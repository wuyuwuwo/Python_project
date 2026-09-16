import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(-5,5,100)
y = x ** 2
fig, ax = plt.subplots()
fig.suptitle('Quadratic Function')
ax.plot(x, y)
ax.set_xlabel('x')
ax.set_ylabel('y')
ax.set_title('Quadratic Function')
ax.grid()
plt.show()