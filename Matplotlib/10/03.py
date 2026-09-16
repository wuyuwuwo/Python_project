
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import Normalize, LogNorm

x = np.linspace(-3, 3, 301)
y = np.linspace(-3, 3, 301)
X, Y = np.meshgrid(x, y)

Z = 0.01 + 100 * np.exp(
    -0.5 * (
        (X / 0.8)**2
        + (Y / 0.8)**2
    )
)

fig, axes = plt.subplots(
    1, 2,
    figsize=(11.3, 4.5),
    constrained_layout=True
)

# 线性归一化
linear = axes[0].contourf(
    X, Y, Z,
    levels=np.linspace(0.01, 101, 22),
    cmap="magma",
    norm=Normalize(vmin=0.01, vmax=101)
)

# 对数归一化
logarithmic = axes[1].contourf(
    X, Y, Z,
    levels=np.geomspace(0.01, 101, 22),
    cmap="magma",
    norm=LogNorm(vmin=0.01, vmax=101)
)

for ax, cf, title in zip(
    axes,
    [linear, logarithmic],
    ["Linear Normalize", "LogNorm"]
):
    ax.set_title(title)
    ax.set_xlabel("x (mm)")
    ax.set_ylabel("y (mm)")
    ax.set_aspect("equal")

    fig.colorbar(
        cf,
        ax=ax,
        label="Intensity (a.u.)"
    )

plt.show()
