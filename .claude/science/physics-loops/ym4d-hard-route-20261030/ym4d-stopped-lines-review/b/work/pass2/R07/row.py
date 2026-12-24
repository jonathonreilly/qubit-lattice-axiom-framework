# print RESULT part of log rows A..B: python3 -I row.py A B [CAP]
import re,io,sys
a,b=int(sys.argv[1]),int(sys.argv[2]); cap=int(sys.argv[3]) if len(sys.argv)>3 else 3000
L=io.open("(SSD)/Mac Storage/Work/Codex/ym4d/review-b/record/FINISH.md",encoding="utf-8").read().split("\n")
for i,s in enumerate(L):
    m=re.match(r"\| (\d+) \| (.*?) \|",s)
    if m and a<=int(m.group(1))<=b:
        s=re.sub(r"\[([^\]]*)\]\((https?:[^)]*)\)",r"\1",s)
        k=s.find("RESULT")
        if k<0: k=0
        print(f"L{i+1} {m.group(1)} {m.group(2)} :: {s[k:k+cap]}{'…' if len(s)>k+cap else ''}\n")
