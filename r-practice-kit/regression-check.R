train <- data.frame(hours = 1:6, minutes = c(51, 48, 44, 43, 39, 35))
test <- data.frame(hours = c(1.5, 4.5, 7), minutes = c(50, 41, 33))

fit <- lm(minutes ~ hours, data = train)
near_mean <- function(hours) {
  closest <- order(abs(train$hours - hours), train$hours)[1:3]
  mean(train$minutes[closest])
}
predictions <- data.frame(
  baseline = rep(mean(train$minutes), nrow(test)),
  linear = predict(fit, newdata = test),
  neighbors = vapply(test$hours, near_mean, numeric(1))
)
print(round(cbind(test, predictions), 2), row.names = FALSE)

mae <- vapply(predictions, function(values) {
  mean(abs(values - test$minutes))
}, numeric(1))
print(round(mae, 2))
