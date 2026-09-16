import matplotlib.pyplot as plt
import numpy as np

rng = np.random.default_rng(1)
x = rng.normal(5,0.5,100)
y = rng.normal(5,1,100)
z = rng.normal(5,2,100)


fig = plt.figure()
plt.boxplot([x,y,z])
plt.show()
