import pandas as pd

df = pd.read_csv("data/table.csv")
smallest = df.groupby("district")["harvested_area_da"].min()
print(smallest.sort_values())