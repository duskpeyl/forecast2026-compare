# Search protocol: published forecast2026 answers (category-blind sweep)

**Fixed:** 27 Nov 2026, before the search ran. Linked to PREREGISTRATION.md sections 2 and 8.

## Goal

Find **everyone** who publicly posted numeric forecasts for any of the 10 survey questions on or before **25 Jan 2026**, whatever their background. The search does not target any category; people are categorised afterwards with the pre-registered rules.

## Sources, split across three searchers

- **A. Long-form:** Substack, personal blogs, LessWrong, EA Forum, Medium, organisation blogs (AI Futures Project, Epoch, METR, FRI, AI Digest), newsletters.
- **B. Short-form and markets:** X/Twitter, Bluesky, Threads, Mastodon, Reddit, Hacker News, LinkedIn, Manifold and Metaculus comments.
- **C. Second-hand:** AI Digest's own pages and newsletter, podcasts and transcripts, news articles, roundups of 2026 predictions, public docs and spreadsheets, any page linking to forecast2026.ai.

## Fixed search terms (each searcher runs all that suit its sources, then may follow links)

1. `forecast2026` / `forecast2026.ai`
2. `"2026 AI Forecasting Survey"` / `"AI Digest" 2026 survey`
3. `"my forecasts" OR "my answers" AI Digest 2026`
4. `"AI predictions for 2026"` / `"2026 AI predictions"` benchmarks
5. `"FrontierMath" "Tier 4" 2026 forecast`
6. `"Remote Labor Index" forecast 2026`
7. `METR "time horizon" "doubling time" 2026 prediction`
8. `"Epoch Capabilities Index" 2026 forecast`
9. `"OpenAI-Proof Q&A"` / `GSOBench` forecast
10. `OpenAI Anthropic xAI "annualized revenue" end of 2026 prediction`
11. `METR uplift 2026 forecast` / `Gallup "most important problem" AI 2026 forecast` / `YouGov AI sentiment 2026 forecast`

## Rules

- **Record every candidate**, usable or not, with the reason for any exclusion (no numbers, posted after the close, unrelated question, no date).
- `made_on` = the date the forecast was published. (Amended 27 Nov 2026, after the sweep: survey share cards count as made before close whatever the posting date; see PREREGISTRATION.md Deviations log.) After 25 Jan 2026: record it, but status `excluded_post_close`.
- `comparability`: `exact` (states it is their survey answer, or the same quantity, date and resolution source), `approximate` (same quantity, different date or definition), `related` (similar but different quantity).
- **Archive:** look up an existing Wayback snapshot (`http://archive.org/wayback/available?url=<url>&timestamp=20260125`). Never trigger a new capture.
- **No categorising.** Record evidence of the person's affiliation as of 25 Jan 2026 (URL) so the labellers can apply the rules. Do not judge whether someone is a skeptic, superforecaster and so on.
- Already known (still record when found, as a recall check): Ajeya Cotra (Planned Obsolescence, 14 Jan 2026).
- Copy at most a short quote (under 15 words) as evidence.

## Output

One CSV per searcher in `research/sweep_<A|B|C>.csv`:
`forecaster,question_id,median,p_low,p_high,interval,comparability,made_on,source_url,archive_url,quote,affiliation_evidence,status,exclude_reason,search_term`

`status` is `usable` or `excluded_<reason>`. One row per person per question; a candidate with no numbers gets one row with an empty `question_id`.

## Follow-up: X search (28 Nov 2026, signed-in browser)

Queries: `forecast2026.ai until:2026-03-01`, `"My 2026 AI Forecast"`, `forecast2026 since:2026-01-01 until:2026-04-01`, `"forecasting survey" since:2026-01-10 until:2026-03-01`, `to:aidigest_` (Dec 2025 to Feb 2026), `from:aidigest_` and `from:adambinksmith` (Jan to Feb 2026), and the quotes of AI Digest's 20 and 24 Jan survey posts and Eli Lifland's 17 Jan announcement. Results in `sweep_X.csv`; card images in `evidence/`. Replies to tweets are only partly searchable on X, so more cards may exist.
