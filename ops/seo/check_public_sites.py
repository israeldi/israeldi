#!/usr/bin/env python3
"""Read-only, bounded checks of the public URLs explicitly listed in sites.json."""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from datetime import datetime, timezone
from html import escape
from html.parser import HTMLParser
from http.client import HTTPException
import ipaddress
import json
from pathlib import Path
import re
import socket
import ssl
import sys
from urllib.error import HTTPError, URLError
from urllib.parse import urljoin, urlsplit, urlunsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener
import xml.etree.ElementTree as ET

USER_AGENT = "PortfolioSEOHealth/1.0 (+https://github.com/israeldi/israeldi/tree/main/ops/seo)"
BODY_LIMIT = 2_500_000
UNCERTAIN_HTTP = {401, 403, 408, 425, 429}


def uncertain_status(status: int | None) -> bool:
    return status in UNCERTAIN_HTTP or (status is not None and 500 <= status <= 599)


def normal_url(value: str, base: str = "") -> str:
    parsed = urlsplit(urljoin(base, value))
    return urlunsplit((parsed.scheme.lower(), parsed.netloc.lower(), parsed.path or "/", parsed.query, ""))


def origin(value: str) -> str:
    parsed = urlsplit(value)
    return f"{parsed.scheme.lower()}://{parsed.netloc.lower()}"


class ScopeRedirect(HTTPRedirectHandler):
    max_redirections = 5
    max_repeats = 1

    def __init__(self, allowed_origins: set[str]):
        self.allowed_origins = allowed_origins

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        if origin(newurl) not in self.allowed_origins or urlsplit(newurl).username:
            raise ValueError("Redirect leaves the public allowlist; not followed")
        return super().redirect_request(req, fp, code, msg, headers, newurl)


@dataclass
class Response:
    url: str
    status: int | None = None
    final_url: str = ""
    headers: dict[str, str] = field(default_factory=dict)
    body: bytes = b""
    problem: str | None = None

    def text(self) -> str:
        return self.body.decode("utf-8-sig", errors="replace")


def fetch(url: str, allowed_origins: set[str], timeout: float = 12) -> Response:
    result = Response(url=url, final_url=url)
    try:
        request = Request(url, headers={"User-Agent": USER_AGENT, "Accept-Encoding": "identity"})
        opener = build_opener(ScopeRedirect(allowed_origins))
        try:
            response = opener.open(request, timeout=timeout)
        except HTTPError as exc:
            response = exc
        with response:
            result.status = response.status
            result.final_url = normal_url(response.geturl())
            result.headers = {
                key.lower(): ", ".join(response.headers.get_all(key))
                for key in {key.lower() for key in response.headers.keys()}
            }
            result.body = response.read(BODY_LIMIT + 1)
            if len(result.body) > BODY_LIMIT:
                result.problem = f"Response exceeds the {BODY_LIMIT}-byte inspection limit"
                result.body = b""
            elif result.headers.get("content-encoding", "identity").lower() != "identity":
                result.problem = "Server ignored identity encoding; content was not inspected"
                result.body = b""
    except (URLError, TimeoutError, socket.timeout, ssl.SSLError, HTTPException, OSError, ValueError) as exc:
        # Deliberately omit raw exception text, cookies, response headers and raw HTML from reports.
        result.problem = f"Request could not be verified ({type(exc).__name__})"
    return result


def fetch_many(urls: list[str], allowed_origins: set[str], timeout: float, workers: int) -> dict[str, Response]:
    unique = list(dict.fromkeys(urls))
    with ThreadPoolExecutor(max_workers=min(max(workers, 1), 4)) as pool:
        return dict(zip(unique, pool.map(lambda url: fetch(url, allowed_origins, timeout), unique)))


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.titles: list[str] = []
        self.h1: list[str] = []
        self.meta: dict[str, list[str]] = defaultdict(list)
        self.canonicals: list[str] = []
        self.links: list[str] = []
        self.schemas: list[str] = []
        self._title = False
        self._h1 = False
        self._json = False

    def handle_starttag(self, tag, attrs):
        attrs = {key.lower(): value or "" for key, value in attrs}
        if tag == "title":
            self.titles.append("")
            self._title = True
        elif tag == "h1":
            self.h1.append("")
            self._h1 = True
        elif tag == "meta":
            self.meta[attrs.get("name", attrs.get("property", "")).lower()].append(attrs.get("content", ""))
        elif tag == "link" and "canonical" in attrs.get("rel", "").lower().split():
            self.canonicals.append(attrs.get("href", ""))
        elif tag == "a" and attrs.get("href"):
            self.links.append(attrs["href"])
        elif tag == "script" and attrs.get("type", "").lower().split(";")[0].strip() == "application/ld+json":
            self.schemas.append("")
            self._json = True

    def handle_endtag(self, tag):
        if tag == "title":
            self._title = False
        elif tag == "h1":
            self._h1 = False
        elif tag == "script":
            self._json = False

    def handle_data(self, data):
        if self._title:
            self.titles[-1] += data
        if self._h1:
            self.h1[-1] += data
        if self._json:
            self.schemas[-1] += data


