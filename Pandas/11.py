import pandas as pd

df = pd.DataFrame({
    "学号": ["S001", "S002", "S003", "S002",
           "S004", "S001", "S005", "S003"],
    "姓名": ["张三", "李四", "王五", "李四",
           "赵六", "张三", "钱七", "王五"],
    "Python": [90, 85, 95, 85, 78, 90, 88, 96]
})

print(df)
"""
练习1：基础检测
1. 检测整行重复。
2. 统计整行重复数量。
3. 根据学号检测重复。
4. 找出所有学号重复的记录。
5. 统计每个学号出现的次数。
"""
print(df.duplicated())
print(df.duplicated().sum())
print(df[df.duplicated(subset='学号')])
print(df['学号'].value_counts())

"""
练习2：去重参数
1. 删除整行重复。
2. 根据学号去重，保留第一条。
3. 根据学号去重，保留最后一条。
4. 根据学号去重，删除所有重复组。
5. 重置索引。
"""
d = df.copy()
print(d.drop_duplicates())
print(d.drop_duplicates(subset='学号', keep='first'))
print(d.drop_duplicates(subset='学号', keep='last'))
print(d.drop_duplicates(subset='学号', keep=False, ignore_index=True))

"""
练习3：排序后去重
要求每个学生只保留 Python 最高成绩，并按照学号升序排列。
"""
df.sort_values('Python', inplace=True, ascending=False)
print(df.drop_duplicates(subset='姓名', keep='first'))