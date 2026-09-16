
import numpy as np
import matplotlib.pyplot as plt

fig, axes = plt.subplots(
    1, 3,
    figsize=(12, 3.8),
    constrained_layout=True
)

# 1. semilogx：x 轴为对数
x1 = np.logspace(-2, 2, 400)
y1 = 1 / (1 + x1)

axes[0].semilogx(x1, y1, color="tab:blue")
axes[0].set_title("semilogx(): log x")

# 2. semilogy：y 轴为对数
x2 = np.linspace(0, 8, 400)
y2 = np.exp(-x2)

axes[1].semilogy(x2, y2, color="tab:orange")
axes[1].set_title("semilogy(): log y")

# 3. loglog：x、y 都为对数
x3 = np.logspace(-1, 2, 400)
y3 = x3**(-1.5)

axes[2].loglog(x3, y3, color="tab:green")
axes[2].set_title("loglog(): log x and y")

for ax in axes:
    ax.grid(True, which="both", alpha=0.25)

plt.show()
