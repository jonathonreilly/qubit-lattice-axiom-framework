import re,sys
from pathlib import Path
lane=Path(sys.argv[1])
t=(lane/"library/next-plan-2545-astra63.md").read_text()
jobs=t.split("## 2 · Full run texts\n",1)[1].split("## 3 · ",1)[0]
br=re.findall(r"^### (\w+) · [^\n]+\n\n~~~text\n(.*?)^~~~$",jobs,re.M|re.S)
for k,b in br:
    print(k,(lane/"ym4d-plan-2545/briefs"/(k+".txt")).read_text()==b,len(b.split()))
print([int(x) for x in re.findall(r"\\tag\{(\d+)\}",t)])
