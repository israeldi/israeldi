held_out <- data.frame(
  machine = rep(c("A", "B"), c(8, 2)),
  observed = c(101, 98, 105, 102, 99, 103, 104, 100, 106, 96),
  predicted = c(100, 99, 104, 101, 100, 102, 103, 99, 97, 105)
)

held_out$absolute_error <- abs(held_out$observed - held_out$predicted)
group_summary <- aggregate(absolute_error ~ machine, held_out, mean)
names(group_summary)[2] <- "mae"
group_summary$rows <- as.integer(table(held_out$machine)[group_summary$machine])

mae_per_reading <- mean(held_out$absolute_error)
mae_per_machine <- mean(group_summary$mae)

stopifnot(
  isTRUE(all.equal(mae_per_reading, 2.6)),
  isTRUE(all.equal(mae_per_machine, 5)),
  isTRUE(all.equal(weighted.mean(group_summary$mae, group_summary$rows), mae_per_reading))
)

print(group_summary[c("machine", "rows", "mae")], row.names = FALSE)
cat(sprintf("Average per reading: %.1f\n", mae_per_reading))
cat(sprintf("Average per machine: %.1f\n", mae_per_machine))
