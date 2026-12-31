# packages: matplotlib numpy
# task: heatmap and 3D surface plot
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

rng = np.random.default_rng(5)
data = rng.random((6, 8))

fig = plt.figure(figsize=(13, 5))
ax1 = fig.add_subplot(1, 2, 1)
im = ax1.imshow(data, cmap="viridis", aspect="auto")
ax1.set_xticks(range(8), [f"h{i}" for i in range(8)])
ax1.set_yticks(range(6), [f"d{i}" for i in range(6)])
for i in range(6):
    for j in range(8):
        ax1.text(j, i, f"{data[i, j]:.2f}", ha="center", va="center",
                 color="white" if data[i, j] < 0.5 else "black", fontsize=8)
fig.colorbar(im, ax=ax1, label="value")
ax1.set_title("Activity heatmap")

X, Y = np.meshgrid(np.linspace(-4, 4, 80), np.linspace(-4, 4, 80))
Z = np.sin(np.sqrt(X ** 2 + Y ** 2))
ax2 = fig.add_subplot(1, 2, 2, projection="3d")
surf = ax2.plot_surface(X, Y, Z, cmap=matplotlib.colormaps["coolwarm"], linewidth=0)
ax2.contour(X, Y, Z, zdir="z", offset=-2, cmap="coolwarm")
ax2.set_zlim(-2, 1.2)
ax2.view_init(elev=28, azim=40)
ax2.set_title("Ripple surface")
fig.colorbar(surf, ax=ax2, shrink=0.6)

fig.tight_layout()
fig.savefig("plots.png", dpi=130)
plt.close(fig)
print("wrote plots.png", data.mean().round(3))
