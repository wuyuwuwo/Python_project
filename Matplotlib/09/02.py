import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(-2, 2, 100)
y = np.linspace(-2, 2, 100)

# 生成网格
X, Y = np.meshgrid(x, y)

# 计算每个网格点的 z 值（利用了 NumPy 的向量化运算）
Z = X**2 + Y**2

# 绘制等高线图
plt.figure(figsize=(5, 4))
plt.contourf(X, Y, Z, cmap="viridis")
plt.colorbar()
plt.title("Z = X^2 + Y^2")
plt.show()