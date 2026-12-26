# find every quoted phrase of R08.md in the record and print the lines where it stands
import re,os,sys,glob
base="record/"
s=open("work/pass2/R08.md",encoding="utf-8").read()
def norm(t):
    t=t.replace("‑","-").replace("–","-").replace("—","-").replace("’","'").replace("“",'"').replace("”",'"')
    t=re.sub(r"\s+"," ",t)
    return t
files=[]
names=["library/"+os.path.basename(x) for x in glob.glob(base+"library/*.md")]
extra=["FINISH.md","ym4d-method-transfer-astra63/transfer.md","ym4d-method-transfer-1214-astra63/transfer.md","ym4d-fresh-attack-astra63/build.md","committee-Y/carbon/report.md","committee-Y/opus/report.md","committee-Y/opus/brief-crux-y.txt"]
D={}
for n in names+extra:
    try: D[n]=[norm(l) for l in open(base+n,encoding="utf-8",errors="replace").read().split("\n")]
    except FileNotFoundError: print("missing",n)
lines=s.split("\n")
cur=""
out=[]
# join lines for quotes that run over a line end
offs=[];pos=0
for i,l in enumerate(lines):
    offs.append(pos);pos+=len(l)+1
import bisect
for m in re.finditer(r'"([^"]{6,600}?)"',s,flags=re.S):
    q=norm(m.group(1)).strip()
    ln=bisect.bisect_right(offs,m.start())
    head=[x for x in lines[:ln] if x.startswith("## ")]
    note=head[-1].split()[2] if head and len(head[-1].split())>2 and head[-1].split()[1].isdigit() else ""
    ctx=norm(s[max(0,m.start()-90):m.start()])
    hits=[]
    parts=[x.strip() for x in re.split(r"\s*(?:\[\.\.\.\]|\.\.\.)\s*",q) if len(x.strip())>5]
    for n,L in D.items():
        for i,l in enumerate(L):
            if parts and all(p in l for p in parts):
                hits.append((n.replace("library/",""),i+1))
    pri=[h for h in hits if note and h[0].startswith(note)]
    oth=[h for h in hits if h not in pri]
    print(f"R08:{ln} [{note}] «{q[:150]}»\n     before: …{ctx[-70:]}\n     own note: {pri[:6]}  other: {oth[:5]}{' (+%d)'%(len(oth)-5) if len(oth)>5 else ''}")
