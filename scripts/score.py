"""Run the pre-registered analysis (PREREGISTRATION.md) and write reports/report.md.

  python scripts/score.py                 # primary analysis
  python scripts/score.py --sensitivity   # also writes reports/sensitivity_S1..S5.md
Options (used by the sensitivity runs): --include-approximate (S1) --norm-scale X (S2)
  --include-post-close (S3) --drop-known (S5)
"""
import csv
import json
import math
import pathlib
import statistics as st
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import stats  # noqa: E402
from label_names import locked_labels  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[1]
DATA, REPORTS = ROOT / "data", ROOT / "reports"
CLOSE = "2026-01-25"
BENCH = ["metr_doubling", "frontiermath_t4", "remote_labor_index", "openai_proof_qa", "gsobench", "eci"]
KNOWN = {"revenue", "frontiermath_t4", "remote_labor_index", "gsobench", "metr_uplift", "eci"}  # prereg section 0
PRIMARY_GROUPS = ["lab", "superforecaster", "skeptic", "researcher"]
MIN_N = 3
SENSITIVITY = {
    "S1": ["--include-approximate"], "S2a": ["--norm-scale", "0.5"], "S2b": ["--norm-scale", "2"],
    "S3": ["--include-post-close"], "S5": ["--drop-known"],
}


# ---------- helpers ----------
def read_csv(name):
    p = DATA / name
    return list(csv.DictReader(p.open(encoding="utf-8"))) if p.exists() else []


def num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def fmt(x, nd=2):
    return "" if x is None else f"{x:.{nd}f}"


def fp(p):
    return "<0.001" if p < 0.001 else f"{p:.3f}"


def table(headers, rows):
    out = ["| " + " | ".join(headers) + " |", "|" + "---|" * len(headers)]
    return "\n".join(out + ["| " + " | ".join("" if c is None else str(c) for c in r) + " |" for r in rows])


def transform(v, scale):
    if scale == "log":
        return math.log(max(v, 1e-9))
    if scale == "logit":
        p = min(max(v / 100, 1e-4), 1 - 1e-4)
        return math.log(p / (1 - p))
    return v


class Opts:
    def __init__(self, argv):
        self.approx = "--include-approximate" in argv
        self.post_close = "--include-post-close" in argv
        self.drop_known = "--drop-known" in argv
        self.norm_scale = float(argv[argv.index("--norm-scale") + 1]) if "--norm-scale" in argv else 1.0

    def describe(self):
        bits = [n for n, on in [("approximate forecasts included", self.approx), ("post-close edits included", self.post_close),
                                ("[partly known] questions dropped", self.drop_known)] if on]
        if self.norm_scale != 1:
            bits.append(f"norm_width x {self.norm_scale}")
        return "; ".join(bits) or "primary analysis"

    def group(self, category):
        if category in ("lab_exec", "lab_employee"):
            return "lab"
        return category


class Study:
    def __init__(self, opts):
        self.o = opts
        qs = json.loads((DATA / "questions.json").read_text(encoding="utf-8"))["questions"]
        self.q = {q["id"]: q for q in qs if not (opts.drop_known and q["id"] in KNOWN)}
        self.people = {r["name"]: r for r in read_csv("forecasters.csv")}
        self.res = {r["question_id"]: num(r["value"]) for r in read_csv("resolutions.csv") if num(r["value"]) is not None}
        self.manifold = {r["question_id"]: (fmt(num(r["manifold_median"])) or f'resolved {r["manifold_resolved_to"]}')
                         for r in read_csv("manifold_snapshot.csv")}
        self.all_fc = read_csv("forecasts.csv")
        self.fc = self.eligible()

    def norm(self, q):
        return q["norm_width"] * self.o.norm_scale

    def signed(self, qid, pred):
        """Signed normalized error; positive = forecast more AI progress than happened."""
        q = self.q[qid]
        d = (transform(pred, q["scale"]) - transform(self.res[qid], q["scale"])) / self.norm(q)
        return d if q["higher_is_faster"] else -d

    def eligible(self):
        ok = {"exact"} | ({"approximate"} if self.o.approx else set())
        best = {}
        for r in self.all_fc:
            if r["question_id"] not in self.q or r["comparability"] not in ok or num(r["median"]) is None:
                continue
            if not self.o.post_close and r["made_on"] > CLOSE:
                continue
            key = (r["forecaster"], r["question_id"])
            if key not in best or r["made_on"] >= best[key]["made_on"]:
                best[key] = r
        return list(best.values())

    def cat(self, name):
        return self.o.group(self.people.get(name, {}).get("category", "none"))


