import json


def load_json(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def get_use_contest(history):
    use_contests = set()
    for row in history:
        if not row["IsRated"]:
            continue
        use_contests.add(row["ContestScreenName"].split(".")[0])
    return use_contests


def get_contest_time(contests, use_contests):
    contest_time = {}
    for contest in contests:
        name = contest["id"]
        if name not in use_contests:
            continue
        contest_time[name] = (
            contest["start_epoch_second"],
            contest["start_epoch_second"] + contest["duration_second"],
        )
    return contest_time


def get_use_pair(pairs, use_contests):
    use_pairs = {}
    for pair in pairs:
        name = pair["contest_id"]
        if name not in use_contests:
            continue
        use_pairs.setdefault(name, []).append(pair["problem_id"])
    return use_pairs


def get_AC_problem(submissions, use_contests, contest_time):
    AC_problems = set()
    for submission in submissions:
        contest_id = submission["contest_id"]
        if contest_id not in use_contests:
            continue
        if submission["result"] != "AC":
            continue
        start, end = contest_time[contest_id]
        if not (start <= submission["epoch_second"] <= end):
            continue
        AC_problems.add((contest_id, submission["problem_id"]))
    return AC_problems


rates = load_json("data/rates.json")
use_contests = get_use_contest(rates)

contests = load_json("data/contests.json")
contest_time = get_contest_time(contests, use_contests)

pairs = load_json("data/pairs.json")
use_pairs = get_use_pair(pairs, use_contests)

submissions = load_json("data/submissions.json")
AC_problems = get_AC_problem(submissions, use_contests, contest_time)


result = []

for contest, problems in use_pairs.items():
    for problem in problems:
        if (contest, problem) in AC_problems:
            result.append(
                {"contest_id": contest, "problem_id": problem, "success": True}
            )

        else:
            result.append(
                {"contest_id": contest, "problem_id": problem, "success": False}
            )

with open("data/contest_results.json", "w", encoding="utf-8") as f:
    json.dump(result, f)
