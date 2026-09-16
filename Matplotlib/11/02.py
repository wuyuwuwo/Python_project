
import numpy as np
import matplotlib.pyplot as plt

t = np.linspace(0, 6 * np.pi, 400)

x = np.cos(t)
y = np.sin(t)
z = t / (2 * np.pi)

fig = plt.figure(figsize=(6.5, 5.3))
ax = fig.add_subplot(111, projection="3d")

ax.plot(
    x, y, z,
    color="darkorange",
    linewidth=2.5,
    label="Helix"
)

ax.scatter(
    [x[0]], [y[0]], [z[0]],
    c="green", s=65, label="Start"
)

ax.scatter(
    [x[-1]], [y[-1]], [z[-1]],
    c="red", s=65, label="End"
)

ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.set_zlabel("Z")
ax.set_title("3D parametric curve")

ax.legend(loc="upper left")
ax.view_init(elev=24, azim=-55)

plt.tight_layout()
plt.show()
