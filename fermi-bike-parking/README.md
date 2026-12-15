# How many bike spaces? A Fermi problem

A library gets about 80 visitors per hour during a busy period. Suppose 20% arrive by bike and stay an average of 45 minutes. How many bikes would you expect to be parked at once?

Take a minute to estimate before opening the solution. Keep the units in your calculation.

[Play the 20-second classroom teaser](https://israeldi.github.io/quantlab/fermi/bike-parking/library-bike-parking-teaser.mp4) · [Run the free bike-parking exercise](https://israeldi.github.io/quantlab/fermi/bike-parking/)

<details>
<summary>Check the worked solution</summary>

1. Find the bike arrivals. **80 visitors/hour × 20% = 16 bikes/hour.**
2. Convert the average visit. **45 minutes ÷ 60 = 0.75 hours.**
3. Multiply the arrival rate by the time each bike stays. **16 bikes/hour × 0.75 hours = 12 bikes parked on average.**

That estimate assumes a steady arrival rate in the busy period and one bike per cyclist. An average of 12 can still leave some moments with more than 12 bikes parked.
</details>

## Change one assumption

If the average visit lasts 90 minutes, the estimate becomes **24 parked bikes**, with the other guesses held fixed. If 10% rather than 20% of visitors bike, the baseline falls to **6 parked bikes**, using the original 45-minute visit.

To replace a guess with evidence, count the occupied spaces at intervals during a few busy periods. Compare the observed average and highest count with your estimate before deciding on a rack size.

[Download the interactive exercise](fermi-bike-parking.html) and open it in a browser to check your answer and try other assumptions. [Review the Quant Lab Fermi guide](https://israeldi.github.io/quantlab/fermi/).

[Download the 18-second preview](fermi-bike-parking-preview.mp4) or [open the cover image](fermi-bike-parking-preview-cover.jpg).
