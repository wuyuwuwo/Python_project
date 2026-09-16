import pandas as pd
import json

"""
练习1：读取 JSON
读取 products.json，计算商品销售额，并输出销售额最高的商品。
"""
df = pd.read_json('products.json')
print(df)
df['num'] = df['price'] * df['sales']
print(df.sort_values('num', ascending=False).iloc[0])

"""
练习2：保存 JSON
将一个 DataFrame 保存为 records 格式 JSON，要求中文不转义。
"""
df.to_json('products_records.json', orient='records', force_ascii=False, indent=2)
df.to_json('products_columns.json', orient='columns', force_ascii=False, indent=2)
df.to_json('products_index.json', orient='index', force_ascii=False, indent=2)
df.to_json('products_values.json', orient='values', force_ascii=False, indent=2)
df.to_json('products_split.json', orient='split', force_ascii=False, indent=2)
df.to_json('products_table.json', orient='table', force_ascii=False, indent=2)
"""
练习3：JSON Lines
将 DataFrame 保存为 JSON Lines，再分块读取，每块2行。
"""
df.to_json('products_lines.jsonl', orient='records', force_ascii=False, lines=True)
a = pd.read_json('products_lines.jsonl', lines=True, chunksize=2)
for i in a:
    print(i)

"""
练习4：展开嵌套字典
将 shop 中的 name、city 展开为 shop_name、shop_city。
"""
with open('api_response.json', 'r', encoding='utf-8') as a:
    data = json.load(a)
print(data)
df = pd.json_normalize(data, sep='_', record_path=['data','products'], meta='code')
print(df)
print(df.columns.to_list())


"""
练习5：解析订单商品
将订单 JSON 中的 items 展开，同时保留 order_id。
"""
