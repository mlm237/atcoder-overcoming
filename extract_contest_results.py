import json
from datetime import datetime

use_contests=[]
set_contests=set()
with open("data/rates.json", "r", encoding="utf-8") as f:
    rates=json.load(f)
    for X in rates:
        if not X["IsRated"]:
            continue
        contest_name=X["ContestScreenName"].split(".")
        use_contests.append(contest_name[0])
        set_contests.add(contest_name[0])

contest_time={}
with open("data/contests.json", "r", encoding="utf-8") as f:
    contests=json.load(f)
    for contest in contests:
        name=contest["id"]
        if name not in set_contests:
            continue
        contest_time[name]=(contest["start_epoch_second"],contest["start_epoch_second"]+contest["duration_second"])

use_pairs={}

with open("data/pairs.json", "r", encoding="utf-8") as f:
    pairs=json.load(f)
    for pair in pairs:
        name=pair["contest_id"]
        if name not in set_contests:
            continue
        use_pairs.setdefault(name, []).append(pair["problem_id"])
