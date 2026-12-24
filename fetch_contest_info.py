import requests
import time
import json


D=[]
res=requests.get("https://kenkoooo.com/atcoder/resources/problem-models.json")
L=res.json()
D.extend(L)

with open("data/difficults.json", "w", encoding="utf-8") as f:
    json.dump(D, f)

D=[]
res=requests.get("https://kenkoooo.com/atcoder/resources/contests.json")
L=res.json()
D.extend(L)

with open("data/contests.json", "w", encoding="utf-8") as f:
    json.dump(D, f)

D=[]
res=requests.get("https://kenkoooo.com/atcoder/resources/contest-problem.json")
L=res.json()
D.extend(L)

with open("data/pairs.json", "w", encoding="utf-8") as f:
    json.dump(D, f)
