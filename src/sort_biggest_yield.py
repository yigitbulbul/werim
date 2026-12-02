import pandas as pd
df = pd.read_csv("data/table.csv")
biggest_yield = df.sort_values("yield_kg_da", ascending=False).head(3)
print(biggest_yield[["province", "district", "year", "yield_kg_da", "ndvi_july"]])