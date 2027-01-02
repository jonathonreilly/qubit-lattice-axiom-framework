# list rows 1924-2440 whose log text names a stop for a non-mathematical reason
import re,sys
L=open('record/FINISH.md',encoding='utf-8').read().split('\n')
pat=re.compile(r'(usage limit|quota|budget|paused?\b|parked?\b|\bheld\b|not dispatched|never dispatched|not launched|never launched|stopped by|STOPPED|two rounds|round two|weekly|K4\b|withdrawn|superseded|cancel|rule 13 \(d\)|rule 13 \(g\)|no further|deprioriti|owner decision|scale down)',re.I)
lo,hi,w=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3])
for i,l in enumerate(L,1):
    m=re.match(r'\| (\d{4}) \|',l)
    if not m: continue
    n=int(m.group(1))
    if lo<=n<=hi:
        hits=[]
        last=-999
        for h in pat.finditer(l):
            if h.start()-last<w: continue
            last=h.start()
            hits.append(l[max(0,h.start()-w//2):h.end()+w//2].replace('\n',' '))
        if hits:
            name=l.split('|')[2].strip()[:46]
            print(f"## {n} L{i} {name}")
            for h in hits[:4]: print("   ..",h)
