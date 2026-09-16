import pandas as pd
import numpy as np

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
二、练习1：单列排序
要求：
1. 按 Python 成绩从低到高排序。
2. 按数学成绩从高到低排序。
3. 按年龄从小到大排序。
4. 按 Python 成绩降序排列，并重新生成连续行索引。
"""
dt = df.copy()
print(dt.sort_values('Python'))
print(dt.sort_values('数学', ascending=False))
print(dt.sort_values(by='年龄'))
print(dt.sort_values('Python', ascending=False, ignore_index=True))

"""
三、练习2：多列排序
要求：
1. 按年龄升序，年龄相同时按 Python 成绩降序。
2. 按 Python 成绩降序，成绩相同时按数学成绩降序。
3. 按班级自然顺序（一班、二班、三班）排序，同班内按 Python 成绩降序。
第三题需要使用 pd.Categorical() 设置班级的自定义顺序。
"""
dt = df.copy()
print(dt.sort_values(by=['年龄','Python'], ascending=[True, False]))
print(dt.sort_values(['Python','数学'], ascending=False))
dt['班级'] = pd.Categorical(dt['班级'], categories=['一班','二班','三班'], ordered=True)
print(dt.sort_values(['班级','Python'], ascending=[True, False]))

"""
四、练习3：nlargest() 获取最大值
要求：
1. 找出 Python 成绩最高的3名学生。
2. 找出数学成绩最高的2名学生。
3. 找出年龄最大的2名学生。
4. 先比较 Python 成绩，再比较数学成绩，获取排名前3的学生。
"""
dt = df.copy()
print(dt.nlargest(3, 'Python',keep='all'))
print(dt.nlargest(n=2, columns='数学', keep='last'))
print(dt.nlargest(2, '年龄', keep='first'))
print(dt.nlargest(3, ['Python', '数学'], keep='first'))

"""
五、练习4：nsmallest() 获取最小值
要求：
1. 找出 Python 成绩最低的2名学生。
2. 找出数学成绩最低的3名学生。
3. 找出年龄最小的2名学生。
4. 对年龄最小的2名学生，要求并列年龄全部保留。
"""
dt = df.copy()
print(dt.nsmallest(2, 'Python'))
print(dt.nsmallest(3, '数学'))
print(dt.nsmallest(2, '年龄', keep='all'))



data = pd.DataFrame({
    "姓名": ["张三", "李四", "王五", "赵六", "钱七"],
    "成绩": [90, np.nan, 85, 95, np.nan]
})
"""
六、练习5：缺失值排序
要求：
1. 按成绩升序，缺失值放末尾。
2. 按成绩降序，缺失值放开头。
3. 按成绩降序，缺失值放末尾，同时重置索引。
4. 删除缺失成绩后，再按成绩降序排列。
"""
print(data)
print(data.sort_values('成绩', na_position='last'))
print(data.sort_values('成绩', ascending=False, na_position='first'))
print(data.sort_values('成绩', ascending=False, na_position='last', ignore_index=True))
data.drop(index=data[data['成绩'].isna()].index, inplace=True)
print(data.sort_values('成绩', ascending=False))
