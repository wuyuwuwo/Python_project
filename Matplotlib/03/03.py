import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0, 10, 100)
y1 = np.sin(x)
y2 = np.cos(x)
fig, ax = plt.subplots()
ax.plot(x, y1, linestyle='-', linewidth=2, color='b', label='sin')
ax.plot(x, y2, linestyle='--', linewidth=2, color='red', label='cos')
ax.legend(loc='upper right')
plt.show()