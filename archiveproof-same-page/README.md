# Which PDF passes the archive check?

These two fictional PDFs look identical at the rendered page level. Can you tell which one passed its PDF/A-2b check?

![Preview of the fictional archive handoff used by both sample PDFs](archiveproof-page-preview.png)

[Open the interactive PDF/A exercise in your browser](https://israeldi.github.io/archiveproof/same-page/). Use the following steps if you want a local copy.

1. Download [the interactive exercise](archiveproof-same-page.html) using GitHub’s download control and open it in your browser. The HTML contains both previews and the result reveal.
2. Open PDF A and PDF B, then reveal their results. The exercise uses the publicly recorded ArchiveProof comparison and requires no upload or account.
3. Save the [pixel verification record](archiveproof-pixel-verification.json) alongside the HTML if you want to open it through the exercise.

## How the example was checked

I checked the two input hashes against the original ArchiveProof receipt, then checked both embedded XML reports against the published copies. I rendered page one of each PDF with Poppler at 110 DPI and found zero differences across 1,171,170 pixels. The compliance results come from the recorded veraPDF 1.30.3 run against the PDF/A-2b profile.

The visual comparison answers whether the rendered pixels match at those settings. The rule report answers whether the source PDF meets the chosen archival profile. Check which profile your recipient expects and review the source files as part of the same handoff. [Library of Congress PDF/A-2b profile](https://www.loc.gov/preservation/digital/formats/fdd/fdd000322.shtml) · [veraPDF profile selection](https://docs.verapdf.org/cli/validation/)

[Read the ArchiveProof guide](https://israeldi.github.io/archiveproof/) · [Inspect the published source PDFs, receipt, and reports](https://github.com/israeldi/flamingo-api-examples/tree/4492b59dc951cc82ee9cc7018f7bd8e139ee6cdf/archiveproof)

[Continue with one failed rule in each of two PDFs](equal-failure-counts.md) to see why the rule identity matters when the counts are equal.
