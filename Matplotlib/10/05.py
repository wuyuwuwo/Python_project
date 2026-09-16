import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(-20, 20, 100)
y = np.linspace(-20, 20, 100)
X, Y = np.meshgrid(x, y)
z = X ** 2 + Y ** 2
fig, ax = plt.subplots(figsize=(8, 8))
cs = ax.contour(
    X, Y, z,
    levels=[0,15,30,45,60,75,90],
    cmap='inferno',)
ax.contourf(
    X, Y, z,
    levels=[0,15,30,45,60,75,90],
    cmap='inferno',)
ax.clabel(
    cs,
    fmt='%1.1f',
    colors='k'
    )
plt.show()