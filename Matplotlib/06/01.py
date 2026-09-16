import numpy as np
import matplotlib.pyplot as plt

methods = ["Gray", "Threshold", "Gaussian", "Subpixel"]

# 模拟处理耗时
times = [2.5, 3.2, 8.4, 5.1]

# 模拟调用次数
counts = [40, 30, 20, 10]

fig, axes = plt.subplots(1, 2, figsize=(12, 5))

# 左侧柱状图
bars = axes[0].bar(
    methods,
    times,
    color="cornflowerblue",
    edgecolor="black"
)

axes[0].bar_label(bars, fmt="%.1f", padding=3)
axes[0].set_title("Processing Time")
axes[0].set_ylabel("Time (ms)")
axes[0].set_ylim(0, 10)

# 右侧饼图
axes[1].pie(
    counts,
    labels=methods,
    autopct="%1.1f%%",
    startangle=90
)

axes[1].set_title("Usage Distribution")

plt.tight_layout()
plt.show()