# print the start of every cited line, to check the file:line references of refute-d.md
import re,os
rec="../record"; lib=rec+"/library"
t=open("refute-d.md",encoding="utf-8").read()
cache={}
def lines(f):
    if f not in cache:
        cache[f]=open(f,encoding="utf-8",errors="replace").read().split("\n")
    return cache[f]
seen=set()
for m in re.finditer(r"([A-Za-z0-9_./\-]+\.(?:md|lean)):(\d+)((?:[-,]\d+)*)",t):
    name,a,rest=m.group(1),int(m.group(2)),m.group(3)
    key=(name,a,rest)
    if key in seen: continue
    seen.add(key)
    cand=[os.path.join(rec,name),os.path.join(lib,name)]
    f=next((c for c in cand if os.path.exists(c)),None)
    if not f:
        print("??",name,a,rest); continue
    L=lines(f); nums=[a]+[int(x) for x in re.findall(r"\d+",rest)]
    ok=all(n<=len(L) for n in nums)
    i=a
    while i<=len(L) and not L[i-1].strip(): i+=1
    print(("" if ok else "BEYOND END ")+f"{name}:{a}{rest} | "+L[i-1][:110])
