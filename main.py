import requests
from bs4 import BeautifulSoup
r = requests.get("https://www.crummy.com/software/BeautifulSoup/bs4/doc/")
soup = BeautifulSoup(r.text, "html.parser")
print(soup.prettify())

