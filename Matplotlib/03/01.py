import numpy as np
import matplotlib.pyplot as plt

# 1. 中文字体设置
plt.rcParams["font.sans-serif"] = ["Microsoft YaHei"]
plt.rcParams["axes.unicode_minus"] = False

# 2. 准备数据
x = np.arange(1, 11)

y1 = np.array([12, 15, 14, 18, 20, 19, 23, 25, 24, 28])
y2 = np.array([10, 12, 13, 15, 17, 18, 20, 21, 23, 25])

# 3. 创建画布
fig, ax = plt.subplots(figsize=(10, 6))

# 4. 绘制两组数据
ax.plot(
    x, y1,
    color="blue",
    linestyle="-",
    linewidth=2,
    marker="o",
    markersize=6,
    label="算法 A"
)

ax.plot(
    x, y2,
    color="red",
    linestyle="--",
    linewidth=2,
    marker="s",
    markersize=6,
    label="算法 B"
)

# 5. 设置标题和标签
ax.set_title("两种算法实验结果对比", fontsize=16)
ax.set_xlabel("实验次数", fontsize=12)
ax.set_ylabel("测量结果", fontsize=12)

# 6. 设置坐标范围和刻度
ax.set_xlim(1, 10)
ax.set_ylim(0, 35)
ax.set_xticks(np.arange(1, 11))
ax.set_yticks(np.arange(0, 36, 5))

# 7. 设置网格和图例
ax.grid(
    True,
    linestyle="--",
    linewidth=0.5,
    alpha=0.5
)

ax.legend(loc="upper left", fontsize=11, frameon=False, ncol=2)

# 8. 调整布局
fig.tight_layout()

# 9. 显示
plt.show()