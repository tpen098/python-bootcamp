from bs4 import BeautifulSoup

with open("data/shop.html", encoding="utf-8") as file:
    soup = BeautifulSoup(file, "html.parser")

for product in soup.find_all("div", class_="product"):
    name = product.find("h2").text
    price = product.find("span", class_="price").text
    print(name, price)
