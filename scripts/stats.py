"""Small stats helpers (stdlib only). Seed fixed by PREREGISTRATION.md section 5."""
import random
import statistics as st

SEED, N_RESAMPLES = 20261127, 10_000


def diff_means(a, b):
    return st.mean(a) - st.mean(b)


def bootstrap_ci(a, b, n=N_RESAMPLES, seed=SEED, alpha=0.05):
    """95% CI for mean(a) - mean(b), resampling people within each group."""
    rng = random.Random(seed)
    diffs = sorted(diff_means(rng.choices(a, k=len(a)), rng.choices(b, k=len(b))) for _ in range(n))
    return diffs[int(alpha / 2 * n)], diffs[int((1 - alpha / 2) * n) - 1]


def permutation_p(a, b, n=N_RESAMPLES, seed=SEED, alternative="two-sided"):
    rng = random.Random(seed)
    obs = diff_means(a, b)
    pool, k, hits = list(a) + list(b), len(a), 0
    for _ in range(n):
        rng.shuffle(pool)
        d = diff_means(pool[:k], pool[k:])
        if alternative == "greater":
            hits += d >= obs
        elif alternative == "less":
            hits += d <= obs
        else:
            hits += abs(d) >= abs(obs)
    return (hits + 1) / (n + 1)


def one_sample_test(a, mu=0.0, n=N_RESAMPLES, seed=SEED, alternative="less"):
    """Sign-flip permutation test of mean(a) against mu, plus bootstrap 95% CI of the mean."""
    rng = random.Random(seed)
    xs = [x - mu for x in a]
    obs = st.mean(xs)
    hits = 0
    for _ in range(n):
        d = st.mean(x if rng.random() < 0.5 else -x for x in xs)
        hits += (d <= obs) if alternative == "less" else (d >= obs) if alternative == "greater" else abs(d) >= abs(obs)
    boots = sorted(st.mean(rng.choices(a, k=len(a))) for _ in range(n))
    return (hits + 1) / (n + 1), (boots[int(0.025 * n)], boots[int(0.975 * n) - 1])


def holm(pvals):
    """Holm-adjusted p-values, same order as input."""
    order = sorted(range(len(pvals)), key=lambda i: pvals[i])
    adj, running = [0.0] * len(pvals), 0.0
    for rank, i in enumerate(order):
        running = max(running, min(1.0, (len(pvals) - rank) * pvals[i]))
        adj[i] = running
    return adj


def cohen_kappa(x, y):
    pairs = [(a, b) for a, b in zip(x, y) if a and b]
    if not pairs:
        return None
    n = len(pairs)
    po = sum(a == b for a, b in pairs) / n
    cats = {c for p in pairs for c in p}
    pe = sum((sum(a == c for a, _ in pairs) / n) * (sum(b == c for _, b in pairs) / n) for c in cats)
    return 1.0 if pe == 1 else (po - pe) / (1 - pe)
