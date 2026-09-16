import matplotlib.pyplot as plt
import numpy as np

x = np.arange(0, 10, 0.1)
y = np.sin(x)

fig, ax = plt.subplots(figsize=(8,5))
ax.plot(x, y)
fig.savefig('test1.png', dpi=100)
fig.savefig('test2.png', dpi=300)
fig.savefig('test3.png', dpi=600)