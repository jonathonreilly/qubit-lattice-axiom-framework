import io,glob,re,json
rows=json.load(open("work/rows.json"))
who={}
helper={"R01","R03","R04","R07","R08","R15","R16","R17","R18","R33","R34"}
m={}
for f in sorted(glob.glob("work/pass2/R*.list")):
    n=f.split("/")[-1][:-5]
    if n=="R17": f="work/pass2/R17.list.full" 
    for l in io.open(f,encoding="utf-8"):
        if l.startswith("#") or "|" not in l: continue
        a=l.split("|")[0].strip()
        if re.fullmatch(r"\d{4}[A-Z]?\d?",a): m.setdefault(n,[]).append(a)
for n in sorted(m): print(n,"helper" if n in helper else "me",len(m[n]),", ".join(m[n]))
allr=set(x for v in m.values() for x in v)
miss=[str(k) for k in range(1924,2441) if str(k) not in allr]
print("rows in no batch",len(miss)); print(", ".join(miss))
