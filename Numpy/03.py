import numpy as np


a= np.array([[10,20,30],[40,50,60]])
print(a.shape)
print(a.ndim)
print(a.size)


b = np.arange(2,21,2)
print(b)


c = np.linspace(0,10,5,endpoint=False)
print(c)


d = np.linspace(-3,3,7)
print(d ** 2)
print(d.shape)
