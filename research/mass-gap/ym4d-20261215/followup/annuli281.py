"""Exact finite checks for AR281. No cutoff-to-continuum inference."""
from fractions import Fraction as F
from itertools import product
from math import prod


def check_layers(p, u, n=6):
    m = (1-p, p)
    P = [[u*(i == j)+(1-u)*m[j] for j in range(2)] for i in range(2)]
    paths = {s: m[s[0]]*prod(P[i][j] for i,j in zip(s,s[1:]))
             for s in product(range(2),repeat=n+1)}
    def prob(event):
        return sum(w for s,w in paths.items() if event(s))
    initial = prob(lambda s:s[0])
    b = (prob(lambda s:s[0] and s[n])-initial**2)/(p*(1-p))
    assert initial == p and b == u**n
    vprev = None
    for j in range(n+1):
        f = [prob(lambda s:s[0] and s[j]==i)/m[i] for i in range(2)]
        v = sum(m[i]*(f[i]-p)**2 for i in range(2))
        assert v == p*(1-p)*u**(2*j)
        if j:
            assert vprev-v == sum(w*(old[s[j-1]]-f[s[j]])**2 for s,w in paths.items())
        t = v/(256*p)
        D = [x-f[0]>2*t for x in f]
        B = [x-f[0]>t for x in f]
        assert D == B == [False,True] and p*b*b/32 <= p <= 1536*p/(b*b)
        if j<n:
            c = sum(min(prob(lambda s:D[s[j]] and s[j+1]==i),
                        prob(lambda s:not B[s[j]] and s[j+1]==i)) for i in range(2))/p
            assert c == 2*(1-p)*(1-u) <= 128*(1-u*u)
        vprev,old = v,f
    return c


def reveal():
    # Uniform four-bit source. D is 111*, B is 11**. Read 2nd or 3rd
    # bit according to the first. The posterior paths use the true cells.
    paths = list(product(range(2),repeat=4))
    D = {x for x in paths if all(x[:3])}
    B = {x for x in paths if all(x[:2])}
    def history(x):
        return (x[0],x[1+x[0]],x[2-x[0]],x[3])
    def cell(x,j):
        return {y for y in paths if history(x)[:j]==history(y)[:j]}
    for j0 in range(4):
        atoms = {frozenset(cell(x,j0)) for x in paths}
        e = F(sum(min(len(D & a),len(a-B)) for a in atoms),len(D))
        for a in (F(1,4),F(1,2),F(3,4)):
            fail = sum(any(F(len(cell(x,j)&B),len(cell(x,j))) <= 1-a
                           for j in range(j0,5)) for x in D)
            assert F(fail,len(D)) <= e/a
    # Stopped decisions on adaptive cells, with any deterministic labelling.
    terminal = {frozenset(cell(x,1 if not x[0] else 3)) for x in paths}
    atoms = list(terminal)
    z = F(len(D),len(paths))
    for lab in product((False,True), repeat=len(atoms)):
        accepted = set().union(*(a for a,v in zip(atoms,lab) if v))
        err = F(len(D-accepted)+len(accepted-B),len(D))
        for cost in (1,2,4,8):
            cheap = set().union(*(a for a in atoms if len(paths)<=cost*len(a)))
            assert F(len(cheap & D),len(D)) <= err+(8+err)*z*cost
    # Free unobserved side information would falsify (5).
    assert F(len(D),len(paths)) < 1
    assert F(len(B & D),len(D)) > F(len(B),len(paths))


if __name__ == '__main__':
    for k in (2,5,10):
        p = F(1,2**k)
        assert check_layers(p,F(3,4)) >= F(3,8)
        assert check_layers(p,1-p) <= 2*p
        assert check_layers(p,F(1)) == 0
    reveal()
    print('AR281 exact return, variance, rare and collapsing signs, adaptive reveal: OK')
