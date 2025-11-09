# kent/main.py

import requests
import pandas as pd
import duckdb
from bs4 import BeautifulSoup
from pathlib import Path
from fake_useragent import UserAgent


results = []
for i in range(1, 7):
    url = f"https://www.dutchgrown.com/collections/tulips?page={i}"
    base = 'https://www.dutchgrown.com'
    print(url)
    ua = UserAgent()
    headers = {'user-agent': ua.random}
    page = requests.get(url,  headers=headers)
    soup = BeautifulSoup(page.content, 'html.parser')

    tulips = soup.find_all("li", class_="is-col-6 is-col-4-md is-col-3-lg")

    for tulip in tulips:
        result = {
            'name': tulip.find('div', class_="product-card__meta").find('a').text,
            'link': base + tulip.find('div', class_="product-card__meta").find('a')['href'],
            'price': tulip.find('div', class_="product-card__meta").find_all('p')[1].text.strip().replace('\n', ' to ')
        }
        results.append(result)
df = pd.DataFrame(results)
df.to_csv('results.csv', index=False)
