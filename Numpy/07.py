import numpy as np
from numpy.ma.core import clip

a = np.array([10,20,30],dtype=np.int32)
print(a.dtype)
b = a.astype(np.float32)
print(b.dtype)
print(b)


c = np.array([1.9,2.5,-3.8])
print(c.astype(np.int32))
print(np.round(c,1).astype(np.int32))
print(np.rint(c).astype(np.int32))


d = np.array([250,200],dtype=np.uint8)
e = np.array([10,100],dtype=np.uint8)
print(d.astype(np.int32) + e.astype(np.int32))


f = np.array([0,64,128,255],dtype=np.uint8)
print(np.iinfo(np.uint8))
print(np.iinfo(np.int64).min)
print(np.iinfo(np.int64).max)
print(f.astype(np.float64) / 255.0)


g = np.array([-20,50.6,128.2,300],dtype=np.float32)
g,clip(g,0,255)
print(g)
print(np.rint(clip(g,0,255)).astype(np.uint8))