import json

import requests

url = 'https://api.bulgarianhistory.shop/api/1/products'
file_path = 'books_retrieved.txt'
prices_path = 'prices.txt'

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:142.0) Gecko/20100101 Firefox/142.0',
    'Accept': 'application/json, text/plain, */*',
    'Accept-Language': 'en-US,en;q=0.5',
    # 'Accept-Encoding': 'gzip, deflate, br, zstd',
    'x-cf-shop-key': 'bulgarianhistory',
    'Origin': 'https://bulgarianhistory.shop',
    'Connection': 'keep-alive',
    'Referer': 'https://bulgarianhistory.shop/',
    'Sec-Fetch-Dest': 'empty',
    'Sec-Fetch-Mode': 'cors',
    'Sec-Fetch-Site': 'same-site',
    'DNT': '1',
    'Sec-GPC': '1',
    # Requests doesn't support trailers
    # 'TE': 'trailers',
}

params = {
    'categoryKey': '4',
    'skip': '0',
    'limit': '998',
    'sort': 'date',
}

response = requests.get(url=url, headers=headers, params=params)

# If something goes wrong during retrieval, don't rewrite the file with nothing.
if response.status_code != 200:
    exit(1)

names = []
prices = []
for pair in enumerate(json.loads(response.text)['result']['products']):
    dynamic_name = pair[1]['data']['name']
    dynamic_price = pair[1]['data']['price']
    names.append(dynamic_name)
    prices.append(float(dynamic_price))

with open(f'{file_path}', 'w', encoding='utf-8') as f:
    f.write('\n'.join(sorted(names))+'\n')

with open(f'{prices_path}', 'w', encoding='utf-8') as f:
    f.write('Price to obtain them all: ' + str(sum(prices)))