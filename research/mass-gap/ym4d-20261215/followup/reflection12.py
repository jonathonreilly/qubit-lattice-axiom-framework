"""Conditional fourth moments and finite cycles. Standard-library exact checks."""
from fractions import Fraction as Q
from itertools import product


def dist(u, v):
    return sum((x-y)**2 for x,y in zip(u,v))


def conditional():
    points = [(0,1), (1,0), (-1,0), (2,-3)]
    for weights in product(range(4),repeat=len(points)):
        if not sum(weights):
            continue
        law = list(zip(points,[Q(x,sum(weights)) for x in weights]))
        a = sum(p*dist(u,(0,0))**2 for u,p in law)
        b = sum(p*dist(u,(0,0)) for u,p in law)
        lhs = sum(p*q*dist(u,v)**2 for u,p in law for v,q in law)
        projection = sum(q*sum(p*dist(u,v) for u,p in law)**2 for v,q in law)
        assert lhs <= 4*a+4*b*b <= 8*a
        assert projection <= 4*a
        if weights == (0,1,1,0):
            assert lhs == 8*a and projection == 4*a


def cycle(T, period):
    # The cyclic spin law is proportional to the product of symmetric
    # nearest-neighbor weights. No Perron limit is taken.
    X = [(1,0), (-1,0), (Q(3,5),Q(4,5))]
    I = range(len(T))
    assert all(T[i][j] == T[j][i] for i,j in product(I, repeat=2))
    P = [[[int(i==j) for j in I] for i in I]]
    for _ in range(period):
        P.append([[sum(P[-1][i][k]*T[k][j] for k in I) for j in I] for i in I])
    def fourth(length):
        return sum(dist(X[i],X[j])**2 * P[length][i][j]*P[period-length][j][i]
                   for i,j in product(I, repeat=2))
    # All comparisons are homogeneous, so the common trace cancels.
    for n in range(1,(period-1)//8+1):
        a,b,c = map(fourth,(n,2*n,4*n))
        h = sum(dist(X[i],X[j])*dist(X[j],X[k]) * P[2*n][i][j] *
                P[2*n][j][k]*P[period-4*n][k][i] for i,j,k in product(I,repeat=3))
        assert b <= 8*a and c <= 4*b+4*h and h*h <= 4*a*b


if __name__ == "__main__":
    lower = Q(71,10)
    assert lower**6 < 2**17 and lower*(lower-4)**2 > 64
    # A tempting but insufficient recurrence majorant.
    upper = Q(32,5)
    assert upper**3 > 2**8 and upper*(upper-4)**2 < 64
    conditional()
    for T in ([[8,1,2],[1,5,1],[2,1,4]], [[1,7,1],[7,1,4],[1,4,1]],
              [[2,0,0],[0,1,0],[0,0,4]], [[1]*3 for _ in range(3)]):
        for L in (10,16,34,68):
            cycle(T,L)
    print("255 conditional laws, 16 cycles and both exponent comparisons passed")
