import requests
from bs4 import BeautifulSoup

headers = {"User-Agent": "Mozila/5.0 (Windows NT 10.0; win64; x64)"}
url = "https://www.baitoru.com/kansai/jlist/hyogo/kobeshi/conveni/stp4/"

res = requests.get(url, headers=headers)
soup = BeautifulSoup(res.text, "html.parser")

jobs = []
for link in soup.find_all("a"):
    href = link.get("href")
    if href and "/job" in href and href not in jobs:
        jobs.append(href)

print(len(jobs))
for j in jobs[:5]:
    print(j)
