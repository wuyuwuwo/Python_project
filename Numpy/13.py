import numpy as np

a = np.array([10,20,30,40])
row = a.reshape(1,-1)
col = a.reshape(-1,1)
print(row)
print(col)


