# CV unit = complete steady-state experimental operating condition.
# Never split RAW sensor rows into random training/test samples.

run_all_validation <- function(summary) {
  assert_true(nrow(summary) == 45L, "Validation uses exactly 45 steady-state points")
  summary$condition_id <- seq_len(nrow(summary))
  models <- c("PCHIP", "Ridge", "ExtraTrees", "GPR", "Sugeno")
  targets <- c("thrust_gf", "power_w")
  propellers <- unique(summary$propeller)
  folds <- list()
  # Held-out interior PWM: five ordered setpoints per propeller -> hold 2, 3, 4.
  for (p in propellers) {
    ii <- which(summary$propeller == p)
    ii <- ii[order(summary$pwm_us[ii])]
    assert_true(length(ii) == 5L, "Five PWM stages required for each propeller")
    for (j in 2:4) {
      test_idx <- ii[j]
      folds[[length(folds) + 1L]] <- list(protocol = "interior_PWM",
                                              fold = paste0(p, "_PWM", summary$pwm_us[test_idx]),
                                              test_idx = test_idx)
    }
  }
  # Held-out propeller: all five points removed from training in each of nine folds.
  for (p in propellers) {
    folds[[length(folds) + 1L]] <- list(protocol = "LOPO", fold = p,
                                            test_idx = which(summary$propeller == p))
  }
  assert_true(length(folds) == 36L, "Expected 27+9 validation folds")
  preds <- list(); k <- 0L
  for (fi in seq_along(folds)) {
    fold <- folds[[fi]]
    tr <- summary[-fold$test_idx, , drop = FALSE]
    te <- summary[fold$test_idx, , drop = FALSE]
    mods <- if (fold$protocol == "LOPO") setdiff(models, "PCHIP") else models
    for (target in targets) {
      for (model in mods) {
        predict <- model_predict(model, tr, te, target, seed = 20261124L + fi)
        assert_true(length(predict) == nrow(te) && all(is.finite(predict)),
                    paste("Non-finite prediction:", fold$fold, model, target))
        k <- k+1L
        preds[[k]] <- data.frame(protocol = fold$protocol, fold = fold$fold,
                   condition_id = te$condition_id, source_file = te$source_file,
                   propeller = te$propeller, pwm_us = te$pwm_us,
                   model = model, target = target,
                   measured = as.numeric(te[[target]]), predicted = predict,
                   residual = predict-as.numeric(te[[target]]),
                   n_training_points = nrow(tr), stringsAsFactors = FALSE)
      }
    }
    if (fi %% 9L == 0L) message("Completed validation fold ", fi, "/", length(folds))
  }
  pred <- do.call(rbind, preds)
  rownames(pred) <- NULL
  assert_true(nrow(pred) == 630L, "Expected 630 out-of-fold predictions")
  assert_true(nrow(subset(pred, protocol == "interior_PWM")) == 270L,
              "Expected 270 interior-PWM predictions")
  assert_true(nrow(subset(pred, protocol == "LOPO")) == 360L,
              "Expected 360 LOPO predictions")
  
  split_by <- split(pred, interaction(pred$protocol, pred$model, pred$target, drop = TRUE))
  metrics <- do.call(rbind, lapply(split_by, function(x) {
    mm <- metric_frame(x$measured, x$predicted)
    data.frame(protocol=x$protocol[1], model=x$model[1], target=x$target[1],
               n=as.integer(mm["n"]), MAE=as.numeric(mm["MAE"]),
               RMSE=as.numeric(mm["RMSE"]), R2=as.numeric(mm["R2"]))
  }))
  rownames(metrics) <- NULL
  metrics <- metrics[order(metrics$protocol,metrics$target,metrics$model), ]
  
  split_per_prop <- split(pred, interaction(pred$protocol, pred$propeller, pred$model,
                                            pred$target, drop = TRUE))
  by_prop <- do.call(rbind, lapply(split_per_prop, function(x) {
    mm <- metric_frame(x$measured, x$predicted)
    data.frame(protocol=x$protocol[1], propeller=x$propeller[1],
               model=x$model[1], target=x$target[1],
               n=as.integer(mm["n"]), MAE=as.numeric(mm["MAE"]),
               RMSE=as.numeric(mm["RMSE"]), R2=as.numeric(mm["R2"]))
  }))
  rownames(by_prop) <- NULL
  utils::write.csv(pred, "outputs/tables/02_predictions_out_of_fold_630.csv", row.names = FALSE)
  utils::write.csv(metrics, "outputs/tables/03_benchmark_metrics_18.csv", row.names = FALSE)
  utils::write.csv(by_prop, "outputs/tables/04_metrics_by_propeller.csv", row.names = FALSE)
  assert_true(nrow(metrics) == 18L, "18 protocol/model/target summary combinations")
  list(predictions = pred, metrics = metrics, by_propeller = by_prop)
}
