import matplotlib.pyplot as plt
import numpy as np

data = np.array([[1,2,3,4,5],
                 [6,7,8,9,10],
                 [11,12,13,14,15],
                 [16,17,18,19,20],
                 [21,22,23,24,25]])
fig, ax = plt.subplots()
im = ax.imshow(data, cmap='viridis', interpolation='nearest', origin='lower')
fig.colorbar(im, ax= ax, aspect=5)
plt.show()