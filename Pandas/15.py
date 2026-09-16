import pandas as pd

# 左表：商品信息
products = pd.DataFrame({
    "商品ID": [101, 102, 103, 104],
    "商品名称": ["鼠标", "键盘", "耳机", "显示器"],
    "店铺ID": [1, 2, 1, 4]
})

# 右表：店铺信息
shops = pd.DataFrame({
    "店铺ID": [1, 2, 3],
    "店铺名称": ["数码旗舰店", "电脑专卖店", "办公用品店"],
    "城市": ["北京", "上海", "广州"]
})

print(products)
print(shops)
"""
练习1：基础合并
商品表有商品ID、店铺ID，店铺表有店铺ID、店铺名称。要求使用 inner 连接，只保留匹配成功的商品。
"""
merged = pd.merge(products,shops,on='店铺ID',how='inner',indicator=True,suffixes=('_shop','_shop_inner'))
print(merged)

"""
练习2：保留全部商品
将商品表和店铺表合并，要求保留所有商品，即使某件商品没有对应店铺。
"""
mg = pd.merge(products,shops,on='店铺ID',how='left')
print(mg)

"""
练习3：不同列名合并
商品表连接字段叫 shop_id，店铺表连接字段叫 id，要求使用左连接。
"""
# 为了演示不同列名，复制并重命名
products2 = products.rename(columns={'店铺ID': 'shop_id'})
shops2 = shops.rename(columns={'店铺ID': 'id'})

mg = pd.merge(products2, shops2, left_on='shop_id', right_on='id', how='left')
print(mg)


"""
练习4：检查未匹配数据
使用 outer 合并和 indicator=True，找出仅出现在左表中的记录。
"""
a = pd.merge(products,shops,on='店铺ID',how='outer',indicator=True,validate='many_to_one')
print(a)
print(a[a['_merge']=='left_only'])

"""
练习5：合并后分组统计
将商品表和店铺表左连接，然后按城市统计总销量，要求包含缺失城市分组。
"""