def header_canonicals(value: str) -> list[str]:
    # Commas within a quoted parameter or <URI> are not link separators.
    parts, start, quote, angle, escaped = [], 0, None, False, False
    for index, char in enumerate(value):
        if quote:
            if escaped:
                escaped = False
            elif char == "\\":
                escaped = True
            elif char == quote:
                quote = None
        elif char in {'"', "'"} and not angle:
            quote = char
        elif char == "<":
            angle = True
        elif char == ">":
            angle = False
        elif char == "," and not angle:
            parts.append(value[start:index])
            start = index + 1
    parts.append(value[start:])
    result = []
    for part in parts:
        match = re.match(r"\s*<([^>]+)>(.*)$", part)
        if not match:
            continue
        relation = re.search(r'''(?:^|;)\s*rel\s*=\s*(?:"([^"]*)"|'([^']*)'|([^;\s,]+))''', match[2], re.I)
        if relation and "canonical" in next(group for group in relation.groups() if group is not None).lower().split():
            result.append(match[1])
    return result


def has_noindex(value: str) -> bool:
    return bool(re.search(r"(?:^|[,;:\s])(?:noindex|none)(?:$|[,;\s])", value.lower()))


class Robots:
    """The allow/disallow, wildcard and end-anchor rules used by the monitored sites."""

    def __init__(self, text: str):
        self.groups: list[dict] = []
        self.sitemaps: list[str] = []
        current = {"agents": [], "rules": []}
        for line in text.splitlines():
            key, sep, value = line.split("#", 1)[0].partition(":")
            if not sep:
                continue
            key, value = key.strip().lower(), value.strip()
            if key == "sitemap":
                self.sitemaps.append(value)
            elif key == "user-agent":
                if current["rules"]:
                    self.groups.append(current)
                    current = {"agents": [], "rules": []}
                current["agents"].append(value.lower())
            elif key in {"allow", "disallow"} and current["agents"]:
                current["rules"].append((key == "allow", value))
        if current["agents"]:
            self.groups.append(current)

    def allowed(self, url: str, agent: str) -> bool:
        choices = []
        for group in self.groups:
            weights = [0 if name == "*" else len(name) for name in group["agents"] if name == "*" or name in agent.lower()]
            if weights:
                choices.append((max(weights), group["rules"]))
        if not choices:
            return True
        specificity = max(weight for weight, _ in choices)
        target = urlsplit(url).path or "/"
        if urlsplit(url).query:
            target += "?" + urlsplit(url).query
        matches = []
        for weight, rules in choices:
            if weight != specificity:
                continue
            for allow, path in rules:
                if not path:
                    continue
                terminal = path.endswith("$")
                rule = path[:-1] if terminal else path
                pattern = "^" + re.escape(rule).replace(r"\*", ".*") + ("$" if terminal else "")
                if re.search(pattern, target):
                    matches.append((len(rule.replace("*", "")), allow))
        return max(matches, default=(0, True))[1]


def new_check(site: str, url: str, kind: str) -> dict:
    return {"site": site, "url": url, "kind": kind, "observed": {}, "findings": []}


def add(check: dict, severity: str, code: str, detail: str):
    check["findings"].append({"severity": severity, "code": code, "detail": detail})


def check_http(check: dict, response: Response, expected: int = 200) -> bool:
    check["observed"].update(http_status=response.status, final_url=response.final_url)
    if response.problem or uncertain_status(response.status):
        add(check, "unknown", "request_unverified", response.problem or f"HTTP {response.status}; content could not be assessed")
        return False
    if response.status != expected:
        add(check, "error", "unexpected_http_status", f"Expected HTTP {expected}; observed HTTP {response.status}")
        return False
    if normal_url(response.final_url) != normal_url(response.url):
        add(check, "warning", "redirected_url", "The declared URL redirects; review the manifest and links")
    return True


