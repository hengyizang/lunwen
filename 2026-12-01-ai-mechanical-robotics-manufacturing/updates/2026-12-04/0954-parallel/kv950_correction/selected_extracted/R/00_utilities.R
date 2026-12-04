# JEST motor-propeller study - generic utilities
# R >= 4.2; all paths relative to the project root.

read_raw_csv <- function(path) {
  # First three lines contain two metadata records and a blank line.
  meta <- readLines(path, n = 2, warn = FALSE, encoding = "UTF-8")
  dat <- utils::read.csv(path, skip = 3, check.names = FALSE,
                         stringsAsFactors = FALSE, fileEncoding = "UTF-8-BOM")
  required <- c("Run_ID", "Step", "Elapsed_ms", "Step_Elapsed_ms", "PWM_us",
                "Duration_s", "RPM", "Thrust_g", "Voltage_V", "Current_A", "Power_W")
  if (!all(required %in% names(dat))) {
    stop("CSV columns do not match the documented instrument format: ", basename(path),
         "\nMissing: ", paste(setdiff(required, names(dat)), collapse = ", "))
  }
  for (nm in required) {
    val <- suppressWarnings(as.numeric(dat[[nm]]))
    if (any(!is.finite(val))) stop("Invalid numeric field ", nm, " in ", basename(path))
    dat[[nm]] <- val
  }
  prop <- sub('^Propeller,"?([^"]*)"?$', '\\1', meta[2])
  prop <- gsub('"', '', prop, fixed = TRUE)
  prop <- gsub(' +', '', prop)
  prop <- gsub('[Xx]', 'x', prop)
  # Expected metadata: 8x4, 8x6, 9x4.5, ..., 12x8
  if (!grepl('^[0-9]+(\\.[0-9]+)?x[0-9]+(\\.[0-9]+)?$', prop)) {
    stop("Cannot parse propeller metadata in ", basename(path), ": ", meta[2])
  }
  dat$propeller <- prop
  dat$source_file <- basename(path)
  dat
}

safe_median <- function(z) stats::median(z[is.finite(z)])
safe_cv <- function(z) {
  z <- z[is.finite(z)]
  if (length(z) < 2L || abs(mean(z)) < 1e-9) return(NA_real_)
  100 * stats::sd(z) / abs(mean(z))
}

metric_frame <- function(obs, pred) {
  good <- is.finite(obs) & is.finite(pred)
  x <- obs[good]; y <- pred[good]
  if (!length(x)) return(c(n = 0, MAE = NA, RMSE = NA, R2 = NA))
  mse <- mean((y - x)^2)
  sst <- sum((x - mean(x))^2)
  c(n = length(x), MAE = mean(abs(y-x)), RMSE = sqrt(mse),
    R2 = if (sst > 0) 1 - sum((y-x)^2) / sst else NA_real_)
}

make_predictor_matrix <- function(df) {
  out <- as.matrix(data.frame(pwm_us = as.numeric(df$pwm_us),
                              diameter_in = as.numeric(df$diameter_in),
                              pitch_in = as.numeric(df$pitch_in),
                              voltage_v = as.numeric(df$voltage_v)))
  storage.mode(out) <- "double"
  out
}

scale_train_test <- function(xtrain, xtest) {
  mu <- colMeans(xtrain)
  sig <- apply(xtrain, 2, stats::sd)
  sig[!is.finite(sig) | sig < 1e-12] <- 1
  ztr <- sweep(sweep(xtrain, 2, mu, FUN = "-"), 2, sig, FUN = "/")
  zte <- sweep(sweep(xtest, 2, mu, FUN = "-"), 2, sig, FUN = "/")
  list(train = ztr, test = zte, center = mu, scale = sig)
}

# Allow the extractor and tests to run before the full pipeline.
ensure_output_dirs <- function() {
  for (p in c("outputs", "outputs/tables", "outputs/figures", "outputs/metadata")) {
    if (!dir.exists(p)) dir.create(p, recursive = TRUE, showWarnings = FALSE)
    if (!dir.exists(p)) stop("Cannot create output directory: ", p,
                             ". Check folder permissions.")
  }
  invisible(TRUE)
}

check_environment <- function() {
  required <- c("ggplot2", "patchwork", "ranger")
  missing <- required[!vapply(required, requireNamespace, logical(1), quietly = TRUE)]
  if (length(missing)) stop("Missing R packages: ", paste(missing, collapse = ", "),
                            ". Run install_packages.R first.")
}

plot_colors <- c("8x4" = "#CC79A7", "8x6" = "#808080", "9x4.5" = "#A6A119",
                 "9x6" = "#009EAA", "11x4.5" = "#0072B2", "11x7" = "#E69F00",
                 "12x4.5" = "#009E73", "12x6" = "#D55E00", "12x8" = "#7A5C55")
model_colors <- c("GPR" = "#0072B2", "PCHIP" = "#E69F00", "Ridge" = "#009E73",
                  "ExtraTrees" = "#D55E00", "Sugeno" = "#CC79A7")

save_figure <- function(plot, name, width = 9.0, height = 6.0, dpi = 450) {
  base <- file.path("outputs", "figures", name)
  ggplot2::ggsave(paste0(base, ".png"), plot = plot, width = width,
                  height = height, units = "in", dpi = dpi, bg = "white", limitsize = FALSE)
  ggplot2::ggsave(paste0(base, ".pdf"), plot = plot, width = width,
                  height = height, units = "in", device = if (capabilities("cairo")) grDevices::cairo_pdf else grDevices::pdf,
                  bg = "white", limitsize = FALSE)
  if (capabilities("tiff")) {
    try(ggplot2::ggsave(paste0(base, ".tiff"), plot = plot, width = width,
                        height = height, units = "in", dpi = 600,
                        compression = "lzw", bg = "white", limitsize = FALSE), silent = TRUE)
  }
  if (requireNamespace("svglite", quietly = TRUE)) {
    ggplot2::ggsave(paste0(base, ".svg"), plot = plot, width = width,
                    height = height, units = "in", bg = "white", limitsize = FALSE)
  }
  invisible(base)
}

journal_theme <- function(base_size = 10) {
  ggplot2::theme_bw(base_size = base_size, base_family = "sans") +
    ggplot2::theme(plot.title = ggplot2::element_text(size = base_size + 2, face = "bold"),
                   panel.grid.minor = ggplot2::element_blank(),
                   panel.grid.major = ggplot2::element_line(linewidth = 0.20, colour = "#E1E5E9"),
                   panel.border = ggplot2::element_rect(linewidth = 0.4, colour = "#333333"),
                   strip.background = ggplot2::element_rect(fill = "#F5F6F7", colour = "#555555"),
                   strip.text = ggplot2::element_text(face = "bold"),
                   legend.position = "bottom",
                   plot.margin = ggplot2::margin(8, 8, 8, 8))
}

assert_true <- function(ok, what) if (!isTRUE(ok)) stop("Validation failed: ", what)
