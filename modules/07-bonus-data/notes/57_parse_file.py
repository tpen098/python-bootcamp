from bs4 import BeautifulSoup

with open("data/shop.html", encoding="utf-8") as file:
    soup = BeautifulSoup(file, "html.parser")

print(soup.title.text)
print(soup.h1.text)
