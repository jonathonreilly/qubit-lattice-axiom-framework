# usage: finish_attack.py attack.md brief.md log18.md   (inserts/replaces section 0 and section 18)
import sys
A,B,L=sys.argv[1:4]
s=open(A,encoding='utf-8').read(); b=open(B,encoding='utf-8').read().rstrip("\n"); l=open(L,encoding='utf-8').read().rstrip("\n")
m1="## 1. Where the difficulty sits (ARGUED)"; i1=s.index(m1)
if "## 0. RESULT IN BRIEF" in s: i0=s.index("## 0. RESULT IN BRIEF"); s=s[:i0]+b+"\n\n"+s[i1:]
else: s=s[:i1]+b+"\n\n"+s[i1:]
k=s.find("\n\n## 18. ")
if k>=0: s=s[:k]
s=s.rstrip("\n")+"\n\n"+l+"\n"
open(A,"w",encoding='utf-8').write(s); print(len(s.encode()))
