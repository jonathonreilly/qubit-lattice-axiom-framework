# search only the large run folders: python3 -I big.py "regex" [max] [context]
import re,sys,io,os
pat=re.compile(sys.argv[1],re.I); mx=int(sys.argv[2]) if len(sys.argv)>2 else 40; w=int(sys.argv[3]) if len(sys.argv)>3 else 130
n=0
for d,ds,fs in os.walk("record"):
    ds.sort()
    if not any(x in d for x in ("fresh-attack","method-transfer","tool-first","_astra-thread","ym4d-20261215","committee-")): continue
    for f in sorted(fs):
        if not f.endswith(".md") or f.startswith("._"): continue
        p=os.path.join(d,f); s=io.open(p,encoding="utf-8",errors="replace").read()
        for m in pat.finditer(s):
            n+=1
            if n<=mx:
                ln=s.count("\n",0,m.start())+1
                print(p.replace("record/","")+":"+str(ln)+": "+s[max(0,m.start()-w):m.end()+w].replace("\n"," "))
print("total",n)
