"""Small stats helpers (stdlib only). Seed fixed by PREREGISTRATION.md section 5."""
import random
import statistics as st

SEED, N_RESAMPLES = 20261127, 10_000


def diff_medians(a, b):
    return st.median(a) - st.median(b)


def bootstrap_ci(a, b, stat=diff_medians, n=N_RESAMPLES, seed=SEED, alpha=0.05):
    """95% CI for stat(a, b), resampling people within each group."""
    rng = random.Random(seed)
    diffs = sorted(stat(rng.choices(a, k=len(a)), rng.choices(b, k=len(b))) for _ in range(n))
    return diffs[int(alpha / 2 * n)], diffs[int((1 - alpha / 2) * n) - 1]


def permutation_p(a, b, stat=diff_medians, n=N_RESAMPLES, seed=SEED):
    """Two-sided permutation p-value for stat(a, b), shuffling group labels."""
    rng = random.Random(seed)
    obs = abs(stat(a, b))
    pool, k, hits = list(a) + list(b), len(a), 0
    for _ in range(n):
        rng.shuffle(pool)
        hits += abs(stat(pool[:k], pool[k:])) >= obs
    return (hits + 1) / (n + 1)


def spearman_p(x, y, n=N_RESAMPLES, seed=SEED):
    """Spearman rho and one-sided (rho > 0) permutation p-value."""
    def ranks(xs):
        r = [0] * len(xs)
        for k, i in enumerate(sorted(range(len(xs)), key=lambda i: xs[i])):
            r[i] = k
        return r
    rx, ry = ranks(x), ranks(y)
    rho = st.correlation(rx, ry)
    rng, hits = random.Random(seed), 0
    for _ in range(n):
        yy = ry[:]
        rng.shuffle(yy)
        hits += st.correlation(rx, yy) >= rho
    return rho, (hits + 1) / (n + 1)
