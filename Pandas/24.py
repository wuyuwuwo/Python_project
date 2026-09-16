import pandas as pd

products = pd.DataFrame({
    "商品ID": [101, 102, 103, 104, 105],
    "商品名称": ["鼠标", "键盘", "耳机", "显示器", "音箱"],
    "分类": ["电脑配件", "电脑配件", "数码产品", "电脑配件", "数码产品"],
    "店铺ID": [1, 1, 2, 2, 1]
})

shops = pd.DataFrame({
    "店铺ID": [1, 2],
    "店铺名称": ["A店", "B店"],
    "城市": ["上海", "北京"]
})

orders_sep = pd.DataFrame({
    "订单号": ["S001", "S002", "S003", "S004", "S005"],
    "商品ID": [101, 102, 103, 104, 105],
    "数量": [2, 1, 3, 1, 2],
    "成交单价": [59, 129, 199, 899, 299],
    "月份": ["2026-09"] * 5
})

orders_oct = pd.DataFrame({
    "订单号": ["O001", "O002", "O003", "O004", "O005"],
    "商品ID": [101, 102, 103, 104, 105],
    "数量": [3, 2, 4, 1, 1],
    "成交单价": [55, 125, 189, 879, 289],
    "月份": ["2026-10"] * 5
})
print('1. 商品信息表')
print(products.to_string(index=False))
print('2. 店铺信息表')
print(shops.to_string(index=False))
print('3. 9月订单表')
print(orders_sep.to_string(index=False))
print('4. 10月订单表')
print(orders_oct.to_string(index=False))
"""
练习1：统计每个城市的销售额
按照城市分组，计算总销量和总销售额。
"""
orders_month = pd.concat([orders_sep, orders_oct], axis=0, ignore_index=True, join='outer')
order_1 = pd.merge(products, orders_month, on='商品ID', how='outer')
orders = pd.merge(order_1, shops, on='店铺ID', how='outer')
print(orders.dtypes)
orders['销售额'] = orders['数量'] * orders['成交单价']
print(orders_month)
print(order_1)
print(orders)
gp_1 = orders.groupby('城市')
print(gp_1['数量'].agg(总销量='sum'))
print(gp_1['销售额'].sum().reset_index(name='总销量').set_index('城市'))
"""
练习2：筛选销售额最高的3种商品
使用 groupby() 和 nlargest() 统计销售额最高的3种商品。
"""
gp_2 = orders.groupby('商品名称')
print(gp_2['销售额'].agg('sum').nlargest(3))

"""
练习3：计算各店铺的月度销售额
使用 pivot_table()，行是月份，列是店铺，值是销售额。
"""
pivot = orders.pivot_table(index='月份', columns='店铺名称', values='销售额', aggfunc=sum)
print(pivot)

"""
练习4：统计每个分类的订单数量
使用 groupby()，计算每个分类对应的不重复订单号数量。
"""
gp_3 = orders.groupby('分类')
print(gp_3['数量'].sum().reset_index(name='数量'))

"""
练习5：保存新的透视表
生成月份与店铺的销售额透视表，并保存为Excel。
"""
pivot.to_excel('month_shopping.xlsx')