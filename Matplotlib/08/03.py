import matplotlib.pyplot as plt
import numpy as np

x = [0, 1, 2, 3, 4]
y = [1, 3, 2, 4, 3]

fig, axes = plt.subplots(1, 3, figsize=(12, 4))

for ax, mode in zip(axes, ["pre", "post", "mid"]):
    ax.step(x, y, where=mode)
    ax.scatter(x, y, color="red")
    ax.set_title(f"where = {mode}")
    ax.grid(True)

plt.tight_layout()
plt.show()