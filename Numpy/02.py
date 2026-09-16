import numpy as np

a = np.array([5,10,15,20,25],dtype = np.int32)
print(a.ndim)
print(a.shape)
print(a.size)
print(a.dtype)


b = np.array([[1,2],
              [3,4],
              [5,6],])
print(b.itemsize)
print(b.nbytes)
b[0,1] = 99
print(b)