import requests #pip install request

query = " artifical intelligence"
api = "c3fef030d8134be6a49690b2f11532b4"

url = f"https://newsapi.org/v2/everything?q={query}&from=2026-03-30&sortBy=publishedAt&apiKey={api}" 

print(url)
r = requests.get(url)

data = r.json()
articles = data["articles"]

for  index, article in enumerate(articles):
    print(index+1,article["title"], article["url"])
    print("\n******************************************\n")
    