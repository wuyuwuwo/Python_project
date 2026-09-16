import matplotlib.pyplot as plt
import numpy as np

x = np.arange(1, 8)
y = [2, 3, 5, 4, 7, 6, 8]
print(np.corrcoef(x, y)[0,1])

quality = [20, 30, 45, 60, 70, 85, 100]

plt.figure(figsize=(7, 4))

sc = plt.scatter(
    x, y,
    c=quality,
    cmap="viridis",
    s=y
)

plt.colorbar(sc, label="Quality")

plt.xlabel("X")
plt.ylabel("Y")
plt.title("Color Mapping")
plt.show()