import pandas as pd

df = pd.DataFrame({
    "学号": ["S001", "S002", "S003", "S004"],
    "姓名": ["张三", "李四", "王五", "赵六"],
    "年龄": [18, 19, 20, 21],
    "Python": [90, 85, 95, 78],
    "数学": [85, 92, 88, 80]
})
print(df)
"""
练习1：修改列名
1. 将 Python 改为 Python成绩。
2. 将 数学 改为 数学成绩。
3. 使用 rename() 同时修改两个列名。
4. 将所有英文列名转换成小写，同时保持中文列名不变。
"""
df.rename(columns={'Python':'Python成绩','数学':'数学成绩'}, inplace=True)
df.columns = df.columns.str.lower()
print(df)

"""
练习2：修改行索引
1. 将索引 0 修改为 "A"。
2. 将索引 1 修改为 "B"。
3. 使用 df.index 将所有行索引改为 "S1"～"S4"。
"""
df.rename(index={0: "A", 1: "B"}, inplace=True)
print(df)
df.index = ['S1', 'S2', 'S3', 'S4']
print(df)


"""
练习3：索引轴名称
1. 使用 rename_axis() 给行索引轴设置名称 "学生编号"。
2. 给列索引轴设置名称 "字段名称"。
3. 观察 rename() 与 rename_axis() 的输出区别。
"""
df.rename_axis("学生编号", axis=0, inplace=True)
print(df)
df.rename_axis("字段名称",axis=1, inplace=True)
print(df)


df_1 = pd.DataFrame({
    "学号": ["S001", "S002", "S003", "S004"],
    "姓名": ["张三", "李四", "王五", "赵六"],
    "年龄": [18, 19, 20, 21],
    "Python": [90, 85, 95, 78],
    "数学": [85, 92, 88, 80]
})
print(df_1)
"""
练习4：综合操作
1. 将 学号 列设置为行索引。
2. 将 Python 改为 编程成绩。
3. 新增 总分 列。
4. 将行索引轴名称修改为 "学生ID"。
5. 使用 reset_index() 恢复普通整数索引。
"""
df_1.set_index('学号', inplace=True)
df_1.rename(columns={'Python':'编程成绩'}, inplace=True)
df_1['总分'] = (lambda x: x['编程成绩'] + x['数学'])(df_1)
df_1['总分'] = df_1['编程成绩'] + df_1['数学']
print(df_1)
df_1.rename_axis("学生ID", axis=1, inplace=True)
print(df_1)
df_1.reset_index(inplace=True)
print(df_1)