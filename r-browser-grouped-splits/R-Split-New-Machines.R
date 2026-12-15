# Six fictional machines from the original grouped-validation lesson.
readings <- data.frame(
  machine = rep(paste0("M", 1:6), each = 2),
  vibration = c(1.00, 1.03, 2.00, 2.03, 3.00, 3.03,
                4.00, 4.03, 5.00, 5.03, 6.00, 6.03),
  repair_minutes = c(20, 21, 50, 51, 30, 29, 60, 59, 40, 41, 80, 79)
)

test_rows <- list(
  "rows" = seq(2, nrow(readings), by = 2),
  "upper" = which(readings$machine %in% c("M4", "M5", "M6")),
  "interior" = which(readings$machine %in% c("M2", "M3", "M5"))
)

evaluate_split <- function(split) {
  indices <- test_rows[[split]]
  stopifnot(length(indices) > 0)
  train <- readings[-indices, ]
  test <- readings[indices, ]
  nearest <- vapply(test$vibration, function(value) {
    which.min(abs(train$vibration - value))
  }, integer(1))
  training_range <- range(train$vibration)
  outside_range <- test$vibration < training_range[1] |
    test$vibration > training_range[2]

  c(
    shared_machines = length(intersect(train$machine, test$machine)),
    outside_training_range = sum(outside_range),
    test_readings = nrow(test),
    mae_minutes = mean(abs(train$repair_minutes[nearest] - test$repair_minutes))
  )
}

results <- t(vapply(
  names(test_rows), evaluate_split, numeric(4L)
))
stopifnot(
  all(results[, "shared_machines"] == c(6, 0, 0)),
  all(results[, "outside_training_range"] == c(1, 6, 0)),
  all(results[, "test_readings"] == 6),
  results["rows", "mae_minutes"] == 1,
  isTRUE(all.equal(results["upper", "mae_minutes"], 185 / 6))
)

if (sys.nframe() == 0L) print(round(results, 2))
