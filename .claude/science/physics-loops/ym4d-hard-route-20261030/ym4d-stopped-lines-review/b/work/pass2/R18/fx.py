# fx.py LINE REGEX W : excerpt(s) of FINISH.md line around regex
import io,re,sys
L=io.open('(SSD)/Mac Storage/Work/Codex/ym4d/review-b/record/FINISH.md',encoding='utf-8',errors='replace').read().split('\n')
a=sys.argv[1:]
while a:
    n=int(a.pop(0)); rx=re.compile(a.pop(0)); w=int(a.pop(0))
    s=L[n-1]; k=0
    for m in rx.finditer(s):
        print('F:%d …%s…'%(n,s[max(0,m.start()-w):m.end()+w])); k+=1
        if k>=3: break
    if not k: print('F:%d no match; head: %s'%(n,s[:200]))
