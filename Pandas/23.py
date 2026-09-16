import io
import pandas as pd

raw_data = """商品ID,商品名称,采集时间,价格
101,鼠标,2026-10-01,¥60
101,鼠标,2026-10-02,¥62
101,鼠标,2026-10-03,¥61
101,鼠标,2026-10-04,¥63
101,鼠标,2026-10-05,¥65
101,鼠标,2026-10-06,¥64
101,鼠标,2026-10-07,¥80
101,鼠标,2026-10-08,¥66
101,鼠标,2026-10-09,¥65
101,鼠标,2026-10-10,¥63
102,键盘,2026-10-01,¥130
102,键盘,2026-10-02,¥129
102,键盘,2026-10-03,¥128
102,键盘,2026-10-04,¥130
102,键盘,2026-10-05,¥131
102,键盘,2026-10-06,¥129
102,键盘,2026-10-07,¥128
102,键盘,2026-10-08,¥127
102,键盘,2026-10-09,¥129
102,键盘,2026-10-10,¥128
103,耳机,2026-10-01,¥200
103,耳机,2026-10-02,¥198
103,耳机,2026-10-03,¥199
103,耳机,2026-10-04,¥201
103,耳机,2026-10-05,¥200
103,耳机,2026-10-06,¥199
103,耳机,2026-10-07,¥198
103,耳机,2026-10-08,¥170
103,耳机,2026-10-09,¥199
103,耳机,2026-10-10,¥200
"""
df = pd.read_csv(io.StringIO(raw_data))
df['价格'] = df['价格'].str.replace('¥', '', regex=False).astype(int)
print(df)
"""
练习1：计算5日移动平均
分别计算每种商品的5日移动平均价格。
"""
group = df.groupby('商品名称')
df['移动平均价格'] = group['价格'].rolling(5, min_periods=1).mean().tolist()
print(df[df['商品名称'] == '鼠标'])


"""
练习2：计算历史累计最高价
使用 expanding() 计算每种商品截至当前日期的历史最高价格。
"""
df['历史最高价格'] = group['价格'].expanding().max().to_list()
print(df)

"""
练习3：计算指数移动平均
使用 span=5、adjust=False 计算每种商品的指数加权平均价格。
"""
df['指数加权平均价格'] = group['价格'].ewm(span=5, adjust=False).mean().round(2).to_list()
print(df)
"""
练习4：找出价格上涨最多的记录
使用 diff() 计算价格变化，再找出单次上涨金额最大的商品记录。
"""
df['价格变化'] = group['价格'].diff(periods=1).to_list()
print(df)

"""
练习5：导出异常价格记录
将涨跌幅绝对值大于10%的记录保存为CSV文件。
"""
df['涨跌幅'] = group['价格'].pct_change() * 100
data = df[df['涨跌幅'].abs() > 10]
data.to_csv('change.csv', index=False)
print(df[df['涨跌幅'].abs() > 10])


import pandas as pd

df = pd.DataFrame({
    '商品': ['鼠标', '键盘', '鼠标', '键盘', '鼠标', '键盘'],
    '价格': [60, 130, 62, 129, 64, 135]
})
print(df)
"""要求同时计算每种商品的：
1. 最近2条记录的移动平均价格。
2. 历史累计最高价格。
3. 指数加权平均价格（span=2）。
4. 相邻两次的价格变化。"""
gp = df.groupby('商品')
df['移动平均价格'] = gp['价格'].transform(lambda x: x.rolling(2).mean())# type: ignore
print(df)
df['历史最高价格'] = gp['价格'].transform(lambda x: x.expanding().max())#type: ignore
print(df)
df['指数加权平均价格'] = gp['价格'].transform(lambda x: x.ewm(span=2).mean())#type: ignore
print(df)
df['价格变化'] = gp['价格'].transform(lambda x: x.diff())#type: ignore
print(df)



