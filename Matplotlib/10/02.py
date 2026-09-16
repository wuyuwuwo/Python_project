
import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(42)

# 1. 创建物理坐标
x = np.linspace(-3.0, 3.0, 241)
y = np.linspace(-2.4, 2.4, 193)
X, Y = np.meshgrid(x, y)

# 2. 生成旋转椭圆光斑
x_true, y_true = 0.42, -0.30
angle = np.deg2rad(25)

dx = X - x_true
dy = Y - y_true

xr = np.cos(angle) * dx + np.sin(angle) * dy
yr = -np.sin(angle) * dx + np.cos(angle) * dy

ideal = 200 * np.exp(
    -0.5 * (
        (xr / 0.95)**2
        + (yr / 0.55)**2
    )
)

# 3. 加入背景光和噪声
background = 12
noise = rng.normal(0, 3, X.shape)

observed = np.clip(
    ideal + background + noise,
    0, None
)

corrected = np.clip(
    observed - background,
    0, None
)

# 4. 阈值灰度重心估计
weights = np.where(
    corrected >= 20,
    corrected,
    0
)

x_est = np.sum(weights * X) / np.sum(weights)
y_est = np.sum(weights * Y) / np.sum(weights)

error = np.hypot(
    x_est - x_true,
    y_est - y_true
)

# 5. 绘图
fig, axes = plt.subplots(
    1, 2,
    figsize=(12, 4.6),
    constrained_layout=True
)

# 原始图像的物理边界
extent = [
    x[0] - (x[1] - x[0]) / 2,
    x[-1] + (x[1] - x[0]) / 2,
    y[0] - (y[1] - y[0]) / 2,
    y[-1] + (y[1] - y[0]) / 2
]

line_levels = [20, 50, 100, 150]

# 左图：原始图像 + 等高线
im = axes[0].imshow(
    observed,
    cmap="gray",
    origin="lower",
    extent=extent
)

cs = axes[0].contour(
    X, Y, corrected,
    levels=line_levels,
    colors="cyan",
    linewidths=1.1
)

axes[0].clabel(cs, inline=True, fmt="%d")
axes[0].set_title("Raw image + intensity contours")
fig.colorbar(im, ax=axes[0])

# 右图：填充等高线 + 中心位置
cf = axes[1].contourf(
    X, Y, corrected,
    levels=np.linspace(0, 220, 23),
    cmap="inferno"
)

axes[1].contour(
    X, Y, corrected,
    levels=line_levels,
    colors="white",
    linewidths=0.6
)

axes[1].plot(
    x_true, y_true, "c+",
    markersize=11,
    label="True center"
)

axes[1].plot(
    x_est, y_est, "go",
    markersize=5,
    markerfacecolor="none",
    label="Estimated center"
)

axes[1].set_title("Filled contours + spot center")
axes[1].legend()
fig.colorbar(cf, ax=axes[1])

for ax in axes:
    ax.set_xlabel("x (mm)")
    ax.set_ylabel("y (mm)")
    ax.set_aspect("equal")

print(f"True center     : ({x_true:.4f}, {y_true:.4f}) mm")
print(f"Estimated center: ({x_est:.4f}, {y_est:.4f}) mm")
print(f"Position error  : {error:.5f} mm")

plt.show()
