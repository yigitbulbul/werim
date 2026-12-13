import pandas as pd

df = pd.read_csv("data/table.csv")
control = df.groupby("year")["yield_kg_da"].mean()

print(control)