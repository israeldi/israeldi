# How Citi Bike’s trip mix changed

NYC reported **45.621 million Citi Bike trips in fiscal 2025 and 45.531 million in fiscal 2026**. Over the same period, pedal-assist trips grew by about **1.30 million** and classic trips fell by about **1.39 million**. Pedal-assist accounted for **71.4%** of the reported rides in the latest fiscal year. [NYC Mayor’s Management Report, DOT table on printed page 349](https://www.nyc.gov/assets/operations/downloads/pdf/mmr2026/dot.pdf#page=7)

![From FY2025 to FY2026, pedal-assist rides rose by 1.303 million, classic rides fell by 1.392 million, and total trips fell by 90,000. Pedal-assist rose from 31.1% of trips in FY2022 to 71.4% in FY2026.](citi-bike-fiscal-trip-mix.png)

| Reported measure | Fiscal 2025 | Fiscal 2026 | Change |
| --- | ---: | ---: | ---: |
| Pedal-assist trips | 31.184M | 32.487M | +1.303M |
| Classic trips | 14.436M | 13.044M | −1.392M |
| All trips | 45.621M | 45.531M | −0.090M |

The city reports values rounded to thousands. The all-trips figure uses the city's published total. The changes for the two individual types add to −89,000 due to rounding. An individual rider or bike can account for multiple trips. The latest fiscal year ran from July 1, 2025, through June 30, 2026. [NYC’s fiscal-year reporting period](https://www.nyc.gov/mayors-office/news/2026/09/more-affordable--safer--better-run--mayor-mamdani-s-first-manage)

## Try the arithmetic

Divide the FY2026 pedal-assist count by the published FY2026 total. Using 32,487 ÷ 45,531 gives about 71.4%. Do the same for FY2022 to get 31.1%. [Five-year source table transcribed as CSV](citi-bike-fiscal-trips.csv)

With Matplotlib installed, run `python3 plot-citi-bike-trip-mix.py` to reproduce the chart. The [Python plot script](plot-citi-bike-trip-mix.py) calculates the share from the CSV and draws each bar from the change in reported count. The chart and accompanying copy were produced with AI assistance. [Earlier calendar-year exercise on trips per day](../citi-bike-2024-trip-rates/)
