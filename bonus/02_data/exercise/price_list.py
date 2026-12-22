from bs4 import BeautifulSoup

with open("data/shop.html", encoding="utf-8") as file:
    soup = BeautifulSoup(file, "html.parser")

# TODO: Print each product's name and its price as a number
# TODO: Print the total of all the prices
