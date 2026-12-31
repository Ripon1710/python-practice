import requests

headers = {"User-Agent": "Mozila/5.0 (Windows NT 10.0; win64; x64)"}
urls = [
    "https://www.baitoru.com/kansai/jlist/hyogo/kobeshi/conveni/stp4/",
    "https://crew.lawson.co.jp/jobfind-pc/job/All/149709",
]

for url in urls:
    res = requests.get(url, headers=headers)
    print(res.status_code, len(res.text), url)