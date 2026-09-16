import pandas as pd

df1 = pd.DataFrame({"商品": ["鼠标", "键盘"]})
df2 = pd.DataFrame({"商品": ["耳机", "音箱"]})
"""
练习1：按行拼接
使用 concat() 按行拼接，并重新生成连续索引。
"""
print(pd.concat([df1,df2], ignore_index=True))


names = pd.DataFrame({"商品": ["鼠标", "键盘", "耳机"]})
prices = pd.DataFrame({"价格": [59, 129, 199]})
"""
练习2：按列拼接
创建商品名称表和商品价格表，两张表的索引都是0、1、2。使用 axis=1 将它们拼接成商品信息表。
"""
print(pd.concat([names,prices], axis=1))



df3 = pd.DataFrame({"商品": ["鼠标", "键盘"]})
df4 = pd.DataFrame({"商品": ["耳机", "音箱"]})
"""
练习3：使用 keys 标记来源
将两个商品 DataFrame 拼接，并通过 keys 添加“第1页”“第2页”来源标签。
"""
print(pd.concat([df3,df4],keys=['第1页','第2页'],names=['页数']))
print(pd.concat([df3,df4],keys=['第1页','第2页'],names=['页数']).reset_index(level=0))
print(pd.concat([df3,df4],keys=['第1页','第2页'],names=['页数']).reset_index(level=0).reset_index(drop=True))


df5 = pd.DataFrame({"商品": ["鼠标"], "价格": [59]})
df6 = pd.DataFrame({"商品": ["耳机"], "销量": [2300]})
"""
练习4：join 的区别
分别使用 join='outer' 和 join='inner' 按行拼接，观察结果的列数。
"""
print(pd.concat([df5,df6],axis=0,join='outer'))
print(pd.concat([df5,df6],axis=0,join='inner'))



page1 = pd.DataFrame({"商品ID": [101, 102], "价格": [59, 129], "销量": [100, 200]})
page2 = pd.DataFrame({"商品ID": [103, 104], "价格": [199, 899], "销量": [300, 50]})
page3 = pd.DataFrame({"商品ID": [101, 105], "价格": [59, 299], "销量": [100, 150]})
"""
练习5：多页爬虫数据综合
模拟三页商品数据，每页包含商品ID、价格和销量。拼接后按照商品ID去重，并按价格降序排序。
"""
pages = [page1,page2,page3]
pd = pd.concat(pages,keys=['page1','page2','page3'],names=['pages']).reset_index(level=0).reset_index(drop=True)
print(pd[~pd.duplicated(subset='商品ID')].sort_values('价格',ascending=False,ignore_index=True))
