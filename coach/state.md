# Coach state

**Updated:** 2026-12-31 (Thu) · Stage 4 (Review and submit) · Models frozen Dec 13 · Submit target **Jan 8–9** (mentor's OK pending) · Deadline extended to **Mon Jan 11, 17:30**: announced Dec 31 by several provincial education directorates; TÜBİTAK's own page did not load for me, so he should check it once

## Status
- **Report:** full draft done Dec 28. Mentor's correction list applied Dec 29–30. Now 14 pages, özet 246 words. On Dec 31 the school teacher sent a similarity and originality review (it says itself that it is not a Turnitin report). He made 9 wording fixes from it; no number changed. New version sent to the mentor (Drive) and the school teacher (mail) Dec 31, answers pending.
- **First test (leave one year out, 2018–25), MAE kg/da:** district mean 54.55 · last year 36.14 · model 1 34.90 · model 2 **32.20** (~11% better than last year).
- **Second test (only past years, 2019–25), added Dec 29 at the mentor's request:** district mean 52.24 · last year 38.21 · model 1 36.54 · model 2 **35.69** (~7% better). Last year wins clearly in 2022 and 2023, model 2 in 2024 and 2025. Same formulas, frozen files untouched. All numbers re-checked independently.
- **Repo:** results files, 3 graphs, comparison script, decision row, log entry (12-29) and README with rerun steps are all pushed.

## Remaining (honest)
- Mentor: OK on the new version and the Jan 8–9 date; earlier questions on the declaration wording and rice in Pehlivanköy and Babaeski (TÜİK).
- School teacher, asked Dec 31: whether to add the review tool to the AI declaration (the review tells him to if he uses it), Turnitin with no repository, ana alan (Coğrafya in the report; Yazılım is the alternative). The teacher's ARBİS record is up to date.
- His ARBİS account is active. TYBS login failed on Dec 30; first login needs the ARBİS password, not e-Devlet. Not confirmed yet.
- **Jan 1–3:** full rerun from scratch. Then last fixes, PDF (check Tablo 1 shows), rename the file. **Jan 8–9:** submit.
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
TYBS login, then the full rerun from scratch, then the answers from the mentor and the teacher.
