import requests
import csv
from lxml import html
from concurrent.futures import ThreadPoolExecutor

url = "https://www.themoviedb.org"
url_1 = "https://www.themoviedb.org/movie/top-rated"

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8"
}

all_movies = []

def parse_detail(href):
    """子线程函数：爬取详情页"""
    url_2 = url + href
    try:
        response_2 = requests.get(url_2, headers=headers, timeout=10)
        document_2 = html.fromstring(response_2.text)

        movie_1 = document_2.xpath('//*[@id="original_header"]/div[2]/section/div[1]/h2/a/text()')
        movie_2 = document_2.xpath('//*[@id="original_header"]/div[2]/section/div[1]/h2/span/text()')
        movie_3 = document_2.xpath('//*[@id="original_header"]/div[2]/section/div[1]/div/span[2]/text()')
        movie_4 = document_2.xpath('//*[@id="original_header"]/div[2]/section/div[1]/div/span[3]/a/text()')
        movie_5 = document_2.xpath('//*[@id="original_header"]/div[2]/section/div[1]/div/span[4]/text()')

        movie_1 = movie_1[0].strip() if movie_1 else ""
        movie_2 = movie_2[0].strip() if movie_2 else ""
        movie_3 = movie_3[0].strip() if movie_3 else ""
        movie_4 = "、".join(x.strip() for x in movie_4)
        movie_5 = movie_5[0].strip() if movie_5 else ""
        print(f"{movie_1} {movie_2}")
        return {
            "电影名": movie_1,
            "年份": movie_2,
            "上映日期": movie_3,
            "类型": movie_4,
            "时长": movie_5,
            "网址": url_2
        }
    except Exception as e:
        print(f"详情页失败 {url_2}, error:{e}")
        return None


if __name__ == "__main__":
    # 获取首页所有链接
    resp = requests.get(url_1, headers=headers, timeout=10)
    doc = html.fromstring(resp.text)
    href_list = doc.xpath("//div[@class='media-list-results contents']/div//a/@href")
    href_list = list(set(href_list)) # 去重

    # 多线程并发请求
    with ThreadPoolExecutor(max_workers=3) as executor:
        results = executor.map(parse_detail, href_list)

    # 过滤掉None（失败的请求）
    all_movies = [item for item in results if item]

    # 一次性写入csv
    with open("movies_thread.csv", "w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["电影名", "年份", "上映日期", "类型", "时长", "网址"])
        writer.writeheader()
        writer.writerows(all_movies)

    print(f"多线程爬取结束，共 {len(all_movies)} 条")
