import pandas as pd
ndvi = pd.read_csv("data/processed/ndvi_july.csv")
tuik = pd.read_csv("data/processed/tuik_yield.csv")
df = ndvi.merge(tuik, on=["code", "year", "province", "district"])
df.to_csv("data/table.csv", index=False)
print(df.shape)