import pandas as pd

"""
练习1：创建 Series（基础）
创建以下 Series：
姓名	工资
张三	8000
李四	9500
王五	7000
赵六	11000
要求：
1. 使用字典创建 Series。
2. 设置名称为 员工工资。
3. 输出索引、数据类型、形状和元素数量。
4. 使用 loc 获取李四的工资。
"""
a = pd.Series([8000,9500,7000,11000],index=["张三","李四","王五","赵六"],name="工资")
print(a.index)
print(a.dtype)
print(a.shape)
print(a.size)
print(a.loc['李四'])

"""
练习2：创建 DataFrame（基础）
使用以下数据：
data = {
    "商品": ["鼠标", "键盘", "显示器"],
    "价格": [59, 129, 899],
    "库存": [100, 50, 20]
}
要求：
1. 创建 DataFrame。
2. 输出 shape、size、ndim。
3. 输出所有列名。
4. 提取价格列，并判断其类型是否为 Series。
"""
data = {
    "商品": ["鼠标", "键盘", "显示器"],
    "价格": [59, 129, 899],
    "库存": [100, 50, 20]
}
df = pd.DataFrame(data)
print(df.shape)
print(df.size)
print(df.ndim)
print(df.columns)
print(df["价格"])
print(isinstance(df,pd.DataFrame))
print(isinstance(df,pd.Series))

"""
练习3：数据结构转换（进阶）
import numpy as np

arr = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])
要求：
1. 将数组转换成 DataFrame。
2. 设置列名为 A、B、C。
3. 提取 B 列转换成 Series。
4. 将 Series 转换回 DataFrame。
5. 将 DataFrame 转换回 NumPy 数组。
"""
import numpy as np
arr = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])

x = pd.DataFrame(arr,columns=['A','B','C'])
print(x)
b = x["B"]
print(b)
print(isinstance(b,pd.Series))
c = b.to_frame()
print(c)
print(isinstance(c,pd.DataFrame))
d = c.to_numpy()
print(d)
print(isinstance(d,np.ndarray))
print(x)

