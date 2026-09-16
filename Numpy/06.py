import numpy as np


a = np.zeros((3,4),dtype=np.int32)
print(a)
print(a.ndim)
print(a.shape)
print(a.size)
print(a.dtype)
print(a.itemsize)
print(a.nbytes)
print(a.strides)


b = np.arange(6000,dtype=np.float64).reshape(10,20,30)
print(b.size)
print(b.nbytes)
print(b.strides)


c= np.ones((3,5),dtype=np.int32,order='C')
print(c.strides)


d = np.ones((2,3),dtype=np.int32,order='C')
e = np.ones((2,3),dtype=np.int32,order='F')
print(d.strides)
print(e.strides)
print(e.flags.c_contiguous)
print(e.flags.f_contiguous)


f = np.zeros((512,512),dtype=np.uint8)
print(f)
print(f.nbytes)
g = f.astype(np.float64)
print(g)
print(g.nbytes)
print(g.flags.c_contiguous)
print(g.flags.f_contiguous)
