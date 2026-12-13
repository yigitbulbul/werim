# Coach state

**Updated:** 2026-12-09 (Wed) · Stage 2 (Model), day 3 · **Freeze Sun Dec 13** · Mentor call Fri Dec 11 (no teacher meeting; participation-form date unknown)

## Status
- Decision day (12-06): all three criteria met (18 × 9 table, plot, every column explained). Details are in git history.
- **12-09:**
  - **Small-district rule** in `DECISIONS.md` before any model: keep all 18. The smallest district-year is Kofçaz at 10,449 da, with no natural break. Kofçaz (forest share) gets a look after the model results. His first draft said "big jumps" (the opposite of the data) and "hasat miktarı" for area. He fixed both.
  - **Baseline 1, "same as last year"** (`baseline_last_year.py`, his own): MAE **36.14 kg/da** on 2018–2025 (144 predictions). Mean yield is ~209, so about 17%. The model must be compared on 2018–2025 too.
  - Taught: train/test, leave-one-year-out and why it isn't a random split, baselines, MAE, `shift`, `groupby`. His log explains these well. He fixed a wrong reason for the missing 2017.
  - **Baseline 2, district mean** (`baseline_district_mean.py`, his own, leave-one-year-out loop, no leak): MAE **54.55** on 2018–2025 and 52.56 on all 9 years. Last year beats the district mean, so the bar is **36.14**. Possible causes are a trend or year-to-year persistence; not yet checked. Bugs he hit: the code was first written over the old file (restored with Discard), years were appended into the error list, and an `extends` typo. Log number typo 56.55 fixed.
  - Committed and synced through 698fb20.
- No work Dec 7–8.

## Remaining (honest)
- **Model week, by Dec 13:**
  1. ~~Baseline 2~~ done. Next: yearly mean yield check (trend?).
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
- **Time (12-09):** he says he can do 2–3 h on school days, not 1. Dec 10–20 then gives ~30–35 h. He wants a full draft on Dec 20 and I accepted that as the target. It works only if the model is frozen on time and the draft is rough (no polish). Fallback if behind: a partial draft and asking the teacher.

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

## Roles (12-11)
- **Mentor (study-abroad advisor):** runs the project itself: scope, science, decisions.
- **School teacher:** TÜBİTAK administration only (form, ana alan, ARBİS, Turnitin, deadlines).
- CLAUDE.md's "teacher" items (template, form, draft reading) split between the two accordingly.

## How he wants it
- Teach before asking: concept, a toy example with the same structure as his file, exact names, pitfalls. **Always repeat the numbers he needs (results, bars) in the message; he won't keep them in his head.** **After every toy example, a table: toy name → its counterpart in his data/code** (names only, never his line). Every task box carries the lesson.
- **Commit messages: give keywords only; he writes the message.** Every commit step includes the public-repo secret check.
- Turkish Mac keyboard: there is no `=` key, so use the command palette for zoom and similar actions.

## Next task
**12-13 (Sun, freeze day):** moved to Windows (venv at `venv/`). Yearly mean yield check done (aa0e5fe, logged): 2017–21 at 238–265, then 208 / 138 / 171 / 123. That explains why the district mean loses to last year. Model 1 and 2 don't exist yet, so the freeze can't happen today: new freeze date is the mentor's call. **Model 1 done 12-13** (`src/model1_ndvi_line.py`, his own after many tries): `np.polyfit` on `train` only inside the LOYO loop, no leak. MAE **34.16** (9 yrs) / **34.90** (2018–25) vs bar 36.14: beats last-year by ~1.2 kg/da, a thin margin with 9 years. Struggled: copied toy `np.array([...])` literally, once replaced `read_csv` with invented toy data (caught, removed), renamed `means` to `polyfit`. What finally clicked: Java analogy (`Math.max`) + `divmod` tuple unpacking + a fill-in template. Also: VS Code had opened a second clone in OneDrive (no venv); fixed by opening Documents\GitHub\werim. Copilot Chat visible in his VS Code: asked him to turn completions off. **Model 2 done 12-13** (`src/model2_ndvi_line.py`, his own, built step by step from his baseline-2 and model-1 lines): district means from `train` only, anomaly line, guess = train district mean + slope × test NDVI anomaly + intercept. MAE **30.94** (9 yrs) / **32.20** (2018–25), beats 36.14 by ~3.9 kg/da (~11%). Independently re-checked in scratchpad: same numbers, no leak. Struggled: variables vs `train["col"]`, statement order, swapped terms in guess (caught via absurd MAE 144k: good sanity-check moment). Freeze possible today once logged and committed; tell mentor. Still before/after freeze: results file (per district-year-model rows), per-year errors, leak hunt Q&A. Open "what if": does July NDVI drop in 2022–25 too? Old note: then a lesson on fitting a line (model 1) inside the same leave-one-year-out loop, compared on 2018–2025 against 36.14.
- Field check: he wants to drop the farmers. I said it's on the never-cut list and proposed 8–10 fields (father's and the cooperative's). He will ask the mentor. Talks: one cooperative director (via family) plus 2 to find.
