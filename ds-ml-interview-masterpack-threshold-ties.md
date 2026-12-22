# Model evaluation: what if the score ties at the review limit?

A free, fictional companion to the [review-cap threshold exercise](https://israeldi.github.io/data-science-ml-interview-masterpack/). Prepared with AI assistance. This exercise uses ten fictional scores and observed binary labels; it is not evidence of model performance in production.

## Question

Your review queue allows at most four events. Three events score above 0.64, and two have exactly 0.64. Can you fill four slots using only an inclusive score threshold without breaking ties?

| Score | Observed label |
| ---: | ---: |
| 0.91 | 1 |
| 0.82 | 0 |
| 0.70 | 0 |
| 0.64 | 1 |
| 0.64 | 0 |
| 0.51 | 0 |
| 0.41 | 1 |
| 0.33 | 0 |
| 0.22 | 0 |
| 0.07 | 0 |

Test on paper or in a calculator. The classifier flags every score greater than or equal to the threshold.

| Threshold | Reviews | True positives | Precision | Recall |
| ---: | ---: | ---: | ---: | ---: |
| 0.641 | 3 | 1 | 33.33% | 33.33% |
| 0.640 | 5 | 2 | 40.00% | 66.67% |

**Answer:** no threshold alone can flag exactly four. If the cap is hard and the only rule is a threshold, review three. If the system supports ranking and a predetermined tie-breaker independent of the unknown label, it can fill four. The fourth selection might catch the other positive or the negative; don't use observed labels to cheat when constructing a production decision.

Test any tie-breaker and the chosen rule on separately held-out data. Define whether a capacity cap is per day, shift or other interval. A review queue with no flagged events has undefined precision; with no actual positives recall is undefined. Don't report these as measured zero. The observed evaluation labels are assumed available only for validation, not decision-making.

## Verification

Seven independently computed arithmetic checks covered the original three thresholds, the two tied-score thresholds above, no flagged events and no actual positives. The example is a small worked exercise, not a claim of measured business value or an executed Python notebook.

[Explore more free practice exercises](https://israeldi.github.io/practice/) or the optional [Data Science & ML Interview Masterpack](https://israeldi.github.io/data-science-ml-interview-masterpack/).
