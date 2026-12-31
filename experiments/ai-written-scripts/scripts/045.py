# packages: matplotlib numpy
# task: line and bar charts
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
x = np.arange(len(months))
sales_a = np.array([12, 15, 14, 19, 22, 25])
sales_b = np.array([9, 11, 15, 15, 18, 21])

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.5), layout="constrained")

ax1.plot(months, sales_a, marker="o", label="Product A")
ax1.plot(months, sales_b, marker="s", linestyle="--", label="Product B")
ax1.fill_between(months, sales_a, sales_b, alpha=0.15)
ax1.set_title("Monthly sales")
ax1.set_ylabel("Units (k)")
ax1.grid(True, alpha=0.3)
ax1.legend()
ax1.annotate("peak", xy=(5, 25), xytext=(3.5, 24), arrowprops={"arrowstyle": "->"})

width = 0.38
bars_a = ax2.bar(x - width / 2, sales_a, width, label="Product A")
bars_b = ax2.bar(x + width / 2, sales_b, width, label="Product B")
ax2.bar_label(bars_a, padding=2)
ax2.bar_label(bars_b, padding=2)
ax2.set_xticks(x, months)
ax2.set_title("Comparison")
ax2.spines[["top", "right"]].set_visible(False)
ax2.legend()

fig.suptitle("Sales overview")
fig.savefig("sales.png", dpi=150)
plt.close(fig)
print("saved sales.png")
