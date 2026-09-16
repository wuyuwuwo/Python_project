import pandas as pd

"""
练习1：索引设置
df = pd.DataFrame({
    "员工ID": ["E001", "E002", "E003"],
    "姓名": ["张三", "李四", "王五"],
    "工资": [8000, 9500, 11000]
})
要求：将员工ID设为索引；通过 loc 获取 E002 的工资；将索引轴名称改为“员工编号”；最后重置索引并保留编号。
"""
df = pd.DataFrame({
    "员工ID": ["E001", "E002", "E003"],
    "姓名": ["张三", "李四", "王五"],
    "工资": [8000, 9500, 11000]
})
print(df)
df.set_index('员工ID', inplace=True)
print(df.loc['E002']['工资'])
df.rename_axis('员工编号', inplace=True)
df_1 = df.reset_index()
print(df_1)



"""
练习2：索引重新排列
s = pd.Series(
    [90, 85, 95],
    index=["张三", "李四", "王五"]
)
要求：按照王五、张三、李四重新排列；新增赵六并填充 0；检查索引是否唯一。
"""
s = pd.Series(
    [90, 85, 95],
    index=["张三", "李四", "王五"]
)
print(s)
s_1 = s.reindex(["王五", "张三", "李四"])
print(s_1)
s_2 = s_1.reindex(["王五", "张三", "李四","赵六"], fill_value=0)
print(s_2.index.is_unique)
print(s_2.index.duplicated())
print(s_2)


"""
练习3：数据类型转换
df = pd.DataFrame({
    "商品": ["鼠标", "键盘", "耳机"],
    "价格": ["59", "错误", "199"],
    "销量": ["120", "80", "60"]
})
要求：价格转换为数值，错误值变 NaN；销量转换为整数；计算有效价格平均值和总销量。
"""
df_2 = pd.DataFrame({
    "商品": ["鼠标", "键盘", "耳机"],
    "价格": ["59", "错误", "199"],
    "销量": ["120", "80", "60"]
})
df_2["价格"] = pd.to_numeric(df_2["价格"], errors='coerce')
df_2["销量"] = df_2["销量"].astype("int64")
print(df_2)
print(df_2.dtypes)
print(df_2["价格"].mean())
print(df_2["销量"].sum())


"""
练习4：日期处理
df = pd.DataFrame({
    "订单ID": ["A001", "A002", "A003"],
    "订单日期": ["2026-01-10", "2026-02-15", "错误日期"]
})
要求：订单ID设置为索引；转换日期；错误日期变 NaT；提取年份和月份；统计缺失日期数量。
"""
df_3 = pd.DataFrame({
    "订单ID": ["A001", "A002", "A003"],
    "订单日期": ["2026-01-10", "2026-02-15", "错误日期"]
})
print(df_3)
df_3.set_index("订单ID", inplace=True)
print(df_3)
df_3["订单日期"] = pd.to_datetime(df_3["订单日期"], format="%Y-%m-%d", errors="coerce")
print(df_3)
print(df_3["订单日期"].dt.year)
print(df_3["订单日期"].isna().sum())
