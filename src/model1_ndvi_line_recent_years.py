import pandas as pd
import numpy as np

df = pd.read_csv("data/table.csv")
errors = []
parts = []
for year in range(2019, 2026):
    train = df[df["year"] < year]
    test = df[df["year"] == year]
    egim, kesisim = np.polyfit( train["ndvi_july"], train["yield_kg_da"], 1 )
    guess = test["ndvi_july"] * egim + kesisim
    part = df[df["year"] == year].copy()
    part["guess"] = guess
    part["model"] = "model1_recent_years"
    parts.append(part)
    errors.extend((test["yield_kg_da"] - guess).abs())
    print(year, len(train),len(test))
out = pd.concat(parts)
out.to_csv("results/model1_recent_years.csv", index = False)
out["error"] = (out["yield_kg_da"] - out["guess"]).abs()
print(out.groupby(["model", "year"])["error"].mean())
    


print(sum(errors) / len(errors))