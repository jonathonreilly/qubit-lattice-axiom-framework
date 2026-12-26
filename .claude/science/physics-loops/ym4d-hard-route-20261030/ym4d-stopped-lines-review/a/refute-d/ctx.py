import sys,re
lo,hi,pat,w=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3],int(sys.argv[4])
rx=re.compile(pat,re.I)
for line in open("record/FINISH.md",encoding="utf-8",errors="replace"):
    m=re.match(r"\|\s*(\d+)\s*\|",line)
    if not m: continue
    n=int(m.group(1))
    if lo<=n<=hi:
        for k in rx.finditer(line):
            print(n,"...",line[max(0,k.start()-w):k.end()+w].replace("\n"," "))
