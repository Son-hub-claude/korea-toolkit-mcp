# packages: beautifulsoup4 lxml
# task: scrape data from an HTML page
import csv
import re

from bs4 import BeautifulSoup

html = """
<html><head><title>Shop</title></head><body>
<div class="product" data-id="1"><h2><a href="/p/1">Lamp</a></h2><span class="price">$25.00</span></div>
<div class="product" data-id="2"><h2><a href="/p/2">Desk</a></h2><span class="price">$120.50</span></div>
<div class="product sold" data-id="3"><h2><a href="/p/3">Chair</a></h2><span class="price">$45.00</span></div>
<table id="specs"><tr><th>k</th><th>v</th></tr><tr><td>color</td><td>red</td></tr></table>
</body></html>
"""

soup = BeautifulSoup(html, "lxml")
print(soup.title.string)

products = []
for card in soup.select("div.product"):
    link = card.select_one("h2 a")
    price = float(card.find("span", class_="price").get_text(strip=True).lstrip("$"))
    products.append({"id": card["data-id"], "name": link.text, "url": link["href"],
                     "price": price, "sold": "sold" in card["class"]})

with open("products.csv", "w", newline="") as fh:
    writer = csv.DictWriter(fh, fieldnames=products[0].keys())
    writer.writeheader()
    writer.writerows(products)

rows = soup.find("table", id="specs").find_all("tr")[1:]
specs = dict([td.get_text() for td in r.find_all("td")] for r in rows)
print(specs)
print(soup.find_all(string=re.compile(r"\$\d+")))
for tag in soup.select(".sold"):
    tag.decompose()
print(len(soup.select(".product")), "products left in page")
for p in sorted(products, key=lambda p: p["price"]):
    print(p)
