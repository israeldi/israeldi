# Would this model work on a new machine?

![Six machine cards each have a training reading and a test reading.](r-split-new-machines-browser-share.jpg)

Compare three ways to split 12 fictional readings from six machines, using the same base R nearest-neighbor rule.

[Run the three splits in your browser](https://israeldi.github.io/r-tutorials/run-grouped-splits-in-r/).

| Split | Shared machines | Test readings outside the training range | Mean absolute error |
| --- | ---: | ---: | ---: |
| One reading from each machine | 6 | 1 of 6 | 1.00 min |
| Whole machines at the top of the vibration range | 0 | 6 of 6 | 30.83 min |
| Whole machines inside the vibration range | 0 | 0 of 6 | 29.67 min |

Both whole-machine splits test unseen machines. Checking the vibration range separately shows which test readings require extrapolation beyond the observed training features. The errors compare different sets of readings, so they describe different tests.

[Download the base R script](R-Split-New-Machines.R) · [Read the original grouped-split lesson](https://israeldi.github.io/r-tutorials/split-repeated-measurements-by-group/)

Run the download in base R with `Rscript --vanilla R-Split-New-Machines.R`. No extra R packages are required.
