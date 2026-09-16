import numpy as np
import matplotlib.pyplot as plt

# 1. 模拟两种算法的误差
rng = np.random.default_rng(42)

gray = np.abs(
    rng.normal(0.23, 0.075, 300)
)

threshold = np.abs(
    rng.normal(0.16, 0.045, 300)
)

# 加入较大的误差值
gray = np.concatenate([gray, [0.65, 0.75, 0.90]])
threshold = np.concatenate([threshold, [0.38, 0.45, 0.51]])

# 2. 绘图
fig, axes = plt.subplots(1, 2, figsize=(12, 5))

# 左侧：直方图
bins = np.linspace(0, 0.95, 24)

axes[0].hist(
    gray,
    bins=bins,
    alpha=0.6,
    label="Gray",
    edgecolor="black"
)

axes[0].hist(
    threshold,
    bins=bins,
    alpha=0.6,
    label="Threshold",
    edgecolor="black"
)

axes[0].set_title("Error Histogram")
axes[0].set_xlabel("Error (pixel)")
axes[0].set_ylabel("Frequency")
axes[0].legend()

# 右侧：箱线图
axes[1].boxplot(
    [gray, threshold],
    patch_artist=True,
    showmeans=True
)

axes[1].set_xticks([1, 2])
axes[1].set_xticklabels(["Gray", "Threshold"])

axes[1].set_title("Error Box Plot")
axes[1].set_ylabel("Error (pixel)")
axes[1].grid(axis="y", alpha=0.3)

plt.tight_layout()
plt.show()

# 3. 统计分析
def count_outliers(data):
    q1, q3 = np.percentile(data, [25, 75])
    iqr = q3 - q1
    lower = q1 - 1.5 * iqr
    upper = q3 + 1.5 * iqr
    return np.sum((data < lower) | (data > upper))

for name, data in [
    ("Gray", gray),
    ("Threshold", threshold)
]:
    print(
        f"{name}: "
        f"mean={np.mean(data):.4f}, "
        f"median={np.median(data):.4f}, "
        f"std={np.std(data):.4f}, "
        f"outliers={count_outliers(data)}"
    )