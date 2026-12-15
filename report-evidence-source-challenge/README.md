# One source changed. Which report needs a recheck?

A fictional image-rendering service corrects a historical warm-start measurement. Its old value was **12.340 seconds**. Before reviewing any numbers, decide which report depends on that measurement.

- **A.** Historical quality summary
- **B.** Release readiness brief
- **C.** Both reports

[Open the live Report Evidence Graph](https://israeldi.github.io/report-evidence-graph-relate/). Under **Source → claim → affected report**, expand **old-1 · 2 paths**. Look at the last word on each path before choosing.

<details>
<summary>Check the answer</summary>

**A. Historical quality summary.** Its historical claim requires this measurement. The release brief records the same source as excluded because its cold-start claim uses a different measurement clock. Review the report that uses the corrected value, then decide whether its historical conclusion changes.

| Report | Claim | Role of this source |
|---|---|---|
| Historical quality summary | Historical warm starts below 10 seconds | Required |
| Release readiness brief | Both required cohorts below 10 seconds | Excluded |

</details>

For a second round, expand **paid-1 · 3 paths** and count the *distinct report names* on the required paths. A single source can feed multiple claims within one report.

[See the original walkthrough and transcript](https://israeldi.github.io/products/report-evidence-graph-demo/) · [Read the exact fictional source fixture](https://github.com/israeldi/report-evidence-graph-relate/blob/d19bf18dd29029bc890d5a5d44e87ce7d8018079/fixtures/demo.json)

[Watch the 15-second preview](report-evidence-source-challenge.mp4)
