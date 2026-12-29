import pandas as pd

df = pd.read_csv("data/table.csv")
errors = []
parts = []
for year in range(2019, 2026):
    train = df[df["year"] < year]
    test = df[df["year"] == year]
    means = train.groupby("code")["yield_kg_da"].mean()
    guess = test["code"].map(means)
    part = df[df["year"] == year].copy()
    part["guess"] = guess
    part["model"] = "district_mean_recent_years"
    parts.append(part)
    errors.extend((test["yield_kg_da"] - guess).abs())
    print(year, len(train),len(test))
out = pd.concat(parts)
out.to_csv("results/district_mean_recent_years.csv", index = False)
out["error"] = (out["yield_kg_da"] - out["guess"]).abs()
print(out.groupby(["model", "year"])["error"].mean())
    


print(sum(errors) / len(errors))