# ---------- report sections ----------
def section_side_by_side(s):
    used = {(r["forecaster"], r["question_id"], r["made_on"]) for r in s.fc}
    lines = ["## 1. Forecasts side by side", "",
             "All recorded forecasts. **Used** = meets the inclusion rules for this run (prereg section 2).", ""]
    for qid, q in s.q.items():
        rows = sorted((s.cat(r["forecaster"]), r["forecaster"], r["median"],
                       f'{r["p_low"]} to {r["p_high"]} ({r["interval"]})' if r["p_low"] else "", r["made_on"], r["comparability"],
                       "yes" if (r["forecaster"], qid, r["made_on"]) in used else "no")
                      for r in s.all_fc if r["question_id"] == qid)
        lines += [f'### {q["title"]} ({q["unit"]})',
                  f'Start of 2026: {q["baseline"]} | Trend baseline: {q.get("trend_baseline") or "none"} | '
                  f'Manifold now: {s.manifold.get(qid, "n/a")} | Resolution: {fmt(s.res.get(qid)) or "pending"}', "",
                  table(["Group", "Forecaster", "Median", "Interval", "Made", "Comparability", "Used"], rows), ""]
    return lines


def section_baselines(s):
    lines = ["## 2. H4: crowd median vs simple baselines", ""]
    resolved = [qid for qid in s.q if qid in s.res]
    if not resolved:
        return lines + ["Waiting for resolutions (`data/resolutions.csv`).", ""]
    rows = []
    for qid in resolved:
        q = s.q[qid]
        err = lambda v: None if v is None else abs(s.signed(qid, v))  # noqa: E731
        crowd, nochange, trend = err(q["crowd_median"]), err(q["baseline"]), err(q.get("trend_baseline"))
        rows.append((qid, fmt(crowd), fmt(nochange), fmt(trend),
                     "yes" if crowd < nochange else "no", "" if trend is None else ("yes" if crowd < trend else "no")))
    return lines + ["Normalized absolute error (lower is better).", "",
                    table(["Question", "Crowd", "No change", "Trend", "Crowd beats no-change", "Crowd beats trend"], rows), ""]


