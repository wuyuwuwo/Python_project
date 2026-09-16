import matplotlib
import matplotlib.pyplot as plt
import numpy as np
matplotlib.use("TkAgg")

x = np.linspace(0, 10, 100)
y = np.linspace(0, 10, 100)
X, Y = np.meshgrid(x, y)
R = np.sqrt(X ** 2 + Y ** 2)
Z = np.cos(R)
fig, ax = plt.subplots(subplot_kw={'projection':'3d'})
surf = ax.plot_surface(
    X, Y, Z,
    cmap="coolwarm",
    rcount=91,
    ccount=91,
    linewidth=0,
    antialiased=True
)
ax.contour(X, Y, Z,zdir="z",offset=-1,cmap="coolwarm")
plt.show()