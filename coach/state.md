# Coach state

**Updated:** 2026-12-02 (Wednesday) · **Stage 1 (Data), day 5 of 9** · Decision day: Sun Dec 6

## Where things stand
The coach rules started today. Work before today was done with an earlier assistant setup that gave much more help (see "Assisted work" below).

| Stage 1 task | Status |
|---|---|
| 1. TÜİK table | Done: `src/clean_tuik.py` → `data/processed/tuik_yield.csv`, 27 districts (Tekirdağ, Kırklareli, Edirne) × 2017–2025. Consistency check: yield vs production×1000/harvested area, max diff < 0.5 kg/da. Kırklareli Demirköy is missing from TÜİK (reason not checked). **To do:** drop Edirne (scope); 5-value eye check against the TÜİK page; small-district rule in decisions before any model. |
| 2. Sources | Not started. Narin et al. 2021 is not in `docs/SOURCES.md` yet. The NASA Harvest / Qadir et al. paper is listed but **not read** (paywall). |
| 3. EE setup | Done (project `werim-514813`). The 3 catalog questions are not written in the log yet. |
| 4. Boundaries | Done: geoBoundaries v6 ADM2 (`WM/geoLab/geoBoundaries/600/ADM2`) has Ergene and Kapaklı; FAO GAUL 2015 doesn't (rejected). `src/match_districts.py` → `data/district_mapping.csv`, 27/27 matched. Note: geoBoundaries shows ş ı ğ İ Ş as "?". |
| 5. July NDVI | Done 2026-11-30: `data/processed/ndvi_july.csv`, 162 rows (18 districts × 9 years), no gaps. Columns add `n_days_july` (distinct dates, min 3), `mean_clear`, `no_clear` (max 0.0012). Yiğit wrote the day-count / clear-measure / scale-30 decisions himself (mentor refused assistant-written decisions). **To do:** compare Tekirdağ values with old `ndvi_tekirdag.csv`, then delete the old file; view one district on a map. |
| 6. Second measure | Not started |
| 7. table.csv + plot | Not started. A first correlation look exists (r ≈ 0.77, almost all between years). He has not made the plot himself. |
| 8. 20 fields | Not started. Ask the teacher about the participation form first. |
| 9. Three talks | Not started. Same form rule. |

## Assisted work (honest record, also in `docs/CLAUDE_LOG.md`)
- The earlier assistant gave him code lines to copy: `read_excel`/`melt`/regex/`merge` in `clean_tuik.py`; the fixed lines in `to_gb_name`; `iterrows`/`isin` in `match_districts.py`; the cloud mask, NDVI and reduceRegion lines in `ndvi_one.py`.
- The assistant restructured `july_ndvi()` itself.
- The assistant wrote all `docs/` files.
- **Yiğit's choice (2026-11-29): no rewrites; stricter from now on.** Mitigation: before the jury, he must explain every line of these files. Use jury mode "Bu satır ne yapıyor?" on them early (week 1).

- **2026-12-02:** in `src/sort_biggest_yied.py`, the `groupby` line came from VS Code's AI Tab autocomplete. He didn't understand it, so I explained it and it is being removed. Suggested turning Tab suggestions off for this repo (his choice).

## Conflicts with earlier decisions (the mentor's plan wins)
- **Edirne:** out completely. The old plan treated it separately.
- **Research question:** earlier decision (11-26) was to compare June-end vs July-end forecasts. Under this plan that is the stretch "lead time" task and is cut early. He should note this in decisions.
- **File names:** the repo uses `docs/LOG.md`, `DECISIONS.md`, `SOURCES.md`, `CLAUDE_LOG.md` and `data/processed/`. The plan uses lowercase names, `data/table.csv`, `results/` and `figures/`. He decides whether to rename.
- **Uncommitted:** `src/ndvi_one.py` (Tekirdağ loop) and the assistant's edits to `docs/DECISIONS.md` and `docs/PLAN.md`.

## Open questions
- **Teacher:**
  - Exact wording of the "sent to another competition" rule. The teacher suggested GençBizzTech (team of 2+, registration closes Dec 14). Until this is clear, send nothing there.
  - Participation form before the first farmer call.
  - Teacher's report deadline: Dec 20 (for a Turnitin check).
- **Mentor:**
  - CLAUDE.md is kept **gitignored** by Yiğit's choice (it has personal info and the repo is public), not committed as the setup sheet says. Copy it by hand to his Windows PC.
- **Decided 2026-11-29:**
  - Not applying to RSI.
  - Logo: the "Dot" set, for site and company only. Never in submitted files.

## Context
- Works on Mac and a Windows PC: `git pull` first, push at the end.
- FRC team member (build season starts in January).
- He tires late in long sessions. Shrink the task rather than doing it for him.

## Next task (as of 2026-12-02, 4 days to decision day)
1. Tekirdağ old/new comparison with `merge` (10 min), then delete the old file.
2. `table.csv`: NDVI + TÜİK yield, without Edirne, plus the first scatter plot. This is the core of the Dec 6 rule.
3. Ask the teacher about the participation form today (the fields and talks depend on it).
`docs/LOG.md` has had no entries since 11-26: he adds entries for today, but doesn't backdate the missing days.
