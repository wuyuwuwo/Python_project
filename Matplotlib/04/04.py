import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0, 10, 100)
y = np.sin(x)
fig, ax = plt.subplots()
ax.plot(x, y, label='sin(x)')
ax.set(xlabel='x', ylabel='y', title='sin')
ax.grid()
ax.legend()
fig.savefig('sin.png')
fig.savefig('sin.svg')
fig.savefig('sin.pdf')