# Werim

**Hasattan önce bil.**

Research code for estimating district-level sunflower yield in Thrace (Tekirdağ, Kırklareli) weeks before harvest, using Sentinel-2 NDVI for the years 2017-2025.

Prepared for TÜBİTAK 2204-A (deadline: 4 January 2027).

## Research question

How accurately can district-level sunflower yield in Thrace be predicted before harvest, using July satellite view, for a year the model has never seen?

## Structure

| Folder | Contents |
|---|---|
| `data/raw` | Original downloads. Not in git. |
| `data/processed` | Cleaned tables, `tuik_yield.csv`, `ndvi_july.csv`. Not in git. |
| `src` | Reusable Python code |
| `docs` | Decisions, logs, sources |
| `data/table.csv` | Every district with all the attributes. |
| `results` | All the predictions. |
| `figures` | All the graphs. |

## Setup

```bash
python3.14 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## How to rerun
Run everything from the main folder. Since I've already done the `table.csv` parts, you can skip parts 1-3. If you want to recreate it with your own project, you might as well do all of these so you can go on while learning.
1. Download the TÜİK list from the website and save it as `data/raw/tuik_aycicegi_ilce.xls`. The exact selections are in `docs/SOURCES.md`.
2. Create a free Earth Engine account and project. Log in with `earthengine authenticate`. Then write your own project name in `match_districts.py` and `ndvi_one.py`.
3. `python src/clean_tuik.py` cleans the downloaded TÜİK file and saves `data/processed/tuik_yield.csv`. `python src/match_districts.py` matches the district names with the boundary file and saves `data/district_mapping.csv`. `python src/ndvi_one.py` calculates the July NDVI of cropland and saves `data/processed/ndvi_july.csv`. It needs internet. `python src/create_table.py` joins the two tables and saves `data/table.csv` (162 rows).
4. `python src/baseline_district_mean.py` predicts each yield with the district average and saves `results/district_mean.csv`.
`python src/baseline_last_year.py` predicts the same yield as last year and saves `results/last_year.csv`.
5. `python src/model1_ndvi_line.py` leaves one year out, trains on the others with one line for all districts and saves `results/model1.csv`. `python src/model2_ndvi_line.py` does the same with the difference from each district's average and saves `results/model2.csv`.
6. These three scripts train only on years before the predicted one, for 2019–2025: `baseline_district_mean_recent_years.py`, `model1_ndvi_line_recent_years.py`, `model2_ndvi_line_recent_years.py`. They are run the same way and save their predictions in `results`. Then `python src/compare_past_years.py` prints the errors of the four methods side by side.
7. `python src/plot_ndvi_vs_yield.py` plots July NDVI against yield and saves `figures/ndvi_vs_yield.png`. `python src/model2_comparison_graph.py` plots the error of model 2 and the last year baseline for each year and saves `figures/error_by_year.png`. `python src/real_vs_predicted_graph.py` plots real yield against predicted yield and saves `figures/real_vs_predicted.png`.
