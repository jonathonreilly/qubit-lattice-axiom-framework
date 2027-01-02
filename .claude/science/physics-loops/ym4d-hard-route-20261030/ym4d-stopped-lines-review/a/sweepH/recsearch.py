# searches record/ for a regex; prints number of files and short contexts
import re,os,sys
B="(SSD)/Mac Storage/Work/Codex/ym4d/review-a/record"
pats=sys.argv[2:]; mx=int(sys.argv[1])
files=[]
for d,_,fs in os.walk(B):
    for f in fs:
        if f.endswith('.md'): files.append(os.path.join(d,f))
files.sort()
rx=[re.compile(p,re.I) for p in pats]
hits=[[] for _ in rx]
for p in files:
    try: s=open(p,encoding='utf-8',errors='replace').read()
    except Exception: continue
    for i,r in enumerate(rx):
        ms=list(r.finditer(s))
        if ms:
            m=ms[0]; ln=s.count('\n',0,m.start())+1
            hits[i].append((p[len(B)+1:],ln,len(ms),re.sub(r'\s+',' ',s[max(0,m.start()-110):m.end()+130])))
for i,p in enumerate(pats):
    print('#####',p,len(hits[i]),'files')
    for h in hits[i][:mx]: print('  ',h[0],h[1],'x%d'%h[2],'|',h[3])
