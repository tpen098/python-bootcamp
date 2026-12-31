from bs4 import BeautifulSoup

html = '<p class="price">PHP <b>250</b></p>'
soup = BeautifulSoup(html, "html.parser")

print(soup.p)
print(soup.b.name)
print(soup.b.text)
