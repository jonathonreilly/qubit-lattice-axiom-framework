"""Exact exponent budget and the conditioned merge-label count."""
from fractions import Fraction as Q
from itertools import product

def powers(e):
    l, r, g = Q(4,3)+e, 1+2*e, -Q(1,3)
    assert r >= 5*Q(4,3)/8
    return dict(outer=r-l, field=3-l+19*(r-l), packet=1+r-2*l,
                signed=3-2*l+g, derivative=3+r-3*l,
                double=4+2*g-l-2*r, linear=4+g-2*l-r,
                real=4-3*l, terminal=4+20*(r-l)-l-r,
                local=2-l-r, qlocal=4-l-4*r, frame=2-2*l)


def count(R,T,d):
    labels = list(product(range(0,R,d),range(0,R,d),range(R),range(R)))
    assert len(labels) == R**4//d**2
    for x in labels:
        n = 1
        for a,b in zip(x,(d,d,1,1)):
            n *= sum(abs(y-a) <= T for y in range(0,R,b))
        assert n <= 81*T**4//d**2
        assert Q(n,len(labels)) <= 81*Q(T,R)**4


if __name__ == "__main__":
    for R,T,d in [(4,2,1),(8,4,2),(16,8,4),(16,4,4)]:
        count(R,T,d)
    # Each listed power plus e is affine. Endpoints cover the full interval.
    for e in (Q(0),Q(1,50)):
        v = powers(e)
        assert max(v.values()) == -e
        print(e, "largest",max(v.values()))
    assert powers(0)["double"]==powers(0)["derivative"]==0
    assert powers(Q(1,50))["double"]+Q(1,3)>0
    for e in [Q(1,50),Q(1,500),Q(1,999)]:
        k = int(2/e)+1
        assert 2-2*e*k < -2
    print("near label counts, endpoint and missing-gain controls passed")
