import matplotlib.pyplot as plt
import numpy as np

x=np.logspace(-2,2,300)
y=x**(-2)
fig, ax = plt.subplots()
ax.loglog(x,y)
plt.show()