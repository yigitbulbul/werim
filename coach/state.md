# Coach state

**Updated:** 2026-12-13 (Sun) · Stage 2 (Model): models 1 and 2 done · **Freeze Sun Dec 13** (DECISIONS note pending, written 12-14) · Report week Dec 14–20

## Status
- Decision day (12-06): all three criteria met (18 × 9 table, plot, every column explained).
- 12-09: small-district rule (keep all 18) in DECISIONS before any model. **Baseline 1, same as last year:** MAE **36.14** on 2018–25 (the bar). **Baseline 2, district mean:** 54.55 (2018–25) / 52.56 (9 yrs).
- **12-13 (Windows move, ~6 h):**
  - Yearly mean yield (aa0e5fe): 2017–21 at 238–265, then 208 / 138 / 171 / 123. Explains why the district mean loses to last year.
  - **Model 1** (`src/model1_ndvi_line.py`, his own): one line, `np.polyfit` on `train` only. MAE 34.16 (9 yrs) / **34.90** (2018–25). Beats 36.14 by 1.24.
  - **Model 2** (`src/model2_ndvi_line.py`, his own): district means from `train` only, anomaly line, guess = district mean + slope × test NDVI anomaly + intercept. MAE 30.94 / **32.20**. Beats 36.14 by **3.94 (~11%)**.
  - Both re-checked independently (scratchpad): same numbers, no leak. "What if `df` instead of `train`" answered right (MAE would shrink, test year seen).
  - He asked to tune model 2 after seeing results; explained why not (freeze, hidden leak). Accepted. Company ideas stay outside the repo.
  - Log written by him for both models. All pushed through 80dbdc6.
- Setup: VS Code had opened a second clone in `OneDrive\Belgeler\GitHub\werim` (no venv); now opens `Documents\GitHub\werim`. Theme + autosave set in his VS Code user settings. Copilot Chat is visible in his VS Code: asked him to turn completions off (unconfirmed).

## Remaining (honest)
- **Next:** DECISIONS freeze note; mentor message; one results file (district, year, model, real, predicted) + errors by year; study the misses (worst year/district, ask father); leak-hunt Q&A.
- **Behind:** sources (0 of 5; Narin 2021 not in `SOURCES.md`), EE catalog questions, map check, 5-value TÜİK eye check, three numeric goals and the ana alan, `report/` empty, 20 fields and 3 talks (participation form).
- **Not done 12-13:** Sunday self-score (do it 12-14, per criterion).
- `docs/IDEAS.md` line 7 has a company/Werim note and the repo will be seen by TÜBİTAK. He should move it out; it stays in git history (ask teacher/mentor).
- Field check: he wants to drop the farmers. It's on the never-cut list; proposed 8–10 fields (father's and the cooperative's). He asks the mentor. Talks: one cooperative director plus 2 to find.
- **Time:** 2–3 h on school days. Full rough draft target Dec 20.

## Sunday self-score 12-06 (coach, per criterion)
1:2 · 2:4 · 3:1 · 4:1 · 5:3 · 6:3 · 7:3 · 8:2 · 9:2 · 10:1 · 11:1 · 12:2. Yiğit scored by section, 3–4. Focus: #4 numeric goals, #11 baselines (now done).

## Assisted work (also in `docs/CLAUDE_LOG.md`)
- Before 11-29, an earlier assistant gave code lines for `clean_tuik.py`, `match_districts.py` and `ndvi_one.py`, and wrote the early `docs/` files. He must explain every line before the jury.
- 12-02: a Tab-autocomplete `groupby` line was removed.
- 12-13: models 1 and 2 built with heavy scaffolding (fill-in-the-blank templates from his own baseline lines). Every line typed by him. Quiz him line by line on `model2_ndvi_line.py` before the jury.

## Open questions
- **Mentor:** freeze done; second measure (green share) or weather, or straight to report? Field-check scope. Decision-day status confirmed?
- **Teacher:** participation form, signatures for phone interviews, agriculture-office permission, ana alan, ARBİS, draft on Dec 20.
- **Official forms:** still the 2025 files (checked 12-06).

## Roles (12-11)
- **Mentor (study-abroad advisor):** scope, science, decisions.
- **School teacher:** TÜBİTAK administration (form, ana alan, ARBİS, Turnitin, deadlines).

## How he wants it
- Teach before asking. What works best: his own earlier lines as templates, Java analogies, fill-in-the-blank patterns, one step at a time with a run after each. Toy examples alone don't transfer; always follow with a table toy name → his name.
- Always repeat the numbers he needs in the message.
- Commits: he runs every commit (from the VS Code Source Control panel). His files: keywords only. `coach/`: I give the full message. I do the secret check each time.
- Short messages when he's tired; he says so directly.

## Next task (12-14)
DECISIONS freeze note (dated honestly) + commit, mentor message, then the results file script.
