import numpy as np


#创建a=[[1,2],[3,4]]和b=[[5,6],[7,8]]，分别沿axis=0和axis=1拼接。
a=[[1,2],[3,4]]
b=[[5,6],[7,8]]
print(np.concatenate((a,b),axis=0))
print(np.concatenate((a,b),axis=1))


#创建两个一维数组[1,2,3]和[4,5,6]，分别使用stack(axis=0)与stack(axis=1)。
c = np.array([1,2,3])
d = np.array([4,5,6])
print(np.stack((c,d),axis=0))
print(np.stack((c,d),axis=1))