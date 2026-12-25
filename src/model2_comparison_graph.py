import pandas as pd
import matplotlib.pyplot as plt
model2 = pd.read_csv("results/model2.csv")
last_year = pd.read_csv("results/last_year.csv")
whole = pd.concat([model2, last_year])
whole = whole[whole["year"] != 2017]
whole["fark"] = (whole["yield_kg_da"] - whole["guess"]).abs()
tablo = whole.groupby(["year", "model"])["fark"].mean().unstack()
tablo.plot(style = ["--o", "-s"])
plt.title("Model 2, 2021'den itibaren her yıl çıtadan iyi tahmin etti.")
plt.xlabel("Yıl")
plt.ylabel("Ortalama hata (kg/da)")
plt.legend(["Önceki Yılla Aynı Çıtası", "Model 2"])
plt.savefig("figures/error_by_year.png", dpi=200)