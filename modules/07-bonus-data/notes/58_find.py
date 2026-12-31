from bs4 import BeautifulSoup

with open("data/shop.html", encoding="utf-8") as file:
    soup = BeautifulSoup(file, "html.parser")

print(soup.find("h2").text)
print(soup.find(id="hours").text)
print(soup.find("table"))
