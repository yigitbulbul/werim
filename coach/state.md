# Coach state

**Updated:** 2026-12-30 (Wed) · Stage 4 (Review and submit) · Models frozen Dec 13 · Submit target **Sat Jan 2**, system closes **Mon Jan 4, 17:30**

## Status
- **Report:** full draft done Dec 28. Mentor's correction list applied Dec 29–30. Now 14 pages, özet 246 words. Corrected version sent to the mentor Dec 30, answer pending.
- **First test (leave one year out, 2018–25), MAE kg/da:** district mean 54.55 · last year 36.14 · model 1 34.90 · model 2 **32.20** (~11% better than last year).
- **Second test (only past years, 2019–25), added Dec 29 at the mentor's request:** district mean 52.24 · last year 38.21 · model 1 36.54 · model 2 **35.69** (~7% better). Last year wins clearly in 2022 and 2023, model 2 in 2024 and 2025. Same formulas, frozen files untouched. All numbers re-checked independently.
- **Repo:** results files, 3 graphs, comparison script, decision row, log entry (12-29) and README with rerun steps are all pushed.

## Remaining (honest)
- Mentor's answer on two questions: the AI declaration wording, and whether to check rice in Pehlivanköy and Babaeski (TÜİK).
- **Dec 31:** full rerun from scratch. **Jan 1:** last read, PDF, rename the file. **Jan 2:** submit.
- School teacher: Turnitin (no repository), ana alan (Coğrafya in the report; Yazılım is the alternative, ask about the ek katsayı), ARBİS.
- `docs/SOURCES.md`: ERA5 is listed but unused; the report's papers and geoBoundaries are missing.
- **Not done:** field check and the 20-field list (dropped, stated as a limit in the report), 5-value TÜİK eye check, weekly self-scores after Dec 6, jury practice.
- One phone talk with a cooperative (Dec 25) stays out of the report: no signed participation form.
- No log entries between Dec 17 and Dec 29. The log says so; nothing was backdated.

## Assisted work (also in `docs/CLAUDE_LOG.md`)
- Before 11-29, an earlier assistant gave code lines for `clean_tuik.py`, `match_districts.py` and `ndvi_one.py`.
- Models and second-test scripts: typed by him, with heavy scaffolding (toy examples plus tables of what to change).
- Report and README: he wrote the sentences from my content tables and sentence patterns on an unrelated topic. The report's AI declaration lists content plans, number checks and language feedback.

## Before the jury
- Line-by-line quiz on `ndvi_one.py` and `model2_ndvi_line.py`.
- Must answer without notes: why the 2023 error rises from 53.7 to 90.6 in the second test, why 2018 is not in it, why July, what the last-year baseline is, who helped and how.

## Roles
- **Mentor (study-abroad advisor):** scope, science, decisions. **School teacher:** TÜBİTAK administration.

## How he wants it
- First message has everything: exact place, facts, a sentence or code pattern from another topic, and what changes in his version. Resend the whole table when something changes.
- I run the scripts and check the report myself.
- Commits: he writes his own messages from keywords and sends them to me first. For `coach/` I give the full message. Secret check every time.

## Next task
Mentor's answer, then PDF for the teacher and the Dec 31 rerun.
