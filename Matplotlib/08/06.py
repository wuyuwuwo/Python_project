"""
练习3：绘制阶梯图
有 5 个时间点，设备状态分别为 [0,0,1,1,2]。绘制 where='post' 的阶梯图，同时对阶梯下方区域进行填充。
"""

import numpy as np
import matplotlib.pyplot as plt

y = [0,0,1,1,2]
x = np.arange(len(y))
fig = plt.figure()
plt.step(x, y, where="post")
plt.fill_between(x, y, 0, step="post")
plt.show()
