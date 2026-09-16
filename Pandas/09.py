import pandas as pd
df = pd.DataFrame({
    "商品ID": ["P001", "P002", "P003", "P004", "P005"],
    "商品名称": ["鼠标", "键盘", "耳机", "显示器", "鼠标垫"],
    "类别": ["外设", "外设", "音频", "显示", "外设"],
    "价格": [59, 129, 199, 899, 29],
    "销量": [500, 300, 200, 80, 900]
})
print(df)

"""
任务：
1. 将 P001 的价格修改为69元。
2. 新增 销售额 列，计算价格 × 销量。
3. 筛选价格在50～300元之间的商品。
4. 筛选类别为外设的商品。
5. 删除 商品ID 列。
6. 将 价格 重命名为 单价。
7. 按销售额降序排列。
8. 找出销售额最高的3个商品。
"""
df.loc[df['商品ID'] == "P001", ['价格']] =69
print(df)
df['销售额'] = df['价格'] * df['销量']
print(df)
print(df[df['价格'].between(50,300)])
print(df[df["类别"] == '外设'])
del df['商品ID']
print(df)
df.rename(columns={'价格':'单价'},inplace=True)
print(df)
df.sort_values('销售额',  ascending=False, inplace=True)
print(df.head(3))








