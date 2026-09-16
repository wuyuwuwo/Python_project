import numpy as np
import matplotlib.pyplot as plt

# 创建二维矩阵
data = np.array([
    [0, 1, 2],
    [3, 4, 5],
    [6, 7, 8]
])

fig, ax = plt.subplots(figsize=(5, 4))

# 显示二维矩阵
im = ax.imshow(
    data,
    cmap="viridis",
    interpolation="nearest"
)

# 在每个像素中显示数字
for row in range(data.shape[0]):
    for col in range(data.shape[1]):
        ax.text(
            col, row, str(data[row, col]),
            ha="center",
            va="center",
            color="white" if data[row, col] < 5 else "black"
        )

ax.set_xticks(range(3))
ax.set_yticks(range(3))
ax.set_title("2D Matrix with imshow")

fig.colorbar(im, ax=ax)

plt.tight_layout()
plt.show()