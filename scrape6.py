import requests
from bs4 import BeautifulSoup

headers = {"User-Agent": "Mozila/5.0 (Windows 10.0; win64; x64)"}
url = "https://www.baitoru.com/kansai/jlist/hyogo/kobeshi/conveni/stp4/"

res = requests.get(url, headers=headers)
soup = BeautifulSoup(res.text, "html.parser")

links = []
for link in soup.find_all("a"):
    href = link.get("href")
    if href and "/jobdetail/" in href and href not in [x.get("href") for x in links]:
        links.append(link)

def get_job(card, href):
    pieces = []
    for line in card.get_text(separator="\n").split("\n"):
        line = line.strip()
        if line:
            pieces.append(line)

    job = {}
    job["id"] = href.split("/jobdetail/")[1].split("#")[0]
    job["url"] = "https://www.baitoru.com" + href.split("#")[0]
    job["title"] = ""
    job["wage"] = ""
    job["place"] = ""

    for piece in pieces:
        if "店" in piece and job["title"] == "":
            job["title"] = piece
        if "円" in piece and job["wage"] == "":
            job["wage"] = piece
        if "徒歩" in piece and job["place"] == "":
            job["place"] = piece
        if "神戸市" in piece and "区" in piece and job["place"] == "":
            job["place"] = piece
    return job

for link in links[:6]:
    card = link
    for i in range(4):
        card = card.parent
    print(get_job(card,link.get("href")))
    print("-----")

