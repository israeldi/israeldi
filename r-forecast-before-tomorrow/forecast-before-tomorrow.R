# A fictional daily-order series. Forecasts are made before each target day.
daily_orders <- c(20, 20, 20, 50, 50, 50, 50, 50)
target_days <- 4:7

# The two most recent actuals are available before the target day.
past_only <- (daily_orders[target_days - 2] + daily_orders[target_days - 1]) / 2

# This interpolates from both sides, including a day after the target.
future_neighbor <- (daily_orders[target_days - 1] + daily_orders[target_days + 1]) / 2
actual <- daily_orders[target_days]

result <- data.frame(day = target_days, actual, past_only, future_neighbor)
result$past_error <- abs(result$actual - result$past_only)
result$future_error <- abs(result$actual - result$future_neighbor)
past_mae <- mean(result$past_error)
future_mae <- mean(result$future_error)

print(result, row.names = FALSE)
cat(sprintf("\nMean absolute error | past-only forecast: %.2f orders\n", past_mae))
cat(sprintf("Mean absolute error | interpolation with tomorrow: %.2f orders\n", future_mae))

write_chart <- function(path) {
  ink <- "#242B32"
  muted <- "#505960"
  paper <- "#F8F6F1"
  past_color <- "#704153"
  future_color <- "#106E66"

  png(path, width = 1575, height = 1000, res = 150, bg = paper)
  on.exit(dev.off())
  par(mar = c(0, 0, 0, 0), family = "sans", xaxs = "i", yaxs = "i")
  plot.new()
  plot.window(xlim = c(0, 100), ylim = c(0, 100))

  text(5, 92, "Can your forecast see tomorrow?", adj = 0,
       cex = 2.45, font = 2, col = ink)
  text(5, 86, "Eight fictional days, the same four targets for both methods", adj = 0,
       cex = 1.28, col = muted)
  text(5, 77, sprintf("%.2f orders MAE", past_mae), adj = 0,
       font = 2, cex = 1.65, col = past_color)
  text(50, 77, sprintf("%.2f orders MAE", future_mae), adj = 0,
       font = 2, cex = 1.65, col = future_color)
  text(5, 72, "Past two days, available at forecast time", adj = 0,
       cex = 1, col = muted)
  text(50, 72, "Yesterday and tomorrow, with future data", adj = 0,
       cex = 1, col = muted)

  day_x <- function(day) 10 + (day - 1) * 12
  order_y <- function(orders) 17 + orders * 0.76
  rect(day_x(4) - 3, order_y(0), day_x(7) + 3, order_y(60),
       border = NA, col = "#EFEBE0")
  for (tick in seq(0, 60, by = 20)) {
    y <- order_y(tick)
    segments(day_x(1), y, day_x(8), y, col = "#D7D3C9")
    text(7.5, y, tick, adj = 1, col = muted, cex = 1)
  }
  text(4.5, 66, "Orders", adj = 0, col = muted, cex = 1)
  text(day_x(5.5), 66, "Four scored days", col = muted, cex = 1)

  days <- seq_along(daily_orders)
  lines(day_x(days), order_y(daily_orders), col = ink, lwd = 3)
  points(day_x(days), order_y(daily_orders), col = ink, pch = 16, cex = 1.2)
  lines(day_x(target_days), order_y(past_only), col = past_color, lwd = 3, lty = 2)
  points(day_x(target_days), order_y(past_only), col = past_color, pch = 17, cex = 1.3)
  lines(day_x(target_days), order_y(future_neighbor), col = future_color, lwd = 2.5, lty = 3)
  points(day_x(target_days), order_y(future_neighbor), col = future_color, pch = 1, cex = 1.8, lwd = 2)
  text(day_x(days), 12.5, paste("Day", days), cex = 1, col = muted)
  points(day_x(1), 5.8, pch = 16, col = ink, cex = 1)
  text(day_x(1) + 2, 5.8, "Actual orders", adj = 0, col = ink, cex = 1)
  points(35, 5.8, pch = 17, col = past_color, cex = 1)
  text(37, 5.8, "Past-only forecast", adj = 0, col = ink, cex = 1)
  points(65, 5.8, pch = 1, col = future_color, cex = 1.3, lwd = 2)
  text(67, 5.8, "Uses tomorrow's actual", adj = 0, col = ink, cex = 1)
}

arguments <- commandArgs(trailingOnly = TRUE)
if (length(arguments) > 1) {
  stop("Usage: Rscript forecast-before-tomorrow.R [chart.png]")
}
if (length(arguments) == 1) {
  write_chart(arguments[1])
}
