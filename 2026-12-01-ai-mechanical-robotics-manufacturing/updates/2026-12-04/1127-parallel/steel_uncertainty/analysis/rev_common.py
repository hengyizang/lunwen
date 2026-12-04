"""Helpers shared by the revision analyses (steps 7 to 16): replicate access, variance components, joint inference, multiplicity."""
from __future__ import annotations

import numpy as np
from scipy import optimize, stats

from common import CLASS_NAMES, DERIVED

_REP = None


def replicates():
    global _REP
    if _REP is None:
        _REP = np.load(DERIVED / "replicates_B10000.npz")
    return _REP


def theta(tags: list[str], ds: str, what: str):
    """Replicates (runs x B) and point estimates (runs) of one quantity: a class name or "mAP50"."""
    rep = replicates()
    if what == "mAP50":
        return np.stack([np.nanmean(rep[t], 1) for t in tags]), np.array([np.nanmean(rep[t + "|pt"]) for t in tags])
    c = CLASS_NAMES[ds].index(what)
    return np.stack([rep[t][:, c] for t in tags]), np.array([rep[t + "|pt"][c] for t in tags])


def components(th: np.ndarray, pt: np.ndarray) -> dict:
    """Seed, test-set and interaction components of  theta(seed, test set) = mu + a(seed) + u(test set) + g(seed, test set).

    th  S seeds x B bootstrap test sets, all resampled from the one actual test set;  pt  the S estimates on the actual test set.
    From the replicates:
      variance over replicates, averaged over seeds   = var_test + var_inter
      variance over replicates of the seed mean       = var_test + var_inter / S
    which identify var_test (the test-set effect shared by all seeds) and var_inter.
    The seed component is NOT read from the replicates: the differences between the seeds on the actual test set are carried into every
    replicate, so the between-seed variance inside the table is var(pt) + var_inter and would count the interaction twice.  The variance
    over seeds on the actual test set, var(pt), estimates var_seed + var_inter; hence var_seed = var(pt) - var_inter (not below zero).
    """
    ok = ~np.isnan(th).any(0)
    th = th[:, ok]
    S = len(th)
    v_within = th.var(axis=1, ddof=1).mean()                 # var_test + var_inter
    v_mean = th.mean(0).var(ddof=1)                          # var_test + var_inter / S
    gamma = max((v_within - v_mean) * S / (S - 1), 0.0)
    beta = max(v_within - gamma, 0.0)
    v_obs = float(np.var(pt, ddof=1))                        # var_seed + var_inter, on the actual test set
    alpha = max(v_obs - gamma, 0.0)
    return dict(var_seed=alpha, var_test=beta, var_inter=gamma, var_seed_obs=v_obs, var_test_fixed_seed=v_within,
                sd_single_run=np.sqrt(alpha + beta + gamma), sd_seed_mean=np.sqrt(beta + (alpha + gamma) / S), n_rep=int(ok.sum()))


K_T = 10          # Student t draws per bootstrap replicate when joint replicates are sampled (rank shares only)


def joint_parts(d_img: np.ndarray, se_seed: float, var_int_part: float):
    """Scale of the two parts of the joint distribution: (shrink factor of the bootstrap deviations, standard error of the seed-related part).

    The interaction part is an estimate and can exceed the bootstrap variance itself when the seeds are few; it is capped there."""
    v = float(np.nanvar(d_img, ddof=1))
    gamma = min(max(var_int_part, 0.0), v)
    shrink = np.sqrt((v - gamma) / v) if v > 0 else 0.0             # leaves the variance of the test-set effect that all seeds share
    return shrink, np.sqrt(max(se_seed ** 2, gamma))


def joint_var(d_img: np.ndarray, se_seed: float, var_int_part: float) -> float:
    """Variance of a seed-averaged estimate from test-set and seed uncertainty together: var_test_shared + max(se_seed^2, var_int_part)."""
    shrink, se = joint_parts(d_img, se_seed, var_int_part)
    return float(shrink ** 2 * np.nanvar(d_img, ddof=1) + se ** 2)


