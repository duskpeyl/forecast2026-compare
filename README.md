# 2026 AI forecasts: who called it?

Do lab staff, superforecasters, researchers and self-described AI skeptics differ in how well they forecast AI progress in 2026? This project compares forecasts for the [2026 AI Forecasting Survey](https://forecast2026.ai) (AI Digest and AI Futures Project; 642 forecasters; closed at the end of 25 Jan 2026 Anywhere on Earth, i.e. 26 Jan 12:00 UTC) and scores them when the official results come out.

The analysis plan was fixed before any results: **[PREREGISTRATION.md](PREREGISTRATION.md)**, publicly timestamped (see [Outside timestamp](#outside-timestamp)). Changes since then are listed in its Deviations log.

## Two comparisons

Individual survey answers are private. AI Digest publishes only the crowd median per question and, at results time, a leaderboard of per-question scores for people who chose to show their name (in 2025, 132 of 413). So the project has two parts:

- **A. Published forecasts** (`data/forecasts.csv`): numbers people posted themselves before the close, each with a source URL and, where one exists, a Wayback snapshot. This includes survey "share cards" ("My 2026 AI Forecast" images), which show answers submitted to the survey. Each row has a `comparability` tag:
  - `exact`: same question. Used in the primary analysis.
  - `approximate`: same quantity, slightly different definition or date. Used only in sensitivity analysis S1.
  - `related`, `component`: different scope (e.g. one company's revenue, LEAP's two-company question). Shown for context, never scored.
- **B. Official leaderboard**: AI Digest's own scores, grouped by category. Two people label the leaderboard names **blind** (without seeing scores), the labels are locked, and only then are group results shown.

## Categories

From the pre-registration (section 3); the first matching rule wins.

| Category | Rule (status as of 25 Jan 2026) |
|---|---|
| `lab_exec` | Founder, C-suite or VP at a frontier lab |
| `lab_employee` | Other frontier-lab staff |
| `skeptic` | Publicly called themselves an AI skeptic (capabilities, progress, timelines or hype) before 25 Jan 2026, with a dated, archived statement |
| `superforecaster` | Good Judgment superforecaster, Samotsvety member, or top 100 on Metaculus or GJ Open |
| `researcher` | Works at an AI safety, evaluations, policy or forecasting organisation |
| `none` | Fits no rule. Not a group, but counted in the comparison pool for the accuracy test (H3) |

`data/forecasters.csv` also has two group-only labels: `aggregate` (survey crowd median, LEAP public) and `expert_panel` (LEAP experts).

## What is recorded so far (28 Nov 2026)

- **Published forecasts, all made before the close:**
  - The survey crowd median for all 10 questions.
  - Share cards from 9 people: Peter Wildeford, Nathan Labenz, Adam Binksmith, jim and Bayesian (Manifold), and @tenobrus, @rohanpaul_ai, @airshaped and @WesternMishima (X).
  - Ajeya Cotra's blog forecasts. Her pre-close $110B revenue forecast counts; her 18 Feb edit to $150B does not.
- **Context only, never scored:** FRI LEAP panel medians and company revenue targets.
- **Lab staff and skeptics:** none found with numeric pre-close forecasts, despite a category-blind sweep and a targeted search (`research/`). These groups will come from the leaderboard.
- **Survey insiders:** Adam Binksmith runs AI Digest, and Bayesian says he wrote the question details. Both are flagged in `forecasters.csv`.
- **Leaderboard and official resolutions:** not published yet.
- **Manifold mirror markets, as of 27 Nov 2026:** these were seen after registration, which is why the plan tags the affected hypotheses [partly known]. Revenue about $204B against the crowd's $100B; Remote Labor Index about 48% against 18%; GSOBench about 94% against 60%; ECI about 177 against 170; METR doubling time about 3.7 against 4.55 months; uplift about 3.0x against 1.4x. The FrontierMath Tier 4 market resolved to "≥90%" on 10 Sep 2026; that is Manifold's resolution, not the official one.

## Repository layout

| Path | Contents |
|---|---|
| `PREREGISTRATION.md` | Hypotheses H1-H4, inclusion and category rules, statistics, sensitivity analyses, Deviations log |
| `data/questions.json` | The 10 questions: baselines, crowd medians, scales, trend baselines |
| `data/forecasters.csv` | People and groups with category, evidence and to-dos |
| `data/forecasts.csv` | Published forecasts with sources |
| `data/resolutions.csv` | Official values (empty until results) |
| `data/manifold_snapshot.csv`, `data/raw/` | Crowd medians, Manifold markets and the 2025 leaderboard as fetched |
| `research/SEARCH_PROTOCOL.md` | Search rules, each fixed before its search ran |
| `research/sweep_*.csv` | Every candidate found, usable or not, with reasons for exclusion |
| `research/skeptic_selfdesc.csv` | Public figures with dated self-descriptions as AI skeptics (a lookup aid for the labellers) |
| `research/RELATED_LISTS.md` | Similar lists by others |
| `scripts/` | `fetch.py` (data), `label_names.py` (blind labelling and lock), `score.py` (report), `stats.py` (tests) |
| `reports/` | Generated report and sensitivity versions |

**Kept out of the repository on purpose:** share-card images, and 70 rows of the skeptic search that name private individuals (Hacker News commenters and Bluesky users). They stay local in `research/private/`, which is gitignored. Every card can still be checked at its source URL in `data/forecasts.csv`.

## Running it

Requires Python 3.10+ and the standard library only.

```powershell
python scripts/fetch.py                 # refresh crowd medians, Manifold mirror, leaderboards (2026 one 404s until release)
python scripts/score.py --sensitivity   # reports/report.md + reports/sensitivity_*.md
```

When results are out:
1. `python scripts/fetch.py` saves the 2026 leaderboard once AI Digest publishes it at `forecast2026.ai/api/leaderboard`. If it lives elsewhere, save it to `data/raw/ai2026_leaderboard.json`.
2. `python scripts/label_names.py` exports the names only to `labels/labels_2026.csv`. Two people fill in `coder_a` and `coder_b` independently using the pre-registration rules, then agree on `final_category` (skeptic rows need `evidence_url` and an `evidence_date` on or before 25 Jan 2026). Then run `python scripts/label_names.py --lock`. Group scores stay hidden until the lock exists, and editing the labels afterwards breaks the lock.
3. Enter AI Digest's official values in `data/resolutions.csv`.
4. If AI Digest publishes median CI widths, put them in `norm_width` and log the change as a deviation.
5. Run `python scripts/score.py --sensitivity`.

To add a published forecast, add a row to `data/forecasts.csv` with `made_on` (the date the forecast was made, in Anywhere-on-Earth time) and a source. Add the person to `data/forecasters.csv`, categorised by the pre-registration rules.

## Scoring

- **Signed error** = (T(forecast) − T(resolution)) / `norm_width`, oriented so that positive means the forecast expected more AI progress than happened. T is log for revenue, doubling time and uplift; logit for percentages; linear for ECI and YouGov.
- **Skill against the crowd** = the crowd median's absolute error minus the forecaster's absolute error.
- **Baselines:** no change since the start of the year, and a trend line fixed at registration (`trend_baseline` in `data/questions.json`).
- **Group tests:** bootstrap 95% confidence intervals, permutation p-values and Holm correction (`scripts/stats.py`, seed 20261127). Groups with fewer than 3 people are described, not tested.
- **Part B** uses AI Digest's own scores (mean per answered question).

## Caveats

- Leaderboard names only cover people who chose to show them, so results describe those people, not their professions.
- Several outcomes were partly known when the plan was registered (pre-registration section 0).
- Share cards posted before the close may differ from the final answers, because people could edit until the close.
- Manifold medians come from bucketed multiple-choice markets; open-ended buckets are given one typical bucket width.

## Outside timestamp

`PREREGISTRATION.md` at commit `08d63eb` was published as a secret GitHub gist on 27 Nov 2026 20:19 UTC, together with sha256 hashes of the data, protocol and scripts: https://gist.github.com/duskpeyl/364e65d9ab8768f1be61c5803df1714b. The gist's copy matches the committed file (same sha256). Later changes to the plan go in the Deviations log and get a new gist revision.

**Commit IDs:** on 28 Nov 2026 the history was rewritten before publication to drop the share-card images and rows naming private individuals. File contents were not otherwise changed, so the gist's commit `08d63eb` is now `29b6b48`; the sha256 of every file listed in the gist's `HASHES.txt` is identical at `29b6b48`.

## License

Code: MIT (see `LICENSE`). Forecasts, quotes and data belong to their sources, which are linked row by row.
