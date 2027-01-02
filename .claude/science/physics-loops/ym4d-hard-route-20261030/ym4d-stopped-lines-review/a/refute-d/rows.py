import sys,re
# usage: rows.py start end [maxchars]
p="record/FINISH.md"
s=int(sys.argv[1]); e=int(sys.argv[2]); m=int(sys.argv[3]) if len(sys.argv)>3 else 100000
with open(p,encoding="utf-8",errors="replace") as f:
    for i,line in enumerate(f,1):
        mm=re.match(r"\|\s*(\d+)\s*\|",line)
        if mm:
            n=int(mm.group(1))
            if s<=n<=e:
                print(f"[L{i}] "+line[:m].rstrip()+(" ...<%d>"%len(line) if len(line)>m else ""))
                print()
