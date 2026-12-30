"""NR288. Finite algebra and adverse controls. No physical inference."""
from fractions import Fraction as Q
from itertools import product
from math import prod


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def add(a,b):
    return tuple(x+y for x,y in zip(a,b))


def wick():
    # Independent coordinates of a three-point law reproduce Gaussian
    # moments through order four, with variance 3 and fourth moment 27.
    choices = [(-3,Q(1,6)),(0,Q(2,3)),(3,Q(1,6))]
    for y,z in [((1,2,-1),(1,2,-1)),((3,1,0),(-2,0,1))]:
        a = b = c = Q(0)
        for row in product(choices,repeat=6):
            pr = prod(v[1] for v in row)
            x = tuple(v[0] for v in row)
            u = add(y,x[:3])
            v = add(z,add(x[:3],x[3:]))
            a += pr*dot(u,u)
            b += pr*dot(v,v)
            c += pr*dot(u,u)*dot(v,v)
        assert c-a*b == 6*3**2 + 4*3*dot(y,z)
        assert c-a*b >= 54 - 6*sum((w-t)**2 for w,t in zip(y,z))


def limits():
    p=2**36
    assert 2**25*Q(3,2)*(Q(32,p)+Q(16,p-1)) < Q(1,4)
    assert 8*(2**25*27+2**50*54*32) < 2**65
    for u,v in product([Q(0),Q(1,1000),Q(1,2),Q(1),Q(2),Q(10)],repeat=2):
        if u <= v:
            assert min(1,54*u*v)**2 <= 54*min(1,u)*v
    # The geometric time resolvent for u = z + 1/z - 2.
    for z in [Q(1,3),Q(3,5),Q(99,100)]:
        u=z+1/z-2
        assert (1/z-z)**2 == u*(u+4)
        assert (2+u)*z**3 == z**2+z**4
        assert (2+u-2*z)/(1/z-z) == 1


def two_state():
    # H=I, stationary masses 1-u,u. Given the visited path, one pair
    # detects a difference exactly when the two next states disagree.
    u=Q(1,10**8)
    pi=[1-u,u]
    m=5
    for rho in [Q(1,10**7),Q(9,10),Q(99999,100000)]:
        P=[[rho*(i==j)+(1-rho)*pi[j] for j in range(2)] for i in range(2)]
        same=[sum(x*x for x in row) for row in P]
        no=same[:]
        for _ in range(m):
            no=[same[i]*dot(P[i],no) for i in range(2)]
        score=1-sum(no)/2
        if rho < Q(1,2):
            assert score < Q(1,10**5) and 1-rho**m > Q(9,10)
        else:
            assert (1-rho**m)/4 < score < 4*(1-rho**m)
            assert 1-dot(pi,no) < score/1000


if __name__ == "__main__":
    wick()
    limits()
    two_state()
    print("NR288 free moment, resolvent, absorption, tilt and fast reset controls passed")
