# import requests
# from bs4 import BeautifulSoup
#
# url = "https://hanime1.me/search?genre=%E8%A3%8F%E7%95%AA"
#
# response = requests.get(url)
# soup = BeautifulSoup(response.text,"html.parser")
#
# a_list = soup.select("div.home-rows-videos-title")
# for a in a_list:
#     print(a.get_text(strip=True))







# from playwright.sync_api import sync_playwright
# from bs4 import BeautifulSoup
# from urllib.parse import urljoin
#
#
# url = "https://hanime1.me/search?genre=%E8%A3%8F%E7%95%AA"
#
#
# with sync_playwright() as p:
#
#     # 启动浏览器
#     browser = p.chromium.launch(headless=False)
#
#     # 创建页面
#     page = browser.new_page()
#
#     while url:
#
#         print("\n正在爬取：", url)
#
#         # 访问网页
#         page.goto(url, wait_until="networkidle")
#
#         # 获取最终 HTML
#         html = page.content()
#
#         # BeautifulSoup 解析
#         soup = BeautifulSoup(html, "html.parser")
#
#         # 找视频标题
#         videos = soup.select("div.home-rows-videos-title")
#
#         print("找到：", len(videos), "个视频")
#
#         for video in videos:
#             title = video.get_text(strip=True)
#             print(title)
#
#         # 找“下一页”
#         next_button = soup.select_one('a[rel="next"]')
#
#         if next_button:
#
#             # 获取 href
#             href = next_button.get("href")
#
#             # 相对 URL → 绝对 URL
#             url = urljoin(url, href)
#
#         else:
#
#             # 没有下一页
#             url = None
#
#     browser.close()




import time
from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup

base_url = "https://hanime1.me/search?genre=%E8%A3%8F%E7%95%AA"

with sync_playwright() as p:

    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    for page_number in range(1, 74):

        print(f"\n========== 第 {page_number} 页 ==========")

        url = f"{base_url}&page={page_number}"

        try:
            page.goto(
                url,
                wait_until="domcontentloaded",
                timeout=60000
            )

            html = page.content()
            soup = BeautifulSoup(html, "html.parser")

            videos = soup.select("div.home-rows-videos-title")

            print("找到：", len(videos), "个")

            for video in videos:
                print(video.get_text(strip=True))

        except Exception as e:
            print(f"第 {page_number} 页发生错误：")
            print(e)
            break

    browser.close()





