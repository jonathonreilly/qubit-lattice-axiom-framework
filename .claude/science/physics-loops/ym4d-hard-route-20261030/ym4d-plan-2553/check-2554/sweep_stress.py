# (5) and (4) on slow signals: strongly coupled ring of 8, arcs of 2 sites, exact rationals. Guide only.
import itertools, sys
from fractions import Fraction as Fr
n=8; cfg=list(itertools.product((1,-1),repeat=n)); 
def run(q,f0,name):
    w=[]
    for x in cfg:
        t=1
        for i in range(n): t*= q if x[i]==x[(i+1)%n] else 1
        w.append(t)
    Z=Fr(sum(w)); ip=lambda a,b:sum(p*s*t for p,s,t in zip(w,a,b))/Z
    def P(B,f):
        g={}
        for k,x in enumerate(cfg): g.setdefault(tuple(x[i] for i in range(n) if i not in B),[]).append(k)
        out=[None]*len(f)
        for ks in g.values():
            v=sum(w[k]*f[k] for k in ks)/Fr(sum(w[k] for k in ks))
            for k in ks: out[k]=v
        return out
    boxes=[{o,(o+1)%n} for o in range(n)]
    conf=lambda A,B:any((a-b)%n in (0,1,n-1) for a in A for b in B)
    d=max(sum(conf(A,B) for B in boxes)-1 for A in boxes)
    col=[]
    for i in range(n):
        used={col[k] for k in range(i) if conf(boxes[i],boxes[k])}; c=0
        while c in used:c+=1
        col.append(c)
    f=[Fr(f0(x)) for x in cfg]; m=ip(f,[1]*len(f)); f=[a-m for a in f]; x=f
    for i in sorted(range(n),key=lambda i:(col[i],i)): x=P(boxes[i],x)
    loss=ip(f,f)-ip(x,x); tot=Fr(0)
    for B in boxes:
        y=[a-b for a,b in zip(x,P(B,x))]; tot+=ip(y,y)
    ok = tot<=d*d*loss
    print(f'q={q} {name}: d={d} colours={max(col)+1} loss={float(loss):.3e} sum={float(tot):.3e} ratio={float(tot/loss):.4f} bound {d*d}', 'ok' if ok else 'FAIL')
    if not ok: sys.exit(1)
for q in (3,30,1000):
    run(q,lambda x:x[0],'one spin'); run(q,lambda x:x[0]-x[4],'spin difference'); run(q,lambda x:sum(x),'total spin'); run(q,lambda x:sum(x)**3,'cube of total')
