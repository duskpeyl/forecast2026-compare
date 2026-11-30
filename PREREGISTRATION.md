# Pre-registration: do forecaster groups differ on 2026 AI progress?

**Registered:** 27 Nov 2026, before the official resolutions and the 2026 leaderboard are published. Registration is the git commit containing this file; publishing its hash or a public copy gives an outside timestamp.
**Data:** 2026 AI Forecasting Survey (forecast2026.ai, closed 25 Jan 2026), published forecasts in `data/forecasts.csv`, and the official 2026 leaderboard when released.
**Changes after registration** go in the Deviations log at the bottom, with date and reason. Nothing above it is edited.

## 0. What was already known at registration

Several outcomes are partly known, so tests on them are not fully confirmatory:
- **Revenue:** Anthropic's run-rate was reported above $65B (Aug 2026). The Manifold mirror's median is about $204B against the crowd's $100B.
- **FrontierMath Tier 4:** the Manifold mirror resolved to "≥90%" on 10 Sep 2026.
- **Remote Labor Index, GSOBench, METR uplift, ECI:** Manifold medians (48%, 94%, 3.0x, 177) are well above the crowd medians.
- **2025 leaderboard:** scores already seen by the analyst, so the 2025 analysis is exploratory only.

Hypotheses touching these questions are tagged **[partly known]**.

## 1. Questions

The 10 survey questions in `data/questions.json`. Benchmark questions: `metr_doubling`, `frontiermath_t4`, `remote_labor_index`, `openai_proof_qa`, `gsobench`, `eci`. Other questions: `revenue`, `public_attention`, `metr_uplift`, `yougov_net`. Resolutions are AI Digest's official values; any disagreement is logged, not substituted. Questions AI Digest resolves as ambiguous are dropped.

## 2. Which forecasts count

1. Made on or before **25 Jan 2026**, the survey close (`made_on`). The survey closed at the end of 25 Jan Anywhere on Earth (UTC-12), which is **26 Jan 2026 12:00 UTC**; `made_on` is the Anywhere-on-Earth date, so a post timestamped before 26 Jan 12:00 UTC counts as 25 Jan. Later forecasts and post-close edits are excluded from primary analyses, e.g. Ajeya Cotra's 18 Feb revision of revenue from $110B to $150B. What counts is when the forecast was made, not when it was posted: a forecast2026.ai share card ("My 2026 AI Forecast") shows answers submitted to the survey, so it counts as made before close whenever it was posted. `made_on` is then the close date and the posting date goes in `notes`.
2. Numeric, with a median or point value.
3. `comparability` is `exact`. `approximate` is used in sensitivity analysis S1 only. `related` and `component` are never scored.
4. Source archived (`archive_url`), with a snapshot dated before close where one exists.
5. One forecast per person per question: the latest one meeting rule 1.

## 3. Categories (one per person)

Status is judged as of 25 Jan 2026 from public bios, LinkedIn or org pages. Where several apply, the first matching rule wins:

1. **lab_exec**: founder, C-suite or VP-level at a frontier lab (OpenAI, Anthropic, Google DeepMind, xAI, Meta AI, Mistral, DeepSeek, or an AI company with over $1B valuation building its own models).
2. **lab_employee**: any other employee of those labs.
3. **skeptic** (self-described): before 25 Jan 2026 the person publicly called themselves a skeptic (or sceptic) about AI capabilities, progress, timelines or hype, e.g. "AI skeptic", "AGI skeptic", "LLM skeptic", "skeptical of short timelines". The statement must be dated and archived (`evidence_url`, `evidence_date`). Skepticism only about AI risk ("doom skeptic") does not count: it is a different claim, often held together with bullish views on capabilities. Coders look for the self-description in bios and posts; they do not judge whether someone's views are skeptical. Skeptics come only from the blind labelling of leaderboard names, not from a hand-picked list.
4. **superforecaster**: Good Judgment superforecaster, Samotsvety member, or top 100 on Metaculus or GJ Open. A good 2025 AI Digest rank does **not** count, because that would make the label depend on the outcome being studied. It is used in the persistence analysis (section 6) instead.
5. **researcher**: works at an AI safety, evaluations, policy or forecasting organization (e.g. Epoch, METR, Redwood, AI Futures Project, Apollo, FAR, IAPS, RAND, Open Philanthropy).
Names that fit none of rules 1-5 (including former lab staff who fit none of them) are marked `none`. `none` is not a group: it is not reported or tested, but those people stay in the "all other named forecasters" pool for H3.

For the primary tests, **lab = lab_exec + lab_employee**.

**Blind labelling.** 2026 leaderboard names are exported without scores (`python scripts/label_names.py`). Two coders label them independently, then disagreements are resolved and the labels locked (`labels/LOCKED`). Scores by category stay hidden until the lock exists. Agreement is reported as Cohen's kappa.

