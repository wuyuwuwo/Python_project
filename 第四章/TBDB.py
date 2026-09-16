import requests
import csv
from lxml import html

url = "https://www.themoviedb.org"
url_1 = "https://www.themoviedb.org/movie/top-rated"

response = requests.get(url_1)

document = html.fromstring(response.text)
movie_list = document.xpath("//div[@class='media-list-results contents']/div")

all_movies = []
for movie in movie_list:
    movie_url = movie.xpath("./div/div/a/@href")
    url_2 = url + movie_url[0]
    # print(url_2)

    headers = {
        "User-Agent": "Mozilla/5.0",
        "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8"
    }

    response_2 = requests.get(
        url_2,
        headers=headers,
        timeout=10
    )
    # response_2 = requests.get(url_2)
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

    print(f"{movie_1} {movie_2} {movie_3} {movie_4} {movie_5}")

    # 一部电影 → 一个字典
    movie_data = {
        "电影名": movie_1,
        "年份": movie_2,
        "上映日期": movie_3,
        "类型": movie_4,
        "时长": movie_5,
        "网址": url_2
    }

    # 字典 → all_movies
    all_movies.append(movie_data)


    with open("movies.csv", "w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=[
                "电影名",
                "年份",
                "上映日期",
                "类型",
                "时长",
                "网址"
            ]
        )

        writer.writeheader()

        writer.writerows(all_movies)


