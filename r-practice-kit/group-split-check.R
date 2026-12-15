readings <- data.frame(
  machine = rep(paste0("M", 1:6), each = 2),
  vibration = c(1.00, 1.03, 2.00, 2.03, 3.00, 3.03,
                4.00, 4.03, 5.00, 5.03, 6.00, 6.03),
  repair_minutes = c(20, 21, 50, 51, 30, 29, 60, 59, 40, 41, 80, 79)
)

check_split <- function(train, test) {
  nearest <- vapply(test$vibration, function(value) {
    which.min(abs(train$vibration - value))
  }, integer(1))
  prediction <- train$repair_minutes[nearest]
  list(
    shared_machines = intersect(train$machine, test$machine),
    mae = mean(abs(prediction - test$repair_minutes))
  )
}

by_row <- check_split(
  readings[seq(1, nrow(readings), by = 2), ],
  readings[seq(2, nrow(readings), by = 2), ]
)
by_machine <- check_split(
  readings[readings$machine %in% c("M1", "M2", "M3"), ],
  readings[readings$machine %in% c("M4", "M5", "M6"), ]
)

stopifnot(length(by_row$shared_machines) == 6L,
          length(by_machine$shared_machines) == 0L,
          by_row$mae == 1,
          isTRUE(all.equal(by_machine$mae, 185 / 6)))
print(data.frame(
  split = c("By row", "By machine"),
  overlapping_machines = c(length(by_row$shared_machines), length(by_machine$shared_machines)),
  mean_absolute_error_minutes = round(c(by_row$mae, by_machine$mae), 2)
), row.names = FALSE)
