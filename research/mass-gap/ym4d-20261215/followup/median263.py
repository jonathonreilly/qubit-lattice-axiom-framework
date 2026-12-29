"""Exact controls for VM263. No field data or spectral hypothesis is fitted."""
from collections import Counter
from fractions import Fraction as F
from itertools import product


def triangular():
    for p in (8,16,32,64):
        r = p//4
        w = Counter(p//2-r+i+j for i in range(r) for j in range(r+1))
        assert min(w)>0 and max(w)<p-1
        assert all(w[i]==w[p-i-1] for i in range(p))
        bad = Counter(p//2-r+i+j for i in range(r) for j in range(r))
        assert any(bad[i]!=bad[p-1-i] for i in range(p))
        assert sum(w.values())==r*(r+1) and max(w.values())<=r
        # Exact circular convolution on a grid, testing both support and phase.
        a = [(i*i+3*i+7)%19 for i in range(p)]
        for k in range(p):
            assert sum(w[i]*a[(k+i)%p] for i in w)==sum(
                sum(a[(k+p//2-r+i+j)%p] for i in range(r)) for j in range(r+1))
        # Grid-pair inverse square with four independent coordinate weights.
        h = Counter()
        for i,j in product(w,repeat=2):
            h[abs(i-j)] += w[i]*w[j]
        old = 0
        mass = 0
        val = F(0)
        for k in range(p):
            mass += h[k]
            val += F(mass**4-old**4,(1+k)**2)
            old = mass
        assert mass == sum(w.values())**2
        assert val*p*p < 32*mass**4


def transferred():
    # Symmetric two-state reversible row with a positive nontrivial eigenvalue.
    # Clip around a median and compare the marked half to the full trace.
    for p in (F(1,2), F(1,17), F(1,1000)):
        for r in (F(1,4),F(2,3),F(9,10)):
            pi = (1-p,p)
            def row(i,j):
                return r*int(i==j)+(1-r)*pi[j]
            def g(i,j):
                return (i-j)**2
            obs = sum(pi[i]*row(i,j)*g(i,j) for i,j in product(range(2),repeat=2))
            hs = sum(row(i,j)*row(j,i)*g(i,j)**2 for i,j in product(range(2),repeat=2))
            assert obs**2 <= hs
            assert obs==2*(1-r)*p*(1-p)
            assert p<=4*p*(1-p)
            if r==F(9,10):
                assert obs<2*p*(1-p)  # dropping the loss is invalid


if __name__=="__main__":
    triangular()
    transferred()
    print("triangular symmetry, inverse-square grid, half transfer and median controls passed")
