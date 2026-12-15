# Which month was actually busier for Citi Bike?

October had the most recorded trips in 2024. September averaged more trips per day. The calendar is enough to change the answer.

![Monthly Citi Bike trips and daily averages for 2024](citi-bike-2024-trip-rates.png)

## Try the estimate first

If a city bike-share system records about 5 million trips in a month, start with 30 days. That puts it near 167,000 trips per day. Now compare two actual months with different lengths. Which one has the higher daily rate?

| Month | Recorded trips | Days | Trips per day |
| --- | ---: | ---: | ---: |
| September | 5,014,178 | 30 | 167,139 |
| October | 5,145,740 | 31 | 165,992 |

October recorded 131,562 more trips. It also had an extra day. Divide by the number of days to answer the question about a typical day in each month. September’s daily average was about 1,148 trips higher. These are period averages across the trips covered by the report, so they give no estimate of how many bikes a particular station needed at rush hour. [NYC DOT Bike Share Usage Data Report, Q1 2025](https://www.nyc.gov/html/dot/downloads/pdf/bike-share-usage-data-report-q1-2025.pdf)

## One more denominator

NYC DOT reported 44,292,951 qualifying trips initiated in New York City in 2024. Divide by 366 days, then by 1,440 minutes per day, and you get **84.04 trips per minute** averaged across the year. The report covers customer trips longer than 60 seconds from public stations, assigned to a period by start time. [NYC DOT annual table](https://www.nyc.gov/html/dot/downloads/pdf/bike-share-usage-data-report-q1-2025.pdf#page=11)

[Download the 12 monthly counts](citi-bike-2024-trips.csv) · [Reproduce the figure in Python](plot-citi-bike-2024-rates.py) · [Try the separate bike-parking estimation exercise](https://israeldi.github.io/quantlab/fermi/bike-parking/)

[See the follow-up on the fiscal-year shift toward pedal-assist rides](../citi-bike-fiscal-trip-mix/).
