"""Compare forecasts by category and score them once questions resolve.

Usage:  python scripts/score.py [--include-related]
Writes reports/report.md plus CSVs in reports/.

Two independent comparisons:
  A. Published forecasts (data/forecasts.csv) scored against data/resolutions.csv.
     skill = crowd_error - forecaster_error, in transformed units / norm_width.
     Positive = beat the survey crowd median on that question.
  B. Official leaderboards (data/raw/ai{year}_leaderboard.json, AI Digest's own scores)
     grouped by the categories in data/forecasters.csv.
"""
import csv
import json
import math
import pathlib
import statistics as st
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
DATA, REPORTS = ROOT / "data", ROOT / "reports"
SCORED = {"exact", "approximate"}


def read_csv(name):
    p = DATA / name
    return list(csv.DictReader(p.open(encoding="utf-8"))) if p.exists() else []


def num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def transform(v, scale):
    if scale == "log":
        return math.log(max(v, 1e-9))
    if scale == "logit":
        p = min(max(v / 100, 1e-4), 1 - 1e-4)
        return math.log(p / (1 - p))
    return v


def fmt(x, nd=2):
    return "" if x is None else f"{x:.{nd}f}"


def table(headers, rows):
    out = ["| " + " | ".join(headers) + " |", "|" + "---|" * len(headers)]
    out += ["| " + " | ".join("" if c is None else str(c) for c in r) + " |" for r in rows]
    return "\n".join(out)


def load():
    qs = json.loads((DATA / "questions.json").read_text(encoding="utf-8"))["questions"]
    people = {r["name"]: r for r in read_csv("forecasters.csv")}
    alias = {}
    for r in people.values():
        for n in filter(None, (r.get("leaderboard_names") or "").split(";")):
            alias[n.strip().lower()] = r["name"]
    return qs, people, alias


def forecasts_by_question(qs, people, include_related):
    allowed = SCORED | ({"related"} if include_related else set())
    fc = [r for r in read_csv("forecasts.csv") if r["comparability"] in allowed and num(r["median"]) is not None]
    manifold = {r["question_id"]: (fmt(num(r["manifold_median"])) or f'resolved {r["manifold_resolved_to"]}')
                for r in read_csv("manifold_snapshot.csv")}
    res = {r["question_id"]: num(r["value"]) for r in read_csv("resolutions.csv") if num(r["value"]) is not None}
    lines = ["## 1. Forecasts side by side", "",
             "Medians only. Category comes from `data/forecasters.csv`. "
             "`Manifold now` is the current market median (made late, not a pre-registered forecast).", ""]
    for q in qs:
        rows = [(people.get(r["forecaster"], {}).get("category", "?"), r["forecaster"], r["median"],
                 f'{r["p_low"]}-{r["p_high"]} ({r["interval"]})' if r["p_low"] else "", r["comparability"])
                for r in fc if r["question_id"] == q["id"]]
        rows.sort()
        lines.append(f'### {q["title"]} ({q["unit"]})')
        lines.append(f'Start of 2026: {q["baseline"]} | Manifold now: {manifold.get(q["id"], "n/a")} | '
                     f'Resolution: {fmt(res.get(q["id"])) or "pending"}')
        lines.append("")
        lines.append(table(["Category", "Forecaster", "Median", "Interval", "Comparability"], rows))
        lines.append("")
    return lines, fc, res


