# Five baseline implementations in R. See IMPLEMENTATION_DIFFERENCES.md.
# Pure R: PCHIP, quadratic Ridge, GPR Matern 3/2, 8-rule Sugeno.
# ranger::ranger is used for ExtraTrees; no other ML libraries are required.

# PCHIP, Fritsch-Butland weighted-harmonic interior derivatives and
# one-sided shape-preserving endpoint derivatives. No extrapolation.
pchip_value <- function(x, y, at) {
  oo <- order(x); x <- as.numeric(x[oo]); y <- as.numeric(y[oo]);
  if (anyDuplicated(x)) stop("PCHIP needs unique PWM x-coordinates")
  n <- length(x)
  out <- rep(NA_real_, length(at))
  if (n < 2L) return(out)
  h <- diff(x); delta <- diff(y) / h
  if (n == 2L) {
    m <- rep(delta[1], 2)
  } else {
    end_slope <- function(h1, h2, d1, d2) {
      z <- ((2*h1 + h2)*d1 - h1*d2)/(h1+h2)
      if (sign(z) != sign(d1)) return(0)
      if (sign(d1) != sign(d2) && abs(z) > abs(3*d1)) return(3*d1)
      z
    }
    m <- numeric(n)
    m[1] <- end_slope(h[1], h[2], delta[1], delta[2])
    m[n] <- end_slope(h[n-1], h[n-2], delta[n-1], delta[n-2])
    for (k in 2:(n-1L)) {
      if (delta[k-1L] == 0 || delta[k] == 0 || sign(delta[k-1L]) != sign(delta[k])) {
        m[k] <- 0
      } else {
        w1 <- 2*h[k] + h[k-1L]
        w2 <- h[k] + 2*h[k-1L]
        m[k] <- (w1+w2) / (w1/delta[k-1L] + w2/delta[k])
      }
    }
  }
  ok <- is.finite(at) & at >= min(x) & at <= max(x)
  if (!any(ok)) return(out)
  xx <- at[ok]
  i <- findInterval(xx, x, all.inside = TRUE)
  i <- pmin(i, n-1L)
  t <- (xx-x[i]) / h[i]
  v <- (2*t^3-3*t^2+1)*y[i] + (t^3-2*t^2+t)*h[i]*m[i] +
       (-2*t^3+3*t^2)*y[i+1L] + (t^3-t^2)*h[i]*m[i+1L]
  out[ok] <- v
  out
}

quadratic_features <- function(x) {
  out <- x
  p <- ncol(x)
  for (j in seq_len(p)) for (k in j:p) {
    out <- cbind(out, x[,j]*x[,k])
    colnames(out)[ncol(out)] <- paste0("q",j,"_",k)
  }
  out
}

fit_and_predict_ridge <- function(train, test, target) {
  z <- scale_train_test(make_predictor_matrix(train), make_predictor_matrix(test))
  X <- cbind(intercept = 1, quadratic_features(z$train))
  Xt <- cbind(intercept = 1, quadratic_features(z$test))
  penalty <- diag(ncol(X)) * 10
  penalty[1,1] <- 0
  beta <- solve(crossprod(X) + penalty + diag(1e-9, ncol(X)),
                crossprod(X, as.numeric(train[[target]])))
  as.numeric(Xt %*% beta)
}

matern32_matrix <- function(A, B, ell = 2) {
  # Euclidean input distance, Matérn nu=3/2, unit signal amplitude.
  sqA <- rowSums(A*A); sqB <- rowSums(B*B)
  d2 <- outer(sqA, sqB, "+") - 2 * tcrossprod(A, B)
  d <- sqrt(pmax(d2, 0))
  z <- sqrt(3)*d / ell
  (1+z)*exp(-z)
}

