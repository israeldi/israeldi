# Can your forecast see tomorrow?

The same four test days yield two very different mean absolute errors. A forecast using only the preceding two days scores **11.25 orders**. An interpolation that uses tomorrow’s actual orders scores **3.75 orders**. The second number answers a retrospective question.

[Inspect which orders were available on each forecast day](https://israeldi.github.io/r-tutorials/forecast-before-tomorrow/) in the browser.

![Actual orders and the two estimates on four scored days](forecast-before-tomorrow.png)

## Compare predictions on the same days

A fictional shop recorded **20, 20, 20, 50, 50, 50, 50, 50** orders over eight days. The goal is to forecast each day's volume before that day starts. For the example, keep the four evaluation targets fixed at days 4 through 7.

| Target | Actual | Average of the previous two days | Average of yesterday and tomorrow |
| --- | ---: | ---: | ---: |
| Day 4 | 50 | 20 | 35 |
| Day 5 | 50 | 35 | 50 |
| Day 6 | 50 | 50 | 50 |
| Day 7 | 50 | 50 | 50 |
| **Mean absolute error** | | **11.25** | **3.75** |

Before day 4, the only two inputs to the first estimate are the 20 orders each from days 2 and 3. The second estimate uses 20 from day 3 and 50 from day 5. Day 5 has yet to happen. That later value lets the interpolation react to the jump ahead of time.

For a missing historical value, averaging neighbors can be a reasonable starting point once both neighbors exist. For a forecast, ask when each input first became available. Run that check again when an input is an aggregate, a revised value, or an attached file from another source. Use the same forecast origins and targets when comparing candidate methods. [Forecasting: Principles and Practice, time series cross-validation](https://otexts.com/fpp3/tscv.html)

## Reproduce it in base R

Download [forecast-before-tomorrow.R](forecast-before-tomorrow.R) and run it with base R. It prints every estimate and absolute error. Pass a PNG filename to save the chart.

```sh
Rscript forecast-before-tomorrow.R
Rscript forecast-before-tomorrow.R forecast-before-tomorrow.png
```

For a second experiment, keep the same targets and move the jump from day 4 to day 6. Inspect the rows to see when the estimate first responds and which inputs were available on each date.
