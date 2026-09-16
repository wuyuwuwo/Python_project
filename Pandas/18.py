import pandas as pd

df = pd.read_csv('products.csv')
print(df.dtypes)
"""
练习1：读取指定列
只读取商品名称、价格、销量三列，并且只读取前3行。
"""
a = pd.read_csv('products.csv', sep=',',header=0, usecols=['商品名称', '价格', '销量'], nrows=3)
print(a)

"""
练习2：指定数据类型
读取products.csv，商品ID使用string类型，价格使用float64类型。
"""
b = pd.read_csv('products.csv', sep=',',header=0, dtype={'商品ID': 'string', '价格': 'float64'})
print(b)
print(b.dtypes)

"""
练习3：筛选并保存CSV
读取商品数据，筛选价格大于100的商品，保存为expensive_products.csv，不能保留行索引。
"""
df[df['价格'] > 100].to_csv('expensive_products.csv', index=False, encoding='utf-8', mode='w')

"""
练习4：分块统计销量
使用chunksize=2分块读取products.csv，计算所有商品的总销量。
"""
print(df['销量'].sum())
c = pd.read_csv('products.csv', sep=',', chunksize=2, header=0)
s = 0
for i in c:
    s = i['销量'].sum() + s
print(s)

"""
练习5：综合CSV处理
读取products.csv，新增销售额列，按分类统计总销售额，保存为stats.csv。
"""
df['销售额'] = df['价格'] + df['销量']
result = df.groupby('分类')
print(result['销售额'].sum().reset_index())
