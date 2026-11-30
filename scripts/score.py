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
import cohort  # noqa: E402
from cohort import CLOSE, norm_name  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[1]
DATA, REPORTS = ROOT / "data", ROOT / "reports"
KNOWN = {"revenue", "frontiermath_t4", "remote_labor_index", "gsobench", "metr_uplift", "eci"}  # prereg section 0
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

    def kind(self, name):
        return self.people.get(name, {}).get("kind", "person")


# ---------- report sections ----------
def section_side_by_side(s):
    used = {(r["forecaster"], r["question_id"], r["made_on"]) for r in s.fc}
    lines = ["## 1. Forecasts side by side", "",
             "All recorded forecasts. **Used** = meets the inclusion rules for this run (prereg section 2).", ""]
    for qid, q in s.q.items():
        rows = sorted((s.kind(r["forecaster"]), r["forecaster"], r["median"],
                       f'{r["p_low"]} to {r["p_high"]} ({r["interval"]})' if r["p_low"] else "", r["made_on"], r["comparability"],
                       "yes" if (r["forecaster"], qid, r["made_on"]) in used else "no")
                      for r in s.all_fc if r["question_id"] == qid)
        lines += [f'### {q["title"]} ({q["unit"]})',
                  f'Start of 2026: {q["baseline"]} | Trend baseline: {q.get("trend_baseline") or "none"} | '
                  f'Manifold now: {s.manifold.get(qid, "n/a")} | Resolution: {fmt(s.res.get(qid)) or "pending"}', "",
                  table(["Kind", "Forecaster", "Median", "Interval", "Made", "Comparability", "Used"], rows), ""]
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
        out.append({"forecaster": r["forecaster"], "kind": s.kind(r["forecaster"]), "question_id": qid, "median": pred,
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
        per.setdefault((r["kind"], r["forecaster"]), []).append(r)
    rows = sorted(((k, n, len(v), fmt(st.mean(x["signed_error"] for x in v)), fmt(st.mean(x["abs_error"] for x in v)),
                    fmt(st.mean(x["skill_vs_crowd"] for x in v))) for (k, n), v in per.items()), key=lambda x: x[0])
    lines += ["Signed error > 0 means more progress was forecast than happened (bullish). Skill > 0 means closer than the crowd median.", "",
              table(["Kind", "Forecaster", "Questions", "Mean signed", "Mean abs error", "Mean skill vs crowd"], rows), ""]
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


def leaderboard_rows(year):
    p = DATA / "raw" / f"ai{year}_leaderboard.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None


def per_q_score(r):
    return r["overallScore"] / r["questionsAnswered"] if r.get("questionsAnswered") else None


def summary(groups):
    return table(["Group", "n", "Median score per Q", "Mean score per Q"],
                 [(g, len(v), fmt(st.median(v)), fmt(st.mean(v))) for g, v in groups if v])


def score_2025(m):
    return float(m["overall_score_2025"]) / int(m["questions_answered_2025"])


def h5_groups(members, rows):
    """({timeline: [(2026 score, 2025 score)]} for members found on the 2026 leaderboard, all named 2026 scores)."""
    groups, everyone, seen = {}, [], set()
    for r in rows:
        v, m = per_q_score(r), members.get(norm_name(r.get("name")))
        if v is None or not norm_name(r.get("name")):
            continue
        everyone.append(v)
        if m and m["rank_2025"] not in seen:
            seen.add(m["rank_2025"])
            groups.setdefault(cohort.timeline(m), []).append((v, score_2025(m)))
    return groups, everyone


def h5_test(short, long_, label):
    if len(short) < MIN_N or len(long_) < MIN_N:
        return f"{label}: descriptive only (short n={len(short)}, long n={len(long_)}; need {MIN_N} each)."
    lo, hi = stats.bootstrap_ci(short, long_)
    return (f"**{label}: median short minus median long = {fmt(stats.diff_medians(short, long_))}** "
            f"(95% CI {fmt(lo)} to {fmt(hi)}), two-sided permutation p = {fp(stats.permutation_p(short, long_))}.")


def adjusted(groups):
    """2026 score minus the value predicted from the 2025 score, by a line fitted to all found members."""
    pairs = [p for ps in groups.values() for p in ps]
    if len(pairs) < 3 or len({x for _, x in pairs}) < 2:
        return {}
    slope, icpt = st.linear_regression([x for _, x in pairs], [y for y, _ in pairs])
    return {g: [y - (icpt + slope * x) for y, x in ps] for g, ps in groups.items()}


def h5_block(members, rows, show_all=True):
    groups, everyone = h5_groups(members, rows)
    named = len({m["rank_2025"] for m in members.values()})
    score = {g: [y for y, _ in ps] for g, ps in groups.items()}
    adj = adjusted(groups)
    return [f"{named} named members; {sum(map(len, groups.values()))} found on the 2026 leaderboard.", "",
            h5_test(score.get("short", []), score.get("long", []), "Official score per answered question"), "",
            h5_test(adj.get("short", []), adj.get("long", []), "Exploratory, adjusted for 2025 score"), "",
            summary([*sorted(score.items()), ("whole cohort", [v for vs in score.values() for v in vs]),
                     *[("all named 2026", everyone)] * show_all]), ""]


def section_h5(s):
    lines = ["## 4. H5: short vs long AGI timelines among 2025 forecasters, on 2026 scores", "",
             f"Short = own stated AGI median of {cohort.SHORT_BY} or earlier. The adjusted line compares what is left "
             "of each member's 2026 score after a straight-line fit on their 2025 score.", ""]
    top, locked = cohort.members("top100")
    rest, rest_locked = cohort.members("rest")
    rows = leaderboard_rows(2026)
    if not locked:
        return lines + ["Timeline labels are not locked yet (`python scripts/cohort.py --lock`).", ""]
    if rows is None:
        return lines + ["2026 leaderboard not published yet (`python scripts/fetch.py`).", ""]
    if s.o.drop_known:
        lines += ["**S5 is not implemented for H5 yet:** the official scores are per question, but mapping the 2026 "
                  "leaderboard's question keys to `KNOWN` needs the published format. The numbers below are the primary numbers.", ""]
    lines += [f"### Primary: the 2025 top {cohort.TOP_N}", ""] + h5_block(top, rows)
    lines += ["### Secondary: all named 2025 forecasters", ""]
    lines += h5_block({**rest, **top}, rows, show_all=False) if rest_locked else [
        "Labels for ranks 101 and below are not locked yet (`python scripts/cohort.py --rest --lock`).", ""]
    return lines + section_persistence()


def section_persistence():
    r25, r26 = leaderboard_rows(2025), leaderboard_rows(2026)
    lines = ["### Secondary: skill persistence 2025 -> 2026", ""]
    if not (r25 and r26):
        return lines + ["Needs both leaderboards.", ""]
    a = {norm_name(r.get("name")): per_q_score(r) for r in r25 if norm_name(r.get("name"))}
    pairs = [(a[n], per_q_score(r)) for r in r26 for n in [norm_name(r.get("name"))]
             if n and a.get(n) is not None and per_q_score(r) is not None]
    if len(pairs) < MIN_N:
        return lines + [f"Only {len(pairs)} people on both leaderboards.", ""]
    rho, p = stats.spearman_p([x for x, _ in pairs], [y for _, y in pairs])
    return lines + [f"{len(pairs)} people on both. Spearman rho = {fmt(rho)}, one-sided p = {fp(p)}.", ""]


def section_backtest(s):
    lines = ["## 5. Exploratory: the same groups on their 2025 scores", "",
             "The cohorts were chosen on these scores, so this is descriptive only.", ""]
    top, _ = cohort.members("top100")
    rest, _ = cohort.members("rest")
    for title, members in ((f"2025 top {cohort.TOP_N}", top), ("All named 2025 forecasters", {**rest, **top})):
        groups = {}
        for m in {m["rank_2025"]: m for m in members.values()}.values():
            groups.setdefault(cohort.timeline(m), []).append(score_2025(m))
        lines += [f"**{title}**", "", summary(sorted(groups.items())) if groups else "Cohort not frozen.", ""]
    return lines


def run(argv, outname):
    s = Study(Opts(argv))
    lines = ["# 2026 AI forecasts: results", "",
             f"Run: **{s.o.describe()}**. Pre-registered plan: `PREREGISTRATION.md`. Inclusion cutoff: {CLOSE}.", ""]
    for sec in (section_side_by_side, section_baselines, section_published, section_h5, section_backtest):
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
