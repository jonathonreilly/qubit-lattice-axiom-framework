import re,sys
# usage: rg.py lo hi ctx pattern...   : print matches in FINISH rows lo..hi, short context
lo,hi,ctx=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]); pats=sys.argv[4:]
cur=None
with open('record/FINISH.md',encoding='utf-8',errors='replace') as f:
    for ln,line in enumerate(f,1):
        m=re.match(r'^\|\s*\**(\d+)[a-z]?\**\s*\|',line)
        n=int(m.group(1)) if m else None
        if n is None:
            if lo>0: continue
            n=-1
        elif not (lo<=n<=hi): continue
        for p in pats:
            last=-10**9
            for k in re.finditer(p,line,re.I):
                i=k.start()
                if i<last+ctx: continue
                last=i
                print('%s (l.%d): ..%s..'%(n,ln,line[max(0,i-ctx):i+ctx].replace('\n',' ')))
