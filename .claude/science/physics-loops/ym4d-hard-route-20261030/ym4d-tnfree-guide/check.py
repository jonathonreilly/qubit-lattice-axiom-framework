"""Reconstruct every reported interval directly from the saved block observables."""
import csv
import json
import os
import math
from collections import defaultdict
from pathlib import Path

root = Path(os.environ.get("TNFREE_DATA", Path(__file__).resolve().parent))
cells = [json.loads(line) for line in (root/"cells.jsonl").read_text().splitlines()]
group = defaultdict(list)
seeds = set()
with (root/"blocks.csv").open() as source:
    for row in csv.DictReader(source):
        key = (int(row["side"]),float(row["beta"]),int(row["depth"]),row["end"],row["phase"])
        assert row["seed"] not in seeds
        seeds.add(row["seed"])
        b = key[1]*(1-float(row["H"])+4*(float(row["p"])-float(row["J"])))/math.sqrt(12)
        assert abs(b-(float(row["early"])+float(row["late"]))/2)<3e-14
        group[key].append((int(row["block"]),int(row["hot"]),b))

records = {}
for row in cells:
    if "phase" not in row:
        continue
    key = tuple(row[k] for k in ("side","beta","depth","end","phase"))
    assert key not in records
    records[key] = row
    blocks = group.pop(key)
    assert [(i,h) for i,h,_ in blocks] == [(i,1-i%2) for i in range(16)]
    values = [b for _,_,b in blocks]
    mean = sum(values)/16
    se = math.sqrt(sum((b-mean)**2 for b in values)/(16*15))
    assert abs(se-row["se"])<1e-14
    for name,m in (("lo",-5),("estimate",0),("hi",5)):
        bound=max(0.,mean+m*se)
        if key[2]:
            bound=(2*bound)**2
        assert abs(row[name]-bound)<1e-12
assert not group
baselines={"flat","pattern-a","rough"}
for side in (4,6,8):
    for beta in (1.02,1.1,1.2):
        batch = next((r for r in cells if r["side"]==side and r["beta"]==beta and "skipped" in r),None)
        if batch or (side==8 and not any(k[0]==8 for k in records)):
            continue
        for depth in (1,2,0):
            train = {k[3]:r for k,r in records.items() if k[:3]==(side,beta,depth) and k[4]=="train"}
            test = {k[3] for k in records if k[:3]==(side,beta,depth) and k[4]=="test"}
            assert len(train)==8
            chosen=max(train.keys()-baselines,key=lambda e:train[e]["B"])
            assert test==baselines|{chosen}
print(f"Checked {len(records)} cells and {len(seeds)} distinct block seeds.")
