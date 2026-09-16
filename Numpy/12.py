import numpy as np


a = np.array([10,20,30,40,50,60])
print(a[[5,1,3,1]])


#创建 a = np.arange(12).reshape(3,4)，使用行索引 [0,1,2] 和列索引 [3,1,0] 提取元素。
b = np.arange(12).reshape(3,4)
print(b[[0,1,2],[3,1,0]])


#创建 a = np.arange(12).reshape(3,4)，使用行索引  和列索引  提取结果
c = np.arange(12).reshape(3,4)
x = [[0],[2]]
y = [[1,3]]
m, n = np.broadcast_arrays(x, y)
print(m)
print(n)
print(c[m,n])
print(c[[[[0, 0],[2, 2]]],[[1,3],[1, 3]]])


#给定 a = np.arange(20).reshape(4,5)，提取第0、3行与第1、4列的交叉区域。
d = np.arange(20).reshape(4,5)
print(d[np.ix_([0,3],[1,4])])


#创建长度为5的零数组，索引 [1,1,2,2,2,4] 每出现一次，对相应位置加1。
e = np.zeros((5,))
np.add.at(e,[1,1,2,2,2,4],1)
print(e)


#给定 image = [[10,150,30],[200,50,180],[40,90,220]]，提取灰度值大于100的所有像素坐标和值。
image = [[10,150,30],[200,50,180],[40,90,220]]
img = np.array(image)
o,p = np.where(img > 100)
print(o)
print(p)
print(img[o,p])