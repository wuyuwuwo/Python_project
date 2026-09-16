from unittest.mock import inplace

import pandas as pd
import numpy as np
pd.set_option('display.precision', 2)

df = pd.DataFrame({
    "姓名": ["张三", "李四", "王五", "赵六", "钱七"],
    "年龄": [18, 19, np.nan, 20, 21],
    "Python": [90, np.nan, 95, 78, np.nan],
    "数学": [85, 92, 88, np.nan, 90]
})
print(df)
"""
练习1：缺失值检测
使用本课最初创建的 df：
1. 检测整个 DataFrame 的缺失值。
2. 统计每列缺失值数量。
3. 统计整个 DataFrame 的缺失值总数。
4. 筛选 Python 成绩缺失的学生。
5. 筛选数学成绩不缺失的学生。
"""
print(df.isna())
print(df.isna().sum())
print(df.isnull().sum().sum())
print(df[df['Python'].isna()])
print(df[df['数学'].notna()])

"""
练习2：删除缺失值
1. 删除存在任意缺失值的行。
2. 删除存在任意缺失值的列。
3. 只删除 Python 成绩缺失的行。
4. 保留至少有3个非缺失值的行。
"""
d = df.copy()
print(d.dropna())
print(d.dropna(axis=1))
print(d.dropna(subset=['Python']))
print(d.dropna(thresh=3))

"""
练习3：填充缺失值
1. 将所有数值缺失值填充为0。
2. 将 Python 缺失值填充为平均分。
3. 将年龄缺失值填充为中位数。
4. 使用不同固定值填充不同列。
"""
print(d.fillna(0))
d['Python'] = d['Python'].fillna(d['Python'].mean())
print(d)
d['年龄'] = d['年龄'].fillna(d['年龄'].median())
print(d)
d['数学'] = d['数学'].ffill()
print(d)

dt = pd.DataFrame({
    "商品": ["鼠标", "键盘", "耳机", "显示器"],
    "价格": [59, np.nan, 199, 899],
    "销量": [500, 300, np.nan, 80]
})
print(dt)
"""
练习4：综合练习
1. 统计缺失值。
2. 用价格中位数填充缺失价格。
3. 用销量平均值填充缺失销量。
4. 新增销售额。
5. 按销售额降序排序。
"""
print(dt.isna().sum().sum())
dt['价格'] = dt['价格'].fillna(dt['价格'].median())
print(dt)
dt['销量'] = dt['销量'].fillna(dt['销量'].mean())
print(dt)
dt['销售额'] = dt['销量'] * dt['价格']
print(dt)
dt.sort_values(by=['销售额'], inplace=True, ascending=False)
print(dt.round(1))
print(dt)