"""Finite stress tests of BG107 geometry, triangular elimination and controls."""
from itertools import product
from fractions import Fraction as F
from math import exp

def inc(x,i):
    return x[:i]+(x[i]+1,)+x[i+1:]

def cube(r):
    v=list(product(range(-r,r+1),repeat=4))
    # Known surface edges and gauge-fixed forest links.
    e={(x,i) for x in v for i in range(4) if x[i]<r}
    fixed={(x,i) for x,i in e if any(abs(x[k])==r for k in range(4) if k!=i)}
    forest={(x,3) for x,i in e if i==3 and max(map(abs,x[:3]))<r and x[3]<r-1}
    assert len(forest)==(2*r-1)**4 and not fixed&forest
    known=fixed|forest
    unknown=e-known
    chosen=set()
    def add(x,i,j,target):
        sq={(x,i),(x,j),(inc(x,i),j),(inc(x,j),i)}
        assert sq-known=={target} and sq<=e and (x,i,j) not in chosen
        chosen.add((x,i,j))
        known.add(target)
    for x,i in sorted((p for p in unknown if p[1]<3), key=lambda p:p[0][3]):
        add(x[:3]+(x[3]-1,),i,3,(x,i))
    for x,i in sorted(p for p in unknown if p[1]==3):
        add((x[0]-1,)+x[1:],0,3,(x,3))
    assert known==e and len(chosen)==len(unknown)
    print('cube',r,'forest',len(forest),'pivots',len(chosen))

def patches(r):
    I=tuple(i for i in range(-4,5) if i)
    def val(x,i):
        return x[abs(i)-1]*(1 if i>0 else -1)
    for x in product(range(-r,r+1),repeat=4):
        if max(map(abs,x))!=r:
            continue
        w={i for i in I if 2*val(x,i)>r}
        assert w
        for j in range(4):
            y=inc(x,j)
            if max(map(abs,y))==r:
                assert all(4*val(y,i)>=r for i in w)
                assert all(4*val(x,i)>=r for i in I if 2*val(y,i)>r)
    for b in I:
        N={i for i in I if abs(i)!=abs(b)}
        assert all(any(u!=-x and u!=-y for u in N) for x in N for y in N)
    print('patch edge support and common-neighbor paths',r)

def controls():
    a=F(1,3)
    theta=2*a
    # Marginal cost for two assignments and the conditioning penalty.
    assert (a+a*a)/2 > a*a
    # Shared repeats have cost p, independent repetitions p^q.
    p=F(1,37)
    assert p**5<p and 1-(1-p)**5>p
    for j in (8,64,512):
        print('j',j,'fixed and collapsing sign losses',
              round(1-exp(-1),6),round(1-exp(-1/j),6))
    assert 0<theta<1

if __name__=='__main__':
    for r in range(1,5): cube(r)
    for r in (4,7,9): patches(r)
    controls()