def check_page(check: dict, response: Response, spec: dict):
    if not check_http(check, response):
        return
    if "html" not in response.headers.get("content-type", "").lower():
        add(check, "error", "not_html", "Expected an HTML page")
        return
    page = Page()
    page.feed(response.text())
    titles = [" ".join(title.split()) for title in page.titles]
    title = titles[0] if titles else ""
    if title.lower() in {"just a moment...", "attention required! | cloudflare", "access denied"}:
        add(check, "unknown", "interstitial", "An access/challenge page was returned; no bypass or retry attempted")
        return
    desc = page.meta.get("description", [])
    html_canonicals = [normal_url(url, response.final_url) for url in page.canonicals if url]
    http_canonicals = [normal_url(url, response.final_url) for url in header_canonicals(response.headers.get("link", ""))]
    canonical_set = set(html_canonicals + http_canonicals)
    index_directives = page.meta.get("robots", []) + page.meta.get("googlebot", []) + page.meta.get("bingbot", [])
    index_directives.append(response.headers.get("x-robots-tag", ""))
    noindex = any(has_noindex(value) for value in index_directives)
    check["observed"].update(title=title, description_count=len(desc), h1_count=len(page.h1), html_canonicals=html_canonicals,
                              http_canonicals=http_canonicals, noindex=noindex, jsonld_blocks=len(page.schemas))
    if spec.get("require_metadata", True):
        if len(titles) != 1 or not title:
            add(check, "error", "title_missing_or_duplicate", "Expected one non-empty title")
        if len(desc) != 1 or not desc[0].strip():
            add(check, "error", "description_missing_or_duplicate", "Expected one non-empty meta description")
        if len(page.h1) != 1 or not " ".join(page.h1[0].split()):
            add(check, "warning", "primary_heading", f"Expected one non-empty H1; observed {len(page.h1)}")
    expected_canonical = normal_url(spec.get("canonical", check["url"]), check["url"])
    if not canonical_set and spec.get("require_canonical", True):
        add(check, "error", "missing_canonical", "Neither HTML nor HTTP Link supplies the expected canonical")
    elif len(canonical_set) > 1:
        add(check, "error", "conflicting_canonicals", "HTML/HTTP canonical signals disagree")
    elif canonical_set and canonical_set != {expected_canonical}:
        add(check, "error", "unexpected_canonical", f"Expected canonical {expected_canonical}")
    if len(page.canonicals) > 1:
        add(check, "warning", "multiple_html_canonicals", "More than one HTML canonical tag is present")
    policy = spec.get("indexing", "index")
    if policy == "index" and noindex:
        add(check, "error", "unexpected_noindex", "A page intended for search has a noindex/none directive")
    elif policy == "noindex" and not noindex:
        add(check, "error", "missing_expected_noindex", "The intentional noindex rule is absent")
    for block in page.schemas:
        try:
            json.loads(block)
        except (ValueError, TypeError):
            add(check, "error", "invalid_jsonld", "A JSON-LD block does not parse as JSON")
    for name in ("og:image", "twitter:image"):
        for value in page.meta.get(name, []):
            if urlsplit(value).scheme not in {"http", "https"}:
                add(check, "warning", "relative_social_image", f"{name} is not an absolute HTTP(S) URL")
    links = {normal_url(url, response.final_url) for url in page.links}
    anchored_links = {normal_url(url, response.final_url) + "#" + urlsplit(urljoin(response.final_url, url)).fragment
                      for url in page.links if urlsplit(urljoin(response.final_url, url)).fragment}
    for link in spec.get("required_links", []):
        target = normal_url(link, response.final_url)
        anchor = urlsplit(urljoin(response.final_url, link)).fragment
        target_links = links
        if anchor:
            target += "#" + anchor
            target_links = anchored_links
        if target not in target_links:
            add(check, "error", "missing_important_link", f"Expected a crawlable link to {target}")


