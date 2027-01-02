# every line of the big run files that names a note of my rows; grouped by note
import io,re,json,sys
B="(SSD)/Mac Storage/Work/Codex/ym4d/review-b/"
rf=json.load(io.open(B+"work/row_files.json",encoding="utf-8"))
notes={}
def walk(o,row=None):
    if isinstance(o,dict):
        for k,v in o.items(): walk(v,k)
    elif isinstance(o,list):
        for v in o: walk(v,row)
    elif isinstance(o,str):
        m=re.findall(r'([A-Za-z0-9_.-]+\.md)',o)
        for x in m: notes.setdefault(x,set()).add(row)
walk(rf)
print("notes",len(notes))
files={"T56":"record/ym4d-method-transfer-astra63/transfer.md","B53":"record/ym4d-fresh-attack-astra63/build.md","T63":"record/ym4d-method-transfer-1214-astra63/transfer.md","B67":"record/ym4d-fresh-attack-b-astra63/build.md"}
out={}
for tag,p in files.items():
    for i,l in enumerate(io.open(B+p,encoding="utf-8",errors="replace"),1):
        for x in set(re.findall(r'([A-Za-z0-9_-]+)\.md',l)):
            n=x+".md"
            if n in notes: out.setdefault(n,[]).append((tag,i))
for n in sorted(out):
    print(n,sorted(notes[n],key=str)[:4]," ".join("%s:%d"%t for t in out[n]))
