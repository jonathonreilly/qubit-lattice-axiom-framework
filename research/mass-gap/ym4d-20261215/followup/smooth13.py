"""Boundary source, pair counts, and exponent losses. Standard library."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product


def boundary(u,v):
    d=Counter()
    for x,y in product(range(u),range(v)):
        d[(x,y,0)]+=1
        d[(x,y,1)]-=1
        d[(x+1,y,1)]+=1
        d[(x,y+1,0)]-=1
    nonzero={k:v for k,v in d.items() if v}
    assert len(nonzero)==2*(u+v)
    assert all(abs(c)==1 for c in nonzero.values())
    assert all((y in (0,v) if j==0 else x in (0,u)) for x,y,j in nonzero)


def colors():
    # Third component of A cross B. Its mean is zero when covariance
    # of a pair of colors is scalar. A dot B would not cancel.
    covariance=[[Q(i==j,3) for i in range(3)] for j in range(3)]
    assert covariance[0][1]-covariance[1][0]==0
    assert sum(covariance[i][i] for i in range(3))==1
    covariance[0][1]=Q(1,4)
    assert covariance[0][1]-covariance[1][0]!=0


def powers():
    s,h,w=Q(6,100),Q(51,100),Q(45,100)
    r,L=Q(1475,1000),Q(1499,1000)
    assert 6*s-w < 0
    assert 4*s < Q(148,100)
    # All admissible R>=m.
    saving=max(2*(h-1),-w/2)
    assert s+saving <= -s/2
    assert 2*s+saving <= -s/2
    assert 4*s-Q(148,100) <= -s/2
    assert max(-r,-L)-s/2 == -Q(1505,1000)
    assert 3-L-r>0 and 3-L-r-s/2<0
    # Countercheck: going too far on small rectangles defeats both gains.
    s=Q(10,100)
    assert 6*s-w>0 and 2*s+saving>-s/2


if __name__=='__main__':
    for u,v in product(range(1,25),repeat=2):
        boundary(u,v)
    colors()
    powers()
    print("576 boundary sources, signed colors, close and distant powers passed")
