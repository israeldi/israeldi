# Average error per reading or per machine?

[Compare both averages in your browser](https://israeldi.github.io/r-tutorials/average-error-across-groups/).

Two machines were held out during training. Machine A has eight test readings, and machine B has two. A’s mean absolute error is **1** and B’s is **9**. Which error should go in your report?

| Held-out machine | Test readings | Mean absolute error |
| --- | ---: | ---: |
| A | 8 | 1 |
| B | 2 | 9 |

**For a typical reading in this test set**, average all ten absolute errors. Machine A contributes eight of those errors. The result is `(8 × 1 + 2 × 9) ÷ 10 = 2.6`.

**For a typical machine in this test set**, calculate each machine’s mean absolute error and give the two machines equal weight. The result is `(1 + 9) ÷ 2 = 5.0`.

Choose the unit of evaluation before comparing models. If large machines also generate more readings in production, the reading-weighted score may describe the error a single incoming reading will see. If the goal is to compare how well machines are served, the machine-weighted score gives each one equal influence. Report the group counts and individual errors alongside either average. This fictional test set has two machines, so use it to check the arithmetic.

[Download and run the base R script](R-Error-Across-Uneven-Groups.R). It builds ten fictional predictions, calculates both averages, and checks that weighting the per-machine errors by their reading counts reproduces the per-reading result.

[Run the earlier group split in your browser](https://israeldi.github.io/r-tutorials/run-grouped-splits-in-r/) · [Explore the Statistical Learning in R workbook and sample](https://israeldi.github.io/statistical-learning-in-r/)
