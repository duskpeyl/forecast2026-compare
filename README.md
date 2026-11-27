# 2026 AI forecasts: who called it?

Compares forecasts for the [2026 AI Forecasting Survey](https://forecast2026.ai) (AI Digest + AI Futures Project, closed 25 Jan 2026, 642 forecasters) by category, and scores them when the results come out (AI Digest says results are emailed "at the end of 2026").

Categories (`category` column in `data/forecasters.csv`; add new ones freely):

| Category | Meaning |
|---|---|
| `lab_exec` | Founders/executives of AI labs, incl. company targets and projections |
| `lab_employee` | Current frontier-lab staff |
| `superforecaster` | Track-record forecasters and forecasting groups (e.g. FRI's LEAP superforecasters) |
| `skeptic` | Self-described AI skeptics (public statement before 25 Jan 2026), found by blind labelling of leaderboard names |
| `researcher` | Safety, evals and forecasting researchers (Epoch, METR, Redwood, AI Futures, ...) |
| `expert_panel` | Group medians from expert panels |
| `aggregate` | Crowd baselines (survey median, LEAP public) |
| `none` | Fits no category; not a group, but counted in the H3 comparison pool |

## Where the numbers come from

Individual survey answers are **private**. AI Digest only publishes:
1. the crowd median per question (`/api/median-max`, already captured), and
2. at results time, a **leaderboard** of per-question scores for people who opted in to show their name (2025 example: ai2025.org, 132 of 413 named). Raw forecasts are not shown.

So there are two comparisons:

- **A. Published forecasts** (`data/forecasts.csv`). Numbers people posted themselves, such as Ajeya Cotra's blog post, FRI LEAP group medians and company revenue targets. Each row has a source URL and a `comparability` tag:
  - `exact`: same question. Scored.
  - `approximate`: same quantity, slightly different resolution. Scored.
  - `related`: different poll or scope, e.g. LEAP revenue covers OpenAI + Anthropic without xAI. Shown, scored only with `--include-related`.
  - `component`: one part of a sum, e.g. Anthropic's own revenue target. Shown only.
- **B. Official leaderboard** (`data/raw/ai2026_leaderboard.json`, AI Digest's own scores), grouped by category. Names are labelled **blind** (scores hidden) by two coders, then locked.

The analysis follows **[PREREGISTRATION.md](PREREGISTRATION.md)**: hypotheses H1-H4, inclusion rules (only forecasts made on or before 25 Jan 2026), category rules, statistics and sensitivity analyses. Any change to it goes in its Deviations log.

## Workflow

```powershell
python scripts/fetch.py                 # refresh crowd medians, Manifold mirror, leaderboards (2026 one 404s until release)
python scripts/score.py --sensitivity   # reports/report.md + reports/sensitivity_*.md
```

When results are out:
1. `python scripts/fetch.py` pulls the 2026 leaderboard once AI Digest publishes it at `forecast2026.ai/api/leaderboard`. If it lives elsewhere, save it to `data/raw/ai2026_leaderboard.json`.
2. `python scripts/label_names.py` exports names only to `labels/labels_2026.csv`. Two people fill `coder_a` / `coder_b` independently using the rules in the pre-registration, then agree on `final_category`. Then run `python scripts/label_names.py --lock`. Group scores stay hidden until the lock exists, and editing the labels afterwards breaks the lock.
3. Enter AI Digest's official values in `data/resolutions.csv`.
4. If AI Digest publishes median CI widths, put them in `norm_width` and log it as a deviation.
5. `python scripts/score.py --sensitivity`.

To add a published forecast: add a row to `data/forecasts.csv` with the real `made_on` date and an `archive_url` (a Wayback snapshot, dated before 25 Jan 2026 if one exists). Add the person to `data/forecasters.csv`, categorized by the pre-registration rules.

## Scoring

- **Signed error** = (T(forecast) − T(resolution)) / `norm_width`, oriented so positive = forecast more AI progress than happened. T = log for revenue, doubling time and uplift; logit for percentages; linear for ECI and YouGov.
- **Skill vs crowd** = crowd-median absolute error − forecaster absolute error.
- **Baselines:** no change, and a trend line fixed at registration (`trend_baseline` in `data/questions.json`).
- **Group tests:** bootstrap 95% confidence intervals, permutation p-values, Holm correction (`scripts/stats.py`, seed 20261127).
- Part B uses AI Digest's own per-question scores (mean per answered question).

## State on 27 Nov 2026

- 2026 leaderboard: not published (HTTP 404).
- Published forecasts recorded: survey crowd median (10 questions); Ajeya Cotra (ECI and revenue exact, Gallup approximate; her post-close revenue edit is excluded); LEAP groups and Anthropic target (related or component, never scored).
- **Not found yet:** survey-comparable numbers from Dan Schwarz or any current frontier-lab exec or employee. Most likely route: their names on the 2026 leaderboard, if they opted in. Placeholders are in `forecasters.csv`.
- Manifold mirror now (late, not pre-registered): revenue ~$204B vs crowd $100B; RLI ~48% vs 18%; GSOBench ~94% vs 60%; ECI ~177 vs 170; METR doubling ~3.7 vs 4.55 months; uplift ~3.0x vs 1.4x. The FrontierMath Tier 4 market resolved to ≥90% on 10 Sep 2026 (Manifold's resolution, not the official one). The OpenAI-Proof Q&A market sits mostly on "<10%" (if OpenAI publishes no 2026 result, the question resolves as ambiguous).
- 2025 backtest: exploratory only (categories assigned after seeing scores).

## Caveats

- Category labels for real people are hand-assigned. `confidence` and `todo` columns flag the ones to verify.
- Leaderboard names only cover people who opted in, so categories may be sparse, especially lab staff and skeptics.
- Manifold medians come from bucketed multiple-choice markets (open buckets get one typical bucket width).

## Outside timestamp

`PREREGISTRATION.md` at commit `08d63eb` was published as a secret GitHub gist on 27 Nov 2026 20:19 UTC, with sha256 hashes of the data, protocol and scripts: https://gist.github.com/duskpeyl/364e65d9ab8768f1be61c5803df1714b. The gist's copy was checked against the committed file (same sha256). Later changes go in the Deviations log and need a new gist revision to be timestamped.
