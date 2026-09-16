import matplotlib.pyplot as plt
import numpy as np

data = np.array([1,2,2,3,4,5,8,20])
plt.figure()
plt.boxplot(data)
plt.show()
q1 = np.percentile(data,25)
q3 = np.percentile(data,75)
iqr = q3 - q1
x = q1 - iqr * 1.5
y = q3 + iqr * 1.5
print(x,y)
result = data[(data < x) | (data > y)]
print(result)
