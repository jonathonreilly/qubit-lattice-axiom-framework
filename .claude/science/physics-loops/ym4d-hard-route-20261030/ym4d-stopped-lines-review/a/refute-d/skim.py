import re,sys
f,pat,w,mx=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4])
rx=re.compile(pat)
n=0
for i,l in enumerate(open(f,encoding="utf-8",errors="replace"),1):
    m=rx.search(l)
    if m:
        s=max(0,m.start()-60)
        print(i,"|",l[s:s+w].strip().replace("\n"," "))
        n+=1
        if n>=mx: break
