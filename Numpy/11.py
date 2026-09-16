import numpy as np

a = np.array([5,15,25,35,45,55])
print(a[a > 20])


b = np.arange(1,11)
print(b[(b > 3) & (b < 8)])


c = np.array([[10,20,30],[40,50,60],[70,80,90]])
print(c[c > 50])


d = np.array([10,20,30,40,50])
print(d[[4,0,2]])


e = np.arange(9).reshape(3,3)
print(e[[0,1,2],[2,0,1]])


f = np.array([[20,80,150],[60,200,30],[100,255,40]])
f[f <= 100] = 0
print(f)


