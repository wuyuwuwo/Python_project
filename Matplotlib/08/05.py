"""
练习1：绘制误差棒图
给定 x=[1,2,3,4,5]、y=[2,3,2.5,4,4.5]、
误差长度=[0.2,0.4,0.3,0.5,0.4]，绘制蓝色圆点折线图，并设置红色误差棒和 capsize=5。
提示：使用 yerr、fmt、ecolor、capsize 参数。
"""

import matplotlib.pyplot as plt


x=[1,2,3,4,5]
y=[2,3,2.5,4,4.5]
err=[0.2,0.4,0.3,0.5,0.4]

fig = plt.figure()
plt.errorbar(x, y, yerr=err, fmt="-o", capsize=5, ecolor="red", color="blue")
plt.show()