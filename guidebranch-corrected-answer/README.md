# Change one answer. Check the whole support summary.

![The original CSV export path and the corrected queued-export path end with different guidance.](guidebranch-replay-corrected-answer-share.jpg)

The fictional TableNest guide asks whether a CSV file appeared. Start on the file-present path, then return to the first question and correct the answer. Check the exported path as well as the on-screen guidance.

| Replay | Path saved in the JSON | Next step |
| --- | --- | --- |
| [Original](GuideBranch-Original-Path.json) | File appeared → it opened → headings matched | Review the downloaded rows |
| [Corrected](GuideBranch-Corrected-Path.json) | No file appeared → Export queued was displayed | Wait for the existing export |
| [Uncertain](GuideBranch-Uncertain-Path.json) | Not sure whether a file appeared | Ask the support owner |

An opening-file answer and a matching-headings answer would be stale after the initial correction. The guide drops both and exports only the current observations. The corrected JSON from a browser download matched the public guide’s reader runtime byte for byte.

[Try the browser replay and compare three downloads](https://israeldi.github.io/guidebranch/replay-a-corrected-answer/) · [Replay the fictional guide](https://guidebranch-demo.idiego612.chatgpt.site/) · [Read the original GuideBranch coverage-check example](https://israeldi.github.io/guidebranch/)