def section_published(s):
    lines = ["## 3. Published forecasts: direction, accuracy, calibration", ""]
    scored = [r for r in s.fc if r["question_id"] in s.res]
    if not scored:
        return lines + [f"{len(s.fc)} eligible forecasts recorded; waiting for resolutions.", ""]
    out, cover = [], []
    for r in scored:
        qid, pred = r["question_id"], num(r["median"])
        q = s.q[qid]
        se = s.signed(qid, pred)
        skill = abs(s.signed(qid, q["crowd_median"])) - abs(se)
        out.append({"forecaster": r["forecaster"], "group": s.cat(r["forecaster"]), "question_id": qid, "median": pred,
                    "resolution": s.res[qid], "signed_error": round(se, 4), "abs_error": round(abs(se), 4),
                    "skill_vs_crowd": round(skill, 4)})
        lo, hi = num(r["p_low"]), num(r["p_high"])
        if lo is not None and hi is not None:
            cover.append((r["forecaster"], qid, r["interval"], lo <= s.res[qid] <= hi))
    with (REPORTS / "published_scores.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0]))
        w.writeheader()
        w.writerows(out)
    per = {}
    for r in out:
        per.setdefault((r["group"], r["forecaster"]), []).append(r)
    rows = sorted(((g, n, len(v), fmt(st.mean(x["signed_error"] for x in v)), fmt(st.mean(x["abs_error"] for x in v)),
                    fmt(st.mean(x["skill_vs_crowd"] for x in v))) for (g, n), v in per.items()), key=lambda x: x[0])
    lines += ["Signed error > 0 means more progress was forecast than happened (bullish). Skill > 0 means closer than the crowd median.", "",
              table(["Group", "Forecaster", "Questions", "Mean signed", "Mean abs error", "Mean skill vs crowd"], rows), ""]
    lines += hypotheses_direction(s, {n: [x for x in v if x["question_id"] in BENCH] for (_, n), v in per.items()})
    if cover:
        def nominal(label):  # 'p10-p90' -> 0.8
            ps = [float(x) for x in label.replace("p", "").split("-")]
            return (ps[1] - ps[0]) / 100
        hit = sum(c[3] for c in cover)
        expected = sum(nominal(c[2]) for c in cover)
        lines += [f"**Calibration:** {hit}/{len(cover)} resolutions inside stated intervals; "
                  f"{expected:.1f} expected if well calibrated. "
                  + ("Too few intervals for a test (need 20)." if len(cover) < 20 else ""), ""]
    return lines


def hypotheses_direction(s, bench_by_person):
    """H1 and H2 on per-person mean signed benchmark error."""
    per_person = {n: st.mean(x["signed_error"] for x in v) for n, v in bench_by_person.items() if v}
    groups = {}
    for n, v in per_person.items():
        groups.setdefault(s.cat(n), []).append(v)
    lines = ["### H1 / H2 (benchmark direction, published forecasts)", ""]
    lab, sf, sk = groups.get("lab", []), groups.get("superforecaster", []), groups.get("skeptic", [])
    if len(lab) >= MIN_N and len(sf) >= MIN_N:
        lo, hi = stats.bootstrap_ci(lab, sf)
        p = stats.permutation_p(lab, sf, alternative="greater")
        lines.append(f"H1: lab minus superforecaster = {fmt(stats.diff_means(lab, sf))} (95% CI {fmt(lo)} to {fmt(hi)}), one-sided p = {fp(p)}.")
    else:
        lines.append(f"H1: descriptive only (lab n={len(lab)}, superforecaster n={len(sf)}; need {MIN_N} each).")
    crowd = st.mean(s.signed(q, s.q[q]["crowd_median"]) for q in BENCH if q in s.q and q in s.res) if any(q in s.res for q in BENCH) else None
    if len(sk) >= MIN_N:
        p0, (lo, hi) = stats.one_sample_test(sk, 0, alternative="less")
        pc, _ = stats.one_sample_test(sk, crowd, alternative="less")
        lines.append(f"H2: skeptics' mean = {fmt(st.mean(sk))} (95% CI {fmt(lo)} to {fmt(hi)}); p(< 0) = {fp(p0)}; "
                     f"p(< crowd {fmt(crowd)}) = {fp(pc)}.")
    else:
        lines.append(f"H2: descriptive only (skeptic n={len(sk)}). Crowd median's mean signed benchmark error: {fmt(crowd)}.")
    desc = [(g, len(v), fmt(st.mean(v))) for g, v in sorted(groups.items())]
    return lines + ["", table(["Group", "People", "Mean signed benchmark error"], desc), ""]


def leaderboard_rows(year):
    p = DATA / "raw" / f"ai{year}_leaderboard.json"
    if not p.exists():
        return None, None
    rows = json.loads(p.read_text(encoding="utf-8"))
    qkeys = [k for k, v in rows[0].items() if isinstance(v, (int, float)) and k not in ("overallScore", "questionsAnswered")]
    return rows, qkeys


def per_q_score(r):
    return r["overallScore"] / r["questionsAnswered"] if r.get("questionsAnswered") else None


def section_leaderboard_2026(s):
    lines = ["## 4. H3: official 2026 leaderboard by group", ""]
    rows, qkeys = leaderboard_rows(2026)
    if rows is None:
        return lines + ["Leaderboard not published yet (`python scripts/fetch.py`).", ""]
    labels = locked_labels(2026)
    named = [r for r in rows if (r.get("name") or "Anonymous").strip() not in ("", "Anonymous")]
    if labels is None:
        return lines + [f"{len(rows)} forecasters, {len(named)} named. **Scores by group are hidden until labels are locked**: "
                        "run `python scripts/label_names.py`, label blind, then `--lock`.", ""]
    if s.o.drop_known:
        lines += ["**S5 is not implemented for H3 yet:** the official scores are per question, but mapping the 2026 leaderboard's "
                  "question keys to `KNOWN` needs the published format. The numbers below are the primary H3 numbers.", ""]
    lab_rows = list(labels.values())
    kappa = stats.cohen_kappa([r["coder_a"] for r in lab_rows], [r["coder_b"] for r in lab_rows])
    scores = {}
    for r in named:
        lab = labels.get(r["name"].strip().lower())
        v = per_q_score(r)
        if lab and v is not None:
            scores.setdefault(s.o.group(lab["final_category"]), []).append(v)
    allv = [v for vs in scores.values() for v in vs]
    tests, out = [], []
    for g in PRIMARY_GROUPS:
        a = scores.get(g, [])
        rest = [v for gg, vs in scores.items() if gg != g for v in vs]
        if len(a) >= MIN_N and len(rest) >= MIN_N:
            lo, hi = stats.bootstrap_ci(a, rest)
            tests.append((g, len(a), stats.diff_means(a, rest), lo, hi, stats.permutation_p(a, rest)))
        else:
            out.append((g, len(a), fmt(st.mean(a)) if a else "", "", "", "descriptive only"))
    adj = stats.holm([t[5] for t in tests]) if tests else []
    for t, pa in zip(tests, adj):
        out.append((t[0], t[1], fmt(t[2]), f"{fmt(t[3])} to {fmt(t[4])}", fp(t[5]), fp(pa)))
    lines += [f"{len(rows)} forecasters; {len(named)} named; {len(allv)} labelled and scored. Inter-coder kappa: {fmt(kappa)}.", "",
              "Mean official score per answered question, group minus all other named forecasters.", "",
              table(["Group", "n", "Difference", "95% CI", "p", "Holm p"], out), "",
              table(["Group", "n", "Mean score per Q"], [(g, len(v), fmt(st.mean(v))) for g, v in sorted(scores.items())]), ""]
    return lines + section_persistence(labels)


def section_persistence(labels_2026):
    r25, _ = leaderboard_rows(2025)
    r26, _ = leaderboard_rows(2026)
    lines = ["### Secondary: skill persistence 2025 -> 2026", ""]
    if not (r25 and r26):
        return lines + ["Needs both leaderboards.", ""]
    a = {r["name"].strip().lower(): per_q_score(r) for r in r25 if r.get("name") not in (None, "Anonymous")}
    pairs = [(a[n], per_q_score(r)) for r in r26 for n in [(r.get("name") or "").strip().lower()]
             if n and n != "anonymous" and a.get(n) is not None and per_q_score(r) is not None]
    if len(pairs) < MIN_N:
        return lines + [f"Only {len(pairs)} people on both leaderboards.", ""]

    def ranks(xs):
        order = sorted(range(len(xs)), key=lambda i: xs[i])
        r = [0] * len(xs)
        for k, i in enumerate(order):
            r[i] = k
        return r

    def spearman(x, y):
        return st.correlation(ranks(x), ranks(y))

    x, y = [p[0] for p in pairs], [p[1] for p in pairs]
    rho = spearman(x, y)
    import random
    rng, hits = random.Random(stats.SEED), 0
    for _ in range(stats.N_RESAMPLES):
        yy = y[:]
        rng.shuffle(yy)
        hits += spearman(x, yy) >= rho
    return lines + [f"{len(pairs)} people on both. Spearman rho = {fmt(rho)}, one-sided p = {fp((hits + 1) / (stats.N_RESAMPLES + 1))}.", ""]


def section_backtest(s):
    rows, qkeys = leaderboard_rows(2025)
    lines = ["## 5. Exploratory: 2025 backtest (not blind)", "",
             "Categories from `data/forecasters.csv`, assigned after seeing 2025 scores. Descriptive only.", ""]
    if rows is None:
        return lines
    alias = {}
    for r in s.people.values():
        for n in filter(None, (r.get("leaderboard_names") or "").split(";")):
            alias[n.strip().lower()] = r["name"]
    ranked = sorted(rows, key=lambda r: -(r.get("overallScore") or -1e9))
    found, groups = [], {}
    for rank, r in enumerate(ranked, 1):
        who = alias.get((r.get("name") or "").strip().lower())
        if who and per_q_score(r) is not None:
            g = s.cat(who)
            found.append((g, who, rank, fmt(per_q_score(r)), r["questionsAnswered"]))
            groups.setdefault(g, []).append(per_q_score(r))
    named = sum(1 for r in rows if (r.get("name") or "Anonymous") != "Anonymous")
    lines += [f"{len(rows)} forecasters, {named} named, {len(found)} categorized.", "",
              table(["Group", "Forecaster", "Rank", "Score per Q", "Qs"], found), "",
              table(["Group", "n", "Mean score per Q"], [(g, len(v), fmt(st.mean(v))) for g, v in sorted(groups.items())]), ""]
    return lines


def run(argv, outname):
    s = Study(Opts(argv))
    lines = ["# 2026 AI forecasts by group", "",
             f"Run: **{s.o.describe()}**. Pre-registered plan: `PREREGISTRATION.md`. Inclusion cutoff: {CLOSE}.", ""]
    for sec in (section_side_by_side, section_baselines, section_published, section_leaderboard_2026, section_backtest):
        lines += sec(s)
    (REPORTS / outname).write_text("\n".join(lines), encoding="utf-8")
    print(f"wrote reports/{outname}")


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    REPORTS.mkdir(exist_ok=True)
    run(sys.argv[1:], "report.md")
    if "--sensitivity" in sys.argv:
        for name, args in SENSITIVITY.items():
            run(args, f"sensitivity_{name}.md")


if __name__ == "__main__":
    main()
