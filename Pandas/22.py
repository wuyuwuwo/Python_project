import pandas as pd

# 1. 原始数据
data = {
    "商品ID": [101]*6 + [102]*6 + [103]*6,
    "商品名称": ["鼠标"]*6 + ["键盘"]*6 + ["耳机"]*6,
    "采集时间": [
        "2026-08-01", "2026-08-15",
        "2026-09-01", "2026-09-15",
        "2026-10-01", "2026-10-10"
    ] * 3,
    "价格": [
        69, 65, 62, 60, 59, 55,
        149, 145, 139, 135, 129, 125,
        229, 219, 209, 205, 199, 189
    ]
}

df = pd.DataFrame(data)

# 2. 转换日期
df["采集时间"] = pd.to_datetime(df["采集时间"])

# 3. 按商品、时间排序
df = df.sort_values(
    ["商品ID", "采集时间"]
).reset_index(drop=True)

# 4. 计算降价统计
price_summary = (
    df.groupby(["商品ID", "商品名称"], as_index=False)
    .agg(
        初始价格=("价格", "first"),
        最新价格=("价格", "last"),
        最低价格=("价格", "min"),
        最高价格=("价格", "max")
    )
)

price_summary["降价金额"] = (
    price_summary["初始价格"] -
    price_summary["最新价格"]
)

price_summary["降价幅度"] = (
    price_summary["降价金额"] /
    price_summary["初始价格"] * 100
).round(2)

# 5. 每月统计
monthly_stats = (
    df.groupby("商品名称")
    .resample("MS", on="采集时间")["价格"]
    .agg(
        平均价格="mean",
        最低价格="min",
        最高价格="max",
        采集次数="count"
    )
    .reset_index()
)

# 6. 每日统计
daily_stats = (
    df.groupby("商品名称")
    .resample("D", on="采集时间")["价格"]
    .agg(
        平均价格="mean",
        最低价格="min",
        最高价格="max",
        采集次数="count"
    )
    .reset_index()
)

daily_stats = daily_stats[
    daily_stats["采集次数"] > 0
].reset_index(drop=True)

print("数据准备完成！")
print("\n原始价格数据：")
print(df)
print(df.dtypes)

print("\n商品降价统计：")
print(price_summary)

print("\n每月价格统计：")
print(monthly_stats)


"""
练习1：筛选10月份的价格记录
筛选2026年10月份采集的商品价格数据。
"""
print(df[df['采集时间'].dt.month == 10])

"""
练习2：计算每种商品最低价格
使用 groupby() 统计每种商品的历史最低价格。
"""
gp = df.groupby('商品名称')
print(gp['价格'].min())

"""
练习3：筛选降价幅度超过17%的商品
从 df 中找出降价幅度大于17%的商品。
"""
df = df.set_index('采集时间').sort_index()
b = df.groupby('商品名称')
for i in b:
    print(i[1])
b.resample('D')



"""
练习4：按月统计最低价格
使用 resample('MS') 计算每种商品每个月的最低价格。
"""
df = df.resample('MS')['价格'].min()
print(df)

"""
练习5：保存月度统计
将 monthly_stats 保存为CSV和JSON两种格式。
"""
print(monthly_stats)

monthly_stats.to_csv('monthly_stats.csv')
monthly_stats.to_json('monthly_stats.json', orient='records',  force_ascii=False, date_format='iso' ,indent=2)
