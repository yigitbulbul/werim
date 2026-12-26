import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("results/model2.csv")
plt.scatter(df["yield_kg_da"], df["guess"], alpha=0.5)
plt.plot([50, 400], [50, 400], "k--")
plt.title("Düşük verim olduğundan yüksek,\nyüksek verim ise olduğundan düşük tahmin edildi")
plt.xlabel("Gerçek verim (kg/da)")
plt.ylabel("Tahmin edilen verim (kg/da)")
plt.savefig("figures/real_vs_predicted.png", dpi=200)