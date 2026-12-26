import json,re
R=json.load(open('work/rows.json'))
# rows.json: row -> text or list
pat=re.compile(r'(?i)\b(is held|held (?:until|back|for)|on hold|not run\b|never run|postpon\w*|deferred?|paused?|stopped by|cancel\w*|killed by the (?:lead|limit|runner)|usage limit|quota|session limit|account limit|timed? ?out|budget (?:cap|stop|limit)|not launched|will not be run|dropped|superseded|not dispatched|not started|awaiting|parked|out of (?:time|budget)|cut off|retarget\w*)')
def items():
    if isinstance(R,dict):
        for k,v in R.items(): yield k,v
    else:
        for e in R: yield e.get('n') or e.get('row'),e
for k,v in items():
    m=re.match(r'\d+',str(k))
    if not m: continue
    n=int(m.group())
    if not 1924<=n<=2440: continue
    t=v if isinstance(v,str) else json.dumps(v,ensure_ascii=False)
    hits=[(x.start(),x.group()) for x in pat.finditer(t)]
    for s,g in hits[:6]:
        print(n,'|',g,'|',t[max(0,s-110):s+150].replace('\n',' '))
