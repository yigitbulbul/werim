import pandas as pd
import numpy as np

df = pd.read_csv("data/table.csv")
errors = []
errors_2018 = []
parts = []
for year in df["year"].unique():
    train = df[df["year"] != year]
    test = df[df["year"] == year]
    egim, kesisim = np.polyfit( train["ndvi_july"], train["yield_kg_da"], 1 )
    guess = test["ndvi_july"] * egim + kesisim
    part = df[df["year"] == year].copy()
    part["guess"] = guess
    part["model"] = "model1"
    parts.append(part)
    errors.extend((test["yield_kg_da"] - guess).abs())
    if year != 2017:
        errors_2018.extend((test["yield_kg_da"] - guess).abs())
    print(year, len(train),len(test))
out = pd.concat(parts)
out.to_csv("results/model1.csv", index = False)
out["error"] = (out["yield_kg_da"] - out["guess"]).abs()
print(out.groupby(["model", "year"])["error"].mean())
    


print(sum(errors) / len(errors))
print(sum(errors_2018) / len(errors_2018))