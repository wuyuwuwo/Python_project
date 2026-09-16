import matplotlib
import pandas as pd
from matplotlib import pyplot as plt

matplotlib.rcParams['font.sans-serif'] = ['SimHei']
matplotlib.rcParams['axes.unicode_minus'] = False
data = pd.read_csv('laser_measurements_matplotlib16.csv')
data.plot(kind='line',x='采集时间',y='峰值强度')
plt.show()