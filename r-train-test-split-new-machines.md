# Has your model already seen the test machines?

A short base R exercise about evaluating a model on machines it has never seen. Three fictional machines each have two readings. Which split tests whether a model will generalize to a new machine?

<details open>
<summary>Watch the 24-second visual example</summary>

![In the row split, machine IDs A, B and C all appear in training and testing. Holding out both readings from machine C eliminates the overlap.](assets/r/r-group-split-new-machines.gif)

</details>

[Download the 24-second MP4](assets/r/r-group-split-new-machines.mp4). [Get the full three-split R exercise](https://github.com/israeldi/israeldi/tree/main/r-browser-grouped-splits).


## Try the two splits

The row split uses the first reading from each machine for training and its second reading for testing. The machine split keeps both readings from machine C in testing and both readings from A and B in training.

```r
readings <- data.frame(
  machine = rep(c("A", "B", "C"), each = 2),
  reading = c(11, 12, 24, 25, 37, 38)
)

row_train <- c(1, 3, 5)
row_test <- c(2, 4, 6)
row_overlap <- intersect(readings$machine[row_train], readings$machine[row_test])

machine_train <- readings$machine != "C"
machine_test <- readings$machine == "C"
machine_overlap <- intersect(
  readings$machine[machine_train], readings$machine[machine_test]
)

row_overlap      # "A" "B" "C"
machine_overlap  # character(0)
```

With the row split, all three test machines appear in training. With the machine split, zero test machines appear in training. Match the split to the question you want the test to answer. Use a machine split for performance on unseen machines. For future readings from known machines, a time-ordered split answers a different question.

**Try one change.** Hold out machine B instead. Verify that the overlap is still zero and that all of B’s readings are in the test set.

Continue with the complete [base R guide to splitting repeated measurements by group](https://israeldi.github.io/r-tutorials/split-repeated-measurements-by-group/), which includes a worked comparison of validation results.
