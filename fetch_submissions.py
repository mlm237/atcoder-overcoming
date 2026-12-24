import requests
import time
import json

T=0
D=[]
while True:
    res=requests.get(f"https://kenkoooo.com/atcoder/atcoder-api/v3/user/submissions?user=mlm237&from_second={T}")
    L=res.json()
    if len(L)==500:
        D.extend(L)
        T=L[-1]["epoch_second"]+1
        time.sleep(1.5)
    elif len(L)==0:
        break
    else:
        D.extend(L)
        break
with open("data/submissions.json", "w", encoding="utf-8") as f:
    json.dump(D, f)