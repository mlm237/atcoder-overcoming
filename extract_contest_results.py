import json

use_contests=set()
with open("data/rates.json", "r", encoding="utf-8") as f:
    rates=json.load(f)
    for X in rates:
        if not X["IsRated"]:
            continue
        contest_name=X["ContestScreenName"].split(".")
        use_contests.add(contest_name[0])

contest_time={}
with open("data/contests.json", "r", encoding="utf-8") as f:
    contests=json.load(f)
    for contest in contests:
        name=contest["id"]
        if name not in use_contests:
            continue
        contest_time[name]=(contest["start_epoch_second"],contest["start_epoch_second"]+contest["duration_second"])

use_pairs={}

with open("data/pairs.json", "r", encoding="utf-8") as f:
    pairs=json.load(f)
    for pair in pairs:
        name=pair["contest_id"]
        if name not in use_contests:
            continue
        use_pairs.setdefault(name, []).append(pair["problem_id"])

AC_problems=set()
with open("data/submissions.json", "r", encoding="utf-8") as f:
    submissions=json.load(f)
    for submission in submissions:
        contest_id=submission["contest_id"]
        if (contest_id not in use_contests) or (submission["result"] != "AC") or not (contest_time[contest_id][0] <= submission["epoch_second"] <= contest_time[contest_id][1]):
            continue
        AC_problems.add((contest_id,submission["problem_id"]))

result=[]

for contest,problems in use_pairs.items():
    for problem in problems:
        if (contest,problem) in AC_problems:
            result.append({"contest_id":contest, "problem_id":problem, "success": True})

        else:
            result.append({"contest_id":contest, "problem_id":problem, "success": False})


with open("data/contest_results.json", "w", encoding="utf-8") as f:
    json.dump(result, f)