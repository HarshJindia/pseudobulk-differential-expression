center_xlim <- function(x) {
  xmax <- ceiling(max(abs(x), na.rm = TRUE))
  if (!is.finite(xmax) || xmax < 1) xmax <- 1
  c(-xmax, xmax)
}
auto_ylim <- function(y) {
  ymax <- ceiling(max(y, na.rm = TRUE) + 1)
  if (!is.finite(ymax) || ymax < 5) ymax <- 5
  c(0, ymax)
}
