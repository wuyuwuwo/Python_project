import pandas as pd

"""
练习1：astype() 类型转换
要求将年龄转换为整数、成绩转换为浮点数，并输出数据类型。
"""
data = pd.DataFrame({
    "年龄": ["18", "19", "20"],
    "成绩": ["90.5", "85.0", "95.5"]
})
print(data)
print(data.dtypes)
data = data.astype({'年龄':'int64','成绩':'float64'})
print(data.dtypes)

"""
练习2：pd.to_numeric() 处理异常值
要求删除 ¥，将价格转换为数字，并把无法转换的值设为缺失值。
"""
df = pd.DataFrame({
    "价格": ["¥100", "¥200", "暂无", "¥400"]
})
print(df)
df['价格'] = df['价格'].str.replace('¥', '')
print(df['价格'].dtype)
df['价格'] = pd.to_numeric(df['价格'], errors='coerce')
print(df)
print(df.dtypes)

"""
练习3：日期与时间间隔
要求转换开始时间、创建时间间隔，并计算结束时间。
"""
dt = pd.DataFrame({
    "开始时间": [
        "2026-10-12 08:00",
        "2026-10-12 09:00"
    ],
    "耗时分钟": [30, 90]
})
print(dt)
dt['开始时间'] = pd.to_datetime(dt['开始时间'], format='%Y-%m-%d %H:%M')
dt['时间间隔'] = pd.to_timedelta(dt['耗时分钟'], unit='m')
dt['结束时间'] = dt['开始时间'] + dt['时间间隔']
print(dt)
"""
练习4：convert_dtypes() 自动推断
要求使用 convert_dtypes()，比较转换前后的数据类型。
"""
import numpy as np

d = pd.DataFrame({
    "姓名": ["张三", "李四", None],
    "年龄": [18.0, 19.0, np.nan],
    "是否通过": [True, False, None]
})
print(d.dtypes)
d = d.convert_dtypes()
print(d.dtypes)
