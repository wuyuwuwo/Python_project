import numpy as np


#创建a=np.arange(6)，使用view()和copy()创建b、c，检查base属性
a = np.arange(6)
b = a.view()
c = a.copy()
print(a.base)
print(b.base)
print(c.base)


#创建0～9的一维数组，分别使用a[2:6]和a[[2,3,4,5]]获取数据，判断是否共享内存。
d = np.arange(10)
print(np.shares_memory(d,d[2:6]))
print(np.shares_memory(d,b[[2,3,4,5]]))


#创建4×4灰度图像，复制后将所有小于8的像素设为0，验证原图未改变。
e = np.arange(16).reshape(4,4)
f= e.copy()
f[f < 8] = 0
print(e)
print(f)