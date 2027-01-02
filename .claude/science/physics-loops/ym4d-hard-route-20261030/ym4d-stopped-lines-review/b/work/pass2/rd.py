# print lines A..B of a note under record/library without web links (reading aid)
import sys,re,io
f,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
cap=int(sys.argv[4]) if len(sys.argv)>4 else 10**9
p="(SSD)/Mac Storage/Work/Codex/ym4d/review-b/record/"
import os
q=p+"library/"+f if os.path.exists(p+"library/"+f) else p+f
L=io.open(q,encoding="utf-8").read().split("\n")
for i in range(a,min(b,len(L))+1):
    s=L[i-1]
    s=re.sub(r"\[([^\]]*)\]\((https?:[^)]*)\)","",s)
    s=re.sub(r"( ?· ?)+"," ",s)
    if not s.strip(): continue
    if len(s)>cap: s=s[:cap]+" …["+str(len(s))+"]"
    print(str(i)+": "+s)
