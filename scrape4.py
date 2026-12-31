import requests
from bs4 import BeautifulSoup

headers = {"User-Agent": "Mozila/5.0 (Windows NT 10.0; win64; x64)"}
url = "https://www.baitoru.com/kansai/jlist/hyogo/kobeshi/conveni/stp4/"

res = requests.get(url, headers=headers)
soup = BeautifulSoup(res.text, "html.parser")

links = []
for link in soup.find_all("a"):
    href = link.get("href")
    if href and "/jobdetail/" in href and href not in [x.get("href") for x in links]:
        links.append(link)

print(len(link))

card = links[5]
for i in range (5):
    card = card.parent
    print("---- level", i+1, card.name, card.get("class"))
    print(card.get_text()[:150])
