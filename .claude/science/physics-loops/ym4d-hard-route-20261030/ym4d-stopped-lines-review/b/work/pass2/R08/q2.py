# stricter check: every quotation must be found (also across line ends, also without math signs) and a line number near it must fit
import re,os,glob,bisect
base="record/"
s=open("work/pass2/R08.md",encoding="utf-8").read()
def norm(t):
    for a,b in [("‑","-"),("–","-"),("—","-"),("’","'"),("“",'"'),("”",'"'),("β","beta"),("∞","infinity")]: t=t.replace(a,b)
    t=re.sub(r"\\(beta|infty|chi|sigma|phi|Phi|gamma|Delta|alpha|varepsilon)",lambda m:{"infty":"infinity","varepsilon":"eps"}.get(m.group(1),m.group(1)),t)
    t=re.sub(r"[\$\*`\\{}]","",t)
    t=t.replace("~"," ")
    t=re.sub(r"\s+"," ",t)
    return t.strip()
names=["library/"+os.path.basename(x) for x in glob.glob(base+"library/*.md")]
extra=["FINISH.md","ym4d-method-transfer-astra63/transfer.md","ym4d-method-transfer-1214-astra63/transfer.md","ym4d-fresh-attack-astra63/build.md","committee-Y/carbon/report.md","committee-Y/opus/report.md","committee-Y/opus/brief-crux-y.txt"]
D={}
for n in names+extra:
    L=[norm(l) for l in open(base+n,encoding="utf-8",errors="replace").read().split("\n")]
    txt=" ".join(L); offs=[];p=0
    for l in L: offs.append(p); p+=len(l)+1
    D[n]=(txt,offs)
lines=s.split("\n"); offs=[];pos=0
for l in lines: offs.append(pos);pos+=len(l)+1
def find(n,parts):
    txt,o=D[n]; res=[]
    i=0
    while True:
        i=txt.find(parts[0],i)
        if i<0: break
        j=i+len(parts[0]); ok=True
        for q in parts[1:]:
            k=txt.find(q,j)
            if k<0 or k-j>3000: ok=False;break
            j=k+len(q)
        if ok: res.append((bisect.bisect_right(o,i),bisect.bisect_right(o,j-1)))
        i+=1
    return res
bad=0;good=0
inq=False
# pair quotation marks line by line, skipping marks inside code spans
for ln,l in enumerate(lines,1):
    marks=[m.start() for m in re.finditer('"',l)]
    # quotes that run over the line end are joined with the next line
    if len(marks)%2==1:
        l2=l+" "+(lines[ln] if ln<len(lines) else "")
        marks=[m.start() for m in re.finditer('"',l2)]; l=l2
    for a,b in zip(marks[0::2],marks[1::2]):
        q=norm(l[a+1:b])
        if len(q)<14: continue
        parts=[x.strip() for x in re.split(r"\s*(?:\[\.\.\.\]|\.\.\.)\s*",q) if len(x.strip())>3]
        near=l[max(0,a-260):b+140]
        nums=[(int(x),int(y) if y else int(x)) for x,y in re.findall(r"L(\d+)(?:\s*(?:-|to|, )\s*L?(\d+))?",near)]
        nums=[(x,y if y>=x else x) for x,y in nums]
        head=[x for x in lines[:ln] if x.startswith("## ")]
        note=head[-1].split()[2] if head and len(head[-1].split())>2 and head[-1].split()[1].isdigit() else ""
        pref=["library/"+note+".md"] if "library/"+note+".md" in D else []
        named=[n for n in D if os.path.basename(n) in near and n not in pref]
        allh=[]
        for n in pref+named: allh+= [(n,h) for h in find(n,parts)]
        if not allh:
            for n in D:
                if n in pref+named: continue
                allh+=[(n,h) for h in find(n,parts)]
        fit=[(n,h) for n,h in allh if any(x<=h[1] and y>=h[0] for x,y in nums)]
        if fit: good+=1
        else:
            bad+=1
            print(f"R08:{ln} [{note}] «{q[:120]}» near lines {nums[:6]} found {[(os.path.basename(n),h) for n,h in allh[:4]]}")
print("fit",good,"to look at",bad)
