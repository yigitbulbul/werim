import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("data/table.csv")
plt.scatter(df["ndvi_july"], df["yield_kg_da"])
plt.xlabel("NDVI (July)")
plt.ylabel("Yield (kg/da)")
plt.title("NDVI vs Yield")
plt.savefig("figures/ndvi_vs_yield.png", dpi=300)