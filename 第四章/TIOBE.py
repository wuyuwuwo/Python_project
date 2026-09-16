# from playwright.sync_api import sync_playwright
# from bs4 import BeautifulSoup
#
# url = "https://hanime1.me/search?genre=%E8%A3%8F%E7%95%AA"
#
# with sync_playwright() as p:
#     # 启动Chromium浏览器，无头模式后台运行
#     browser = p.chromium.launch(headless=True)
#     # 创建页面
#     page = browser.new_page()
#     # 访问网页，等待页面加载完成
#     page.goto(url, wait_until="networkidle")
#
#     # 获取JS渲染完毕后的完整网页源码
#     html = page.content()
#     # 交给BeautifulSoup解析
#     soup = BeautifulSoup(html, "html.parser")
#
#     # 你之前写的选择器 #top20 tr
#     a_list = soup.select("div.home-rows-videos-title")
#     for a in a_list:
#         print(a.get_text(strip=True))
#
#     # 关闭浏览器释放资源
#     browser.close()
from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup

url = "https://hanime1.me/search?genre=%E8%A3%8F%E7%95%AA"

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    page.goto(url, wait_until="domcontentloaded")

    print("当前网址：", page.url)
    print("网页标题：", page.title())

    html = page.content()

    print("HTML长度：", len(html))
    print(html[:3000])

    soup = BeautifulSoup(html, "html.parser")

    result = soup.select("div.home-rows-videos-title")

    print("找到数量：", len(result))

    for item in result:
        print(item.get_text(strip=True))

    browser.close()
