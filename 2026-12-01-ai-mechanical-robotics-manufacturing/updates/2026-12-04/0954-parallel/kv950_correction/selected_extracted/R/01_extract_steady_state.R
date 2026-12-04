# Import only the nine selected KV950 RAW files. Do not scan adjacent directories:
# they may contain older datasets that were explicitly invalidated.

extract_steady_state <- function() {
  if (!file.exists(file.path("data", "RAW_MANIFEST_SHA256.csv"))) {
    stop("Project data not found. Open JEST_KV950_Reproducibility.Rproj in RStudio ",
         "or set the working directory to the extracted project root.")
  }
  ensure_output_dirs()
  raw_files <- sort(list.files(file.path("data", "raw"), pattern = "\\.csv$", full.names = TRUE))
  assert_true(length(raw_files) == 9L, "Exactly nine RAW CSV files are required")
  all_raw <- lapply(raw_files, read_raw_csv)
  raw <- do.call(rbind, all_raw)
  rownames(raw) <- NULL
  assert_true(nrow(raw) == 40309L, "Expected 40,309 sensor observations")
  assert_true(length(unique(raw$propeller)) == 9L, "Expected nine propellers")
  assert_true(length(unique(raw$Run_ID)) == 1L, "Expected Run001 in these source CSVs")
  assert_true(all(raw$PWM_us >= 900 & raw$PWM_us <= 2200), "Unexpected PWM values")

  # One stage is one unique (file, Run_ID, Step), not every RAW row.
  stage_id <- interaction(raw$source_file, raw$Run_ID, raw$Step, drop = TRUE)
  stages <- split(raw, stage_id, drop = TRUE)
  summaries <- vector("list", length(stages))
  for (i in seq_along(stages)) {
    stage <- stages[[i]]
    stage <- stage[order(stage$Step_Elapsed_ms), , drop = FALSE]
    assert_true(length(unique(stage$PWM_us)) == 1L, "Stage has >1 PWM setpoint")
    tmin <- min(stage$Step_Elapsed_ms)
    tmax <- max(stage$Step_Elapsed_ms)
    observed_s <- tmax / 1000  # Step_Elapsed_ms is elapsed since step start
    # As documented in the current manuscript:
    # last min(5 seconds, 30% of *observed* step duration).
    window_s <- min(5, 0.30 * observed_s)
    start_ms <- tmax - 1000 * window_s
    tail <- stage[stage$Step_Elapsed_ms >= start_ms, , drop = FALSE]
    if (nrow(tail) < 3L) stop("Too few points in steady-state window")
    geom <- strsplit(stage$propeller[1], "x", fixed = TRUE)[[1]]
    planned_s <- stats::median(stage$Duration_s)
    summaries[[i]] <- data.frame(
      source_file = stage$source_file[1], motor = "SunnySky X2216 V3 KV950",
      propeller = stage$propeller[1], run_id = stage$Run_ID[1],
      step = stage$Step[1], diameter_in = as.numeric(geom[1]),
      pitch_in = as.numeric(geom[2]), pwm_us = stage$PWM_us[1],
      n_raw = nrow(stage), n_steady = nrow(tail),
      planned_duration_s = planned_s, observed_duration_s = observed_s,
      window_duration_s = window_s, window_start_s = start_ms / 1000,
      window_end_s = tmax / 1000,
      incomplete_stage = observed_s < planned_s - 2,
      thrust_gf = safe_median(tail$Thrust_g),
      power_w = safe_median(tail$Power_W),
      current_a = safe_median(tail$Current_A),
      voltage_v = safe_median(tail$Voltage_V),
      rpm = safe_median(tail$RPM),
      thrust_cv_pct = safe_cv(tail$Thrust_g),
      thrust_sd_gf = stats::sd(tail$Thrust_g),
      voltage_sd_v = stats::sd(tail$Voltage_V),
      power_sd_w = stats::sd(tail$Power_W),
      n_negative_thrust_raw = sum(stage$Thrust_g < 0),
      stringsAsFactors = FALSE)
  }
  summary <- do.call(rbind, summaries)
  summary <- summary[order(summary$diameter_in, summary$pitch_in, summary$pwm_us), ]
  rownames(summary) <- NULL
  summary$thrust_per_w_gfW <- ifelse(summary$power_w > 0,
                                      summary$thrust_gf / summary$power_w, NA_real_)
  assert_true(nrow(summary) == 45L, "Expected 45 experimental operating points")
  assert_true(all(table(summary$propeller) == 5L), "Expected five PWM stages per propeller")
  assert_true(sum(summary$n_raw) == 40309L, "Stage counts must sum to 40,309")
  if (anyDuplicated(summary[, c("source_file", "run_id", "step")])) {
    stop("Duplicate stage identifiers were found")
  }
  raw$time_s <- raw$Elapsed_ms / 1000
  raw$stage_s <- raw$Step_Elapsed_ms / 1000
  utils::write.csv(summary, file.path("outputs", "tables", "01_steady_state_45_conditions.csv"), row.names = FALSE)
  utils::write.csv(data.frame(source_file = basename(raw_files),
                              observations = vapply(all_raw, nrow, integer(1))),
                   file.path("outputs", "tables", "00_raw_file_counts.csv"), row.names = FALSE)
  utils::write.csv(data.frame(metric = c("RAW samples", "Propellers", "Run per propeller",
                                          "Operating points", "Negative raw thrust readings",
                                          "Incomplete steps (>2 s short)", "Min measured voltage (V)",
                                          "Max measured voltage (V)"),
                              value = c(nrow(raw), length(unique(raw$propeller)), 1,
                                        nrow(summary), sum(raw$Thrust_g < 0),
                                        sum(summary$incomplete_stage), min(raw$Voltage_V),
                                        max(raw$Voltage_V))),
                   file.path("outputs", "tables", "00_quality_audit.csv"), row.names = FALSE)
  list(raw = raw, summary = summary)
}
