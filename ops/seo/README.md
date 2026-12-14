# Public SEO health checks

This directory monitors an explicit set of public product, learning, and demonstration URLs. It reports technical regressions that could interrupt discovery or a useful visitor path. It does not estimate rankings, search demand, traffic, purchases, or revenue.

## What runs automatically

The **Public SEO health** GitHub Actions workflow runs on the default `main` branch:

- Daily at **6:37 a.m. America/Detroit**, using the documented timezone-aware schedule.
- When this monitor or its workflow changes on `main`.
- When the owner chooses **Run workflow** in Actions.

It uses a standard `ubuntu-latest` runner, Python's standard library, read-only repository permission, and no account credentials, API keys, paid APIs, or installed Python dependencies. It never edits a site, sends a search-engine submission, creates an issue, writes a comment, or commits files. Only declared public URLs are requested. Public reports contain URL observations and findings; no raw HTML, cookies, private analytics, or request credentials are retained.

Each run has an eight-minute limit and at most four simultaneous network requests. Individual GET requests have a 12-second timeout and a 2.5 MB body limit. Redirects outside the explicit origin allowlist are not followed. GET is intentional: some managed sites do not implement HEAD consistently.

The job summary contains `report.md`; the `seo-health-<run id>` artifact retains that report and the machine-readable `report.json` for 30 days. The JSON includes all checked URLs, including passing observations. The run fails on a failed expectation or incomplete network coverage so these cases do not silently look healthy.

## What is checked

- HTTP responses for the priority pages and selected public resources.
- Existing robots files, sitemap declarations, XML/plain-text sitemaps, and expected priority-page membership.
- Search-bot allow/disallow rules and accidental `noindex` directives on pages intended for search.
- Titles, descriptions, primary headings, syntactically valid JSON-LD, and selected important links.
- HTML and HTTP `Link: ...; rel="canonical"` signals, including disagreements between them.
- Absolute social-image URLs when sharing-image fields are present.
- Expected HTTP 404 responses for one deliberately nonexistent path per origin.

The manifest is the scope. This is **not** a complete crawl: it does not request every sitemap URL or every outbound link, render JavaScript, test checkout, validate every structured-data vocabulary, or establish search-engine indexing. A sitemap index is recognized but not recursively followed; declare its child sitemap paths if membership checking is needed. Image/video extension locations are not mistaken for page URLs. If robots.txt advertises an uninspected sitemap, the report records that coverage gap and cannot declare an unfound page absent. Known excluded maps are recorded with their reasons; newly advertised maps produce a warning to update the manifest.

The original EditionReceipt HTML evidence report is an artifact, so marketing metadata is not required. The Python exercise embed intentionally has `noindex` and points to its parent lesson. The Reconcile application uses a canonical HTTP Link header so its released HTML can remain unchanged. These are documented expectations, not hidden global exclusions. The portfolio's HTML library is intentionally outside its main sitemap; its tags archive explicitly declares `sitemap: false` in the published source, while its other metadata is still checked. Echoes of Eden is outside this monitor's scope. The one Echoes sitemap and two cross-origin sitemap declarations are recorded as uninspected with explicit reasons, and cannot support an assertion that a URL is absent from all advertised maps.

## Interpret the result

- **PASS:** No checked error or incomplete request was observed. Warnings can still warrant a contextual review.
- **FAIL:** A checked expectation failed, such as an important page returning 404, a changed canonical target, malformed structured data, or a lost required link.
- **INCOMPLETE / UNKNOWN:** A request timed out, was denied or rate limited, returned a server error, exceeded the inspection bound, or could not otherwise be verified. It does not mean zero traffic or that a page has been deindexed.

The checker never retries an access challenge or rate-limit response. A weekly review should inspect the exact finding and repeat only a justified check before fixing source. Changes to intentional canonical/noindex policies must update the manifest in the same reviewed change. Keep product claims and pricing independent of this technical checker.

## Run locally

From the repository root with Python 3.10 or later:

```bash
python3 -m unittest discover -s ops/seo -p 'test_*.py' -v
python3 ops/seo/check_public_sites.py --output seo-health-report
```

Exit codes: `0` for a complete pass, `1` for failed expectations, `2` for incomplete coverage. Test fixtures run offline.

## Operational limits and maintenance

GitHub schedules can be delayed or dropped under load; 6:37 is a requested execution time, not a delivery guarantee. GitHub also disables scheduled workflows in public repositories after 60 days without repository activity. The regular SEO review should check that the workflow is enabled and inspect its last run. Do not create meaningless commits to keep it alive. A fresh run can be requested manually when necessary.

Review the manifest when a page moves, a product changes, or a new important resource is published. Update the immutable action pins through the normal reviewed maintenance process. A network error is not permission to disable TLS validation or bypass a site's controls.

Official references:

- [GitHub scheduled workflows, timezone behavior and inactivity limits](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule)
- [GitHub workflow permissions](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#permissions)
- [Official upload-artifact action](https://github.com/actions/upload-artifact)
- [Google crawlable links](https://developers.google.com/search/docs/crawling-indexing/links-crawlable)
- [Google canonical URLs, including HTTP headers](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls)
