import requests
from bs4 import BeautifulSoup

url = "https://books.toscrape.com"
response = requests.get(url)
response.raise_for_status()

soup = BeautifulSoup(response.content, "html.parser")

prix = soup.find_all(class_="price_color")
for p in prix:
    print(p.get_text(strip=True))
