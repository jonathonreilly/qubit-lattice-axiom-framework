# context search: ctx.py WIDTH MAXHITS REGEX file...   (prints file:line: ...context...)
import sys,re
w=int(sys.argv[1]); mx=int(sys.argv[2]); rx=re.compile(sys.argv[3],re.I); n=0
for fn in sys.argv[4:]:
    try: f=open(fn,encoding='utf-8',errors='replace')
    except OSError: continue
    for i,l in enumerate(f,1):
        last=-1
        for m in rx.finditer(l):
            if m.start()<last: continue
            a=max(0,m.start()-w); b=min(len(l),m.end()+w); last=b
            print('%s:%d: %s'%(fn.split('/record/')[-1],i,l[a:b].replace('\n',' '))); n+=1
            if n>=mx: sys.exit()
