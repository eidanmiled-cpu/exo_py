let a=2
a=2
a+2
import requests
request.get('books.toscrape.com')
requests.get('books.toscrape.com')
requests.get('https://books.toscrape.com')
import requests
a=requests('https://books.toscrape.com/')
a=requests.get('https://books.toscrape.com/')
html=a.content
print(html)
soup = BeautifulSoup(html,"html.parser")

prix = soup.find_all(class_="price_color")
for p in prix:
    print(p.get_text(strip=True))

nom = soup.find_all("a")
for n in nom:
    print(n.get_text(strip=True))
