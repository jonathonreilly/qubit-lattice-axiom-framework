# rx.py ROW REGEX W [ROW REGEX W ...] : excerpts of log rows (all lines of that row number)
import io,re,sys
L=io.open('(SSD)/Mac Storage/Work/Codex/ym4d/review-b/record/FINISH.md',encoding='utf-8',errors='replace').read().split('\n')
a=sys.argv[1:]
while a:
    r=a.pop(0); rx=re.compile(a.pop(0)); w=int(a.pop(0)); hit=0
    for i,s in enumerate(L,1):
        if re.match(r'\|\s*%s\s*\|'%r,s):
            k=0
            for m in rx.finditer(s):
                print('F:%d row %s …%s…\n'%(i,r,s[max(0,m.start()-w):m.end()+w])); k+=1; hit=1
                if k>=2: break
            if not k: print('F:%d row %s no match; head: %s\n'%(i,r,s[:160]))
