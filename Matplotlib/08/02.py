import numpy as np
from matplotlib import pyplot as plt

x = np.linspace(0, 6, 150)

mean = 0.25 + 0.06 * x + 0.03 * np.sin(2 * x)
spread = 0.06 + 0.01 * x

lower = mean - spread
upper = mean + spread

plt.figure(figsize=(8, 5))

plt.plot(x, mean, color="blue", label="Mean")

plt.fill_between(
    x,
    lower,
    upper,
    color="blue",
    alpha=0.2,
    label="Uncertainty Band"
)

plt.xlabel("Noise Level")
plt.ylabel("Error (pixel)")
plt.title("Shaded Uncertainty Band")
plt.legend()
plt.grid(True, alpha=0.3)
plt.show()