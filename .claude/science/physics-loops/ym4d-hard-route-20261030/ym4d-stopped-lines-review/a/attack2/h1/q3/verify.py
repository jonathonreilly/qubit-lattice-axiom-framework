# independent check of the DP path in 50-digit arithmetic; every step is re-solved and rounded up
import sys
from decimal import Decimal as D, getcontext
getcontext().prec=50
one=D(1)
def ln1p(x): return (one+x).ln()
def solve(a,b,h,y):
    R=D(h)*ln1p(y); r=D(b)/D(a)
    lo,hi=D(0),D(1)
    f=lambda x: D(b)*ln1p(x)-D(a)*ln1p((x.ln()*r).exp()) if x>0 else D(0)
    assert f(one)>R
    for _ in range(120):
        m=(lo+hi)/2
        if f(m)<=R: lo=m
        else: hi=m
    return hi*(one+D(10)**-30)
res=[]
for line in open(sys.argv[1]):
    if not line.startswith('PATH'): continue
    nodes=[(int(t.split(':')[0]),tuple(map(int,t.split(':')[1].split(',')))) for t in line.split()[1:]][::-1]
    assert nodes[0]==(2,(3,3,3)); x=D('0.00813')
    for (a,L),(a2,L2) in zip(nodes,nodes[1:]):
        if a2!=a:
            assert L2==L and a2==a+1; x=(x.ln()*D(a2)/D(a)).exp()*(one+D(10)**-30)
        else:
            l=list(L); l2=list(L2)
            for v in list(l):
                if v in l2: l2.remove(v); l.remove(v)
            assert len(l)==1 and len(l2)==1 and a<=l[0]<l2[0] and min(L)>=3
            x=solve(a,l[0],l2[0],x)
    res.append((nodes[-1],x)); print(nodes[-1],len(nodes),'%.6g'%x)
n=res[0][0][0]
phi=sum(w*ln1p(x) for w,(q,x) in zip((16,8,4,2),res))
print('D =',n,' Phi <= %.8f'%phi, 'OK' if phi<=D('0.01') else 'too big')
