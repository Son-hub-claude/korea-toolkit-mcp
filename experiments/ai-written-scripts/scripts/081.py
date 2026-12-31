# packages: seaborn matplotlib pandas numpy
# task: statistical plots with seaborn
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

rng = np.random.default_rng(0)
df = pd.DataFrame({"group": rng.choice(["a", "b", "c"], 300), "x": rng.normal(0, 1, 300)})
df["y"] = df["x"] * 2 + rng.normal(0, 1, 300)

sns.set_theme(style="whitegrid", palette="muted")
fig, axes = plt.subplots(2, 2, figsize=(11, 8))
sns.histplot(data=df, x="x", hue="group", kde=True, ax=axes[0, 0])
sns.boxplot(data=df, x="group", y="y", hue="group", legend=False, ax=axes[0, 1])
sns.regplot(data=df, x="x", y="y", scatter_kws={"s": 10}, ax=axes[1, 0])
sns.heatmap(df[["x", "y"]].corr(), annot=True, cmap="coolwarm", ax=axes[1, 1])
fig.tight_layout()
fig.savefig("seaborn.png", dpi=120)
plt.close(fig)

grid = sns.pairplot(df, hue="group", corner=True)
grid.savefig("pairs.png")

bars = sns.catplot(data=df, x="group", y="y", kind="bar", errorbar="sd")
bars.savefig("bars.png")
plt.close("all")
print(df.groupby("group")[["x", "y"]].mean())
