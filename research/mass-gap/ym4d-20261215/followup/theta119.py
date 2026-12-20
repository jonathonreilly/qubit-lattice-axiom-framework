"""Finite algebra only. Run python3 theta119.py."""
from math import log, sqrt, pi, atan
from itertools import product


def example(weights, r, l, j):
    n = len(weights)
    I = range(n)
    # A reversible reset with normalized top and an (n-1)-dimensional complement.
    v = [sqrt(t/sum(weights)) for t in weights]
    def kernel(power, a, b):
        return (1-r**power)*v[a]*v[b] + (a==b)*r**power
    diagonal = [kernel(l,a,a) for a in I]
    Z = sum(diagonal)
    eta = [d/Z for d in diagonal]
    assert abs(Z - 1 - (n-1)*r**l) < 1e-12
    k = [[kernel(l,a,b)/sqrt(diagonal[a]*diagonal[b]) for b in I] for a in I]
    one = [[0.]*n for _ in I]
    for word in product(I, repeat=j+1):
        # Explicit independent pins with a shared middle variable.
        t = eta[word[0]]
        for a,b in zip(word,word[1:]):
            t *= k[a][b]*eta[b]
        one[word[0]][word[-1]] += t
    for a,b in product(I,repeat=2):
        expected = kernel(j*l,a,b)*sqrt(eta[a]*eta[b])/Z**j
        assert abs(one[a][b]-expected) < 1e-11
    def W(A,F):
        return sum(one[a][b] for a in A for b in F)
    def mass(A):
        return sum(eta[a] for a in A)
    events = [frozenset(a for a in I if mask>>a & 1) for mask in range(1,1<<n)]
    q = {A: W(A,A)/mass(A) for A in events}
    alpha,H = max(q.values()),1+log(2*Z)
    good = [A for A in events if q[A]>=alpha/(32*H)]
    D = min((W(A,F)/sqrt(W(A,A)*W(F,F)) for A,F in product(good,repeat=2)
             if A.isdisjoint(F)),default=1.)
    assert 1/(2*H)<=alpha*Z**j<=1+1e-12
    assert min(map(mass,good))>=1/(64*Z*H**2)
    assert 1-64*H**2*r**(j*l)-1e-11<=D<=5*(1-r**(j*l))+1e-11
    return D,eta


for power in (1,2,4):
    for decay in (0.005,0.5,0.9999999):
        example([1,3,7,89],decay,6,power)
D,thermal = example([10**12,1],1-1e-8,8,1)
assert thermal[1]>0.49 and D<1e-8
# The stationary law would fail this mass lower even for this near-top state.
assert 1/(1+10**12)<1/(128*(1+log(4))**2)
assert example([10**12,1],0.01,8,1)[0]>0.99
for r in (1.,0.53,0.01,0.0001):
    p = r/(1+r)
    h = sqrt(r)
    first = h*atan(1/h)
    second = h*atan(h)
    assert abs((2/pi)*(first+second)-h)<1e-12
    assert (8/pi**2)*(first+r+2*r*r)<=4*h
    for t in (0.,0.2,0.99):
        actual = sum((1-t*t)**b*p**(b+1) for b in range(120))
        assert abs(actual - r/(1+r*t*t))<1e-12
    assert abs(p-h)>1e-6  # A single equal-prior vote is biased.
print('TH119 independent chains, disjoint events, rare sign and wire costs pass')
