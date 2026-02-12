from bs4 import BeautifulSoup
import requests
content = requests.get("https://en.wikipedia.org/wiki/Data_science").text
soup = BeautifulSoup(content, 'html5lib')

title = soup.find("title").text
print(title)

paragraphs = soup.find("div", {"id": "mw-content-text"})
for paragraph in paragraphs.find_all('p'):
    text = paragraph.text.strip()
    if len(text) > 50:
        print(text)