def score_published(qs, people, fc, res):
    qmap = {q["id"]: q for q in qs}
    out_rows, lines = [], ["## 2. Scores for published forecasts", ""]
    if not res:
        return lines + ["No resolutions yet. Fill `data/resolutions.csv` when results are out.", ""], []
    for r in fc:
        q = qmap.get(r["question_id"])
        if not q or q["id"] not in res:
            continue
        t_res = transform(res[q["id"]], q["scale"])
        err = abs(transform(num(r["median"]), q["scale"]) - t_res) / q["norm_width"]
        crowd_err = abs(transform(q["crowd_median"], q["scale"]) - t_res) / q["norm_width"]
        out_rows.append({"forecaster": r["forecaster"], "category": people.get(r["forecaster"], {}).get("category", "?"),
                         "question_id": q["id"], "median": r["median"], "resolution": res[q["id"]],
                         "norm_error": round(err, 4), "skill_vs_crowd": round(crowd_err - err, 4)})
    with (REPORTS / "published_scores.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(out_rows[0]) if out_rows else ["forecaster"])
        w.writeheader()
        w.writerows(out_rows)
    by_person = {}
    for r in out_rows:
        by_person.setdefault((r["category"], r["forecaster"]), []).append(r["skill_vs_crowd"])
    rows = sorted(((c, n, len(v), fmt(sum(v)), fmt(st.mean(v))) for (c, n), v in by_person.items()),
                  key=lambda x: -float(x[3]))
    lines += ["Skill = how much closer than the survey crowd median, in normalized units. Positive = beat the crowd.", "",
              table(["Category", "Forecaster", "Questions", "Total skill", "Mean skill"], rows), ""]
    cats = {}
    for r in out_rows:
        if r["category"] != "aggregate":
            cats.setdefault(r["category"], []).append(r["skill_vs_crowd"])
    lines += ["By category (mean skill per question):", "",
              table(["Category", "Forecasts scored", "Mean skill"], [(c, len(v), fmt(st.mean(v))) for c, v in sorted(cats.items())]), ""]
    return lines, out_rows


def leaderboard(year, people, alias):
    path = DATA / "raw" / f"ai{year}_leaderboard.json"
    lines = [f"## 3. Official {year} leaderboard by category", ""]
    if not path.exists():
        return lines + [f"Not published yet. Run `python scripts/fetch.py` after AI Digest releases results.", ""]
    rows = json.loads(path.read_text(encoding="utf-8"))
    n_total = len(rows)
    ranked = sorted(rows, key=lambda r: -(r.get("overallScore") or -1e9))
    qkeys = [k for k, v in rows[0].items() if isinstance(v, (int, float)) and k not in ("overallScore", "questionsAnswered")]
    matched, unmatched = [], []
    for rank, r in enumerate(ranked, 1):
        name = (r.get("name") or "").strip()
        if not name or name.lower() == "anonymous":
            continue
        who = alias.get(name.lower())
        rec = {"rank": rank, "percentile": round(100 * (1 - (rank - 1) / n_total), 1), "leaderboard_name": name,
               "overall": r.get("overallScore"), "answered": r.get("questionsAnswered"), **{k: r.get(k) for k in qkeys}}
        if who:
            matched.append({"forecaster": who, "category": people[who]["category"], **rec})
        else:
            unmatched.append(rec)
    with (REPORTS / f"unmatched_{year}.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["leaderboard_name", "rank", "overall", "answered"])
        w.writerows([(u["leaderboard_name"], u["rank"], fmt(u["overall"]), u["answered"]) for u in unmatched])
    lines.append(f"{n_total} forecasters; {n_total - sum(1 for r in rows if (r.get('name') or 'Anonymous') == 'Anonymous')} named; "
                 f"{len(matched)} matched to a category; {len(unmatched)} named but uncategorized "
                 f"(see `reports/unmatched_{year}.csv`). Overall score is AI Digest's own (sum of per-question relative scores; >0 = better than average).")
    lines.append("")
    rows_out = sorted(((m["category"], m["forecaster"], m["rank"], m["percentile"], fmt(m["overall"]), m["answered"]) for m in matched),
                      key=lambda x: x[2])
    lines += [table(["Category", "Forecaster", "Rank", "Percentile", "Overall", "Qs"], rows_out), ""]
    cats = {}
    for m in matched:
        cats.setdefault(m["category"], []).append(m)
    crow = []
    for c, ms in sorted(cats.items()):
        per_q = [m["overall"] / m["answered"] for m in ms if m["answered"]]
        crow.append((c, len(ms), fmt(st.median(m["overall"] for m in ms)), fmt(st.mean(per_q)) if per_q else "",
                     fmt(st.median(m["percentile"] for m in ms), 0)))
    lines += ["By category:", "", table(["Category", "People", "Median overall", "Mean score per answered Q", "Median percentile"], crow), ""]
    qrows = []
    for c, ms in sorted(cats.items()):
        vals = []
        for k in qkeys:
            xs = [m[k] for m in ms if isinstance(m.get(k), (int, float))]
            vals.append(fmt(st.mean(xs)) if xs else "")
        qrows.append((c, *vals))
    lines += ["Mean relative score per question, by category:", "", table(["Category", *qkeys], qrows), ""]
    return lines


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    REPORTS.mkdir(exist_ok=True)
    include_related = "--include-related" in sys.argv
    qs, people, alias = load()
    lines = ["# 2026 AI forecasts: who called it?", "",
             "Generated by `scripts/score.py`. Edit data in `data/`, then rerun.", ""]
    l1, fc, res = forecasts_by_question(qs, people, include_related)
    l2, _ = score_published(qs, people, fc, res)
    lines += l1 + l2 + leaderboard(2026, people, alias)
    lines += ["## 4. Backtest: 2025 survey by category", "",
              "Same grouping applied to last year's leaderboard, to test the pipeline and compare groups.", ""]
    lines += leaderboard(2025, people, alias)[2:]
    (REPORTS / "report.md").write_text("\n".join(lines), encoding="utf-8")
    print("wrote reports/report.md")


if __name__ == "__main__":
    main()
