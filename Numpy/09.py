import numpy as np


a = np.array([10,20,30,40,50,60])
print(a[0])
print(a[3])
print(a[-1])


b = np.arange(10)
print(b[2:7])


c = np.linspace(10,70,7)
print(c[::-2])


d = np.arange(1,7)
d[1:4] = 0
print(d)


f = np.array([10,20,30,40,50,60])
g = np.array(f).copy()
x = f[:]
f[1] = 10
print(f)
print(g)
print(np.shares_memory(f,g))
print(np.shares_memory(f,x))


e = np.arange(8,dtype=np.int32)
print(e)
print(e.strides)
print(e[::2])
print(e[::2].strides)
print(e[::-1])
print(e[::-1].strides)


