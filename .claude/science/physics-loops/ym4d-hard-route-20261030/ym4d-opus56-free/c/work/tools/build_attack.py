# usage: build_attack.py attack.md anchor-gap.md "status label"
import sys
A,D,label=sys.argv[1:4]
s=open(A,encoding='utf-8').read()
d=open(D,encoding='utf-8').read()
mark="\n\n## 16. THE ANCHOR THEOREM: full statement and proof\n"
i=s.find(mark)
tail=""
if i>=0:
    j=s.find("\n\n## 17. ",i)
    if j>=0: tail=s[j:]
    s=s[:i]
s=s.rstrip("\n")
# shift the headings of the document by two levels so that attack.md keeps its own numbering
out=[]
for line in d.split("\n"):
    if line.startswith("# "): line="### "+line[2:]
    elif line.startswith("## "): line="#### 16-"+line[3:]
    out.append(line)
s=s+mark+"\nLabel: "+label+"\nStandalone copy: work/"+D.split("/")[-1]+". Section numbers inside this part (0 to 9) are those of the standalone file.\n\n"+"\n".join(out).rstrip("\n")+"\n"+tail
open(A,'w',encoding='utf-8').write(s)
print("attack.md now",len(s.encode()),"bytes")
