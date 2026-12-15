# Model validation in base R

Use two small fictional datasets to compare models on held-out observations and choose a test split for repeated measurements. The scripts contain all the data and use base R. They run offline once R is installed.

[Download the practice kit (ZIP)](https://raw.githubusercontent.com/israeldi/israeldi/main/r-practice-kit/r-model-validation-practice-kit.zip) · [Read both lessons online](https://israeldi.github.io/r-tutorials/)

## Run the exercises

Extract the ZIP and open a terminal in the extracted folder. Run each command separately. In RStudio, you can open each `.R` file and select **Source** instead.

```sh
Rscript --vanilla regression-check.R
Rscript --vanilla group-split-check.R
```

## 1. Compare regression models on observations they did not train on

Before running the script, predict which model will do best at seven practice hours, beyond the training data’s maximum of six. Run the script, then use the held-out table to compare predictions with observations. Which approach continues the fitted trend at seven hours? Which averages the nearest training observations?

| Model | Held-out mean absolute error | Prediction at seven hours |
| --- | ---: | ---: |
| Training mean | 6.44 min | 43.33 min |
| Linear regression | 0.57 min | 32.53 min |
| Three neighbors | 3.11 min | 39.00 min |

The linear fit does best on these three held-out cases. For a follow-up, change only the third test observation’s practice hours to `5.5` and its observed time to `37`. Compare the new errors and explain what the changed test case measures. Restore the starting values before comparing with the table above. [Full regression lesson](https://israeldi.github.io/r-tutorials/compare-regression-models-on-held-out-data/)

## 2. Test on machines the model has never seen

Before running the script, predict how many machines appear in both training and testing under each split. Point to one shared machine in the row split and one held-out machine in the group split.

| Split | Machines in both sets | Mean absolute error |
| --- | ---: | ---: |
| By row | 6 | 1.00 min |
| By machine | 0 | 30.83 min |

The machine split matches the goal of predicting for unseen machines. In this example the split also changes the feature coverage, so the two scores cannot isolate the effect of overlapping machine IDs. For a follow-up, choose a different set of three training machines and hold out the other three in the same way. Update the fixed expected values or print the results before the assertions. Check for zero overlap and compare the test vibrations with the training range. [Full grouped-validation lesson](https://israeldi.github.io/r-tutorials/split-repeated-measurements-by-group/)

## Use it with a group

Allow about 25 minutes. Give the group three minutes to predict the results, seven minutes per exercise, and eight minutes to compare what each test set represents. Show the tables after participants record their predictions. Finish by asking them to name the unit they would hold out for a new customer, patient, machine, or other repeated group in their own project.

For continued practice, [browse the optional Statistical Learning in R workbook and free sample](https://israeldi.github.io/statistical-learning-in-r/).
