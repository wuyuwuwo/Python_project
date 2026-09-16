
import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(8)

x = np.linspace(-3, 3, 601)

ideal = 200 * np.exp(
    -0.5 * ((x - 0.28) / 0.58)**2
)

measured = ideal + rng.normal(0, 3, x.size)

fig, ax = plt.subplots(figsize=(8.5, 5))

# 主图
ax.plot(x, ideal, label="Ideal")
ax.plot(x, measured, label="Noisy", alpha=0.8)
ax.set_xlabel("Position x (mm)")
ax.set_ylabel("Intensity (a.u.)")
ax.legend()
ax.grid(alpha=0.2)

# 插入局部放大图
axins = ax.inset_axes([0.10, 0.52, 0.38, 0.40])

# 在小图中重复绘制曲线
axins.plot(x, ideal)
axins.plot(x, measured, alpha=0.8)

# 设置放大范围
axins.set_xlim(0.08, 0.58)
axins.set_ylim(177, 211)

# 标记局部放大区域
ax.indicate_inset_zoom(
    axins,
    edgecolor="gray"
)

plt.tight_layout()
plt.show()
