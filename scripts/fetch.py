"""Refresh public data: survey crowd medians, Manifold mirror markets, official leaderboards.

Usage:  python scripts/fetch.py
Only public aggregate endpoints are read. Individual answers are never requested.
"""
import datetime as dt
import json
import pathlib
import re
import sys
import urllib.parse
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
TODAY = dt.date.today().isoformat()
UA = {"User-Agent": "forecast-compare/1.0"}

MANIFOLD_TOPIC = "2026-ai-forecasting-survey-by-ai-di"
# Manifold question text keyword -> our question id
MANIFOLD_MAP = [
    ("time horizon doubling", "metr_doubling"), ("frontiermath", "frontiermath_t4"),
    ("remote labor", "remote_labor_index"), ("openai-proof", "openai_proof_qa"),
    ("gsobench", "gsobench"), ("epoch capabilities", "eci"), ("combined revenue", "revenue"),
    ("top problem", "public_attention"), ("uplift", "metr_uplift"), ("yougov", "yougov_net"),
]


def get(url):
    req = urllib.request.Request(url, headers=UA)
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, b""


def crowd_medians():
    qs = json.loads((ROOT / "data" / "questions.json").read_text(encoding="utf-8"))
    out = {}
    for q in qs["questions"] + qs["background"]:
        code, body = get("https://forecast2026.ai/api/median-max?questionId=" + urllib.parse.quote(q["api_id"]))
        if code == 200:
            out[q["id"]] = json.loads(body)
    path = RAW / f"crowd_medians_{TODAY}.json"
    path.write_text(json.dumps(out, indent=1), encoding="utf-8")
    changed = [k for k, v in out.items()
               for q in qs["questions"] + qs["background"]
               if q["id"] == k and v.get("median") != q.get("crowd_median")]
    print(f"crowd medians -> {path.name}" + (f"  (differs from questions.json: {changed})" if changed else ""))


def bucket_median(answers):
    """Median from a multiple-choice market whose answers are numeric ranges like '10-20%', '<10%', '$180-190B'."""
    closed, low_open, high_open, other = [], [], [], 0.0
    for a in answers:
        t = a["text"].replace(",", "").strip()
        p = a.get("probability", 0)
        t = re.sub(r"(?<=\d)\s*-\s*(?=[$\d])", " ~ ", t)  # range dash -> separator; keeps signs like '-30'
        nums = [float(x) for x in re.findall(r"[-+]?\d+(?:\.\d+)?", t)]
        if not nums:
            other += p  # 'Other' = outside the listed buckets (above the top one in these markets)
        elif t.startswith("<"):
            low_open.append((nums[0], p))
        elif t.startswith((">", "≥")):
            high_open.append((nums[0], p))
        else:
            closed.append((nums[0], nums[-1], p))
    widths = sorted(hi - lo for lo, hi, _ in closed) or [1.0]
    w = widths[len(widths) // 2]
    rows = closed + [(x - w, x, p) for x, p in low_open] + [(x, x + w, p) for x, p in high_open]
    if other and not high_open and closed:
        top = max(hi for _, hi, _ in closed)
        rows.append((top, top + w, other))  # treat 'Other' as the open top bucket
    rows.sort()
    total = sum(p for *_, p in rows)
    if not rows or total <= 0:
        return None, 0
    acc = 0
    for lo, hi, p in rows:
        if acc + p >= total / 2:
            frac = (total / 2 - acc) / p if p else 0
            return lo + frac * (hi - lo), total
        acc += p
    return rows[-1][1], total


def manifold():
    code, body = get(f"https://api.manifold.markets/v0/search-markets?term=&topicSlug={MANIFOLD_TOPIC}&limit=100")
    if code != 200:
        print("manifold: HTTP", code)
        return
    (RAW / "manifold").mkdir(parents=True, exist_ok=True)
    lines = ["question_id,manifold_median,manifold_resolved_to,url,snapshot_date"]
    for m in json.loads(body):
        if m.get("resolution") == "CANCEL":
            continue  # superseded duplicate
        c, b = get(f"https://api.manifold.markets/v0/market/{m['id']}")
        if c != 200:
            continue
        full = json.loads(b)
        (RAW / "manifold" / f"{m['id']}.json").write_bytes(b)
        qid = next((q for k, q in MANIFOLD_MAP if k in full["question"].lower()), None)
        if not qid:
            continue
        med, _ = bucket_median(full.get("answers", []))
        resolved = next((a["text"] for a in full.get("answers", []) if a["id"] == full.get("resolution")), "")
        if full.get("isResolved"):
            med = None  # resolved markets have collapsed probabilities; report the resolved bucket instead
        lines.append(f"{qid},{'' if med is None else round(med, 3)},{resolved},{full['url']},{TODAY}")
    (ROOT / "data" / "manifold_snapshot.csv").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"manifold -> data/manifold_snapshot.csv ({len(lines) - 1} markets)")


def leaderboards():
    for year, url in [(2025, "https://ai2025.org/api/leaderboard"), (2026, "https://forecast2026.ai/api/leaderboard")]:
        code, body = get(url)
        path = RAW / f"ai{year}_leaderboard.json"
        if code == 200 and body.strip().startswith(b"["):
            path.write_bytes(body)
            print(f"leaderboard {year}: {len(json.loads(body))} rows -> {path.name}")
        else:
            print(f"leaderboard {year}: not published yet (HTTP {code})")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    RAW.mkdir(parents=True, exist_ok=True)
    crowd_medians()
    manifold()
    leaderboards()
