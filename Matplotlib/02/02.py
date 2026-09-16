import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0, 10, 100)

fig, axs = plt.subplots(2, 2, figsize=(10, 7))

for i, ax in enumerate(axs.flat):
    y = np.sin((i + 1) * x)

    ax.plot(x, y)
    ax.set_title(f"Frequency {i + 1}")
    ax.grid(True)

plt.tight_layout()
plt.show()

