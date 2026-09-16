import matplotlib.pyplot as plt
import numpy as np

rng = np.random.default_rng(42)
x = rng.normal(10,2,500)
fig = plt.figure()
plt.hist(x,20, density=True, label="data", color="red", alpha=0.5, edgecolor="black")
plt.show()