import os, sys, re, json
from pathlib import Path
root=Path(__file__).resolve().parents[1]
name,method,payload=json.load(sys.stdin)
assert name in ("reading","CHECKPOINT","transfer")
path=root/(name+".md")
src=path.read_text()
if method=="append":
 d,t=payload
 p=src.rindex("\nRESULT: ")
 assert src[p:].strip().count("\n")==0
 dest=src[:p+1]+d.rstrip()+"\n\nRESULT: "+(t if t is not None else src[p+9:].rstrip())+"\n"
elif method=="replace":
 a,b=payload
 assert src.count(a)==1
 dest=src.replace(a,b)
else:raise ValueError(method)
assert dest.strip().splitlines()[-1].startswith("RESULT: ") and "RESULT: " not in dest.strip().splitlines()[-1][8:]
assert src!=dest
tmp=Path(__file__).with_name(name+".append")
with tmp.open('x') as f:
 f.write(dest)
assert path.read_text()==src
os.replace(tmp,path)
print(name,method,len(dest))
