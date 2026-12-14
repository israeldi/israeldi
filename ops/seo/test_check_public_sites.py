"""Offline cases that protect against misleading SEO results and unsafe crawling."""
import unittest
from unittest.mock import patch

import check_public_sites as seo


URL = "https://example.org/lesson/"
GOOD = b'''<!doctype html><html><head><title>A useful lesson</title>
<meta name="description" content="A worked lesson with a source.">
<link rel="canonical" href="/lesson/"></head><body><h1>A <em>useful</em> lesson</h1>
<a href="/tool/">Try the tool</a><script type="application/ld+json">{"@type":"LearningResource"}</script></body></html>'''


def evaluate(body=GOOD, headers=None, spec=None, status=200):
    response = seo.Response(URL, status, URL, {"content-type": "text/html", **(headers or {})}, body)
    result = seo.new_check("example", URL, "page")
    seo.check_page(result, response, spec or {})
    return result


class PublicSEOTests(unittest.TestCase):
    def test_valid_html_with_nested_heading_and_relative_canonical(self):
        result = evaluate(spec={"required_links": ["/tool/"]})
        self.assertEqual(result["findings"], [])
        self.assertEqual(result["observed"]["h1_count"], 1)

    def test_http_canonical_covers_unmodified_application_html(self):
        body = GOOD.replace(b'<link rel="canonical" href="/lesson/">', b"")
        result = evaluate(body, {"link": '<https://example.org/lesson/>; rel="canonical", </style.css>; rel=preload; as=style'})
        self.assertEqual(result["findings"], [])
        self.assertEqual(result["observed"]["http_canonicals"], [URL])

    def test_conflicting_http_and_html_canonical_is_a_failure(self):
        result = evaluate(headers={"link": '<https://example.org/different/>; rel=canonical'})
        self.assertIn("conflicting_canonicals", [f["code"] for f in result["findings"]])

    def test_http_link_with_quoted_comma_and_uri_comma(self):
        value = '<https://example.org/a,b>; title="A, B"; rel="canonical", <https://example.org/fr/>; rel=alternate'
        self.assertEqual(seo.header_canonicals(value), ["https://example.org/a,b"])

    def test_intentional_noindex_embed_and_parent_canonical(self):
        body = GOOD.replace(b"</head>", b'<meta name="robots" content="noindex,follow"></head>')
        result = evaluate(body, spec={"indexing": "noindex", "canonical": URL, "in_sitemap": False})
        self.assertEqual(result["findings"], [])
        indexable_result = evaluate(body)
        self.assertIn("unexpected_noindex", [f["code"] for f in indexable_result["findings"]])

    def test_evidence_artifact_does_not_require_marketing_metadata(self):
        result = evaluate(b"<html><body><h1>Original evidence</h1></body></html>", spec={
            "require_canonical": False, "require_metadata": False, "indexing": "unspecified"})
        self.assertEqual(result["findings"], [])

    def test_denial_is_unknown_but_missing_page_is_failure(self):
        denied, missing = evaluate(status=403), evaluate(status=404)
        self.assertEqual(denied["findings"][0]["severity"], "unknown")
        self.assertEqual(missing["findings"][0]["severity"], "error")
        self.assertEqual(evaluate(status=507)["findings"][0]["severity"], "unknown")

    def test_invalid_jsonld_and_lost_important_link(self):
        result = evaluate(GOOD.replace(b'{"@type":"LearningResource"}', b'{"@type":'), spec={"required_links": ["/missing/"]})
        self.assertEqual({f["code"] for f in result["findings"]}, {"invalid_jsonld", "missing_important_link"})

    def test_required_anchor_must_match_but_page_only_link_can_use_anchor(self):
        body = GOOD.replace(b'href="/tool/"', b'href="/tool/#wrong"')
        anchored = evaluate(body, spec={"required_links": ["/tool/#needed"]})
        self.assertIn("missing_important_link", [f["code"] for f in anchored["findings"]])
        self.assertEqual(evaluate(body, spec={"required_links": ["/tool/"]})["findings"], [])

    def test_image_extension_is_not_a_page_sitemap_location(self):
        xml = '''<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">
        <url><loc>https://example.org/lesson/</loc><image:image><image:loc>https://cdn.example.org/photo.png</image:loc></image:image></url></urlset>'''
        self.assertEqual(seo.sitemap_locations(xml), ("urlset", [URL]))

    def test_plain_text_sitemap(self):
        self.assertEqual(seo.sitemap_locations(URL + '\nhttps://example.org/tool/\n'),
                         ('text', [URL, 'https://example.org/tool/']))

    def test_robots_specificity_wildcard_end_anchor_and_allow_tie(self):
        robot = seo.Robots("User-agent: *\nDisallow: /private\nAllow: /private/public\nDisallow: /*.pdf$\n"
                           "User-agent: Googlebot\nDisallow: /\nAllow: /lesson/\n")
        self.assertTrue(robot.allowed(URL, "Googlebot"))
        self.assertFalse(robot.allowed("https://example.org/tool/", "Googlebot"))
        self.assertFalse(robot.allowed("https://example.org/private/", "bingbot"))
        self.assertTrue(robot.allowed("https://example.org/private/public/", "bingbot"))
        self.assertFalse(robot.allowed("https://example.org/a.pdf", "bingbot"))
        self.assertTrue(robot.allowed("https://example.org/a.pdf/extra", "bingbot"))
        self.assertTrue(seo.Robots("User-agent: *\nDisallow: /\nAllow: /\n").allowed(URL, "bingbot"))

    def test_cross_origin_redirect_is_not_followed(self):
        with self.assertRaises(ValueError):
            seo.ScopeRedirect({"https://example.org"}).redirect_request(None, None, 302, "", {}, "https://elsewhere.invalid/")

    def test_network_request_uses_get_not_head(self):
        class FakeResponse:
            status = 200
            from email.message import Message
            headers = Message()
            def __enter__(self): return self
            def __exit__(self, *args): pass
            def geturl(self): return URL
            def read(self, size): return GOOD
        with patch.object(seo, "build_opener") as factory:
            factory.return_value.open.return_value = FakeResponse()
            response = seo.fetch(URL, {"https://example.org"})
            request = factory.return_value.open.call_args.args[0]
        self.assertEqual(request.get_method(), "GET")
        self.assertEqual(response.status, 200)

    def test_local_origin_is_rejected(self):
        manifest = {"schema_version": 1, "sites": [{"origin": "https://[::1]"}]}
        with self.assertRaises(ValueError):
            seo.validate_manifest(manifest)

    def test_denied_robots_prevents_additional_page_requests(self):
        base = "https://example.org"
        manifest = {"schema_version": 1, "sites": [{"id": "example", "origin": base,
                    "sitemaps": ["/sitemap.xml"], "pages": [{"path": "/lesson/"}], "missing_path": "/missing"}]}
        sitemap = b'<urlset><url><loc>https://example.org/lesson/</loc></url></urlset>'
        infra = {base + "/robots.txt": seo.Response(base + "/robots.txt", 403, base + "/robots.txt"),
                 base + "/sitemap.xml": seo.Response(base + "/sitemap.xml", 200, base + "/sitemap.xml", {}, sitemap)}
        with patch.object(seo, "fetch_many", side_effect=[infra, {}]) as fetcher:
            result = seo.run_checks(manifest)
        self.assertEqual(fetcher.call_args_list[1].args[0], [])
        self.assertEqual(result["status"], "INCOMPLETE")

    def test_declared_sitemap_children_enable_membership_check(self):
        base = "https://example.org"
        manifest = {"schema_version": 1, "sites": [{"id": "example", "origin": base,
                    "sitemaps": ["/sitemap.xml", "/child.xml"], "pages": [{"path": "/lesson/"}], "missing_path": "/missing"}]}
        robots = b'User-agent: *\nAllow: /\nSitemap: https://example.org/sitemap.xml\n'
        index = b'<sitemapindex><sitemap><loc>https://example.org/child.xml</loc></sitemap></sitemapindex>'
        # The expected lesson is deliberately absent; declaring children must not hide that failure.
        child = b'<urlset><url><loc>https://example.org/another/</loc></url></urlset>'
        infra = {base + "/robots.txt": seo.Response(base + "/robots.txt", 200, base + "/robots.txt", {}, robots),
                 base + "/sitemap.xml": seo.Response(base + "/sitemap.xml", 200, base + "/sitemap.xml", {}, index),
                 base + "/child.xml": seo.Response(base + "/child.xml", 200, base + "/child.xml", {}, child)}
        pages = {URL: seo.Response(URL, 200, URL, {"content-type": "text/html"}, GOOD),
                 base + "/missing": seo.Response(base + "/missing", 404, base + "/missing")}
        with patch.object(seo, "fetch_many", side_effect=[infra, pages]):
            result = seo.run_checks(manifest)
        codes = {f["code"] for c in result["checks"] for f in c["findings"]}
        self.assertIn("page_missing_from_sitemap", codes)
        self.assertNotIn("sitemap_index_not_expanded", codes)
        self.assertNotIn("sitemap_not_advertised", codes)

    def test_uninspected_advertised_sitemap_prevents_false_absence(self):
        base = "https://example.org"
        manifest = {"schema_version": 1, "sites": [{"id": "example", "origin": base,
                    "sitemaps": ["/sitemap.xml"], "pages": [{"path": "/lesson/"}], "missing_path": "/missing"}]}
        robots = b'User-agent: *\nAllow: /\nSitemap: https://example.org/sitemap.xml\nSitemap: https://example.org/companion.xml\n'
        xml = b'<urlset><url><loc>https://example.org/another/</loc></url></urlset>'
        infra = {base + "/robots.txt": seo.Response(base + "/robots.txt", 200, base + "/robots.txt", {}, robots),
                 base + "/sitemap.xml": seo.Response(base + "/sitemap.xml", 200, base + "/sitemap.xml", {}, xml)}
        pages = {URL: seo.Response(URL, 200, URL, {"content-type": "text/html"}, GOOD),
                 base + "/missing": seo.Response(base + "/missing", 404, base + "/missing")}
        with patch.object(seo, "fetch_many", side_effect=[infra, pages]):
            result = seo.run_checks(manifest)
        codes = {f["code"] for c in result["checks"] for f in c["findings"]}
        self.assertIn("sitemap_membership_unverified", codes)
        self.assertIn("sitemap_coverage_changed", codes)
        self.assertNotIn("page_missing_from_sitemap", codes)
        self.assertEqual(result["status"], "INCOMPLETE")


if __name__ == "__main__":
    unittest.main()