## 4. Hypotheses and primary analyses

Signed error is measured on the question's scale (log, logit or linear), divided by `norm_width`, and oriented so that **positive = more AI progress forecast than happened (bullish)**. For METR doubling time, a shorter doubling time counts as more progress.

- **H1 (direction): lab forecasters are more bullish on benchmarks than superforecasters.** Mean signed benchmark error, lab minus superforecaster, > 0. [partly known]
- **H2 (direction): skeptics are bearish on benchmarks.** Skeptics' mean signed benchmark error < 0, and below the survey crowd median's. [partly known]
- **H3 (accuracy): no group beats the other named forecasters.** For each primary group (lab, superforecaster, skeptic, researcher): mean official score per answered question, minus that of all other named forecasters. Null: zero difference. Two-sided.
- **H4 (baselines): the survey crowd median beats the simple baselines.** Its normalized error is below the no-change baseline on all questions, and below the trend baseline (`trend_baseline`, fixed in this registration) on the questions that have one (`metr_doubling`, `eci`, `revenue`, `public_attention`). Reported per question; no single test.

Data for H1–H2: per-person predictions. If the 2026 leaderboard publishes the predictions of named forecasters, those are used. Otherwise only published forecasts are used, and H1–H2 are expected to be **underpowered and reported descriptively**. Official scores show accuracy, not direction, so if no predictions are published, H2 cannot be tested for leaderboard skeptics and is reported as untestable; H3 still covers them. H3 uses AI Digest's official per-question scores.

## 5. Statistics

- Unit of analysis is the person. Per-person values are averaged over the questions they answered. Missing questions are not imputed and summed totals are not compared.
- Group difference: 95% bootstrap confidence interval (10,000 resamples of people within groups, seed 20261127). Two-sided permutation p-value (10,000 label shuffles).
- Holm correction across the H3 group tests. H1 and H2 are each a single pre-specified test.
- A group with fewer than **3 people** is reported descriptively, not tested. Power at small n is very low: with 3 vs 3 the smallest achievable one-sided p for H1 is 0.05, and with 3 skeptics the smallest for H2 is 0.125. Below roughly 6 per group, H1 and H2 are read as estimates with intervals, not as significance tests.
- Calibration expects each interval to contain the resolution at its nominal rate (p10-p90 = 80%, p20-p80 = 60%) and compares observed hits with the expected count.
- Questions are strongly correlated: they mostly measure one thing, the pace of AI in 2026. Results are read as one year's evidence and not generalised.

## 6. Secondary and exploratory analyses

- **Skill persistence (secondary, confirmatory):** for named people on both the 2025 and 2026 leaderboards, Spearman correlation between their 2025 and 2026 mean score per answered question. Hypothesis: positive. One-sided permutation test.
- **Calibration:** share of resolutions inside each forecaster's stated interval, compared with nominal coverage. Tested only if 20 or more intervals exist; descriptive otherwise.
- Signed error per question, by group.
- Superforecaster vs expert vs public results from FRI's LEAP panel (revenue, a related question).
- 2025 backtest with the same categories (not blind).

## 7. Sensitivity analyses

- **S1:** also include `approximate` forecasts.
- **S2:** `norm_width` × 0.5 and × 2. If AI Digest publishes median CI widths, those replace the placeholders as the primary value; the placeholders become a sensitivity analysis.
- **S3:** include post-close edits.
- **S4:** removed (see Deviations log, 27 Nov 2026).
- **S5:** a version of H3 that drops the questions tagged [partly known].

## 8. Selection and reporting

- For each category, report how many people were searched for, how many were found with usable forecasts, and how many matched on the leaderboard.
- Named leaderboard forecasters opted in. The results describe them, not their professions as a whole.
- All primary results are reported whatever their direction.

## Deviations log

