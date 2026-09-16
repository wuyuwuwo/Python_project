import pandas as pd


date = pd.read_csv('raw_products.csv', )
print(date)


"""
练习1：筛选高价商品
筛选价格大于200元的商品，只输出商品名称、价格和销量。
"""
df = date.copy()
df['价格'] = df['价格'].str.replace('¥', '', regex=False).astype('Int64')
print(df[df['价格'] > 200][['商品名称','价格','销量']])

"""
练习2：计算分类平均销量
按分类统计商品数量、平均销量，并将平均销量保留2位小数。
"""
dt = date.copy()
dt['销量'] = dt['销量'].str.replace(',', '').str.replace('件', '').astype('float64')
dt = dt.groupby('分类')
print(dt.size().to_list())
result = dt.agg(
    数量=('商品名称', 'count'),  # 或者用 size
    平均销量=('销量', 'mean')
)
print(result.round(2))


"""
练习3：查找销售额前三名
使用 nlargest() 查找销售额最高的3个商品。
"""
dt_1 = date.copy()
dt_1['销量'] = dt_1['销量'].str.replace(r'[,件]', '', regex=True).astype('Int64')
print(dt_1.nlargest(3 , '销量'))

"""
练习4：导出筛选结果
将销量大于1000的商品保存为 high_sales.csv，要求不保存索引。
"""
s = dt_1[dt_1['销量'] > 1000]
s.to_csv('high_sales.csv', index=False)
"""
练习5：生成分类 JSON 报告
将分类统计结果保存为 category_stats.json，使用 records 格式，中文不转义。
"""
