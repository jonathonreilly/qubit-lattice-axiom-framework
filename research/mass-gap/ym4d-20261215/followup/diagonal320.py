"""Exact finite controls for DT320. Run with Python 3, no trajectory data."""
from fractions import Fraction as F
from math import isqrt
from itertools import product


def root(q):
    n = 10**14
    a = isqrt(q.numerator * n * n // q.denominator)
    return F(a, n), F(a+1, n)


tau = F(79,100)
x0, x1 = [(1+u)/2 for u in root(2*tau-1)]
r0, r1 = root(tau)
A0 = root(x0)[0] + root(1-x1)[0]
A1 = root(x1)[1] + root(1-x0)[1]
d0 = (1-r1)/(A1-root(r0)[0])
d1 = (1-r0)/(A0-root(r1)[1])
assert F(32604,100000) < d0 < d1 < F(32605,100000)
assert F(58143,100000) < 1-d1*A1 < 1-d0*A0 < F(58144,100000)
a = F(9,10)
assert a-d1*root(a)[1] > 1-d0*A0
assert a+1000*F(1,10000) == 1 and F(94,100)**4 < tau
assert (F(94,100)-a)*100 > A1
# A single flat competitor prevents using the diffuse-tail line at small d.
d = F(1,10)
assert 1-A1*d > r1-d*root(r0)[0]
# Diffuse tail prevents extending the competing-level line past the crossing.
u = F(8888,10000)
assert u**2+(1-u)**2/1000 < tau
assert u-F(1,2)*root(u)[1] > 1-A0/2


def audit(T, parity=False):
    n = len(T)
    states = range(n)
    K = [[sum(T[i][j]*T[j][h] for j in states) for h in states]
         for i in states]
    Z = sum(v*v for row in K for v in row)
    p = [[v*v/Z for v in row] for row in K]
    mu = list(map(sum,p))
    P = sum(sum(K[i][k]*K[k][j] for k in states)**2
            for i,j in product(states,repeat=2))/Z**2
    assert all(P*p[i][i]**2 >= mu[i]**4 for i in states)
    D = F(1)
    S = list(states)
    signed = False
    while len(S) > 1:
        groups = [S[:len(S)//2], S[len(S)//2:]]
        def prob(A,B):
            return sum(p[i][j] for i in A for j in B)
        z = prob(S,S)
        m = [prob(G,states)/prob(S,states) for G in groups]
        h = [prob(G,S)/z for G in groups]
        diag = [prob(G,G)/z for G in groups]
        I = sum(v/w for v,w in zip(diag,h))-1
        J = sum(v*v/w for v,w in zip(m,h))-1
        assert min(I,J) >= 0
        # Verify the shared bisector second moment by summing both bisectors.
        for i,G in enumerate(groups):
            def bridge(B,y,w):
                return sum(T[y][x]*T[x][w] for x in B)
            second = sum(bridge(S,y,w)**2 * (bridge(G,y,w)/bridge(S,y,w))**2
                         for y,w in product(states,repeat=2))/(z*Z)
            assert second == diag[i]
        if parity:
            assert J == 0
            assert (I == 0) == (len(S)>2)
        signed |= J > 0
        ratio,idx = min((q/v**2,i) for i,(q,v) in enumerate(zip(diag,m)))
        assert ratio <= (1+I)/(1+J)
        D *= ratio
        S = groups[idx]
    i = S[0]
    assert D == p[i][i]/mu[i]**2
    return D, signed


def outer(w):
    return [[F(1+a*b) for b in w] for a in w]


assert audit(outer([1,2,4,8]))[1]
for rho in (F(1,10), F(999,1000)):
    signs = [(-1)**i.bit_count() for i in range(8)]
    D, _ = audit([[1+rho*a*b for b in signs] for a in signs], True)
    assert D == (1+rho**2)**2/(1+rho**4)
    assert (D**(-2)>tau) == (rho<F(1,2))
print("DT320: both envelope obstructions, strict gain, pin identity, signed and parity controls passed")

