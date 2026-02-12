from bs4 import BeautifulSoup
import requests
import pandas as pd
import re
content = requests.get("https://en.wikipedia.org/wiki/Machine_learning").text
soup = BeautifulSoup(content, 'html5lib')

info = soup.find("div", id = "mw-content-text")
for table in info.find_all("table"): #this question I could also never find out how to access the table in the wikipedia page
    rows = table.find_all("tr")
    if len([r for r in rows if r.find_all("td")]) >= 3:
        headers = []
        firstRow = rows[0].find_all("th")
        if firstRow:
            headers = [h.text.strip() for h in firstRow]
        else:
            cols = max([len(r.find_all("td","th")) for r in rows])
            headers = [f"col{i+1}" for i in range(cols)]
        data = []
        for row in rows[1:]:
            cells = row.find_all(["td", "th"])
            rowData = []
            for i, h in enumerate(headers):
                if i < len(cells):
                    text = re.sub(r"\[\d+\]","",cells[i].text.strip())
                else:
                    rowData.append("")
            if any(rowData):
                data.append(rowData)
        pd.DataFrame(data, columns=headers).tocsv("wiki_table.csv", index=False)
