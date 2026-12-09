import pandas as pd

df = pd.read_csv("data/table.csv")
errors = []
errors_2018 = []
for year in df["year"].unique():
    train = df[df["year"] != year]
    test = df[df["year"] == year]
    means = train.groupby("code")["yield_kg_da"].mean()
    guess = test["code"].map(means)
    errors.extend((test["yield_kg_da"] - guess).abs())
    if year != 2017:
        errors_2018.extend((test["yield_kg_da"] - guess).abs())
    print(year, len(train),len(test))
    


print(sum(errors) / len(errors))
print(sum(errors_2018) / len(errors_2018))