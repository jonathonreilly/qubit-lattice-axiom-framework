"""Power audit, small color average and missing-gain controls."""
from fractions import Fraction as Q
from itertools import product

def audit(e):
    l=Q(5,4)+e
    r=1+e/2
    d=r-l
    g,b,T=Q(1,2),Q(1,4),Q(5,6)
    assert Q(15,16)<r<Q(10,9) and g+r<Q(55,36)
    a=Q(86,100)
    assert T<a<1<11*Q(5,4)/12
    point,plane=Q(59,100),Q(73,100)
    assert max(2*r-2,r-T/2,3*a-2)<=point
    assert r+2*a-2<=plane
    assert max(2*d,r+7*d,r-2,plane-l)<=-g
    assert max(g+max(-r,r-2*l,7*d,-2),plane-l,d)<=-b
    assert max(-l,r-T-l,r/2-l,r-T/2-l,d-b)<=-g
    U,D=g,Q(55,100)
    assert U<D and max(-U,-D,D-l,D-2,point-l)<=-g
    assert 2*D-l>-g  # crude transport
    assert d>-g       # uncentered small merges
    assert 3-2*l-g==-2*e
    assert 3+r-b-3*l==-5*e/2
    assert 3+2*r-4*l==-3*e
    fill=[4-2*g-l-2*r,4-g-2*l-r,4-g-3*l,4+20*d-l-r,2-l-r,4-l-4*r,2-2*l]
    assert fill[:3]==[-Q(1,4)-2*e,-5*e/2,-Q(1,4)-3*e]
    assert max(fill)==-5*e/2
    assert max(3-3*l,3+r-4*l,d,1+r-2*l,3-l+19*d)<0
    if e:
        k=int(4/e)+1
        assert 2-k*e/2<0
    print("slack",e,"coefficient",3-2*l-g,"first filling",max(fill))

for e in (Q(0),Q(1,100),Q(1,1000)):
    audit(e)

def cross(a,b):
    return [a[i-2]*b[i-1]-a[i-1]*b[i-2] for i in range(3)]

group=[p for p in product((-1,1),repeat=3) if p[0]*p[1]*p[2]==1]
def rot(x,p):
    return [a*b for a,b in zip(x,p)]
for a,b in [((1,0,0),(0,1,0)),((2,1,4),(3,4,9)),((1,2,3),(1,2,3))]:
    orbit=[cross(rot(a,p),rot(b,p)) for p in group]
    assert orbit==[rot(cross(a,b),p) for p in group]
    assert all(sum(v)==0 for v in zip(*orbit))
print("centered merge and sharp powers passed")