class Joint:
    """Distribution of a seed-averaged estimate that reflects test-set and seed uncertainty together (primary analysis).

    d_img         bootstrap replicates of the estimate with the trained models held fixed (test images resampled)
    se_seed, df   standard error of the estimate over seeds on the actual test set and its degrees of freedom (S - 1 for a mean of
                  S seeds or S paired differences, Welch-Satterthwaite for two independent groups of seeds)
    var_int_part  the part of var(d_img) that is seed x test-set interaction (var_inter / S, summed over independent arms)

    The error of the estimate is  U + R:  U the test-set effect shared by the seeds (variance var_test_shared), R the seed-related part
    (variance (var_seed + var_inter) / S).  The bootstrap replicates have variance var_test_shared + var_int_part; their deviations from
    their mean are scaled to variance var_test_shared and stand for U.  se_seed^2 estimates Var(R) with df degrees of freedom, so R is
    se * T with T Student t (df).  se is not allowed to fall below sqrt(var_int_part), the part of R that is present without any seed
    effect (floor=True), so that the joint distribution is never less dispersed than the bootstrap replicates alone.  The location is
    that of the bootstrap replicates, as for the image-only analysis.

    The distribution is the mixture, over the bootstrap replicates b, of  loc_b + se * T.  Its distribution function is the mean of
    Student t distribution functions, so p-values and quantiles are computed without drawing T: the only Monte Carlo error is that of
    the bootstrap replicates (p_mcse).  Step 16 checks by simulation that the test keeps its level.
    """

    def __init__(self, d_img: np.ndarray, se_seed: float, df: float, var_int_part: float, floor: bool = True):
        d = np.asarray(d_img, float)
        d = d[~np.isnan(d)]
        shrink, se = joint_parts(d, se_seed, var_int_part)
        self.loc = d.mean() + shrink * (d - d.mean())
        self.se = float(se if floor else se_seed)
        self.df = float(df)
        self.floored = bool(se_seed ** 2 <= min(max(var_int_part, 0.0), d.var(ddof=1)))
        self.sd = float(np.sqrt(shrink ** 2 * d.var(ddof=1) + self.se ** 2))        # without the inflation of the t distribution

    def cdf(self, x: float, loc=None) -> float:
        loc = self.loc if loc is None else loc
        if self.se == 0:
            return float(np.mean(loc <= x))
        return float(stats.t.cdf((x - loc) / self.se, self.df).mean())

    def p(self, loc=None) -> float:
        """Two-sided p-value for the hypothesis that the true value is zero."""
        loc = self.loc if loc is None else loc
        if self.se == 0:
            return boot_p(loc)
        m = self.cdf(0.0, loc)
        return float(min(1.0, 2 * min(m, 1 - m)))

    def p_mcse(self, blocks: int = 10) -> float:
        """Monte Carlo standard error of p(): the bootstrap replicates are split into blocks and the p-value is computed in each."""
        ps = np.array([self.p(part) for part in np.array_split(self.loc, blocks)])
        return float(ps.std(ddof=1) / np.sqrt(blocks))

    def quantile(self, q: float) -> float:
        if self.se == 0:
            return float(np.quantile(self.loc, q))
        tq = stats.t.ppf(q, self.df)
        lo, hi = self.loc.min() + self.se * tq, self.loc.max() + self.se * tq          # cdf(lo) <= q <= cdf(hi)
        return float(lo) if hi - lo < 1e-15 else float(optimize.brentq(lambda x: self.cdf(x) - q, lo, hi, xtol=1e-10))

    def interval(self, level: float = 0.95):
        return self.quantile((1 - level) / 2), self.quantile(1 - (1 - level) / 2)

    def mde(self, level: float = 0.05, power: float = 0.80) -> float:
        """Smallest true effect that a two-sided test at `level` on this estimate detects with the given power (one comparison)."""
        c = float(self.loc.mean())
        return (self.quantile(1 - level / 2) - c) + (self.quantile(power) - c)

    def sample(self, stream: int, k: int = K_T) -> np.ndarray:
        """k draws of T for every bootstrap replicate; the result has k x B elements, replicate b at positions b, B + b, 2 B + b, ..."""
        t = stats.t.rvs(self.df, size=(k, len(self.loc)), random_state=np.random.default_rng([2026, 7, stream]))
        return (self.loc + self.se * t).ravel()


def seed_draws(n_seeds: int, n_rep: int, stream: int) -> np.ndarray:
    """Seed indices for the fully non-parametric crossed bootstrap: n_seeds - 1 draws with replacement per replicate.

    Drawing one unit fewer than available makes the resampling variance of a mean equal to the usual unbiased
    estimate s^2 / n (the rescaled bootstrap for small samples of Rao and Wu, 1988)."""
    return np.random.default_rng([2026, stream]).integers(0, n_seeds, size=(n_rep, max(n_seeds - 1, 1)))


def crossed_mean(th: np.ndarray, draws: np.ndarray) -> np.ndarray:
    """Seed-averaged quantity under joint resampling of seeds (rows of th) and test images (columns of th).

    Reported for comparison only: with 3 or 5 seeds its percentile interval has normal-type tails for the seed part (too short), while
    resampling both factors counts the interaction more than once (too long); the two errors do not cancel in general."""
    return th[draws, np.arange(th.shape[1])[:, None]].mean(1)


def boot_p(d: np.ndarray) -> float:
    """Two-sided p-value obtained by inverting the percentile interval of the replicates d:
    p = 2 min{(#[d <= 0] + 1) / (B + 1), (#[d >= 0] + 1) / (B + 1)}, not above 1."""
    d = d[~np.isnan(d)]
    return float(min(1.0, 2 * min((np.sum(d <= 0) + 1) / (len(d) + 1), (np.sum(d >= 0) + 1) / (len(d) + 1))))


def holm(p) -> np.ndarray:
    p = np.asarray(p, float)
    o = np.argsort(p)
    adj = np.minimum(1.0, np.maximum.accumulate((len(p) - np.arange(len(p))) * p[o]))
    out = np.empty_like(adj)
    out[o] = adj
    return out


def bh(p) -> np.ndarray:
    p = np.asarray(p, float)
    o = np.argsort(p)
    adj = np.minimum(1.0, np.minimum.accumulate((p[o] * len(p) / (np.arange(len(p)) + 1))[::-1])[::-1])
    out = np.empty_like(adj)
    out[o] = adj
    return out


def pct(d: np.ndarray, level: float = 0.95):
    a = (1 - level) / 2 * 100
    return np.nanpercentile(d, [a, 100 - a])
