import pandas as pd

"""
练习1：清理字符串
将 `['  PYTHON  ', ' JavaScript ', '\nPANDAS\n']` 去除两端空白并转成小写。
"""
a = pd.Series(['  PYTHON  ', ' JavaScript ', '\nPANDAS\n'])
print(a)
a = a.str.strip().str.lower()
print(a)

"""
练习2：关键词筛选
从 `['Python基础', 'JavaScript教程', 'Python爬虫', 'Pandas分析']` 中筛选包含 Python 或 Pandas 的内容。
"""
b = pd.Series(['Python基础', 'JavaScript教程', 'Python爬虫', 'Pandas分析'])
print(b)
print(b[b.str.contains(r"Python|Pandas", regex=True)])

"""
练习3：拆分商品信息
将 `['鼠标-59', '键盘-129', '耳机-199']` 拆分成商品、价格两列，并把价格转换为整数。
"""
c = pd.Series(['鼠标-59', '键盘-129', '耳机-199'])
print(c)
c = c.str.split('-',expand=True)
print(c)

"""
练习4：提取价格
从 `['价格¥99.50', '价格¥199.00', '暂无报价']` 中提取价格并转换为数值，未匹配的保留缺失值。
"""
d = pd.Series(['价格¥99.50', '价格¥199.00', '暂无报价'])
print(d)
d = d.str.replace('价格¥', '', regex=False)
d = pd.to_numeric(d, errors='coerce')
print(d)