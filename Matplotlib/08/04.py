import matplotlib.pyplot as plt
import numpy as np

x = np.arange(0, 7)
y = np.array([1, 1, 2, 2, 3, 3, 3])

plt.figure(figsize=(8, 4))

plt.step(x, y, where="pre", color="blue")

plt.fill_between(
    x,
    y,
    0,
    step="pre",
    alpha=0.25,
    color="blue"
)

plt.xlabel("Time")
plt.ylabel("Level")
plt.title("Step Area Plot")
plt.show()