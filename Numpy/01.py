import numpy as np


a = np.array([5,10,15,20,25])
print(a)
print(type(a))


b = np.array([2,4,6,8,10])
print(b * 3)
print(b + 5)


c = np.array([60,70,80,90,100])
print("总和:",np.sum(c),"平均值:",np.mean(c),"最大值:",np.max(c),"最小值:",np.min(c))


d = np.array([[10,20,30],[40,50,60]])
print(d * 2)
print(np.mean(d))




