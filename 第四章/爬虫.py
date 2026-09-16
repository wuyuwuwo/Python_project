import requests
from bs4 import BeautifulSoup

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}
url = 'https://www.tiobe.com/tiobe-index/'
response = requests.get(url, headers=headers)

soup = BeautifulSoup(response.text,"html.parser")

# # 直接找到 class="table-striped" 的目标表格，页面其他table直接忽略
# table = soup.find("table", id="top20" )
# # 只拿这个表格内部tbody的tr，页面别的tr根本不会进入循环
# tr_list = table.select("tbody tr")

# 直接一次性获取目标表格内所有tr
tr_list = soup.select("#top20 tbody tr")

for tr in tr_list:
    td_list = tr.select("td")
    lang_name = td_list[4].get_text(strip=True)
    percent = td_list[5].get_text(strip=True)
    print(f"{lang_name} 占比：{percent}")