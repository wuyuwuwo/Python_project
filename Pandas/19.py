import pandas as pd

"""
练习1：读取 Excel
读取 products.xlsx 中的“商品明细”工作表，并输出前3行。
"""
df = pd.read_excel('products.xlsx', sheet_name='商品明细')
print(df.head(3))

"""
练习2：读取指定列
只读取商品名称、价格、销量三列。
"""
print(pd.read_excel('products.xlsx', usecols='B,E,F'))

"""
练习3：筛选并保存 Excel
筛选价格大于200的商品，保存为 high_price.xlsx，工作表名称为“高价商品”。
"""
df[df['价格'] >200].to_excel('high_price.xlsx', index=False, sheet_name='高价商品')

"""
练习4：保存两个工作表
把原始商品数据和按分类统计的总销售额保存到同一个 Excel 文件中。
"""
print(df)
df_1 = df.groupby('分类')['销售额'].sum()
with pd.ExcelWriter('report.xlsx') as writer:
    df.to_excel(writer, sheet_name='数据', index=False)
    df_1.to_excel(writer, sheet_name='销售额')

"""
练习5：读取所有工作表
读取练习4生成的 report.xlsx，遍历所有工作表，打印名称和数据行数。
"""
w = pd.read_excel('report.xlsx', sheet_name=None)
for name, sheet in w.items():
    print(name)
    print(sheet)
    
