"""The 2025 cohorts and their timeline labels for H5 (PREREGISTRATION.md, Deviations log, 30 Nov 2026 entries).

  python scripts/cohort.py [--rest]           # freeze a cohort file from data/raw/ai2025_leaderboard.json
  python scripts/cohort.py [--rest] --lock    # validate its timeline columns and lock it (sha256)

Two files: `top100` (ranks 1-100, primary H5) and `rest` (named entries ranked 101 and below, added for the
secondary analysis over all named 2025 forecasters).

Rank is AI Digest's 2025 order (overallScore, descending). Anonymous entries keep their rank but cannot be
followed into 2026. For each named member the labeller fills, from public statements dated on or before the
survey close, `agi_median_year` (their own 50% year for AGI or a stated equivalent), `agi_term`,
`evidence_url`, `evidence_date` and `aliases` (other names the same person uses, for matching 2026 names).
"""
import csv
import datetime as dt
import hashlib
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
SRC = ROOT / "data" / "raw" / "ai2025_leaderboard.json"
TOP_N, SHORT_BY, CLOSE = 100, 2030, "2026-01-25"
COHORTS = {"top100": "top100_2025", "rest": "named2025_rest"}
FIELDS = ["rank_2025", "name_2025", "overall_score_2025", "questions_answered_2025",
          "aliases", "agi_median_year", "agi_term", "evidence_url", "evidence_date", "notes"]


def norm_name(name):
    """Leaderboard name as matched across files and years; '' for anonymous."""
    n = (name or "").strip().lower()
    return "" if n == "anonymous" else n


def timeline(row):
    """'short' if the stated AGI median is SHORT_BY or earlier, 'long' if later, 'unknown' without one."""
    y = row.get("agi_median_year", "").strip()
    return "unknown" if not y else "short" if int(y) <= SHORT_BY else "long"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def paths(which):
    return ROOT / "data" / f"{COHORTS[which]}.csv", ROOT / "data" / f"{COHORTS[which]}.lock.json"


def freeze(which):
    OUT, _ = paths(which)
    if OUT.exists():
        sys.exit(f"{OUT.name} exists; it is frozen. Log any change in the Deviations log first.")
    rows = sorted(json.loads(SRC.read_text(encoding="utf-8")), key=lambda r: -r["overallScore"])
    with OUT.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS, lineterminator="\n")
        w.writeheader()
        for rank, r in enumerate(rows, 1):
            if (rank <= TOP_N) != (which == "top100") or (which == "rest" and not norm_name(r.get("name"))):
                continue
            w.writerow({"rank_2025": rank, "name_2025": (r.get("name") or "").strip(), "overall_score_2025": r["overallScore"],
                        "questions_answered_2025": r["questionsAnswered"]})
    print(f"{which} -> {OUT.relative_to(ROOT)}")


def lock(which):
    OUT, LOCK = paths(which)
    rows = list(csv.DictReader(OUT.open(encoding="utf-8")))
    bad = [r["name_2025"] for r in rows if r["agi_median_year"].strip()
           and not (r["agi_median_year"].strip().isdigit() and r["evidence_url"] and CLOSE >= r["evidence_date"] > "")]
    if bad:
        sys.exit(f"rows with agi_median_year need a 4-digit year, evidence_url and evidence_date (YYYY-MM-DD, <= {CLOSE}): {bad}")
    LOCK.write_text(json.dumps({"sha256": sha(OUT), "locked_at": dt.datetime.now().isoformat(timespec="seconds"),
                                "labelled": sum(timeline(r) != "unknown" for r in rows)}, indent=1), encoding="utf-8")
    print(f"locked {OUT.name}: " + ", ".join(f"{t} {sum(timeline(r) == t for r in rows if norm_name(r['name_2025']))}"
                                              for t in ("short", "long", "unknown")) + " (named members)")


def members(which="top100"):
    """({normalised name or alias: row} for named members, locked?). Empty if not frozen."""
    OUT, LOCK = paths(which)
    if not OUT.exists():
        return {}, False
    locked = LOCK.exists() and json.loads(LOCK.read_text(encoding="utf-8"))["sha256"] == sha(OUT)
    if LOCK.exists() and not locked:
        raise SystemExit(f"{OUT.name} changed after locking. Log the deviation, then re-lock.")
    out = {}
    for r in csv.DictReader(OUT.open(encoding="utf-8")):
        for n in [r["name_2025"], *r["aliases"].split(";")]:
            if norm_name(n):
                out[norm_name(n)] = r
    return out, locked


if __name__ == "__main__":
    which = "rest" if "--rest" in sys.argv else "top100"
    lock(which) if "--lock" in sys.argv else freeze(which)
