import pandas as pd

df = pd.read_csv("data/table.csv")
df = df.sort_values(["code", "year"])
df["guess"] = df.groupby("code")["yield_kg_da"].shift(1)
pred_last_year = (df["yield_kg_da"] - df["guess"]).abs()
print(pred_last_year.mean())
df["model"] = "last_year"
df.to_csv("results/last_year.csv", index = False)