import requests


url = 'https://hanime1.me/search?genre=%E8%A3%8F%E7%95%AA'
headers={
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3'
}
response = requests.get(
    url,
    headers=headers 
    )
# print(response.status_code)
# print(response.cookies)
print(response.request.headers)
