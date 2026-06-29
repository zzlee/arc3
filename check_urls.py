import requests

scorecard_id = "6543aae8-3f10-4e77-92f6-a99228f5d016"

urls = [
    f"https://three.arcprize.org/scorecard/{scorecard_id}",
    f"https://three.arcprize.org/scorecards/{scorecard_id}",
    f"https://three.arcprize.org/api/scorecard/{scorecard_id}",
    f"https://three.arcprize.org/api/scorecard/get?scorecard_id={scorecard_id}",
    f"https://arcprize.org/scorecard/{scorecard_id}",
    f"https://arcprize.org/scorecards/{scorecard_id}",
    f"https://arcprize.org/platform/scorecard/{scorecard_id}",
    f"https://arcprize.org/platform/scorecards/{scorecard_id}",
]

for url in urls:
    try:
        res = requests.get(url, timeout=5)
        print(f"URL: {url} -> Status: {res.status_code}")
    except Exception as e:
        print(f"URL: {url} -> Exception: {e}")