| Date | Change | Reason |
|---|---|---|
| 27 Nov 2026 | Rule 3 (skeptic) changed from analyst-judged statements (human-level AI over 15 years away, plateau, bubble) to self-description before close. Hand-picked skeptics (Ramez Naam, Gary Marcus) removed from the roster. H2 data note added. Original wording: commit a53cb5a. | Decided before any 2026 leaderboard data or outside timestamp; self-description removes the analyst's judgement from who counts as a skeptic. |
| 27 Nov 2026 | Categories `lab_employee_former` and `other` removed; names fitting no rule are marked `none` and stay in the H3 comparison pool. S4 (merge former lab staff into lab) removed. | Decided before any 2026 leaderboard data, to focus on the four primary groups. |
| 27 Nov 2026 | Rule 1: survey share cards count as made before close, whatever the posting date. | A share card shows answers submitted before the survey closed; posting date does not affect when they were made. Decided after the sweep found three cards (Wildeford, jim, Bayesian), before any official results. |
| 28 Nov 2026 | Rule 1: close time made exact (end of 25 Jan Anywhere on Earth = 26 Jan 12:00 UTC). | Clarification: the survey's own text and code give this time (`Date.UTC(2026,0,26,12,0,0)` in forecast2026.ai's site code, read 28 Nov 2026). No forecast already recorded changes status. |
| 28 Nov 2026 | Rule 4 clarified: where no archive snapshot exists, the live source plus a copy kept by the project counts as the record (7 of 9 share cards: Wildeford, Labenz, Binksmith, @tenobrus, @rohanpaul_ai, @airshaped, @WesternMishima; images kept locally, not republished). The lock file is `labels/LOCKED_<year>.json`, as written by `scripts/label_names.py`. | Found by a review of the README after the outside timestamp; Wayback has no captures of these X posts. No forecast changes status. |
| 30 Nov 2026 | **Groups replaced: H1-H3 dropped, H5 added.** (1) Dropped: section 3's categories and their blind labelling of 2026 names, and H1-H3. Kept: H4, per-person accuracy and calibration of published forecasts, skill persistence, S1-S3 and S5. Section 6's by-group and 2025-backtest analyses now use the H5 groups. `data/forecasters.csv` keeps only a `kind` column (person, aggregate, company_target). (2) **Cohort:** ranks 1-100 on AI Digest's 2025 leaderboard (overallScore, descending), frozen in `data/top100_2025.csv`. 51 are named; the 49 anonymous entries cannot be followed. (3) **Groups:** *short timelines* if the member's own stated 50% year for AGI, or for the term they use for it (e.g. transformative AI, powerful AI, superhuman coder), is 2030 or earlier; *long* if later; *unknown* without a public statement dated on or before 25 Jan 2026. Where there are several, the latest before the close counts. A stated range counts at its midpoint, rounded up; a probability that pins the 50% point counts ("45% by 2033" gives 2033); a year given relative to another person's stated year counts (Besiroglu); vaguer statements stay *unknown*. Sources: web, full LessWrong and EA Forum histories, and X histories of verifiable accounts. The analyst labels from public sources before any 2026 leaderboard or resolution data exist, records other names the same person uses (`aliases`) for matching to 2026 names, and locks the file (`python scripts/cohort.py --lock`, sha256). Locked 30 Nov 2026: 6 short, 9 long, 36 unknown (sha256 `fa5b8676…01a0` in `data/top100_2025.lock.json`). (4) **H5 (accuracy): short- and long-timeline members do not differ on 2026 scores.** Median official 2026 score per answered question, short minus long; bootstrap 95% CI and two-sided permutation p (section 5's seed and resamples); descriptive only if either group has fewer than 3. Medians and means are also shown for each group, the whole cohort and all named 2026 forecasters. [partly known] | Requested by the project owner on 30 Nov 2026, before any 2026 leaderboard or resolution data. Published forecasts could not fill the professional groups (no lab staff or skeptics found); timeline views among proven 2025 forecasters can be labelled now. Labelling before any outcome exists makes it blind without separate coders. The cohort is chosen on 2025 scores, already seen (section 0), but the outcome is 2026 scores. Medians, because with groups this small a few extreme scores would dominate means. The 2030 cut-off was fixed before any member was labelled. |
| 1 Dec 2026 | **Secondary H5 cohort, adjusted analysis, expected direction.** (1) **Secondary:** H5 repeated over all 132 named entries on the 2025 leaderboard. The 81 named entries ranked 101-413 are frozen in `data/named2025_rest.csv`, labelled by the 30 Nov rules and sources, and locked separately (`python scripts/cohort.py --rest --lock`); 29 give only a first name or handle and stay *unknown*. Locked 1 Dec 2026: 2 short, 1 long, 78 unknown (sha256 in `data/named2025_rest.lock.json`). The top-100 file and its lock are unchanged. (2) **Exploratory, both cohorts:** the H5 statistic on each member's 2026 score minus the value predicted from their 2025 score by a least-squares line through all found members. (3) **Expected direction, recorded before any 2026 data:** short-timeline members score higher, because the markets in section 0 suggest 2026 outpaced the crowd median. A short-group advantage is then weak evidence of better forecasting; S5 would test this but is not implemented for H5 until the leaderboard format is known. | Requested by the project owner on 30 Nov 2026, before any 2026 leaderboard or resolution data. With 6 short and 9 long, H5 falls below 3 per group if a few members do not return. The wider cohort adds members but includes weaker 2025 forecasters, and in the top 100 short members already scored higher in 2025 (median 0.17 against 0.14; 0.14 each across all named), so a 2026 gap could carry over 2025 skill; the adjusted analysis addresses both. |
