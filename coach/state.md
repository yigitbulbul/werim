# Coach state

**Updated:** 2026-12-09 (Wed) · Stage 2 (Model), day 3 · **Freeze Sun Dec 13** · Teacher meeting Fri Dec 11

## Status
- Decision day (12-06): all three criteria met (18 × 9 table, plot, every column explained). Details are in git history.
- **12-09:**
  - **Small-district rule** in `DECISIONS.md` before any model: keep all 18. The smallest district-year is Kofçaz at 10,449 da, with no natural break. Kofçaz (forest share) gets a look after the model results. His first draft said "big jumps" (the opposite of the data) and "hasat miktarı" for area. He fixed both.
  - **Baseline 1, "same as last year"** (`baseline_last_year.py`, his own): MAE **36.14 kg/da** on 2018–2025 (144 predictions). Mean yield is ~209, so about 17%. The model must be compared on 2018–2025 too.
  - Taught: train/test, leave-one-year-out and why it isn't a random split, baselines, MAE, `shift`, `groupby`. His log explains these well. He fixed a wrong reason for the missing 2017.
  - Committed and synced (a6bdb26, b3af9a9, bbfd1f5, 7c08e07).
- No work Dec 7–8.

## Remaining (honest)
- **Model week, by Dec 13:**
  1. Baseline 2, district mean, with a leave-one-year-out loop (teach the loop first).
  2. Model 1, NDVI → yield line.
  3. Model 2, anomalies.
  4. One results file.
  5. Leak hunt.
  6. Study the misses.
  
  Field check after the calls.
- **Behind:**
  - Sources (0 of 5; Narin 2021 not in `SOURCES.md`).
  - EE catalog questions.
  - Map check.
  - 5-value TÜİK eye check.
  - Three numeric goals and the ana alan.
  - No `report/`.
  - 20 fields and 3 talks wait on the participation form (Friday).
- **Time:** ~60–70 h left against ~60 h available. A full draft on Dec 20 is unrealistic. Ask the teacher whether a partial draft is acceptable.

## Sunday self-score 12-06 (coach, per criterion)
1:2 · 2:4 · 3:1 · 4:1 · 5:3 · 6:3 · 7:3 · 8:2 · 9:2 · 10:1 · 11:1 · 12:2. Yiğit scored by section, 3–4. Focus: #4 numeric goals, #11 baselines (started today). Next self-score Dec 13, per criterion.

## Assisted work (also in `docs/CLAUDE_LOG.md`)
- Before 11-29, an earlier assistant gave code lines for `clean_tuik.py`, `match_districts.py` and `ndvi_one.py`, and wrote the early `docs/` files. He must explain every line before the jury.
- 12-02: a Tab-autocomplete `groupby` line was removed. Turning Tab suggestions off is still unanswered.

## Open questions
- **Teacher (Fri 12-11):** participation form (template drafted in chat), how to get signatures for phone interviews, permission from the agriculture office, ana alan, partial draft on Dec 20, ARBİS.
- **Before Friday:** a list of 5+ farmers (private notes, not the repo) and 3 institutions.
- **Mentor:** told the decision-day status? Not confirmed.
- **Official forms:** still the 2025 files (checked 12-06). GençBizzTech: not entering.

## How he wants it
- Teach before asking: concept, a toy example with the same structure as his file, exact names, pitfalls. Every task box carries the lesson.
- **Commit messages: give keywords only; he writes the message.** Every commit step includes the public-repo secret check.
- Turkish Mac keyboard: there is no `=` key, so use the command palette for zoom and similar actions.

## Next task
Dec 10: lesson on the `for` loop over years and filtering train/test rows. Then `baseline_district_mean.py`: per held-out year, the district mean from training years only, MAE on 2018–2025 and on all 9 years.
