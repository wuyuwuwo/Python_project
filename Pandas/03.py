import pandas as pd

"""
练习1：基础数据查看
使用以下数据：
import pandas as pd

df = pd.DataFrame({
    "姓名": ["张三", "李四", "王五", "赵六", "钱七"],
    "年龄": [18, 19, 20, 18, 21],
    "成绩": [90, 85, 95, 78, 88]
})
要求：查看前 3 行、后 2 行，并输出 shape、size、ndim。
"""
df = pd.DataFrame({
    "姓名": ["张三", "李四", "王五", "赵六", "钱七"],
    "年龄": [18, 19, 20, 18, 21],
    "成绩": [90, 85, 95, 78, 88]
})
print(df.head(3))
print(df.tail(2))
print(df.shape)
print(df.size)
print(df.ndim)


"""
练习2：数据结构检查
使用练习1的数据，完成：
1. 查看全部列名。
2. 查看全部行索引。
3. 查看每列的数据类型。
4. 使用 info() 查看整体信息。
"""
print(df.columns)
print(df.index)
print(df.dtypes)
df.info()


"""
练习3：描述性统计
使用练习1的数据，完成：
1. 查看成绩列的描述性统计。
2. 查看所有数值列的描述性统计。
3. 找出成绩的平均值、最大值和中位数。
"""
print(df['成绩'].describe())
print(df.describe())
print(df['成绩'].mean())
print(df['成绩'].max())
print(df['成绩'].median())


"""
练习4：数据质量检查
df = pd.DataFrame({
    "商品": ["鼠标", "键盘", "耳机", "鼠标", "显示器"],
    "类别": ["外设", "外设", "音频", "外设", "显示设备"],
    "价格": [59, None, 199, 79, 899]
})
要求：
1. 统计每列缺失值数量。
2. 统计每列不同值数量。
3. 统计各商品类别出现次数。
4. 查看价格列的描述性统计。
5. 思考：为什么价格列的 count 是 4，而不是 5？
"""
df_1 = pd.DataFrame({
    "商品": ["鼠标", "键盘", "耳机", "鼠标", "显示器"],
    "类别": ["外设", "外设", "音频", "外设", "显示设备"],
    "价格": [59, None, 199, 79, 899]
})
print(df_1.isna().sum())
print(df_1.nunique())
print(df_1["类别"].value_counts())
print(df_1['价格'].describe())
