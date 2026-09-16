import time
import numpy as np
import matplotlib.pyplot as plt

# 创建一维光强剖面
start_time = time.time()
x = np.linspace(-3, 3, 601)

intensity = 160 * np.exp(
    -0.5 * ((x - 0.35) / 0.65)**2
)

# 沿 x 方向计算累积百分比
cumulative = (
    100 * np.cumsum(intensity) / np.sum(intensity)
)
numpy_time = time.time()
fig, ax1 = plt.subplots(figsize=(8, 4.4))

# 左侧 y 轴：光强
line1, = ax1.plot(
    x, intensity,
    color="tab:blue",
    label="Intensity"
)

ax1.set_xlabel("Position x (mm)")
ax1.set_ylabel("Intensity (a.u.)", color="tab:blue")
ax1.tick_params(axis="y", labelcolor="tab:blue")
ax1.grid(alpha=0.25)

# 创建右侧 y 轴
ax2 = ax1.twinx()

line2, = ax2.plot(
    x, cumulative,
    color="tab:orange",
    label="Cumulative intensity (%)"
)

ax2.set_ylabel(
    "Cumulative intensity (%)",
    color="tab:orange"
)
ax2.tick_params(axis="y", labelcolor="tab:orange")
ax2.set_ylim(0, 105)

# 合并两个坐标轴的图例
ax1.legend(
    [line1, line2],
    [line1.get_label(), line2.get_label()],
    loc="upper left"
)

plt.tight_layout()
plt.show()
end_time = time.time()
print(end_time - start_time)
print(numpy_time - start_time)