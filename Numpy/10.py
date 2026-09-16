import numpy as np


a = np.array([[1,2,3],
              [4,5,6],
              [7,8,9]])
print(a[1,1])
print(a[2,0])
print(a[2,2])


b = np.arange(12).reshape(3,4)
print(b)
print(b[1,:])
print(b[:,2])
print(b[:,:2])


c = np.arange(16).reshape(4,4)
print(c)
print(c[1:3,1:3])


d = np.arange(24).reshape(2,4,3)
print(d)
print(d[1,-1,:])
print(d[:,1,2])