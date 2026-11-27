# 2026 AI forecasts: who called it?

Compares forecasts for the [2026 AI Forecasting Survey](https://forecast2026.ai) (AI Digest + AI Futures Project, closed 25 Jan 2026, 642 forecasters) by category, and scores them when the results come out (AI Digest says results are emailed "at the end of 2026").

Categories (`category` column in `data/forecasters.csv`; add new ones freely):

| Category | Meaning |
|---|---|
| `lab_exec` | Founders/executives of AI labs, incl. company targets and projections |
| `lab_employee` / `lab_employee_former` | Current or former frontier-lab staff |
| `superforecaster` | Track-record forecasters and forecasting groups (e.g. FRI's LEAP superforecasters) |
| `skeptic` | Public AI skeptics (Gary Marcus, Ramez Naam, ...) |
| `researcher` | Safety, evals and forecasting researchers (Epoch, METR, Redwood, AI Futures, ...) |
| `expert_panel` | Group medians from expert panels |
| `aggregate` | Crowd baselines (survey median, LEAP public) |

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
- **B. Official leaderboard** (`data/raw/ai2026_leaderboard.json`, AI Digest's own scores) grouped by category. Names map to people through the `leaderboard_names` column. Named but uncategorized people are listed in `reports/unmatched_2026.csv` so you can assign categories.

## Workflow

```powershell
python scripts/fetch.py   # refresh crowd medians, Manifold mirror, leaderboards (2026 one 404s until release)
python scripts/score.py   # writes reports/report.md (+ CSVs)
```

When results are out:
1. `python scripts/fetch.py` pulls the 2026 leaderboard once AI Digest publishes it at `forecast2026.ai/api/leaderboard`. If it lives elsewhere, save it to `data/raw/ai2026_leaderboard.json`.
2. Enter the official resolution values in `data/resolutions.csv` (one row per `question_id` from `data/questions.json`).
3. Categorize the names in `reports/unmatched_2026.csv` by adding rows to `data/forecasters.csv`.
4. If AI Digest publishes 2026 median CI widths, put them in `norm_width` in `data/questions.json`.
5. `python scripts/score.py`.

To add a forecast, add a row to `data/forecasts.csv` with a source URL, and the person to `data/forecasters.csv` if they're new.

## Scoring (part A)

Like AI Digest's 2025 method: error = |T(forecast) − T(resolution)| / `norm_width`, with T = log for multiplicative quantities (revenue, doubling time, uplift), logit for percentages and linear for ECI and YouGov net. **Skill = crowd-median error − forecaster error**, so positive means the forecaster beat the 642-person survey median. `norm_width` values are placeholders (roughly a typical 80% interval). Part B uses AI Digest's own scores unchanged.

## State on 27 Nov 2026

- 2026 leaderboard: not published (HTTP 404).
- Seeded published forecasts: survey crowd median (10 questions), Ajeya Cotra (ECI, revenue, Gallup, plus a related favorability poll), LEAP superforecasters/experts/public (revenue, related), Anthropic's reported revenue target (component).
- **Not found yet:** survey-comparable numbers from Dan Schwarz, Ramez Naam, Gary Marcus, or any current frontier-lab exec or employee. Most likely route: their names on the 2026 leaderboard, if they opted in. Placeholders are in `forecasters.csv`.
- Manifold mirror now (late, not pre-registered): revenue ~$204B vs crowd $100B; RLI ~48% vs 18%; GSOBench ~94% vs 60%; ECI ~177 vs 170; METR doubling ~3.7 vs 4.55 months; uplift ~3.0x vs 1.4x. The FrontierMath Tier 4 market resolved to ≥90% on 10 Sep 2026 (Manifold's resolution, not the official one). The OpenAI-Proof Q&A market sits mostly on "<10%" (if OpenAI publishes no 2026 result, the question resolves as ambiguous).
- 2025 backtest (`reports/report.md` §4): categorized researchers scored a median overall 1.55 (95th percentile) vs 0.71 for the two tagged forecasters, on a small, self-selected and hand-labelled sample. Treat it as a pipeline test, not a finding.

## Caveats

- Category labels for real people are hand-assigned. `confidence` and `todo` columns flag the ones to verify.
- Leaderboard names only cover people who opted in, so categories may be sparse, especially lab staff and skeptics.
- Manifold medians come from bucketed multiple-choice markets (open buckets get one typical bucket width).
