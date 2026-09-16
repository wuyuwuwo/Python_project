import pandas as pd

df = pd.DataFrame({
    "学号": ["S001", "S002", "S003", "S004", "S005"],
    "姓名": ["张三", "李四", "王五", "赵六", "钱七"],
    "年龄": [18, 19, 20, 18, 19],
    "Python": [90, 85, 95, 78, 88],
    "数学": [85, 92, 88, 80, 90]
})
print(df)
"""
练习1：列选择
使用本课学生成绩表：
1. 选择 Python 成绩列，返回 Series。
2. 选择 Python 成绩列，返回 DataFrame。
3. 同时选择姓名、Python、数学三列。
4. 查看每种结果的 shape 和 ndim。
"""
s = df["Python"]
d = df[["Python"]]
df_1 = df[['姓名','Python','数学']]
print(s,s.shape,s.ndim)
print(d,d.shape,d.ndim)
print(df_1,df_1.shape,df_1.ndim)


"""
练习2：loc
1. 获取 S002 的全部信息。
2. 获取 S001、S004 的姓名和数学成绩。
3. 获取 S002 到 S004 的全部数据。
4. 获取 S003 的 Python 成绩。
"""
df.set_index("学号", inplace=True)
print(df)
print(df.loc['S002'])
print(df.loc[['S001','S004'],['姓名','数学']])
print(df.loc['S001':'S004'])
print(df.loc['S003','Python'])

"""
练习3：iloc
1. 获取第一行。
2. 获取最后一行。
3. 获取前三行、前两列。
4. 获取第二行、第三列的值。
5. 获取位置为 0、2、4 的行。
"""
print('----------')
print(df)
print(df.iloc[0])
print(df.iloc[-1])
print(df.iloc[:3,:2])
print(df.iloc[1,2])
print(df.iloc[[0,2,4]])


"""
练习4：at 和 iat
1. 使用 at 获取 S005 的数学成绩。
2. 使用 iat 获取第三行的 Python 成绩。
3. 将 S004 的 Python 成绩修改为 85。
4. 选择 Python 成绩大于等于 85 的学生姓名和成绩。
"""
print(df.at['S005','数学'])
print(df.iat[2,2])
df.iat[3,2] = 85
print(df)
print(df.loc[df['Python'] >= 85, ['姓名','Python']])