
import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(7)

# 随机生成空间采样位置
x = rng.uniform(-2.5, 2.5, 450)
y = rng.uniform(-2.0, 2.0, 450)

# 计算对应位置的光强
z = 100 * np.exp(
    -0.5 * (
        (x / 0.85)**2
        + (y / 0.60)**2
    )
)

fig = plt.figure(figsize=(7, 5.5))
ax = fig.add_subplot(111, projection="3d")

points = ax.scatter(
    x, y, z,
    c=z,
    cmap="viridis",
    s=18,
    alpha=0.85
)

ax.set_xlabel("x (mm)")
ax.set_ylabel("y (mm)")
ax.set_zlabel("Intensity (a.u.)")
ax.set_title("3D scatter: sampled intensity")

ax.view_init(elev=29, azim=-58)

fig.colorbar(
    points,
    ax=ax,
    shrink=0.65,
    pad=0.10,
    label="Intensity (a.u.)"
)

plt.show()
