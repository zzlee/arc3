import requests

guid = "1e696fde-20d0-446d-a4d8-f825ad063274"

urls = [
    f"https://three.arcprize.org/replay/{guid}",
    f"https://arcprize.org/replay/{guid}",
]

for url in urls:
    try:
        res = requests.get(url, timeout=5)
        print(f"URL: {url} -> Status: {res.status_code}")
    except Exception as e:
        print(f"URL: {url} -> Exception: {e}")
