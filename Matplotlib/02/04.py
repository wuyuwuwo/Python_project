import matplotlib.pyplot as plt
import numpy as np

plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False
x = np.linspace(0,10,100)
function = [
    (1, np.sin(x)),
    (2, np.sin(x * 2)),
    (3, np.sin(x * 3)),
    (4, np.sin(x * 4)),
]

fig, axs = plt.subplots(2,2,sharex=True,sharey=True,figsize=(20,10))
fig.suptitle("Frequency Plot")
for ax, (i, func) in zip(axs.flat, function):
    ax.plot(x,func)
    ax.set_title('所有')
    ax.grid()


plt.show()
