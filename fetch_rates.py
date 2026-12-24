import requests
import time
import json


D=[]
res=requests.get("https://atcoder.jp/users/mlm237/history/json")
L=res.json()
D.extend(L)

with open("data/rates.json", "w", encoding="utf-8") as f:
    json.dump(D, f)