import requests
from urllib.parse import urlparse
from bs4 import BeautifulSoup
class Parser:
    def __init__(self, page: str) -> None:
        self.r = requests.get(page)
        self.soup = BeautifulSoup(self.r.text, "lxml")
        self.parseroot = urlparse(page)
    def get_links(self) -> list[str]:
        prefix_sec = "https://"
        prefix = "http://"
        links = []
        for link in self.soup.find_all("a"):
            href = link.get("href")
            parse = urlparse(str(href))
            if href is None:
                continue
            if not (parse.scheme):
                if parse.path.startswith("/"):
                    if parse.path.endswith("/"):
                        href = (str(self.parseroot.scheme)) + "://" + str(self.parseroot.netloc) + str(parse.path) + "?" + str(parse.query)
                    else:
                        href = (str(self.parseroot.scheme)) + "://" + str(self.parseroot.netloc) + str(parse.path) + "/?" + str(parse.query)
                else:
                    if parse.path.endswith("/"):
                        href = (str(self.parseroot.scheme)) + "://" + str(self.parseroot.netloc) + "/" + str(parse.path) + "?" + str(parse.query)
                    else:
                        href = (str(self.parseroot.scheme)) + "://" + str(self.parseroot.netloc) + "/" + str(parse.path) + "/?" + str(parse.query)
            links.append(str(href))
        return links
    def get_strings(self) -> list[str]:
        strings = []
        for string in self.soup.find_all("a"):
            strings.append(string.get("string"))
        for string in self.soup.find_all("p"):
            strings.append(string.get("string"))
        for string in self.soup.find_all("title"):
            strings.append(string.get("string"))
        return strings

