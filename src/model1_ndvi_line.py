import pandas as pd
import numpy as np

df = pd.read_csv("data/table.csv")
errors = []
errors_2018 = []
for year in df["year"].unique():
    train = df[df["year"] != year]
    test = df[df["year"] == year]
    egim, kesisim = np.polyfit( train["ndvi_july"], train["yield_kg_da"], 1 )
    guess = test["ndvi_july"] * egim + kesisim
    errors.extend((test["yield_kg_da"] - guess).abs())
    if year != 2017:
        errors_2018.extend((test["yield_kg_da"] - guess).abs())
    print(year, len(train),len(test))
    


print(sum(errors) / len(errors))
print(sum(errors_2018) / len(errors_2018))