fit_and_predict_gpr <- function(train, test, target) {
  z <- scale_train_test(make_predictor_matrix(train), make_predictor_matrix(test))
  y <- as.numeric(train[[target]])
  mu <- mean(y); sig <- stats::sd(y)
  if (!is.finite(sig) || sig < 1e-9) sig <- 1
  yy <- (y-mu)/sig
  noise <- 0.04  # Fixed white-noise K addition (variance in standardized target units)
  K <- matern32_matrix(z$train, z$train, ell = 2) + diag(noise+1e-8, nrow(z$train))
  alpha <- solve(K, yy)
  Ks <- matern32_matrix(z$test, z$train, ell = 2)
  as.numeric(mu + sig * (Ks %*% alpha))
}

fit_and_predict_extratrees <- function(train, test, target, seed) {
  xtr <- data.frame(make_predictor_matrix(train), check.names = FALSE)
  xte <- data.frame(make_predictor_matrix(test), check.names = FALSE)
  names(xtr) <- names(xte) <- c("PWM_us","diameter_in","pitch_in","voltage_v")
  xtr$y <- as.numeric(train[[target]])
  model <- ranger::ranger(y ~ ., data = xtr, num.trees = 200,
                          min.node.size = 2, mtry = 4,
                          splitrule = "extratrees", num.random.splits = 1,
                          replace = FALSE, sample.fraction = 1,
                          seed = as.integer(seed), write.forest = TRUE)
  as.numeric(stats::predict(model, data = xte)$predictions)
}

# First-order Sugeno regression with 2 Gaussian sets for each of three
# antecedent variables: PWM, diameter, pitch = 2^3 = 8 rules.
# Each consequent uses intercept, PWM, voltage. Coefficients fit by ridge (lambda=2).
sugeno_design <- function(x) {
  # x must have columns PWM_us, diameter_in, pitch_in, voltage_v (standardized).
  f <- function(v, center) exp(-0.5*((v-center)/1)^2)
  rule_grid <- expand.grid(a = c(-1,1), b = c(-1,1), c = c(-1,1))
  # Maintain an N x 8 matrix even for N = 1 (interior-PWM holdout).
  # sapply() otherwise simplifies 1-row output to a vector and rowSums fails.
  n <- nrow(x)
  if (is.null(n) || n < 1L || ncol(x) != 4L) {
    stop("sugeno_design expects a nonempty numeric matrix with 4 columns")
  }
  weights <- matrix(0.0, nrow = n, ncol = 8L)
  for (j in seq_len(8L)) {
    weights[, j] <- f(x[, 1], rule_grid$a[j]) *
                    f(x[, 2], rule_grid$b[j]) *
                    f(x[, 3], rule_grid$c[j])
  }
  weights <- weights / pmax(rowSums(weights), 1e-12)
  out <- NULL
  for (k in seq_len(8L)) {
    out <- cbind(out, weights[,k], weights[,k]*x[,1], weights[,k]*x[,4])
  }
  out
}

fit_and_predict_sugeno <- function(train, test, target) {
  z <- scale_train_test(make_predictor_matrix(train), make_predictor_matrix(test))
  y <- as.numeric(train[[target]])
  ym <- mean(y); ys <- stats::sd(y)
  if (!is.finite(ys) || ys < 1e-9) ys <- 1
  X <- sugeno_design(z$train)
  Xt <- sugeno_design(z$test)
  lam <- 2
  beta <- solve(crossprod(X) + diag(lam, ncol(X)), crossprod(X, (y-ym)/ys))
  as.numeric(ym + ys * (Xt %*% beta))
}

fit_and_predict_pchip <- function(train, test, target) {
  out <- numeric(nrow(test))
  for (i in seq_len(nrow(test))) {
    tr <- train[train$propeller == test$propeller[i], , drop = FALSE]
    if (!nrow(tr)) {out[i] <- NA_real_; next}
    out[i] <- pchip_value(tr$pwm_us, tr[[target]], test$pwm_us[i])
  }
  out
}

model_predict <- function(model, train, test, target, seed) {
  switch(model,
    PCHIP = fit_and_predict_pchip(train, test, target),
    Ridge = fit_and_predict_ridge(train, test, target),
    ExtraTrees = fit_and_predict_extratrees(train, test, target, seed),
    GPR = fit_and_predict_gpr(train, test, target),
    Sugeno = fit_and_predict_sugeno(train, test, target),
    stop("Unknown method: ", model))
}
