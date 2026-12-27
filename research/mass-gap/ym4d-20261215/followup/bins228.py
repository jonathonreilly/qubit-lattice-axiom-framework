"""FB228. Exact finite tests of the ordered identity, cutoff and inverse.
An interacting sign model checks algebra only. No Wilson estimate is inferred.
"""
from fractions import Fraction as Q
from itertools import product

vertices = range(3)
states = tuple(product((-1, 1), repeat=3))
def density(x):
    return (5+3*x[0]*x[1])*(4+x[1]*x[2])*(3+x[1])
def combine(a, b, c=1):
    return tuple(u+c*v for u, v in zip(a, b))
def mean(i, f):
    out = []
    for x in states:
        idx = [n for n, y in enumerate(states) if all(
            x[k]==y[k] for k in vertices if k!=i)]
        out.append(sum(density(states[n])*f[n] for n in idx)/
                   sum(density(states[n]) for n in idx))
    return tuple(out)
def h(i, f):
    return combine(f, mean(i, f), -1)
def total(f):
    return tuple(map(sum, zip(*(h(j, f) for j in vertices))))
def altered(i, f):
    out = f
    for j in vertices:
        if j!=i:
            z = h(j, f)
            if abs(j-i)==1:
                z = tuple(v if x[i]==1 else Q(0) for v,x in zip(z,states))
            out = combine(out, z)
    return out
def solve(i, rhs):
    # Solve the system by row operations, with no series expansion.
    columns = [altered(i, tuple(Q(k==r) for k in range(len(states))))
               for r in range(len(states))]
    rows = [list(row) for row in zip(*columns, rhs)]
    for j in range(len(states)):
        assert rows[j][j]
        rows[j] = [x/rows[j][j] for x in rows[j]]
        for k in range(len(states)):
            if j!=k:
                rows[k] = list(combine(rows[k], rows[j], -rows[k][j]))
    return tuple(row[-1] for row in rows)

failures = omitted = 0
for r in range(len(states)):
    f = tuple(Q(n==r) for n in range(len(states)))
    for i in vertices:
        v = h(i, f)
        assert not any(mean(i, v))
        k = extra = (Q(0),)*len(states)
        for j in vertices:
            if abs(i-j)==1:
                k = combine(k, combine(mean(i,h(j,f)), h(j,mean(i,f)), -1))
                extra = combine(extra, tuple(u if x[i]<0 else Q(0)
                                             for u,x in zip(h(j,v),states)))
        rhs = combine(h(i,total(f)), k)
        assert total(v)==rhs
        assert solve(i,combine(rhs,extra,-1))==v
        failures += total(v)!=combine(h(i,total(f)), k, -1)
        omitted += solve(i,rhs)!=v
assert failures and omitted
print("wrong commutator sign rejected", failures, "omitted cutoff terms rejected", omitted)
