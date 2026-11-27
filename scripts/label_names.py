"""Blind category labelling for leaderboard names (PREREGISTRATION.md section 3).

  python scripts/label_names.py            # export names (no scores) to labels/labels_<year>.csv
  python scripts/label_names.py --lock     # validate final_category and lock the file (sha256)
  options: --year 2025|2026 (default 2026)

Two coders fill coder_a / coder_b independently (hide the other column), then agree on
final_category. score.py refuses to show 2026 category results until the lock matches the file.
"""
import csv
import datetime as dt
import hashlib
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
LABELS = ROOT / "labels"
CATEGORIES = {"lab_exec", "lab_employee", "skeptic", "superforecaster", "researcher", "lab_employee_former", "other"}
FIELDS = ["leaderboard_name", "coder_a", "coder_b", "final_category", "evidence_url", "evidence_date", "notes"]
CLOSE = "2026-01-25"


def paths(year):
    return LABELS / f"labels_{year}.csv", LABELS / f"LOCKED_{year}.json"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def export(year):
    src = ROOT / "data" / "raw" / f"ai{year}_leaderboard.json"
    if not src.exists():
        sys.exit(f"{src.name} not found; run scripts/fetch.py once the leaderboard is published.")
    names = sorted({(r.get("name") or "").strip() for r in json.loads(src.read_text(encoding="utf-8"))} - {"", "Anonymous"},
                   key=str.lower)
    out, lock = paths(year)
    if lock.exists():
        sys.exit(f"{out.name} is locked; record any change in the Deviations log and delete {lock.name} first.")
    existing = {r["leaderboard_name"]: r for r in csv.DictReader(out.open(encoding="utf-8"))} if out.exists() else {}
    LABELS.mkdir(exist_ok=True)
    with out.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        for n in names:
            w.writerow(existing.get(n, {"leaderboard_name": n}))
    print(f"{len(names)} names -> {out.relative_to(ROOT)} (no scores included). Allowed categories: {sorted(CATEGORIES)}")


def lock(year):
    out, lockfile = paths(year)
    rows = list(csv.DictReader(out.open(encoding="utf-8")))
    bad = [r["leaderboard_name"] for r in rows if r["final_category"] not in CATEGORIES]
    if bad:
        sys.exit(f"{len(bad)} rows lack a valid final_category, e.g. {bad[:5]}")
    # Skeptic is self-described: needs an archived statement dated on or before the survey close (section 3, rule 3).
    weak = [r["leaderboard_name"] for r in rows if r["final_category"] == "skeptic"
            and not (r.get("evidence_url") and r.get("evidence_date") and r["evidence_date"] <= CLOSE)]
    if weak:
        sys.exit(f"skeptic rows need evidence_url and evidence_date (YYYY-MM-DD, <= {CLOSE}): {weak}")
    lockfile.write_text(json.dumps({"sha256": sha(out), "locked_at": dt.datetime.now().isoformat(timespec="seconds"),
                                    "rows": len(rows)}, indent=1), encoding="utf-8")
    print(f"locked {out.name} ({len(rows)} rows)")


def locked_labels(year):
    """Return {name_lower: row} if labels exist and the lock matches, else None."""
    out, lockfile = paths(year)
    if not (out.exists() and lockfile.exists()):
        return None
    if json.loads(lockfile.read_text(encoding="utf-8"))["sha256"] != sha(out):
        raise SystemExit(f"{out.name} changed after locking. Log the deviation, then re-lock.")
    return {r["leaderboard_name"].lower(): r for r in csv.DictReader(out.open(encoding="utf-8"))}


if __name__ == "__main__":
    year = int(sys.argv[sys.argv.index("--year") + 1]) if "--year" in sys.argv else 2026
    lock(year) if "--lock" in sys.argv else export(year)
