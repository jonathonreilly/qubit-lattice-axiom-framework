"""Finite path, partial-square and lag-budget checks, not proof verification."""
from itertools import product
from math import log2


def path(x, root, side):
    p = list(root)
    out = [tuple(p)]
    for i in reversed(range(int(log2(side)))):
        for j in range(len(x)):
            if (x[j]-root[j]) & (1 << i):
                for _ in range(1 << i):
                    p[j] += 1
                    out.append(tuple(p))
    assert tuple(p)==x
    return out


def splice(H,M,lag):
    lo=(0,0,0,-H//2)
    hi=(0,0,0,lag)
    def route(x):
        if x[3]<lag:
            return path(x,lo,H)
        return path((0,0,0,lag-1),lo,H)+path(x,hi,H)
    count=0
    for t in (-M,lag):
        origin=(H//2,)*3+(t,)
        for off in product(range(M),repeat=4):
            x=tuple(a+b for a,b in zip(origin,off))
            r=route(x)
            assert r[r.index(origin):]==path(x,origin,M)
            assert all(route(y)==r[:i+1] for i,y in enumerate(r))
            count+=1
    return count


for M in (2,4):
    H=M*8
    tot=sum(splice(H,M,j) for j in range(1,2*M+1))
    print("M",M,"prefix/suffix checks",tot)

# Straddling children at each length in an M by M section.
for M in (8,16,32,64):
    for j in range(M):
        for i in range(int(log2(M))):
            u=2**i
            n=4*sum(1 for t in range(0,M,2*u) if t<j<t+2*u)*(M//(2*u))
            assert n<=2*M//u

# A fixed M-grid alone fails on intermediate lags.
assert 3%8 != 0
assert path((0,0,0,3),(0,0,0,0),8)[-1]==(0,0,0,3)
# Exact filter W=4x(1-x), center 1/2, outside [1/4,3/4].
from fractions import Fraction as F
for h in (1,4,16,64):
    N=20*h
    L=F(99,100)**N*F(1,8)**h
    assert F(3,4)**N < L/4
    assert 8**N * h * 4**h * F(1,2**(100*h)) < L/4
print("partial-square counts and 4 exact leakage/amplification budgets passed")
