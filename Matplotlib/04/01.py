import matplotlib.pyplot as plt
import numpy as np

x = np.arange(0, 10, 0.1)
y = [
    ('sin', np.sin(x)),
    ('cos', np.cos(x)),
    ('x^2', x ** 2),
    ('x^3', x ** 3)
]

fig, axs = plt.subplots(2,2)
for ax, (name, i) in zip(axs.flat, y):
    ax.plot(x, i)
    ax.set(xlabel='x', ylabel='y', title=name)
fig.tight_layout()
plt.show()
