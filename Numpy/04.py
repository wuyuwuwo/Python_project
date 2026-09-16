import numpy as np

a = np.zeros((4,5),dtype=np.int32)
print(a)
print(a.shape)
print(a.size)


b = np.ones((3,3))
print(b)
print(b * 8)


c = np.eye(4)
print(c)
d = np.eye(4,k=1)
print(d)


e = np.full((2,4),3.5,dtype=np.float64)
print(e)


f = np.zeros((5,5),dtype=np.uint8)
f[2,2] = 255
print(f)

