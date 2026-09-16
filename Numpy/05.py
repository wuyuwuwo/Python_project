import numpy as np


a = np.zeros((3,4,5))
print(a.shape)
print(a.ndim)
print(a.size)


b = np.array([10,20,30,40])
print(b)
c = np.expand_dims(b,0)
print(c)
d = np.expand_dims(b,axis=1)
print(d)


e = np.ones((2,3))
print(e)
f = e[np.newaxis,:,:]
print(f)
g = e[:,np.newaxis,:]
print(g)
h = e[:,:,np.newaxis]
print(h)
i = np.squeeze(f,0)
print(i)
j = np.squeeze(g,1)
print(j)
k = np.squeeze(h,2)
print(k)


x = np.zeros((100,200),dtype=np.uint8)
y = x[:,:,np.newaxis]
print(y.shape)



