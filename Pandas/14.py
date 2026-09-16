import pandas as pd

df = pd.DataFrame({
    "商品": ["鼠标", "键盘", "耳机","显示器", "音箱", "机械键盘","充电器", "蓝牙耳机"],
    "分类": ["电脑配件", "电脑配件", "数码产品","电脑配件", "数码产品", "电脑配件","数码产品", "数码产品"],
    "店铺": ["A店", "A店", "B店", "B店","A店", "B店", "A店", "B店"],
    "价格": [59, 129, 199, 899,299, 399, 79, 259],
    "销量": [1200, 850, 2300, 300,500, 600, 1500, 1100]})
print(df)
"""
练习1：统计商品数量
根据本课的 df，统计每个分类的商品数量，要求返回包含“分类”和“商品数量”两列的 DataFrame。
"""
group = df.groupby('分类')
print(group.size().reset_index(name='商品数量'))

"""
练习2：统计平均价格
按分类计算商品的平均价格，并将结果保留两位小数。
"""
print(group['价格'].mean().reset_index(name='平均价格').round(2))

"""
练习3：同时统计多个指标
使用 agg()，按分类统计商品数量、最高价格、最低价格和总销量。
"""
print(group.agg(商品数量=('商品','count'),最高价格=('价格','max'),最低价格=('价格','min'),总销量=('销量','sum')))

"""
练习4：多列分组
按照分类和店铺进行分组，统计每组的总销量，并按总销量降序排列。
"""
grouped = df.groupby(['分类', '店铺'], as_index=True)
print(grouped['销量'].sum().reset_index(name='总销量').sort_values('总销量', ascending=False))
# grouped = df.groupby(['分类', '店铺'], as_index=False)
# result = grouped['销量'].sum()
# print(result.sort_values('销量', ascending=False))

"""
练习5：综合分析
找出总销售额最高的商品分类，要求使用 groupby()、agg()、sort_values() 和 iloc
"""
print(df)
df['销售额'] = df['价格'] * df['销量']
result = df.groupby('分类').agg(总销售=('销售额', 'sum')).sort_values('总销售', ascending=False)
print(result.iloc[0])
