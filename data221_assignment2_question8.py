from bs4 import BeautifulSoup
import requests
content = requests.get("https://en.wikipedia.org/wiki/Data_science").text
soup = BeautifulSoup(content, 'html5lib')

info = soup.find("div", id = "mw-content-text")
exclude = ["References", "External links", "See also", "Notes"]

headings = []
for h2 in info.find_all("h2"): #tried to make this work for a while, I think it's just the wikipedia article that doesn't work with it
    text = h2.text.replace("[edit]","").strip()
    skip = False
    for word in exclude:
        if word in text:
            skip = True
            break
    if not skip:
        headings.append(h2.text)
with open("headings.txt", "w") as file:
    for heading in headings:
        file.write(heading + "\n")

