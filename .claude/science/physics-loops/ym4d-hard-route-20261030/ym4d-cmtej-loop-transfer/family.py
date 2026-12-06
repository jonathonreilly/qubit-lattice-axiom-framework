# Exact rational evaluation of <da,v>^2/||da||^2 for symmetric integer test potentials (guide search; final value re-checked in Lean)
from fractions import Fraction
import itertools
def E(m): return tuple(1 if k==m else 0 for k in range(4))
def add(z,w): return tuple(a+b for a,b in zip(z,w))
def neg(z): return tuple(-a for a in z)
# boundary of 2x2 square at origin, oriented counterclockwise in (0,1)-plane: list of (tail, dir, sign)
bd=[((0,0,0,0),0,1),((1,0,0,0),0,1),((2,0,0,0),1,1),((2,1,0,0),1,1),
    ((1,2,0,0),0,-1),((0,2,0,0),0,-1),((0,1,0,0),1,-1),((0,0,0,0),1,-1)]
# outward normal (in plane) for each boundary link
outn=[neg(E(1)),neg(E(1)),E(0),E(0),E(1),E(1),neg(E(0)),neg(E(0))]
def pot(w0,w1,w2,w3):
    a={}
    def put(z,m,s):
        a[(z,m)]=a.get((z,m),0)+s
    for (z,m,s),n in zip(bd,outn):
        put(z,m,w0*s)
        for t in (E(2),neg(E(2)),E(3),neg(E(3))): put(add(z,t),m,w1*s)
        put(add(z,n),m,w2*s)
        put(add(z,neg(n)),m,w3*s)
    return a
def evaluate(a):
    F={}
    for (z,m),val in a.items():
        for n in range(4):
            if n==m: continue
            lo,hi=min(m,n),max(m,n)
            # plaquette base z, dirs (lo,hi): da = a(z,lo)+a(z+e_lo,hi)-a(z+e_hi,lo)-a(z,hi)
            for base in (z, add(z,neg(E(n)))):
                F[(base,lo,hi)]=None
    tot=0; inner=0
    for (z,lo,hi) in F:
        g=lambda zz,mm: a.get((zz,mm),0)
        d=g(z,lo)+g(add(z,E(lo)),hi)-g(add(z,E(hi)),lo)-g(z,hi)
        tot+=d*d
        if lo==0 and hi==1 and z in [(0,0,0,0),(1,0,0,0),(0,1,0,0),(1,1,0,0)] : inner+=d
    return inner,tot
best=None
for w in itertools.product(range(0,13),range(0,5),range(-3,4),range(-3,4)):
    if w[0]==0: continue
    inner,tot=evaluate(pot(*w))
    r=Fraction(inner*inner,tot)
    if best is None or r>best[0]: best=(r,w,inner,tot)
print('boundary only:',evaluate(pot(1,0,0,0)), Fraction(evaluate(pot(1,0,0,0))[0]**2,evaluate(pot(1,0,0,0))[1]))
print('best',best, float(best[0]))
