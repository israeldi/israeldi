# One failed rule each. Two different problems.

Both fictional PDFs below fail PDF/A-2b with one failed rule and one failed check. Their rendered pages are identical at 110 DPI. Read the rule IDs to find what changed.

| File | Failed rule | Finding |
| --- | --- | --- |
| [PDF B](https://raw.githubusercontent.com/israeldi/flamingo-api-examples/4492b59dc951cc82ee9cc7018f7bd8e139ee6cdf/archiveproof/archive-after.pdf) | ISO 19005-2:2011, clause 6.6.2.1, test 1 | The PDF catalogue is missing the required XMP metadata stream. |
| [PDF C](archiveproof-wrong-pdfa-part.pdf) | ISO 19005-2:2011, clause 6.6.4, test 2 | The document's XMP declares PDF/A part 3. The test requires part 2. |

PDF C changes one metadata character in the original passing sample. The printed sentence about losing XMP still describes PDF B. PDF C retains its XMP and declares the wrong part. The table reports a fresh local run with veraPDF 1.30.3, separate from the recorded ArchiveProof API comparison shown in the interactive exercise. [Verify the file hashes and results](archiveproof-equal-counts-verification.json)

## Reproduce the check

Download the two files above. Save the first as `archive-after.pdf` and the second as `archiveproof-wrong-pdfa-part.pdf`. With veraPDF available on your path, select the same profile for each file.

```sh
verapdf --flavour 2b --format xml archive-after.pdf > pdf-b.xml
verapdf --flavour 2b --format xml archiveproof-wrong-pdfa-part.pdf > pdf-c.xml
```

Check `isCompliant`, `failedRules`, and the rule's `clause` and `testNumber` in each report. If you compare revision reports by rule identity, this case shows one resolved rule and one added rule. A comparison by total alone would show zero change. [veraPDF's command-line guide](https://docs.verapdf.org/cli/validation/)

[Open the visual exercise](README.md) · [Read the ArchiveProof guide](https://israeldi.github.io/archiveproof/)