def sitemap_locations(text: str) -> tuple[str, list[str]]:
    if text.lstrip().startswith(("https://", "http://")):
        locations = [line.strip() for line in text.splitlines() if line.strip()]
        if not all(urlsplit(loc).scheme in {"http", "https"} and urlsplit(loc).hostname for loc in locations):
            raise ValueError("Plain-text sitemaps require one absolute URL per line")
        return "text", locations
    if "<!DOCTYPE" in text.upper() or "<!ENTITY" in text.upper():
        raise ValueError("DTD/entity declarations are not inspected")
    root = ET.fromstring(text)
    namespace = root.tag.split("}", 1)[0][1:] if root.tag.startswith("{") else ""
    kind = root.tag.rsplit("}", 1)[-1]
    if namespace not in {"", "http://www.sitemaps.org/schemas/sitemap/0.9"} or kind not in {"urlset", "sitemapindex"}:
        raise ValueError("Expected a sitemap urlset or sitemapindex")
    prefix = "{" + namespace + "}" if namespace else ""
    child_name = "url" if kind == "urlset" else "sitemap"
    locations = []
    for child in root.findall(prefix + child_name):
        nodes = child.findall(prefix + "loc")
        if len(nodes) != 1 or not nodes[0].text or not nodes[0].text.strip():
            raise ValueError("Each sitemap entry must have one non-empty loc")
        locations.append(nodes[0].text.strip())
    if not locations:
        raise ValueError("Expected a non-empty sitemap")
    return kind, locations


def validate_manifest(data: dict) -> set[str]:
    if data.get("schema_version") != 1 or not isinstance(data.get("sites"), list):
        raise ValueError("Expected schema_version 1 and a sites array")
    if not 1 <= len(data["sites"]) <= 20:
        raise ValueError("Site count must be between 1 and 20")
    allowed = set()
    total_pages = 0
    for site in data["sites"]:
        base = site["origin"]
        parsed = urlsplit(base)
        if parsed.scheme != "https" or not parsed.hostname or parsed.username or parsed.password or parsed.path or parsed.query or parsed.fragment:
            raise ValueError("Manifest origins must be plain public HTTPS origins")
        try:
            ipaddress.ip_address(parsed.hostname)
            is_ip = True
        except ValueError:
            is_ip = False
        if parsed.hostname == "localhost" or parsed.hostname.endswith(".localhost") or is_ip or re.fullmatch(r"[\d.]+", parsed.hostname):
            raise ValueError("IP and local origins are outside this public monitor")
        allowed.add(base)
        total_pages += len(site.get("pages", []))
        paths = site["sitemaps"] + [p["path"] for p in site["pages"]] + site.get("resources", []) + [site["missing_path"]]
        for path in paths:
            if not path.startswith("/") or path.startswith("//") or urlsplit(path).query or urlsplit(path).fragment:
                raise ValueError("Fetch paths must be relative to their declared origin, without query/fragment")
            if normal_url(path, base).startswith(base + "/echoes-of-eden/"):
                raise ValueError("Echoes is outside this monitor's scope")
    if total_pages > 150:
        raise ValueError("Priority page limit is 150; this is not an unbounded crawler")
    return allowed


