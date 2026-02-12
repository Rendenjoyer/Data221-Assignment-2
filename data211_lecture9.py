#from newsapi import NewsApiClient
#news_api = NewsApiClient(api_key="63975848cda0426aa9656347b082a403")
#articles = news_api.get_everything(q="sierra leone",
#language="en", page_size=3)
#for article in articles["articles"]:
#    print(article["title"])
#    print(article["source"]["name"])
from sklearn.preprocessing import StandardScaler
data = [[10, 90], [12, 96], [9, 120], [13, 112], [8, 88]]

scaler = StandardScaler()
data = scaler.fit_transform(data)
print(data)