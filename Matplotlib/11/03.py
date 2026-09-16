
import numpy as np
import matplotlib.pyplot as plt

# 1. 创建二维网格
x = np.linspace(-5, 5, 91)
y = np.linspace(-5, 5, 91)

X, Y = np.meshgrid(x, y)

# 2. 计算曲面数值
R = np.sqrt(X**2 + Y**2)
Z = np.sin(R)

print("X, Y, Z:", X.shape, Y.shape, Z.shape)

# 3. 创建三维图
fig = plt.figure(figsize=(7, 5.4))
ax = fig.add_subplot(111, projection="3d")

# 4. 绘制三维曲面
surf = ax.plot_surface(
    X, Y, Z,
    cmap="coolwarm",
    rcount=91,
    ccount=91,
    linewidth=0,
    antialiased=True
)

# 5. 设置标题和坐标轴
ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.set_zlabel("Z")
ax.set_title("3D surface: sin(radius)")

ax.view_init(elev=34, azim=-55)

# 6. 添加颜色条
fig.colorbar(
    surf,
    ax=ax,
    shrink=0.62,
    pad=0.12,
    label="Z"
)

plt.show()
