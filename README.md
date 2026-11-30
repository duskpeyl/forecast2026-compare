# 2026 AI forecasts: who called it?

Among the best forecasters of the 2025 AI Forecasting Survey, do those who expected AGI by 2030 forecast 2026 better or worse than those who expected it later? This project follows the 2025 top 100 into the [2026 AI Forecasting Survey](https://forecast2026.ai) (AI Digest and AI Futures Project; [642 people took part](https://x.com/aidigest_/status/2019109214325715416); closed at the end of 25 Jan 2026 Anywhere on Earth, i.e. 26 Jan 12:00 UTC). It also scores the survey's crowd median against simple baselines, and the few forecasts published before the close.

**Status: no scores yet.** The questions resolve on 31 Dec 2026, and AI Digest publishes the official results and leaderboard after that. Locked timeline labels: 6 short, 9 long and 36 unknown in the top 100; 8 short, 10 long and 114 unknown among all named 2025 forecasters.

**How it guards against hindsight.** The analysis plan, **[PREREGISTRATION.md](PREREGISTRATION.md)**, was registered on 27 Nov 2026, ten months after the survey closed. Some outcomes were already partly visible then; they are listed in the plan's section 0.
- All commit times are self-reported. The outside evidence is a [GitHub gist](https://gist.github.com/duskpeyl/364e65d9ab8768f1be61c5803df1714b) created 27 Nov 2026 20:19 UTC, its later revisions, and this repository's publication on 28 Nov 2026.
- Later changes are in the plan's Deviations log; [Verifying the timestamp](#verifying-the-timestamp) says which the gist covers.

## Hypotheses

- **H4:** the crowd median beats two simple baselines: "no change", and a trend line fixed at registration (4 of the 10 questions have one).
- **H5:** within the 2025 top 100, members with short and long AGI timelines do not differ in median 2026 score. Secondary: the same over all named 2025 forecasters. Expected, given the markets in plan section 0: short members score higher, which would say more about 2026 than about skill.

H1-H3 compared lab staff, superforecasters, researchers and self-described skeptics; they were dropped on 30 Nov 2026, before any 2026 data (Deviations log).

## The cohort and its groups

Individual survey answers are private. AI Digest publishes only the crowd median per question and, after resolution, a leaderboard of scores for people who chose to show their name (in 2025, 132 of 413).

- **Cohort** (`data/top100_2025.csv`): ranks 1-100 on the 2025 leaderboard. 51 are named; the anonymous 49 cannot be followed into 2026.
- **Secondary cohort** (`data/named2025_rest.csv`): the 81 named entries ranked below 100, labelled the same way.
- **Groups:** *short* if the member's own stated median year for AGI (or the term they use for it) is 2030 or earlier, *long* if later, *unknown* without a public statement dated on or before 25 Jan 2026. Each labelled row cites its source.
- **Blinding:** labels are made and locked (`python scripts/cohort.py [--rest] --lock`) before any 2026 score exists. Members are matched to 2026 names by name or recorded aliases.
- **Comparison:** short minus long (see [Scoring](#scoring)), shown with each group's median and mean, and those of the whole cohort and all named 2026 forecasters.

## Published forecasts

`data/forecasts.csv` holds forecasts made before the close and posted publicly, each with a source URL. They are scored per person (accuracy, skill against the crowd, calibration) but not grouped.
- Survey "share cards" ("My 2026 AI Forecast" images) show answers submitted to the survey, so they count as made before the close even when posted after it: Wildeford's on 26 Jan, jim's and Bayesian's on 28 Jan.
- Each row has a `comparability` tag:
  - `exact`: same question. Used in the primary analysis.
  - `approximate`: same quantity, slightly different definition or date. Used only in sensitivity analysis S1.
  - `related`, `component`: different scope, for example one company's revenue, or the two-company revenue question asked by the Forecasting Research Institute's LEAP expert panel. Shown for context, never scored.
- `data/forecasters.csv` marks each row's `kind`: `person`, `aggregate` (the survey crowd median, scored as the benchmark for H4 and for skill against the crowd; LEAP panel medians) or `company_target` (Anthropic's revenue target).

## What is recorded so far (30 Nov 2026)

**Published forecasts made before the close:** 10 people, plus the survey crowd median for all 10 questions.
- Share cards from 9 people: Peter Wildeford, Nathan Labenz, Adam Binksmith, jim and Bayesian (Manifold), and @tenobrus, @rohanpaul_ai, @airshaped and @WesternMishima (X).
- Ajeya Cotra's blog forecasts. Her pre-close $110B revenue forecast counts; her 18 Feb edit to $150B does not.

**Survey insiders:** Adam Binksmith runs AI Digest, and forecast2026.ai credits Bayesian's Manifold account as a collaborator on the survey. Both are flagged in `forecasters.csv` and included in all analyses; no pre-registered rule excludes insiders.

**Archives:** 7 of the 9 share cards have no Wayback copy. They rely on the live post, with the image kept by the project (Deviations log, 28 Nov).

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

The plan tags six questions [partly known]: revenue, FrontierMath Tier 4, Remote Labor Index, GSOBench, METR uplift and ECI. OpenAI-Proof Q&A (with Manifold well below the crowd), YouGov net sentiment and METR doubling time also differ from the crowd on Manifold but were not tagged. The tag set was the analyst's choice at registration. Sensitivity analysis S5 drops only the six tagged questions.

## Repository layout

| Path | Contents |
|---|---|
| `PREREGISTRATION.md` | Hypotheses, inclusion rules, statistics, sensitivity analyses, Deviations log |
| `data/questions.json` | The 10 questions: baselines, crowd medians and per-question n, scales, `norm_width`, trend baselines |
| `data/forecasters.csv` | People and aggregates with kind, evidence and to-dos |
| `data/top100_2025.csv`, `data/named2025_rest.csv` | The 2025 top 100 and the named rest, with timeline labels and sources; each `.lock.json` holds its lock hash |
| `data/forecasts.csv` | Published forecasts with sources |
| `data/resolutions.csv` | Official values (empty until results) |
| `data/manifold_snapshot.csv`, `data/raw/` | Crowd medians, Manifold markets and the 2025 leaderboard as fetched |
| `research/SEARCH_PROTOCOL.md` | Search rules, fixed before each search ran (the 28 Nov X follow-up was recorded afterwards) |
| `research/sweep_*.csv` | Every candidate found, usable or not, with reasons for exclusion |
| `research/skeptic_selfdesc.csv`, `sweep_targeted.csv` | Searches for the dropped skeptic and lab groups (history; `skeptic_candidate` means "searched as a possible skeptic") |
| `research/RELATED_LISTS.md` | Similar lists by others |
| `scripts/` | `fetch.py` (data), `cohort.py` (freezes the 2025 cohorts, locks their labels), `score.py` (report), `stats.py` (tests) |
| `reports/` | `report.md` and sensitivity versions, generated by `score.py`. Score files appear only once resolutions exist |

**Not published:** share-card images, and 70 rows of the skeptic search about Hacker News and Bluesky users who called themselves skeptics. Both are kept locally in `research/private/`, which is gitignored. Every card can be checked at its source URL. Public files still contain pseudonymous handles (Reddit, X, Bluesky, Manifold) where those accounts posted forecasts themselves.

## Running it

Requires Python 3.10+ and the standard library only.

```
python scripts/score.py --sensitivity   # reproduces reports/report.md and reports/sensitivity_*.md from the committed data
python scripts/fetch.py                 # fetches new data; see below for what it overwrites
```

`fetch.py` writes crowd medians to a new dated file, `data/raw/crowd_medians_<date>.json`. It overwrites:
- `data/manifold_snapshot.csv`, the 27 Nov snapshot quoted above;
- `data/raw/manifold/*.json`;
- `data/raw/ai2025_leaderboard.json`.

The committed snapshot stays in git history.

**When results are out:**
1. Commit any local changes, then run `python scripts/fetch.py`. It saves the 2026 leaderboard once AI Digest publishes it at `forecast2026.ai/api/leaderboard` (it returns 404 until then). If the leaderboard lives elsewhere, save it as `data/raw/ai2026_leaderboard.json` in the 2025 format: a JSON array of objects with `name`, `overallScore`, `questionsAnswered` and one key per question.
2. Enter AI Digest's official values in `data/resolutions.csv` (`question_id,value,resolved_on,source_url,notes`), in the units of `data/questions.json`, e.g. $B and percent from 0 to 100.
3. If AI Digest publishes median confidence-interval widths, they become the primary `norm_width` (pre-specified in plan section 7, S2). Copy each current value to a new `norm_width_placeholder` field in `data/questions.json`, then overwrite `norm_width`. The placeholder run becomes a sensitivity analysis; `score.py` has no flag for it yet.
4. Run `python scripts/score.py --sensitivity`.
5. S5 for H5 needs the leaderboard's per-question scores recomputed without the six [partly known] questions. `score.py` cannot do this yet (its S5 report says so). Add the code once the leaderboard format is known, and log it in the Deviations log.

To add a published forecast, add a row to `data/forecasts.csv` with `made_on` (the date the forecast was made, in Anywhere-on-Earth time) and a source. Add the person to `data/forecasters.csv` with kind `person`.

## Scoring

- **Signed error** = (T(forecast) − T(resolution)) / `norm_width`, oriented so that positive means the forecast expected more AI progress than happened.
  - T is log for revenue, doubling time and uplift; logit for percentages; linear for ECI and YouGov.
  - `norm_width` is a per-question scale set by this project as a placeholder, so errors are comparable across questions. Sensitivity analysis S2 checks it at ×0.5 and ×2.
- **Skill against the crowd** = the crowd median's absolute error minus the forecaster's absolute error.
- **Baselines:** no change since the start of 2026 (all questions). A trend line set at registration from pre-2026 data (`trend_baseline` in `data/questions.json`) exists for 4 questions: METR doubling time, ECI, revenue and Gallup.
- **H5:** AI Digest's own scores (overall score per answered question). Difference in medians with a bootstrap 95% confidence interval and a two-sided permutation p-value (`scripts/stats.py`, seed 20261127). Groups with fewer than 3 people are described, not tested. An exploratory version compares what is left of each member's 2026 score after a straight-line fit on their 2025 score.

## Caveats

- **Correlated questions:** the 10 questions largely track one thing, the pace of AI in 2026, so the results are one year's evidence.
- **Self-selection:** leaderboard names cover only people who chose to show them, and published forecasts cover only people who chose to post them. Timeline labels exist only for members who stated a median in public. Results describe those people.
- **Edited answers:** share cards posted before the close may differ from the final answers, because people could edit until the close.
- **Bucketed markets:** Manifold medians come from multiple-choice markets with answer ranges; open-ended ranges are given one typical bucket width.

## Verifying the timestamp

- The gist's first version (27 Nov 20:19 UTC) holds the plan with the first four changes in its Deviations log. The fifth, an archive-rule clarification, is in a later revision (28 Nov 08:37 UTC). The sixth (30 Nov: new groups and the label lock) is in a revision of 29 Nov 22:18 UTC, which also lists hashes of the locked label file and the scripts. The seventh (1 Dec: secondary cohort, adjusted analysis, expected direction) is not in the gist yet.
- Dates in the Deviations log and in commits are UTC+11, so the log's "28 Nov" close-time entry was made on 27 Nov at 20:16 UTC, before the gist.

The gist's first version names commit `08d63eb`. Before publication, the history was rewritten to drop the share-card images and private rows, and that commit is now `29b6b48`, with identical file hashes. To check, compare the output of `git show 29b6b48:PREREGISTRATION.md | sha256sum` with `HASHES.txt` in the gist's first revision. On any platform (PowerShell's `>` would re-encode the file), use:

```
python -c "import subprocess,hashlib;print(hashlib.sha256(subprocess.check_output(['git','show','29b6b48:PREREGISTRATION.md'])).hexdigest())"
```

## License

Code: MIT (see `LICENSE`). Forecasts, quotes and data belong to their sources, which are linked row by row.
