import pandas as pd

last_year = pd.read_csv("results/last_year.csv")
district_mean = pd.read_csv("results/district_mean_recent_years.csv")
model2 = pd.read_csv("results/model2_recent_years.csv")
model1 = pd.read_csv("results/model1_recent_years.csv")
df = pd.concat([last_year, district_mean, model2, model1])
df = df[df["year"] >= 2019]
df["error"] = (df["yield_kg_da"] - df["guess"]).abs()
print(df.pivot_table(index="year", columns="model", values="error"))
print(df.groupby("model")["error"].mean())