def run_checks(manifest: dict, timeout: float = 12, workers: int = 4) -> dict:
    allowed = validate_manifest(manifest)
    checks = []
    infra_urls = [site["origin"] + path for site in manifest["sites"] for path in ["/robots.txt"] + site["sitemaps"]]
    infra = fetch_many(infra_urls, allowed, timeout, workers)
    pages_to_fetch, work = [], []
    for site in manifest["sites"]:
        name, base = site["id"], site["origin"]
        robot_url = base + "/robots.txt"
        robots_check = new_check(name, robot_url, "robots")
        checks.append(robots_check)
        robot = None
        if check_http(robots_check, infra[robot_url]):
            robot = Robots(infra[robot_url].text())
            robots_check["observed"]["sitemaps"] = robot.sitemaps
        declared_sitemaps = {normal_url(base + path) for path in site["sitemaps"]}
        advertised_sitemaps = {normal_url(url) for url in robot.sitemaps} if robot else set()
        uninspected_sitemaps = advertised_sitemaps - declared_sitemaps
        exclusions = {normal_url(item["url"]): item["reason"] for item in site.get("excluded_sitemaps", [])}
        if uninspected_sitemaps:
            robots_check["observed"]["uninspected_sitemaps"] = [
                {"url": url, "reason": exclusions.get(url, "Not in this monitor's declared sitemap set")}
                for url in sorted(uninspected_sitemaps)]
            if uninspected_sitemaps - exclusions.keys():
                add(robots_check, "warning", "sitemap_coverage_changed", "robots.txt advertises an uninspected sitemap; assess and extend the manifest before claiming missing membership")
        site_unverified = bool(infra[robot_url].problem or uncertain_status(infra[robot_url].status))
        sitemap_urls: set[str] = set()
        parsed_sitemaps: set[str] = set()
        index_children = []
        complete_sitemap = robot is not None and not uninspected_sitemaps
        for path in site["sitemaps"]:
            url = base + path
            check = new_check(name, url, "sitemap")
            checks.append(check)
            if not check_http(check, infra[url]):
                complete_sitemap = False
                continue
            try:
                kind, locations = sitemap_locations(infra[url].text())
                parsed_sitemaps.add(normal_url(url))
                if any(origin(loc) != base or urlsplit(loc).fragment for loc in locations):
                    add(check, "error", "sitemap_url_scope", "A sitemap location is not an absolute same-origin URL without a fragment")
                check["observed"].update(sitemap_type=kind, declared_locations=len(locations))
                if kind in {"urlset", "text"}:
                    sitemap_urls.update(normal_url(loc) for loc in locations)
                else:
                    index_children.append((check, set(normal_url(loc) for loc in locations)))
            except (ET.ParseError, ValueError) as exc:
                complete_sitemap = False
                add(check, "error", "invalid_sitemap", f"Sitemap could not be parsed ({type(exc).__name__})")
        child_sitemaps = set().union(*(children for _, children in index_children)) if index_children else set()
        if robot and declared_sitemaps <= parsed_sitemaps:
            for url in sorted(declared_sitemaps - advertised_sitemaps - child_sitemaps):
                add(robots_check, "error", "sitemap_not_advertised", f"Expected {url} to be advertised by robots.txt or a declared sitemap index")
        for check, children in index_children:
            if children - declared_sitemaps:
                complete_sitemap = False
                add(check, "warning", "sitemap_index_not_expanded", "Some child sitemaps are not declared in the manifest; membership checking is incomplete")
        for spec in site["pages"]:
            url = base + spec["path"]
            check = new_check(name, url, spec.get("kind", "page"))
            checks.append(check)
            if spec.get("in_sitemap", True):
                check["observed"]["found_in_inspected_sitemaps"] = url in sitemap_urls
                if url not in sitemap_urls:
                    if complete_sitemap:
                        add(check, "error", "page_missing_from_sitemap", "Expected page is absent from the inspected, complete advertised sitemap set")
                    else:
                        add(check, "unknown", "sitemap_membership_unverified", "Page was not found in inspected maps, but advertised sitemap coverage is incomplete")
            if robot and spec.get("indexing", "index") == "index":
                for bot in ("Googlebot", "bingbot"):
                    if not robot.allowed(url, bot):
                        add(check, "error", "robots_disallows_search", f"robots.txt disallows {bot} for this page")
            if site_unverified:
                add(check, "unknown", "site_access_unverified", "Origin's robots request was unavailable or denied; further page requests were skipped")
            elif robot and not robot.allowed(url, USER_AGENT):
                add(check, "unknown", "robots_disallows_monitor", "The monitor respects robots.txt and did not fetch this URL")
            else:
                pages_to_fetch.append(url)
                work.append((check, spec))
        for path in site.get("resources", []) + [site["missing_path"]]:
            url = base + path
            check = new_check(name, url, "missing_control" if path == site["missing_path"] else "resource")
            checks.append(check)
            if site_unverified:
                add(check, "unknown", "site_access_unverified", "Origin's robots request was unavailable or denied; further page requests were skipped")
            elif robot and not robot.allowed(url, USER_AGENT):
                add(check, "unknown", "robots_disallows_monitor", "The monitor respects robots.txt and did not fetch this URL")
            else:
                pages_to_fetch.append(url)
                work.append((check, None))
    responses = fetch_many(pages_to_fetch, allowed, timeout, workers)
    for check, spec in work:
        if spec is not None:
            check_page(check, responses[check["url"]], spec)
        else:
            check_http(check, responses[check["url"]], 404 if check["kind"] == "missing_control" else 200)
    titles = defaultdict(list)
    for check in checks:
        if check["kind"] == "page" and check["observed"].get("title"):
            titles[(check["site"], check["observed"]["title"])].append(check)
    for duplicates in titles.values():
        if len(duplicates) > 1:
            for check in duplicates:
                add(check, "warning", "shared_page_title", "Another monitored page on this site has the same title; assess intent before changing it")
    counts = Counter(finding["severity"] for check in checks for finding in check["findings"])
    for check in checks:
        severities = {finding["severity"] for finding in check["findings"]}
        check["status"] = next((label for severity, label in [("error", "FAIL"), ("unknown", "UNKNOWN"), ("warning", "WARN")] if severity in severities), "PASS")
    return {
        "schema_version": 1,
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "scope": {"sites": len(manifest["sites"]), "priority_pages": sum(len(site["pages"]) for site in manifest["sites"]),
                  "checks": len(checks), "full_site_crawl": False, "maximum_workers": min(max(workers, 1), 4)},
        "status": "FAIL" if counts["error"] else "INCOMPLETE" if counts["unknown"] else "PASS",
        "finding_counts": {key: counts[key] for key in ("error", "unknown", "warning")},
        "checks": checks,
        "limits": ["Checks only manifest URLs and declared sitemap membership, not every linked page or sitemap URL.",
                   "Advertised out-of-scope sitemaps are recorded; missing membership is unknown when those maps remain uninspected.",
                   "Does not run browser JavaScript, access accounts, measure rankings, traffic, conversions or sales.",
                   "Network denials, rate limits, server errors and timeouts are unknown coverage, not zero traffic or proof of deindexing.",
                   "Syntactic JSON-LD checks do not establish rich-result eligibility."]
    }


