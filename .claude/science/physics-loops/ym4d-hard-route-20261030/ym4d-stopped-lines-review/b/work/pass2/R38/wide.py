# wide search: python3 -I wide.py "regex" [max] [context chars]; prints file:line and a window round the hit
import re,sys,io,os
pat=re.compile(sys.argv[1],re.I); mx=int(sys.argv[2]) if len(sys.argv)>2 else 40; w=int(sys.argv[3]) if len(sys.argv)>3 else 110
skip=set("""gap-gbntool-astra62 gap-direction-1201-fable gap-crux-skeleton-combined gap-next-neon gap-next-carbon gap-next-fable gap-next-opus gap-next-astra62""".split())
n=0
for d,ds,fs in os.walk("record"):
    ds.sort()
    for f in sorted(fs):
        if not f.endswith((".md",".txt",".item",".tex")) or f.startswith("._"): continue
        if f[:-3] in skip: continue
        p=os.path.join(d,f)
        try: s=io.open(p,encoding="utf-8",errors="replace").read()
        except Exception as e: continue
        for m in pat.finditer(s):
            n+=1
            if n<=mx:
                ln=s.count("\n",0,m.start())+1
                a=max(0,m.start()-w); b=min(len(s),m.end()+w)
                print(p.replace("record/","")+":"+str(ln)+": "+s[a:b].replace("\n"," "))
print("total",n)
