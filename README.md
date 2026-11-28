# 2026 AI forecasts: who called it?

Do frontier-lab staff, superforecasters, researchers and self-described AI skeptics differ in how well they forecast AI progress in 2026? This project compares forecasts for the [2026 AI Forecasting Survey](https://forecast2026.ai) (AI Digest and AI Futures Project; 642 people took part, per AI Digest's 4 Feb 2026 post; it closed at the end of 25 Jan 2026 Anywhere on Earth, i.e. 26 Jan 12:00 UTC).

**Status: no scores yet.** The questions resolve on 31 Dec 2026, and AI Digest publishes the official results and leaderboard after that.

**How it guards against hindsight.** The analysis plan, **[PREREGISTRATION.md](PREREGISTRATION.md)**, was registered on 27 Nov 2026, ten months after the survey closed, when some outcomes were already partly visible (listed in its section 0). The earliest outside evidence of the plan is a [GitHub gist](https://gist.github.com/duskpeyl/364e65d9ab8768f1be61c5803df1714b) created 27 Nov 2026 20:19 UTC; commit times before that are self-reported. Five changes are logged in its Deviations log:
- **Skeptics:** now defined by self-description, so hand-picked skeptics (Gary Marcus, Ramez Naam) were dropped.
- **Categories:** two were removed, "former lab staff" and "other".
- **Share cards:** these count as pre-close forecasts. This rule was adopted after three such cards (Wildeford, jim, Bayesian) had been found.
- **Close time:** made exact.
- **Archive rule:** clarified for posts with no Wayback copy.

## Hypotheses

- **H1:** lab staff are more bullish on benchmark questions than superforecasters.
- **H2:** self-described skeptics are bearish on benchmark questions.
- **H3:** no group (lab, superforecaster, skeptic, researcher) scores better than the other named forecasters on AI Digest's official scores.
- **H4:** the survey's crowd median beats two simple baselines: "no change" and a trend line fixed at registration.

## Two comparisons

Individual survey answers are private. AI Digest publishes only the crowd median per question and, after resolution, a leaderboard of per-question scores for people who chose to show their name (in 2025, 132 of 413). So the project has two parts:

- **A. Published forecasts** (`data/forecasts.csv`): forecasts made before the close and posted publicly, each with a source URL. Survey "share cards" ("My 2026 AI Forecast" images) show answers submitted to the survey, so they count as made before the close even when posted after it: Wildeford's on 26 Jan, jim's and Bayesian's on 28 Jan. Each row has a `comparability` tag:
  - `exact`: same question. Used in the primary analysis.
  - `approximate`: same quantity, slightly different definition or date. Used only in sensitivity analysis S1.
  - `related`, `component`: different scope (e.g. one company's revenue, or the Forecasting Research Institute's LEAP panel question, which covers two companies). Shown for context, never scored.
- **B. Official leaderboard:** AI Digest's scores, grouped by category. Two coders label the leaderboard names from a names-only export, without opening the leaderboard. The labels are locked, and only then are group results shown.

**What each part can test.** The leaderboard shows accuracy, not direction. Unless AI Digest also publishes named people's predictions, lab staff and skeptics found on the leaderboard can be tested for accuracy (H3) but not for being bullish or bearish (H1, H2). H1 and H2 then rest on published forecasts, which so far include no lab staff or skeptics.

## Categories

From the pre-registration (section 3). Where several apply, the first matching rule wins. Status is judged as of 25 Jan 2026.

| Category | Rule |
|---|---|
| `lab_exec` | Founder, C-suite or VP at a frontier lab: OpenAI, Anthropic, Google DeepMind, xAI, Meta AI, Mistral, DeepSeek, or any company valued over $1B that builds its own models |
| `lab_employee` | Other staff at those labs |
| `skeptic` | Publicly called themselves an AI skeptic (about capabilities, progress, timelines or hype) before 25 Jan 2026, with a dated, archived statement |
| `superforecaster` | Good Judgment superforecaster, Samotsvety member, or top 100 on Metaculus or GJ Open |
| `researcher` | Works at an AI safety, evaluations, policy or forecasting organisation |
| `none` | Fits no rule. Not a group, but counted in the comparison pool for H3 |

`data/forecasters.csv` also holds group rows that are shown but never scored: the survey crowd median and LEAP public panel (`aggregate`), the LEAP experts (`expert_panel`), the LEAP superforecasters' median (`superforecaster`), and Anthropic's company revenue target (`lab_exec`).

Pseudonymous accounts are categorised only from what they say publicly about themselves; the project does not try to identify them.

## What is recorded so far (28 Nov 2026)

- **Published forecasts made before the close (part A):** 10 people, plus the survey crowd median for all 10 questions.
  - Share cards from 9 people: Peter Wildeford, Nathan Labenz, Adam Binksmith, jim and Bayesian (Manifold), and @tenobrus, @rohanpaul_ai, @airshaped and @WesternMishima (X).
  - Ajeya Cotra's blog forecasts. Her pre-close $110B revenue forecast counts; her 18 Feb edit to $150B does not.
  - By category: 1 superforecaster (Wildeford), 2 researchers (Cotra, Binksmith), 7 `none`, and no lab staff or skeptics. A category-blind sweep and a targeted search (`research/`) found no pre-close numeric forecasts from lab staff or self-described skeptics.
- **Survey insiders:** Adam Binksmith runs AI Digest. Bayesian says he wrote the survey's question details and created its Manifold mirror markets. Both are flagged in `forecasters.csv`.
- **Archives:** 7 of the 9 share cards have no Wayback copy; they rely on the live post, with the image kept by the project (Deviations log, 28 Nov).
- **Context only, never scored:** FRI LEAP panel medians and company revenue targets.
- **Leaderboard and official resolutions:** not published yet.
- **Manifold mirror markets compared with the crowd median** (seen before registration; snapshot 27 Nov 2026 in `data/manifold_snapshot.csv`):

  | Question | Crowd median | Manifold |
  |---|---|---|
  | METR doubling time (months) | 4.55 | 3.72 |
  | FrontierMath Tier 4 (%) | 62 | resolved "≥90%" on 10 Sep 2026 (Manifold's resolution, not the official one) |
  | Remote Labor Index (%) | 18 | 48 |
  | OpenAI-Proof Q&A (%) | 30 | 6.0 |
  | GSOBench (%) | 60 | 94 |
  | Epoch Capabilities Index | 170 | 177 |
  | Revenue ($B) | 100 | 204 |
  | Gallup, AI most important problem (%) | 1.5 | 1.3 |
  | METR developer uplift (x) | 1.4 | 3.0 |
  | YouGov net sentiment (pp) | −15 | −6.7 |

  The plan tags revenue, FrontierMath Tier 4, Remote Labor Index, GSOBench, METR uplift and ECI as [partly known].

## Repository layout

| Path | Contents |
|---|---|
| `PREREGISTRATION.md` | Hypotheses, inclusion and category rules, statistics, sensitivity analyses, Deviations log |
| `data/questions.json` | The 10 questions: baselines, crowd medians and per-question n, scales, `norm_width`, trend baselines |
| `data/forecasters.csv` | People and groups with category, evidence and to-dos |
| `data/forecasts.csv` | Published forecasts with sources |
| `data/resolutions.csv` | Official values (empty until results) |
| `data/manifold_snapshot.csv`, `data/raw/` | Crowd medians, Manifold markets and the 2025 leaderboard as fetched |
| `research/SEARCH_PROTOCOL.md` | Search rules, fixed before each search ran (the 28 Nov X follow-up was recorded afterwards) |
| `research/sweep_*.csv` | Every candidate found, usable or not, with reasons for exclusion |
| `research/skeptic_selfdesc.csv` | People checked for a dated self-description as an AI skeptic, with a verdict per row (qualifies, borderline or not included). A lookup aid for the labellers, not a list of skeptics |
| `research/RELATED_LISTS.md` | Similar lists by others |
| `scripts/` | `fetch.py` (data), `label_names.py` (blind labelling and lock), `score.py` (report), `stats.py` (tests) |
| `reports/` | Generated report and sensitivity versions |

**Not published:** share-card images, and 70 rows of the skeptic search about Hacker News and Bluesky users who called themselves skeptics. Both are kept locally in `research/private/`, which is gitignored. Every card can be checked at its source URL. Public files still contain pseudonymous handles (Reddit, X, Manifold) where those accounts posted forecasts themselves.

## Running it

Requires Python 3.10+ and the standard library only.

```
python scripts/score.py --sensitivity   # reproduces reports/report.md and reports/sensitivity_*.md from the committed data
python scripts/fetch.py                 # refreshes crowd medians, Manifold and leaderboards; overwrites the snapshot files under data/
```

To reproduce the current report, run only `score.py`.

**When results are out:**
1. Run `python scripts/fetch.py`. It saves the 2026 leaderboard once AI Digest publishes it at `forecast2026.ai/api/leaderboard` (it returns 404 until then). If the leaderboard lives elsewhere, save it as `data/raw/ai2026_leaderboard.json` in the 2025 format: a JSON array of objects with `name`, `overallScore`, `questionsAnswered` and one key per question.
2. Run `python scripts/label_names.py` to export the names only to `labels/labels_2026.csv`.
   - Two coders fill in `coder_a` and `coder_b` independently using the pre-registration rules, then agree on `final_category`.
   - Skeptic rows need an `evidence_url` and an `evidence_date` on or before 25 Jan 2026.
   - Run `python scripts/label_names.py --lock`. This writes `labels/LOCKED_2026.json`.
   - Group scores stay hidden until the lock exists, and editing the labels afterwards breaks the lock.
3. Enter AI Digest's official values in `data/resolutions.csv` (`question_id,value,resolved_on,source_url,notes`), in the units of `data/questions.json`, e.g. $B and percent from 0 to 100.
4. If AI Digest publishes median confidence-interval widths, replace `norm_width` in `data/questions.json` and log the change as a deviation.
5. Run `python scripts/score.py --sensitivity`.

To add a published forecast, add a row to `data/forecasts.csv` with `made_on` (the date the forecast was made, in Anywhere-on-Earth time) and a source. Add the person to `data/forecasters.csv`, categorised by the pre-registration rules.

## Scoring

- **Signed error** = (T(forecast) − T(resolution)) / `norm_width`, oriented so that positive means the forecast expected more AI progress than happened.
  - T is log for revenue, doubling time and uplift; logit for percentages; linear for ECI and YouGov.
  - `norm_width` is a per-question scale set by this project as a placeholder, so errors are comparable across questions. Sensitivity analysis S2 checks it at ×0.5 and ×2.
- **Skill against the crowd** = the crowd median's absolute error minus the forecaster's absolute error.
- **Baselines:** no change since the start of 2026, and a trend line set at registration from pre-2026 data (`trend_baseline` in `data/questions.json`).
- **Group tests:** bootstrap 95% confidence intervals, permutation p-values and Holm correction (`scripts/stats.py`, seed 20261127). Groups with fewer than 3 people are described, not tested.
- **Part B** uses AI Digest's own scores (mean per answered question).

## Caveats

- **Thin data:** part A has 10 people, and none are lab staff or skeptics.
- **Partly known outcomes:** several were partly visible at registration (pre-registration section 0).
- **Opt-in bias:** leaderboard names cover only people who chose to show them, so results describe those people, not their professions.
- **Edited answers:** share cards posted before the close may differ from the final answers, because people could edit until the close.
- **Bucketed markets:** Manifold medians come from multiple-choice markets with answer ranges; open-ended ranges are given one typical bucket width.

## Outside timestamp

`PREREGISTRATION.md` was published as a secret (unlisted) [GitHub gist](https://gist.github.com/duskpeyl/364e65d9ab8768f1be61c5803df1714b) on 27 Nov 2026 20:19 UTC, with sha256 hashes of the data, search protocol and scripts. The gist names commit `08d63eb`. Before publication, the history was rewritten to drop the share-card images and private rows, and that commit is now `29b6b48`, with identical file hashes. Check with `git show 29b6b48:PREREGISTRATION.md | sha256sum`. Later changes to the plan get a new gist revision.

## License

Code: MIT (see `LICENSE`). Forecasts, quotes and data belong to their sources, which are linked row by row.
