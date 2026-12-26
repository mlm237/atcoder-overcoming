import requests
import time
import json

T = 0
submissions = []
while True:
    res = requests.get(
        f"https://kenkoooo.com/atcoder/atcoder-api/v3/user/submissions?user=mlm237&from_second={T}"
    )
    L = res.json()
    if len(L) == 500:
        submissions.extend(L)
        T = L[-1]["epoch_second"] + 1
        time.sleep(1.5)
    elif len(L) == 0:
        break
    else:
        submissions.extend(L)
        break
with open("data/submissions.json", "w", encoding="utf-8") as f:
    json.dump(submissions, f)


res = requests.get("https://atcoder.jp/users/mlm237/history/json")
rates = res.json()

with open("data/rates.json", "w", encoding="utf-8") as f:
    json.dump(rates, f)
