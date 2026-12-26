import requests
import json


res = requests.get("https://kenkoooo.com/atcoder/resources/problem-models.json")
diffs = res.json()

with open("data/difficults.json", "w", encoding="utf-8") as f:
    json.dump(diffs, f)


res = requests.get("https://kenkoooo.com/atcoder/resources/contests.json")
contests = res.json()
with open("data/contests.json", "w", encoding="utf-8") as f:
    json.dump(contests, f)


res = requests.get("https://kenkoooo.com/atcoder/resources/contest-problem.json")
pairs = res.json()
with open("data/pairs.json", "w", encoding="utf-8") as f:
    json.dump(pairs, f)
