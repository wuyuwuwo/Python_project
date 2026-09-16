import pandas as pd

df = pd.DataFrame({
    "学号": ["S001", "S002", "S003", "S004", "S005", "S006"],
    "姓名": ["张三", "李四", "王五", "赵六", "钱七", "孙八"],
    "班级": ["一班", "二班", "一班", "三班", "二班", "三班"],
    "年龄": [18, 19, 20, 18, 21, 20],
    "Python": [90, 85, 95, 78, 88, 92],
    "数学": [85, 92, 88, 80, 90, 76]
})
print(df)
"""
练习1：布尔索引
使用学生成绩表完成：
1. 筛选 Python 成绩大于等于 90 的学生。
2. 筛选年龄小于 20 的学生。
3. 筛选不是三班的学生。
4. 筛选 Python 成绩大于 85 的学生，只显示姓名和 Python 成绩。
"""
print(df[df['Python'] >= 90][['姓名']])
print(df[df['年龄'] < 20])
print(df[df['班级'] != '三班'])
print(df[df['Python'] >= 85][['姓名','Python']])


"""
练习2：isin() 和 between()
1. 筛选一班和三班的学生。
2. 筛选年龄在 19～21 岁之间的学生。
3. 排除一班和二班的学生。
4. 筛选 Python 成绩在 85～92 分之间的学生。
"""
print(df[df['班级'].isin(['一班','三班'])])
print(df[df['年龄'].between(19,21,inclusive='neither')])
print(df[~df['班级'].isin(['一班','二班'])])
print(df[df['Python'].between(85,92,inclusive='both')])

"""
练习3：多条件筛选
1. Python 成绩大于 85，且数学成绩大于 85。
2. Python 成绩大于 90，或者数学成绩大于 90。
3. 一班或二班，并且年龄大于 18。
4. Python 成绩大于等于 85、数学成绩大于等于 85，并且不是三班。
"""
print(df[(df['Python'] >85) & (df['数学'] > 85)])
print(df[(df['Python'] >90) | (df['数学'] > 90)])
print(df[df['班级'].isin(['一班','二班']) &(df['年龄'] >18)])
print(df[(df['Python'] >= 85) & (df['数学'] >= 85) & (df['班级'] != '三班')])

"""
练习4：query()
1. 使用 query() 筛选 Python 成绩大于 85 的学生。
2. 筛选年龄大于 18 且 Python 成绩大于 85 的学生。
3. 筛选一班或二班的学生。
4. 定义 min_score = 90，使用 @min_score 筛选成绩。
"""
print(df)
print(df.query('Python > 85'))
print(df.query('Python > 85 and 年龄 > 18'))
print(df.query('班级 == ["一班","二班"]'))
min_score = 90
print(df.query('Python < @min_score'))