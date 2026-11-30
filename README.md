# 2026 AI forecasts: who called it?

Do top AI forecasters who expect AGI by 2030 predict 2026 better or worse than those who expect it later?

This project follows the best forecasters of the 2025 AI Forecasting Survey into the [2026 survey](https://forecast2026.ai), run by AI Digest and the AI Futures Project. [642 people took part](https://x.com/aidigest_/status/2019109214325715416), and it closed at 26 Jan 2026 12:00 UTC (end of 25 Jan, Anywhere on Earth). The project also checks the survey's crowd median against simple baselines, and scores the few forecasts people posted before the close.

**Status: no scores yet.** The questions resolve on 31 Dec 2026; AI Digest publishes results after that. Timeline labels are locked:

| Cohort | Short | Long | Unknown |
|---|---|---|---|
| 2025 top 100 (named members) | 6 | 9 | 36 |
| All named 2025 forecasters | 8 | 10 | 114 |

**Guarding against hindsight.** The plan, **[PREREGISTRATION.md](PREREGISTRATION.md)**, was registered on 27 Nov 2026, ten months after the survey closed, so some outcomes were already partly visible. Its section 0 lists them. Later changes go in the plan's Deviations log.
- Commit times are self-reported. The outside evidence is a [GitHub gist](https://gist.github.com/duskpeyl/364e65d9ab8768f1be61c5803df1714b) created 27 Nov 2026 20:19 UTC, its later revisions, and this repository going public on 28 Nov 2026. See [Verifying the timestamp](#verifying-the-timestamp).

## Hypotheses

- **H4:** the crowd median beats two simple baselines: "no change", and a trend line fixed at registration (4 of the 10 questions have one).
- **H5:** in the 2025 top 100, people who expect AGI by 2030 and people who expect it later get the same median 2026 score. Also checked across all named 2025 forecasters.

We expect the short group to score higher, because 2026 looks faster than the crowd predicted (plan section 0). That would reflect the year more than skill.

H1-H3 compared lab staff, superforecasters, researchers and self-described skeptics. They were dropped on 30 Nov 2026, before any 2026 data.

## Who is compared

Survey answers are private. AI Digest publishes only the crowd median for each question and, after resolution, a leaderboard for people who chose to show their name (132 of 413 in 2025).

- **Top 100** (`data/top100_2025.csv`): ranks 1-100 on the 2025 leaderboard. 51 are named; the 49 anonymous ones can't be followed into 2026.
- **Wider cohort** (`data/named2025_rest.csv`): the 81 named people ranked below 100.
- **Groups:** *short* if the person's own stated median year for AGI (or their term for it) is 2030 or earlier, *long* if later, *unknown* if they made no public statement by 25 Jan 2026. Each label cites its source.
- **Blinding:** labels were made and locked (`python scripts/cohort.py [--rest] --lock`) before any 2026 score existed. People are matched to 2026 names by name or recorded aliases.

## Published forecasts

`data/forecasts.csv` holds forecasts posted publicly before the close, each with a source. Each person is scored on accuracy, skill against the crowd and calibration; they are not grouped.
- Survey "share cards" ("My 2026 AI Forecast" images) show submitted answers, so they count even if posted after the close (Wildeford's on 26 Jan, jim's and Bayesian's on 28 Jan).
- `comparability` tag: `exact` (same question; primary analysis), `approximate` (slightly different definition or date; sensitivity analysis S1 only), `related` or `component` (different scope, e.g. one company's revenue or the LEAP expert panel's two-company question; context only).
- `data/forecasters.csv` gives each row a `kind`: `person`, `aggregate` (the crowd median, used as the benchmark; LEAP panel medians) or `company_target` (Anthropic's revenue target).

**Recorded so far (30 Nov 2026):** 10 people, plus the crowd median for all 10 questions.
- Share cards from 9 people: Peter Wildeford, Nathan Labenz, Adam Binksmith, jim and Bayesian (Manifold), and @tenobrus, @rohanpaul_ai, @airshaped and @WesternMishima (X).
- Ajeya Cotra's blog forecasts. Her pre-close $110B revenue forecast counts; her 18 Feb edit to $150B does not.
- **Insiders:** Adam Binksmith runs AI Digest, and Bayesian's Manifold account is credited as a survey collaborator. Both are flagged and included; no rule excludes them.
- **Archives:** 7 of the 9 share cards have no Wayback copy. For those, the live post plus the project's saved image is the record.

## Manifold markets against the crowd median

Seen before registration. Snapshot of 27 Nov 2026 in `data/manifold_snapshot.csv`.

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

The plan tags six questions as [partly known]: revenue, FrontierMath Tier 4, Remote Labor Index, GSOBench, METR uplift and ECI. Sensitivity analysis S5 drops them. OpenAI-Proof Q&A, YouGov and METR doubling time also differ on Manifold but were not tagged; the tags were the analyst's choice at registration.

## Scoring

- **Signed error** = (T(forecast) − T(resolution)) / `norm_width`. Positive means the forecast expected more AI progress than happened.
  - T is log for revenue, doubling time and uplift; logit for percentages; linear for ECI and YouGov.
  - `norm_width` is a placeholder scale per question so errors can be compared. S2 tests it at ×0.5 and ×2.
- **Skill against the crowd** = the crowd median's absolute error minus the forecaster's.
- **Baselines:** "no change since the start of 2026" for every question; a trend line from pre-2026 data for METR doubling time, ECI, revenue and Gallup (`trend_baseline` in `data/questions.json`).
- **H5:** AI Digest's own score per answered question. Short median minus long median, with a bootstrap 95% confidence interval and a two-sided permutation p-value (`scripts/stats.py`, seed 20261127). Groups under 3 people are described, not tested. Reports also show each group's median and mean. An exploratory version first removes what each person's 2025 score predicts.

## Caveats

- **One year's evidence:** the 10 questions mostly track one thing, how fast AI moved in 2026.
- **Self-selection:** results cover only people who showed their name, posted forecasts, or stated a timeline in public.
- **Edited answers:** people could change answers until the close, so early share cards may differ from final answers.
- **Market buckets:** Manifold medians come from markets with answer ranges; open-ended ranges get one typical bucket width.

## Running it

Python 3.10+, standard library only.

```
python scripts/score.py --sensitivity   # rebuilds reports/ from the committed data
python scripts/fetch.py                 # fetches new data (overwrites files listed below)
```

`fetch.py` saves crowd medians to a new dated file and overwrites `data/manifold_snapshot.csv`, `data/raw/manifold/*.json` and `data/raw/ai2025_leaderboard.json`. Old versions stay in git history.

**When results are out:**
1. Commit any local changes, then run `python scripts/fetch.py`. It saves the 2026 leaderboard once `forecast2026.ai/api/leaderboard` stops returning 404. If it is published elsewhere, save it as `data/raw/ai2026_leaderboard.json` in the 2025 format: a JSON array of objects with `name`, `overallScore`, `questionsAnswered` and one key per question.
2. Enter the official values in `data/resolutions.csv` (`question_id,value,resolved_on,source_url,notes`), in the units of `data/questions.json` (e.g. $B, percent 0-100).
3. If AI Digest publishes median confidence-interval widths, they replace `norm_width` (plan section 7, S2): copy each current value to a new `norm_width_placeholder` field, then overwrite `norm_width`. `score.py` has no flag for the placeholder run yet.
4. Run `python scripts/score.py --sensitivity`.
5. S5 for H5 needs scores recomputed without the six [partly known] questions. Add this once the leaderboard format is known, and log it in the Deviations log.

To add a published forecast, add a row to `data/forecasts.csv` with `made_on` (Anywhere-on-Earth date) and a source, and add the person to `data/forecasters.csv` with kind `person`.

## Files

| Path | Contents |
|---|---|
| `PREREGISTRATION.md` | Hypotheses, rules, statistics, sensitivity analyses, Deviations log |
| `data/questions.json` | The 10 questions: baselines, crowd medians, scales, trend lines |
| `data/top100_2025.csv`, `data/named2025_rest.csv` | The two cohorts with timeline labels and sources; each `.lock.json` holds its lock hash |
| `data/forecasters.csv`, `data/forecasts.csv` | Published forecasters and their forecasts, with sources |
| `data/resolutions.csv` | Official values (empty until results) |
| `data/manifold_snapshot.csv`, `data/raw/` | Crowd medians, Manifold markets and the 2025 leaderboard as fetched |
| `research/SEARCH_PROTOCOL.md` | Search rules, fixed before each search (the 28 Nov X follow-up was recorded afterwards) |
| `research/sweep_*.csv` | Every candidate found, with reasons for exclusion |
| `research/skeptic_selfdesc.csv`, `sweep_targeted.csv` | Searches for the dropped skeptic and lab groups (history; `skeptic_candidate` = searched as a possible skeptic) |
| `research/RELATED_LISTS.md` | Similar lists by others |
| `scripts/` | `fetch.py` (data), `cohort.py` (cohorts and locks), `score.py` (report), `stats.py` (tests) |
| `reports/` | Reports written by `score.py` |

**Not published:** share-card images, and 70 rows about Hacker News and Bluesky users who called themselves skeptics. They are kept locally in the gitignored `research/private/`. Each card can be checked at its source URL. Pseudonymous handles appear where those accounts posted forecasts themselves.

## Verifying the timestamp

The gist's revisions match the Deviations log:

| Gist revision (UTC) | Deviations log |
|---|---|
| 27 Nov 20:19 (first) | Changes 1-4 |
| 28 Nov 08:37 | 5: archive rule clarified |
| 29 Nov 22:18 | 6: new groups and label lock, with hashes of the label file and scripts |
| 30 Nov 15:12 | 7: wider cohort, adjusted analysis, expected direction |

Log and commit dates are UTC+11, so the log's "28 Nov" close-time entry was made on 27 Nov at 20:16 UTC, before the gist.

The first revision names commit `08d63eb`. Before going public, the history was rewritten to remove share-card images and private rows; that commit is now `29b6b48`, with identical file hashes. To check, compare this output with `HASHES.txt` in the gist's first revision (works on any platform; PowerShell's `>` would re-encode the file):

```
python -c "import subprocess,hashlib;print(hashlib.sha256(subprocess.check_output(['git','show','29b6b48:PREREGISTRATION.md'])).hexdigest())"
```

## License

Code: MIT (see `LICENSE`). Forecasts, quotes and data belong to their sources, linked row by row.
