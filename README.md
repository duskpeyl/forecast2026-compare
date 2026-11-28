# 2026 AI forecasts: who called it?

Do frontier-lab staff, superforecasters, researchers and self-described AI skeptics differ in what they forecast about AI progress in 2026, and in how accurately? This project compares forecasts for the [2026 AI Forecasting Survey](https://forecast2026.ai) (AI Digest and AI Futures Project; [642 people took part](https://x.com/aidigest_/status/2019109214325715416); closed at the end of 25 Jan 2026 Anywhere on Earth, i.e. 26 Jan 12:00 UTC).

**Status: no scores yet.** The questions resolve on 31 Dec 2026, and AI Digest publishes the official results and leaderboard after that. So far, published pre-close forecasts exist from 10 people, none of them lab staff or self-described skeptics. The group comparison therefore depends mainly on the 2026 leaderboard, which shows accuracy but not direction. Unless AI Digest also publishes named people's predictions, the bullish/bearish hypotheses (H1, H2) cannot be tested for lab staff or skeptics.

**How it guards against hindsight.** The analysis plan, **[PREREGISTRATION.md](PREREGISTRATION.md)**, was registered on 27 Nov 2026, ten months after the survey closed. Some outcomes were already partly visible then; they are listed in the plan's section 0.
- All commit times are self-reported. The outside evidence is a [GitHub gist](https://gist.github.com/duskpeyl/364e65d9ab8768f1be61c5803df1714b) created 27 Nov 2026 20:19 UTC, its later revisions, and this repository's publication on 28 Nov 2026.
- Five changes are listed in the plan's Deviations log: four before the gist and one after it (see [Verifying the timestamp](#verifying-the-timestamp)).

## Hypotheses

- **H1:** lab staff are more bullish on benchmark questions than superforecasters.
- **H2:** self-described skeptics are bearish on benchmark questions, and more bearish than the survey's crowd median.
- **H3:** no group (lab, superforecaster, skeptic, researcher) scores better than the other named forecasters on AI Digest's official scores.
- **H4:** the crowd median beats two simple baselines: "no change", and a trend line fixed at registration (4 of the 10 questions have one).

## Two comparisons

Individual survey answers are private. AI Digest publishes only the crowd median per question and, after resolution, a leaderboard of per-question scores for people who chose to show their name (in 2025, 132 of 413). So the project has two parts:

- **A. Published forecasts** (`data/forecasts.csv`): forecasts made before the close and posted publicly, each with a source URL.
  - Survey "share cards" ("My 2026 AI Forecast" images) show answers submitted to the survey, so they count as made before the close even when posted after it: Wildeford's on 26 Jan, jim's and Bayesian's on 28 Jan.
  - Each row has a `comparability` tag:
    - `exact`: same question. Used in the primary analysis.
    - `approximate`: same quantity, slightly different definition or date. Used only in sensitivity analysis S1.
    - `related`, `component`: different scope, for example one company's revenue, or the two-company revenue question asked by the Forecasting Research Institute's LEAP expert panel. Shown for context, never scored.
- **B. Official leaderboard:** AI Digest's scores, grouped by category.
  - Two coders, independent of the analyst, label the names from a names-only export. Each fills in their own column without seeing the other's. The labels are then locked, and only then does the report show group results.
  - The leaderboard itself will be public, so the blinding relies on the coders not looking at it. The lock proves only that labels were not changed afterwards. The coders have not been recruited yet.

**What each part can test.** The leaderboard shows accuracy, not direction. Unless AI Digest also publishes named people's predictions, lab staff and skeptics found on the leaderboard can be tested for accuracy (H3) but not for being bullish or bearish (H1, H2). H1 and H2 then rest on published forecasts, which so far include no lab staff or skeptics.

## Categories

From the pre-registration (section 3). Where several apply, the first matching rule wins. Status is judged as of 25 Jan 2026.

| Category | Rule |
|---|---|
| `lab_exec` | Founder, C-suite or VP at a frontier lab: OpenAI, Anthropic, Google DeepMind, xAI, Meta AI, Mistral, DeepSeek, or any company valued over $1B that builds its own models |
| `lab_employee` | Other staff at those labs |
| `skeptic` | Publicly called themselves an AI skeptic (about capabilities, progress, timelines or hype) before 25 Jan 2026, with a dated, archived statement. The plan says "before"; `label_names.py` also accepts 25 Jan itself |
| `superforecaster` | Good Judgment superforecaster, Samotsvety member, or top 100 on Metaculus or GJ Open |
| `researcher` | Works at an AI safety, evaluations, policy or forecasting organisation |
| `none` | Fits no rule. Not a group, but counted in the comparison pool for H3 |

`data/forecasters.csv` also holds group rows that are not part of any group test: the survey crowd median (`aggregate`; scored only as the benchmark for H4 and for skill against the crowd), the LEAP public panel (`aggregate`), the LEAP experts (`expert_panel`), the LEAP superforecasters' median (`superforecaster`), and Anthropic's company revenue target (`lab_exec`).

Pseudonymous accounts are categorised only from what they say publicly about themselves, and the current files do not link accounts.

## What is recorded so far (28 Nov 2026)

**Published forecasts made before the close (part A):** 10 people, plus the survey crowd median for all 10 questions.
- Share cards from 9 people: Peter Wildeford, Nathan Labenz, Adam Binksmith, jim and Bayesian (Manifold), and @tenobrus, @rohanpaul_ai, @airshaped and @WesternMishima (X).
- Ajeya Cotra's blog forecasts. Her pre-close $110B revenue forecast counts; her 18 Feb edit to $150B does not.
- By category:
  - 1 superforecaster: Wildeford, under rule 4 via his #3 place in Metaculus's medals ranking. The rule says only "top 100 on Metaculus", and this reading was recorded after the gist.
  - 2 researchers: Cotra and Binksmith.
  - 7 `none`.
  - A category-blind sweep and a targeted search (`research/`) found no pre-close numeric forecasts of the survey questions from lab staff or skeptics, only single-company revenue targets (context only).

**Survey insiders:** Adam Binksmith runs AI Digest, and forecast2026.ai credits Bayesian's Manifold account as a collaborator on the survey. Both are flagged in `forecasters.csv` and included in all analyses; no pre-registered rule excludes insiders.

**Archives:** 7 of the 9 share cards have no Wayback copy. They rely on the live post, with the image kept by the project (Deviations log, 28 Nov).

**Context only, never scored:** LEAP panel medians and company revenue targets.

**Leaderboard and official resolutions:** not published yet.

**Manifold mirror markets compared with the crowd median.** These were seen before registration; the snapshot is from 27 Nov 2026, in `data/manifold_snapshot.csv`.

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

The plan tags six questions [partly known]: revenue, FrontierMath Tier 4, Remote Labor Index, GSOBench, METR uplift and ECI. OpenAI-Proof Q&A (with Manifold well below the crowd), YouGov net sentiment and METR doubling time also differ from the crowd on Manifold but were not tagged. The tag set was the analyst's choice at registration. Sensitivity analysis S5 is meant to drop only the six tagged questions; for H3 this needs per-question rescoring of the leaderboard, which `score.py` cannot do yet.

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
| `research/sweep_*.csv` | Every candidate found, usable or not, with reasons for exclusion. In `sweep_targeted.csv`, `skeptic_candidate` means "searched as a possible skeptic", not that the person is one; see `skeptic_selfdesc.csv` for verdicts |
| `research/skeptic_selfdesc.csv` | People checked for a dated self-description as an AI skeptic, with a verdict per row (qualifies, borderline or not included). A lookup aid for the labellers, not a list of skeptics |
| `research/RELATED_LISTS.md` | Similar lists by others |
| `scripts/` | `fetch.py` (data), `label_names.py` (blind labelling and lock), `score.py` (report), `stats.py` (tests) |
| `reports/` | `report.md` and sensitivity versions, generated by `score.py`. Score files appear only once resolutions exist |

**Not published:** share-card images, and 70 rows of the skeptic search about Hacker News and Bluesky users who called themselves skeptics. Both are kept locally in `research/private/`, which is gitignored. Every card can be checked at its source URL. Public files still contain pseudonymous handles (Reddit, X, Bluesky, Manifold) where those accounts posted forecasts themselves.

## Running it

Requires Python 3.10+ and the standard library only.

```
python scripts/score.py --sensitivity   # reproduces reports/report.md and reports/sensitivity_*.md from the committed data
python scripts/fetch.py                 # fetches new data; see below for what it overwrites
```

To reproduce the current report, run only `score.py`.

`fetch.py` writes crowd medians to a new dated file, `data/raw/crowd_medians_<date>.json`. It overwrites:
- `data/manifold_snapshot.csv`, the 27 Nov snapshot quoted above;
- `data/raw/manifold/*.json`;
- `data/raw/ai2025_leaderboard.json`.

The committed snapshot stays in git history.

**When results are out:**
1. Commit any local changes, then run `python scripts/fetch.py`. It saves the 2026 leaderboard once AI Digest publishes it at `forecast2026.ai/api/leaderboard` (it returns 404 until then). If the leaderboard lives elsewhere, save it as `data/raw/ai2026_leaderboard.json` in the 2025 format: a JSON array of objects with `name`, `overallScore`, `questionsAnswered` and one key per question.
2. Run `python scripts/label_names.py` to export the names only to `labels/labels_2026.csv`.
   - Two coders fill in `coder_a` and `coder_b` independently, each without seeing the other's column or the leaderboard, using the pre-registration rules. Then they agree on `final_category`.
   - Skeptic rows need an `evidence_url` and an `evidence_date` on or before 25 Jan 2026.
   - Run `python scripts/label_names.py --lock`. This writes `labels/LOCKED_2026.json`.
   - Editing the labels afterwards breaks the lock.
3. Enter AI Digest's official values in `data/resolutions.csv` (`question_id,value,resolved_on,source_url,notes`), in the units of `data/questions.json`, e.g. $B and percent from 0 to 100.
4. If AI Digest publishes median confidence-interval widths, they become the primary `norm_width` (pre-specified in plan section 7, S2). Copy each current value to a new `norm_width_placeholder` field in `data/questions.json`, then overwrite `norm_width`. The placeholder run becomes a sensitivity analysis; `score.py` has no flag for it yet.
5. Run `python scripts/score.py --sensitivity`.
6. S5 for H3 needs the leaderboard's per-question scores recomputed without the six [partly known] questions. `score.py` cannot do this yet (its S5 report says so). Add the code once the leaderboard format is known, and log it in the Deviations log.

To add a published forecast, add a row to `data/forecasts.csv` with `made_on` (the date the forecast was made, in Anywhere-on-Earth time) and a source. Add the person to `data/forecasters.csv`, categorised by the pre-registration rules.

## Scoring

- **Signed error** = (T(forecast) − T(resolution)) / `norm_width`, oriented so that positive means the forecast expected more AI progress than happened.
  - T is log for revenue, doubling time and uplift; logit for percentages; linear for ECI and YouGov.
  - `norm_width` is a per-question scale set by this project as a placeholder, so errors are comparable across questions. Sensitivity analysis S2 checks it at ×0.5 and ×2.
- **Skill against the crowd** = the crowd median's absolute error minus the forecaster's absolute error.
- **Baselines:** no change since the start of 2026 (all questions). A trend line set at registration from pre-2026 data (`trend_baseline` in `data/questions.json`) exists for 4 questions: METR doubling time, ECI, revenue and Gallup.
- **Group tests:** bootstrap 95% confidence intervals, permutation p-values and Holm correction (`scripts/stats.py`, seed 20261127). Groups with fewer than 3 people are described, not tested.
- **Part B** uses AI Digest's own scores (mean per answered question).

## Caveats

- **Correlated questions:** the 10 questions largely track one thing, the pace of AI in 2026, so the results are one year's evidence.
- **Self-selection:** leaderboard names cover only people who chose to show them, and part A covers only people who chose to post their forecasts. Results describe those people, not their professions.
- **Edited answers:** share cards posted before the close may differ from the final answers, because people could edit until the close.
- **Bucketed markets:** Manifold medians come from multiple-choice markets with answer ranges; open-ended ranges are given one typical bucket width.

## Verifying the timestamp

- The gist's first version (27 Nov 20:19 UTC) holds the plan with the first four changes in its Deviations log. The fifth, an archive-rule clarification, is in a later revision (28 Nov 08:37 UTC).
- Dates in the Deviations log and in commits are UTC+11, so the log's "28 Nov" close-time entry was made on 27 Nov at 20:16 UTC, before the gist.

The gist's first version names commit `08d63eb`. Before publication, the history was rewritten to drop the share-card images and private rows, and that commit is now `29b6b48`, with identical file hashes. To check, compare the output of `git show 29b6b48:PREREGISTRATION.md | sha256sum` with `HASHES.txt` in the gist's first revision. On any platform (PowerShell's `>` would re-encode the file), use:

```
python -c "import subprocess,hashlib;print(hashlib.sha256(subprocess.check_output(['git','show','29b6b48:PREREGISTRATION.md'])).hexdigest())"
```

## License

Code: MIT (see `LICENSE`). Forecasts, quotes and data belong to their sources, which are linked row by row.
