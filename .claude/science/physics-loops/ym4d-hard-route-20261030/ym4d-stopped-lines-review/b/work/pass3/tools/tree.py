import json,sys,re
d=json.load(open(sys.argv[1]))
print("truncated:",d.get("truncated"),"entries:",len(d["tree"]))
pats=sys.argv[2:]
for e in d["tree"]:
    if e["type"]!="blob": continue
    b=e["path"].split("/")[-1]
    for p in pats:
        if re.fullmatch(p,b): print(e["path"],e["size"],e["sha"])
