# Coach state

**Updated:** 2026-11-29 (Sunday) · **Stage 1 (Data), day 2 of 9** · Decision day: Sun Dec 6

## Where things stand
The coach rules started today. Work before today was done with an earlier assistant setup that gave much more help (see "Assisted work" below).

| Stage 1 task | Status |
|---|---|
| 1. TÜİK table | Done: `src/clean_tuik.py` → `data/processed/tuik_yield.csv`, 27 districts (Tekirdağ, Kırklareli, Edirne) × 2017–2025. Consistency check: yield vs production×1000/harvested area, max diff < 0.5 kg/da. Kırklareli Demirköy is missing from TÜİK (reason not checked). **To do:** drop Edirne (scope); 5-value eye check against the TÜİK page; small-district rule in decisions before any model. |
| 2. Sources | Not started. Narin et al. 2021 is not in `docs/SOURCES.md` yet. The NASA Harvest / Qadir et al. paper is listed but **not read** (paywall). |
| 3. EE setup | Done (project `werim-514813`). The 3 catalog questions are not written in the log yet. |
| 4. Boundaries | Done: geoBoundaries v6 ADM2 (`WM/geoLab/geoBoundaries/600/ADM2`) has Ergene and Kapaklı; FAO GAUL 2015 doesn't (rejected). `src/match_districts.py` → `data/district_mapping.csv`, 27/27 matched. Note: geoBoundaries shows ş ı ğ İ Ş as "?". |
| 5. July NDVI | Tekirdağ done: 11 × 9 in `data/processed/ndvi_tekirdag.csv` (`src/ndvi_one.py`). S2_SR_HARMONIZED, SCL mask {3, 8, 9, 10}, July median, WorldCover v200 class 40. Kırklareli not done. **Gap:** stores total image count, not *clear* images. July image count for Çorlu: 2017 = 3, 2018 = 6, 2023 = 7. No map viewed yet. |
| 6. Second measure | Not started |
| 7. table.csv + plot | Not started. A first correlation look exists (r ≈ 0.77, almost all between years). He has not made the plot himself. |
| 8. 20 fields | Not started. Ask the teacher about the participation form first. |
| 9. Three talks | Not started. Same form rule. |

## Assisted work (honest record, also in `docs/CLAUDE_LOG.md`)
- The earlier assistant gave him code lines to copy: `read_excel`/`melt`/regex/`merge` in `clean_tuik.py`; the fixed lines in `to_gb_name`; `iterrows`/`isin` in `match_districts.py`; the cloud mask, NDVI and reduceRegion lines in `ndvi_one.py`.
- The assistant restructured `july_ndvi()` itself.
- The assistant wrote all `docs/` files.
- **Yiğit's choice (2026-11-29): no rewrites; stricter from now on.** Mitigation: before the jury, he must explain every line of these files. Use jury mode "Bu satır ne yapıyor?" on them early (week 1).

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
- His father farms near Çorlu.
- He tires late in long sessions. Shrink the task rather than doing it for him.

## Next task
Kırklareli July NDVI (8 districts × 9 years) with **clear-image count**. He extends his own loop. Done when: 8 × 9 rows, no district-year with 0 clear images, and he can say what changes if a July has only 2 clear images.
