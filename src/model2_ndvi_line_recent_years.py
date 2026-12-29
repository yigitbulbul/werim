import pandas as pd
import numpy as np

df = pd.read_csv("data/table.csv")
errors = []
parts = []
for year in range(2019, 2026):
    train = df[df["year"] < year]
    test = df[df["year"] == year]
    yield_means = train.groupby("code")["yield_kg_da"].mean()
    ndvi_means = train.groupby("code")["ndvi_july"].mean()
    ndvi_anomaly = train["ndvi_july"] - train["code"].map(ndvi_means)
    yield_anomaly = train["yield_kg_da"] - train["code"].map(yield_means)
    egim, kesisim = np.polyfit(ndvi_anomaly, yield_anomaly, 1 )
    test_ndvi_anomaly = test["ndvi_july"] - test["code"].map(ndvi_means)
    guess = test["code"].map(yield_means) + egim * test_ndvi_anomaly + kesisim
    part = df[df["year"] == year].copy()
    part["guess"] = guess
    part["model"] = "model2_recent_years"
    parts.append(part)
    errors.extend((test["yield_kg_da"] - guess).abs())
    print(year, len(train),len(test))
out = pd.concat(parts)
out.to_csv("results/model2_recent_years.csv", index = False)
out["error"] = (out["yield_kg_da"] - out["guess"]).abs()
print(out.groupby(["model", "year"])["error"].mean())
    


print(sum(errors) / len(errors))