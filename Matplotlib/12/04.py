
import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(42)

# 1. 创建二维物理坐标
x = np.linspace(-3, 3, 221)
y = np.linspace(-2.5, 2.5, 181)
X, Y = np.meshgrid(x, y)

# 2. 生成旋转的椭圆高斯光斑
x0, y0 = 0.38, -0.28
theta = np.deg2rad(20)

dx, dy = X - x0, Y - y0

xr = np.cos(theta)*dx + np.sin(theta)*dy
yr = -np.sin(theta)*dx + np.cos(theta)*dy

ideal = 200 * np.exp(
    -0.5 * ((xr / 0.85)**2 + (yr / 0.54)**2)
)

# 3. 模拟相机背景与随机噪声
background = 12

observed = np.clip(
    ideal + background + rng.normal(0, 2.5, X.shape),
    0, None
)

corrected = np.clip(observed - background, 0, None)

# 4. 阈值灰度重心
weights = np.where(corrected >= 20, corrected, 0)

cx = np.sum(X * weights) / np.sum(weights)
cy = np.sum(Y * weights) / np.sum(weights)

error = np.hypot(cx - x0, cy - y0)

# 5. 提取最接近真实 y0 的水平剖面
row = np.argmin(np.abs(y - y0))

profile = corrected[row, :]
profile_ideal = ideal[row, :]

# 6. 创建复杂布局
fig = plt.figure(figsize=(13, 6.2), layout="constrained")
gs = fig.add_gridspec(2, 2, width_ratios=[1.15, 1])

ax1 = fig.add_subplot(gs[:, 0])
ax2 = fig.add_subplot(gs[0, 1])
ax3 = fig.add_subplot(gs[1, 1], sharex=ax2)

# 7. 左图：光斑热力图与等高线
dx_pixel = x[1] - x[0]
dy_pixel = y[1] - y[0]

extent = [
    x[0] - dx_pixel/2, x[-1] + dx_pixel/2,
    y[0] - dy_pixel/2, y[-1] + dy_pixel/2
]

im = ax1.imshow(
    corrected, origin="lower",
    extent=extent, cmap="inferno",
    vmin=0, vmax=205
)

ax1.contour(
    X, Y, corrected,
    levels=[20, 50, 100, 150],
    colors="cyan"
)

ax1.plot(cx, cy, "go", markerfacecolor="none")
ax1.plot(x0, y0, "c+")
ax1.axhline(y[row], color="white", linestyle="--")

ax1.set_title("2D spot + contours")
ax1.set_xlabel("x (mm)")
ax1.set_ylabel("y (mm)")

fig.colorbar(im, ax=ax1, shrink=0.8)

# 8. 右上：光强剖面
ax2.plot(x, profile_ideal, label="Ideal")
ax2.plot(x, profile, label="Measured", alpha=0.8)

ax2.set_title("Horizontal intensity profile")
ax2.set_ylabel("Intensity (a.u.)")
ax2.legend()
ax2.grid(alpha=0.2)

# 局部放大
axins = ax2.inset_axes([0.08, 0.52, 0.37, 0.40])
axins.plot(x, profile_ideal)
axins.plot(x, profile)

axins.set_xlim(0.12, 0.64)
axins.set_ylim(160, 208)

ax2.indicate_inset_zoom(axins, edgecolor="gray")

# 9. 右下：对数强度图
# floor 仅用于绘图显示，不能用于质心计算
floor = 0.5

ax3.semilogy(
    x, np.maximum(profile, floor),
    label="Measured"
)
ax3.semilogy(
    x, np.maximum(profile_ideal, floor),
    "--", label="Ideal"
)

ax3.set_title("Semilogy: weak signal region")
ax3.set_xlabel("Position x (mm)")
ax3.set_ylabel("Intensity (log)")
ax3.grid(True, which="both", alpha=0.2)
ax3.legend()

# 10. 输出中心坐标及误差
print(f"True center: ({x0:.4f}, {y0:.4f}) mm")
print(f"Estimated: ({cx:.4f}, {cy:.4f}) mm")
print(f"Error: {error:.5f} mm")

plt.show()
