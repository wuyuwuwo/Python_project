import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0,10,100)
y = np.linspace(0,10,100)
fig, ax = plt.subplots(1,3)
ax[0].plot(x,y)
plt.tight_layout()
plt.show()