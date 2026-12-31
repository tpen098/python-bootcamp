import requests
from bs4 import BeautifulSoup

URL = "https://quotes.toscrape.com/"
response = requests.get(URL, timeout=10)
response.raise_for_status()

soup = BeautifulSoup(response.text, "html.parser")
for author in soup.find_all("small", class_="author")[:3]:
    print(author.text)
