from fractions import Fraction
import itertools
exec(open('family.py').read().split('best=None')[0])
def pot2(w):
    w0,w1,w2,w4,w5,w6=w
    a={}
    def put(z,m,s): a[(z,m)]=a.get((z,m),0)+s
    T1=[E(2),neg(E(2)),E(3),neg(E(3))]
    T2=[add(E(2),E(2)),neg(add(E(2),E(2))),add(E(3),E(3)),neg(add(E(3),E(3)))]
    TD=[add(s*E(2) if False else tuple(x*s for x in E(2)),tuple(x*t for x in E(3))) for s in (1,-1) for t in (1,-1)]
    for (z,m,s),n in zip(bd,outn):
        put(z,m,w0*s)
        for t in T1: put(add(z,t),m,w1*s); put(add(add(z,t),n),m,w6*s)
        put(add(z,n),m,w2*s)
        for t in T2: put(add(z,t),m,w4*s)
        for t in TD: put(add(z,t),m,w5*s)
    return a
best=None
for w in itertools.product(range(4,16),range(0,5),range(-2,4),range(-1,2),range(0,3),range(-1,2)):
    inner,tot=evaluate(pot2(w))
    r=Fraction(inner*inner,tot)
    if best is None or r>best[0]: best=(r,w,inner,tot)
print('best',best,float(best[0]))
