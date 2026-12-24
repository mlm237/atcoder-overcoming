import json

use_contests=[]
with open("data/rates.json", "r", encoding="utf-8") as f:
    rates=json.load(f)
    for X in rates:
        if not X["IsRated"]:
            continue
        contest=X["ContestScreenName"].split(".")
        use_contests.append(contest[0])
print(len(use_contests))