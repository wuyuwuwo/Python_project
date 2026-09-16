import numpy as np
import matplotlib.pyplot as plt

# 1. 创建坐标
x = np.linspace(-3, 3, 241)
y = np.linspace(-2.5, 2.5, 201)
X, Y = np.meshgrid(x, y)

# 2. 生成二维高斯光强数据
Z = 100 * np.exp(
    -0.5 * (
        ((X - 0.35) / 0.9)**2
        + ((Y + 0.25) / 0.55)**2
    )
)

# 3. 绘制等高线
fig, ax = plt.subplots(figsize=(6.3, 4.8))

levels = [10, 20, 40, 60, 80]

cs = ax.contour(
    X, Y, Z,
    levels=levels,
    colors="royalblue",
    linewidths=1.5
)

# 4. 标注等高线数值
ax.clabel(cs, inline=True, fmt="%d", fontsize=9)

# 5. 标记高斯中心
ax.plot(0.35, -0.25, "r+", markersize=12)

ax.set_title("Contour lines of a Gaussian spot")
ax.set_xlabel("x (mm)")
ax.set_ylabel("y (mm)")
ax.set_aspect("equal")
ax.grid(alpha=0.15)

plt.tight_layout()
plt.show()
