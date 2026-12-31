from bs4 import BeautifulSoup

with open("data/shop.html", encoding="utf-8") as file:
    soup = BeautifulSoup(file, "html.parser")

for link in soup.find_all("a"):
    print(link.text, link["href"])
