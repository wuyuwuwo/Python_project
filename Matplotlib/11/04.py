
import numpy as np
import matplotlib.pyplot as plt

# 1. 创建物理坐标
x = np.linspace(-3, 3, 121)
y = np.linspace(-2.6, 2.6, 105)

X, Y = np.meshgrid(x, y)

# 2. 光斑参数
x0, y0 = 0.35, -0.25
sigma_x, sigma_y = 0.85, 0.52

# 3. 生成高斯光强
I = 200 * np.exp(
    -0.5 * (
        ((X - x0) / sigma_x)**2
        + ((Y - y0) / sigma_y)**2
    )
)

# 4. 创建三维曲面
fig = plt.figure(figsize=(8, 5.8))
ax = fig.add_subplot(111, projection="3d")

surf = ax.plot_surface(
    X, Y, I,
    cmap="inferno",
    rcount=85,
    ccount=85,
    linewidth=0,
    alpha=0.98
)

# 5. 将等强度线投影到曲面下方
ax.contour(
    X, Y, I,
    levels=[20, 50, 100, 150],
    zdir="z",
    offset=-65,
    colors="deepskyblue",
    linewidths=2.0
)

# 6. 设置坐标与视角
ax.set_xlabel("x (mm)")
ax.set_ylabel("y (mm)")
ax.set_zlabel("Intensity (a.u.)")
ax.set_title("Elliptical Gaussian laser spot")

ax.set_zlim(-65, 215)
ax.view_init(elev=26, azim=-58)

fig.colorbar(
    surf,
    ax=ax,
    shrink=0.58,
    pad=0.1,
    label="Intensity (a.u.)"
)

plt.show()
