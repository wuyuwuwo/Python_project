import numpy as np
import matplotlib.pyplot as plt


names = ["Program A", "Program B"]

load = np.array([2, 3])
compute = np.array([5, 4])
save = np.array([1, 2])

plt.bar(names, load, label="Load")
plt.bar(names, compute,
        bottom=load, label="Compute")
plt.bar(names, save,
        bottom=load+compute, label="Save")

plt.legend()
plt.show()