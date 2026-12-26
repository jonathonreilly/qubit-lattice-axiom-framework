# row.py A B CAP : log rows A..B: note name + start + text from first RESULT on, capped
import sys,re,io
p="(SSD)/Mac Storage/Work/Codex/ym4d/review-b/record/FINISH.md"
a,b,cap=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3])
L=io.open(p,encoding="utf-8").read().split("\n")
for i,s in enumerate(L,1):
    m=re.match(r"\| (\d+) \|",s)
    if m and a<=int(m.group(1))<=b:
        k=s.find("RESULT")
        head=s[:150]
        body=s[k:k+cap] if k>0 else s[150:150+cap]
        print("L%d %s … %s\n"%(i,head,body))
