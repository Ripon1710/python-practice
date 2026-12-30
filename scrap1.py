import requests
from bs4 import BeautifulSoup

res = requests.get("https://books.toscrape.com/")
soup = BeautifulSoup(res.text, "html.parser")

books = soup.find_all("article")
print(len(books))



for book in books:
   
    title = book.find("h3").find("a")["title"]
    price = book.find("p", class_= "price_color").text
    print(title)
    print(price)