import matplotlib.pyplot as plt
import numpy as np

x = np.arange(0, 10, 0.1)
y = x ** 2
fig, ax = plt.subplots()
ax.set_xlim(0, 10)
ax.set_ylim(0, 120)
ax.set_xticks(np.arange(0, 10, 2))
ax.set_yticks(np.arange(0, 120, 20))
ax.plot(x, y)
plt.show()