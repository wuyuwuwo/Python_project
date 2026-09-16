import matplotlib.pyplot as plt
import numpy as np

noise = np.array([1, 2, 3, 4, 5])

mean_error = np.array([0.18, 0.25, 0.31, 0.44, 0.50])
error = np.array([0.04, 0.05, 0.06, 0.08, 0.09])


yerr = np.array([0.04, 0.05, 0.06, 0.08, 0.09])
xerr = np.array([0.08, 0.1, 0.12, 0.16, 0.18])
x = np.array([xerr, yerr])
y = np.array([[0.04, 0.05, 0.06, 0.08, 0.09],[0.08, 0.1, 0.12, 0.16, 0.18]])
plt.figure(figsize=(8, 5))

plt.errorbar(
    noise,
    mean_error,
    yerr=y,
    xerr=error,
    fmt="o-",
    capsize=5,
    color="royalblue",
    ecolor="tomato"
)

plt.xlabel("Noise Level")
plt.ylabel("Error (pixel)")
plt.title("Centroid Error Bar Plot")
plt.grid(True, alpha=0.3)

plt.show()