# Coach state

**Updated:** 2026-12-06 (Sunday) · **Decision day** · Stage 1 (Data) ends today, Stage 2 (Model) Dec 7–13

## Decision day status (honest, for the mentor; the mentor decides)
- **Table:** met. `data/table.csv` has 18 districts × 9 years (rule: ≥15 × 8). July NDVI from his own `ndvi_one.py`, TÜİK yield from `clean_tuik.py`, joined in `create_table.py` (his own, 12-02).
- **Plot:** met. `figures/ndvi_vs_yield.png` (his own script). It rises clearly, with wide spread: at NDVI ≈ 0.38, yield runs ~160–325 kg/da. Top yields: Pınarhisar 2020 (372), Pehlivanköy 2020, Lüleburgaz 2019.
- **Can explain every column:** met (12-06). After a lesson he wrote all 12 in his own words in `LOG.md` and fixed two errors (n_days = days, not images; NDVI is cropland only). Quiz: sown vs harvested 4/5, 3 vs 14 days 5/5, code vs name 5/5. Taught one limit: TÜİK yield uses harvested area while NDVI sees all cropland, so a failed-crop year can mislead the model.
- **No repo work Dec 3–6** (no commits). On Dec 4 he practiced the lay explanation for his study-abroad mentor's call: 4 drafts, from muddled to clear.
- **Behind:** sources (0 of 5 read), EE catalog questions, map check, the small-district rule, 20 fields and 3 talks (both waiting on the participation form; not known if the teacher was asked), official documents not downloaded (`docs/official/` doesn't exist), no `report/` folder.
- **Time:** he asked whether 15 h/week is enough. My estimate for the remaining work is ~60–70 h, and 4 weeks × 15 h = 60 h. That is tight, and only works with the cuts in the plan's order. The **Dec 20 full draft to the teacher is not realistic**: about 30 h are available by then, against ~50 h of work. Suggested: ask the teacher whether a partial draft (Giriş + Yöntem + first results) on Dec 20 is acceptable for Turnitin, with the rest by ~Dec 27. Mentor and teacher decide.

## Sunday self-score 2026-12-06 (report form, current state)
- **Yiğit:** by section, no per-criterion scores. Problem "near full", Yöntem "good base", Etki "can't judge until the talks", Sonuçlar "will be good". Overall 3–4 of 5. He scored the expected final state, not today's.
- **Coach (per criterion):** 1 ana alan 2 · 2 problem/soru 4 · 3 goals↔problem 1 · 4 measurable goals 1 · 5 method fit 3 · 6 method detail 3 · 7 novelty 3 · 8 impact 2 · 9 repeatable 2 · 10 evidence 1 · 11 vs standard practice 1 · 12 scalable 2.
- **Focus for week 2:** #4 three numeric goals (+ ana alan with the teacher), and #11 the baselines. #10 and #11 also come from the model week itself. #8 waits on the participation form.

## Stage 1 tasks
| Task | Status |
|---|---|
| 1. TÜİK table | Done. **To do:** 5-value eye check against the TÜİK page; small-district rule in decisions before any model. Demirköy missing from TÜİK (reason not checked). |
| 2. Sources | Not started. Narin et al. 2021 not in `SOURCES.md`. |
| 3. EE setup | Done. The 3 catalog questions are not in the log. |
| 4. Boundaries | Done (geoBoundaries v6 ADM2, 27/27 matched). |
| 5. July NDVI | Done: 162 rows, min 3 clear days, `no_clear` ≤ 0.0012. The Tekirdağ old/new check matches (max diff 1.7e-16) and the old file is deleted. No map viewed yet. |
| 6. Second measure | Not started (cuttable). |
| 7. table.csv + plot | Done 12-02. |
| 8. 20 fields | Not started; waiting on the form. |
| 9. Three talks | Not started; waiting on the form. |

## Assisted work (honest record, also in `docs/CLAUDE_LOG.md`)
- Before 11-29, the earlier assistant gave him code lines for `clean_tuik.py`, `match_districts.py` and `ndvi_one.py`, restructured `july_ndvi()`, and wrote all `docs/` files. He chose not to rewrite them. He must explain every line before the jury.
- 12-02: a `groupby` line came from VS Code's AI Tab autocomplete. He didn't understand it, so it was removed. Turning Tab suggestions off is suggested (his choice, not answered yet).

## Open questions
- **Teacher:** the participation form (blocks fields and talks; to be settled at the **Friday Dec 11** meeting, and I drafted a template for the teacher to check); whether a partial draft is OK on Dec 20; the teacher's ARBİS.
- **Official page checked 12-06:** the call, guide and template are 2026–2027 versions. The two evaluation-criteria PDFs on the page are still the 2025 files (`on_degerlendirme_kriterleri_2025_web.pdf`, `sergi_kriterleri_2025_web.pdf`), so no newer forms are published and the CLAUDE.md tables still apply. The page confirms the "any other competition → eliminated" rule and the signed voluntary participation form.
- **Decided 12-06:** not entering GençBizzTech (agreed with the mentor in their call).
- **Mentor:** the decision-day call; the time plan above.
- Decided: no RSI; Dot logo only outside submissions; CLAUDE.md stays gitignored.

## Context
- Mac + Windows PC: pull first, push at the end.
- FRC build season starts in January.
- He gets angry when asked to do something before it is taught. Every task box carries the lesson (concept, a toy example with the same structure as his file, exact names, pitfalls).

## Next task
1. Today: 12-column lesson, then his explain-back in the log (the last decision-day item). Tell the mentor the status.
2. Week 2 starts with lessons (train/test, leave-one-year-out, baselines, MAE) before any code.
3. Pending from the practice: mentor question 3 ("who uses a district forecast?").
