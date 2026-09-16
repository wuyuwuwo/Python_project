from matplotlib import pyplot as plt
import numpy as np

x = [1,2,3,4,5]
y1 = [10,20,30,40,50]
y2 = [5,10,15,20,25]


plt.plot(
    x,
    y1,
    color='red',
    linestyle=':',
    linewidth=2,
    marker='o',
    markersize=5,
    markerfacecolor='black',
    markeredgecolor='black',
    markeredgewidth=2,
    label='y1'
    )
plt.plot(x,y2,label='y2')
plt.legend()
plt.show()


x = np.linspace(0, 2 * np.pi, 200)

y = np.sin(x)

plt.plot(x, y, color="blue")

plt.show()

"""
练习 4：NumPy 数学函数绘图
使用 np.linspace() 在 -10 到 10 之间生成 200 个点，绘制函数：
y=x^2+2x+1
观察曲线的形状以及最低点的位置。"""
x = np.linspace(-10, 10, 200)
y = x**2 + x * 2 +1
plt.plot(x, y)
plt.title('Title')
plt.xlabel('x')
plt.ylabel('y')
plt.show()