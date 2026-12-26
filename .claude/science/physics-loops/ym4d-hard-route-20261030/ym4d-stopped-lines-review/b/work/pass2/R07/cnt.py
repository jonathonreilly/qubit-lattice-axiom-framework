# list files (outside the note itself) where a regex occurs, with first hit lines
import sys,re,os,io
P="(SSD)/Mac Storage/Work/Codex/ym4d/review-b/record/"
rx=re.compile(sys.argv[1],re.I); mx=int(sys.argv[2]) if len(sys.argv)>2 else 12
out=[]
for r,d,fs in os.walk(P):
    d[:]=[x for x in d if x not in ("lean",".git")]
    for f in fs:
        if f.endswith((".md",".txt")):
            p=os.path.join(r,f)
            try: L=io.open(p,encoding="utf-8",errors="replace").read().split("\n")
            except Exception: continue
            h=[i+1 for i,s in enumerate(L) if rx.search(s)]
            if h: out.append((os.path.relpath(p,P),len(h),h[:6]))
out.sort(key=lambda t:t[0])
print("files",len(out))
for t in out[:mx]: print(t[0],t[1],t[2])
