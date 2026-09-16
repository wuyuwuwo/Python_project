import numpy as np
import matplotlib.pyplot as plt

"""
一组图像检测结果如下：
counts = [50, 25, 15, 10]
绘制饼图，保留一位小数，并让第一个扇区向外突出。
"""
counts = [50, 25, 15, 10]
names = ["A", "B", "C", "D"]

plt.figure(figsize=(8, 8))
plt.pie(counts, labels=names,autopct="%1.1f%%", explode=(0.1, 0, 0, 0),)
plt.show()