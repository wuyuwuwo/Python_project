import matplotlib.pyplot as plt

plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False

x = [1, 2, 3, 4, 5]
y = [15, 18, 16, 22, 25]
fig, ax = plt.subplots()
ax.plot(x, y, color='g', linestyle='--', linewidth=2, marker='o')
ax.set(xlabel='实验次数', ylabel='测试值', title='实验测量结果')
ax.grid()
plt.show()
