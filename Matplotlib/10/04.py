import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(-20, 20, 100)
y = np.linspace(-20, 20, 100)
X, Y = np.meshgrid(x, y)
z = X ** 2 + Y ** 2
fig, ax = plt.subplots(figsize=(8, 8))
cs = ax.contour(X, Y, z, levels=[15,30,45,60,75,90])
ax.clabel(cs, inline=1, fontsize=10)
plt.show()