def markdown(report: dict) -> str:
    def safe(value):
        return escape(str(value)).replace("|", "&#124;").replace("\n", " ")
    lines = [f"# Public SEO health: {report['status']}", "", f"Observed: {report['generated_at_utc']}", "",
             f"{report['scope']['sites']} sites; {report['scope']['priority_pages']} priority pages; {report['scope']['checks']} bounded checks.", "",
             "This is a public technical check, not a ranking, traffic, conversion, or sales report.", "",
             "| Site | URL | Result | Finding |", "|---|---|---|---|"]
    findings = [(check, finding) for check in report["checks"] for finding in check["findings"]]
    if findings:
        for check, finding in findings:
            lines.append(f"| {safe(check['site'])} | {safe(check['url'])} | {safe(finding['severity'])} | {safe(finding['code'])}: {safe(finding['detail'])} |")
    else:
        lines.append("| All monitored sites | Explicit manifest only | PASS | No checked regressions observed |")
    lines += ["", "## Coverage", "", "| Site | Checks | Pass | Warn | Unknown | Fail |", "|---|---:|---:|---:|---:|---:|"]
    for site in sorted({check["site"] for check in report["checks"]}):
        counts = Counter(check["status"] for check in report["checks"] if check["site"] == site)
        lines.append(f"| {safe(site)} | {sum(counts.values())} | {counts['PASS']} | {counts['WARN']} | {counts['UNKNOWN']} | {counts['FAIL']} |")
    lines += ["", "## Interpretation", ""] + [f"- {limit}" for limit in report["limits"]]
    lines += ["- FAIL means a checked expectation failed. INCOMPLETE means some requests could not be verified. Neither is an instruction to rewrite a page automatically.",
              "- The JSON artifact contains per-URL observations. Investigate the exact finding before making a source change.", ""]
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", type=Path, default=Path(__file__).with_name("sites.json"))
    parser.add_argument("--output", type=Path, default=Path("seo-health-report"))
    parser.add_argument("--timeout", type=float, default=12)
    parser.add_argument("--workers", type=int, choices=range(1, 5), default=4)
    args = parser.parse_args()
    if not 1 <= args.timeout <= 30:
        parser.error("--timeout must be between 1 and 30 seconds")
    manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
    report = run_checks(manifest, args.timeout, args.workers)
    args.output.mkdir(parents=True, exist_ok=True)
    (args.output / "report.json").write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (args.output / "report.md").write_text(markdown(report), encoding="utf-8")
    print(json.dumps({"status": report["status"], "scope": report["scope"], "findings": report["finding_counts"], "report": str(args.output / "report.md")}))
    return 1 if report["status"] == "FAIL" else 2 if report["status"] == "INCOMPLETE" else 0


if __name__ == "__main__":
    sys.exit(main())
