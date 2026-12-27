"""Finite checks of the middle-surface decoder. No Wilson large-scale estimate."""
from fractions import Fraction as Q
from itertools import product
from math import log, sqrt
import numpy as np


def free_lift():
    # An elementary cochain analogue only.
    # Check swaps on a smaller 3-D contractible solid with a central square.
    vertices = list(product(range(2), range(2), range(3)))
    edges = [(u,v) for u in vertices for v in vertices
             if sum(abs(i-j) for i,j in zip(u,v)) == 1 and u<v]
    faces = [frozenset(v for v in vertices if
                       all(a<=i<=b for a,i,b in zip(u,v,w)))
             for u in vertices for w in vertices
             if sum(b-a for a,b in zip(u,w))==2 and
                all(b-a in (0,1) for a,b in zip(u,w))]
    masks = [sum(1<<i for i,e in enumerate(edges) if set(e)<=f) for f in faces]
    def horizontal(level):
        return next(i for i,f in enumerate(faces) if all(x[2]==level for x in f))
    mid = horizontal(1)
    top, bottom = horizontal(2), horizontal(0)
    def curl(b):
        return sum((((b&m).bit_count() % 2)<<i) for i,m in enumerate(masks))
    # Relative sign patterns in this tiny example are sampled by fixing
    # both walls and varying all other links, then allowing one wall error.
    walls = masks[top] | masks[bottom]
    variables = [j for j in range(len(edges)) if not (walls>>j)&1]
    def assign(y):
        return sum(((y>>k)&1)<<j for k,j in enumerate(variables))
    allowed = [assign(y) for y in range(1<<len(variables))]
    attainable = {(curl(z),z&masks[mid]) for z in allowed}
    # No wall curl => a simultaneous primitive of all marked components
    # with zero values at the two walls and the old middle link signs.
    for z in allowed:
        for u in (0,masks[top],masks[bottom],walls):
            v=z^u
            assert (curl(v),v&masks[mid]) in attainable
    single = masks[top] & -masks[top]
    assert (curl(single),0) not in attainable  # a wall error needs a free wall
    # Flip a component in a free copy. Compare Boltzmann ratios exactly
    # in units where exp(beta/2)=2 and 2 h is integral.
    for vals in product(range(5),repeat=4):
        if sum(vals)<4:
            old = sum(4-j for j in vals)
            new = sum(vals)
            assert Q(1,2**old) < Q(1,2**new) * Q(1,2**8)
    print("two-wall constraints and free one-field price ok")


def rates():
    stationary = np.array([.0001,.03,.09,.13,.25,.4999])
    D = np.diag(stationary)
    # Reversible heat with no restriction on the minimum mass.
    L = np.zeros((6,6))
    for i in range(5):
        L[i,i+1]=L[i+1,i]=-min(stationary[i:i+2])/(4+i)
    L -= np.diag(L.sum(axis=1))
    K = np.eye(6)-np.linalg.solve(D,L)
    const = np.ones_like(K)*stationary
    for a in [1,4,19,200]:
        T=np.linalg.matrix_power(K,a)
        for raw in (T-const, T-T@T):
            B = D@raw
            norm = np.linalg.eigvalsh(B / np.sqrt(stationary[:,None]*stationary)).max()
            vals=[]
            for x in product((0.,1.),repeat=6):
                x=np.array(x)
                p=x@stationary
                if 0<p<=.5:
                    vals.append((x@B@x)/(p*(1-p)))
            d=max(vals)
            assert 0 < d <= norm+1e-11 and norm <= 2*d*(1-log(d))+1e-11
            if np.allclose(raw,T-const):
                assert d+1e-10 >= 1-2*sqrt(2*max(0,1-norm))
    print("event suprema, signed differences and coarea comparison ok")


def rare():
    for k in (3,10,40):
        p=Q(1,10**(2*k))
        q=Q(1,10**k)
        a=p+(1-p)*q
        assert (p*p/a-p*p)/(p*(1-p)) < 2*q
        assert a/p > 1/(2*q)
        for x in (Q(0),Q(2,3),Q(1)):
            ret=lambda y: y+(1-y)*p
            assert (ret(x)-p)/(1-p)==x
            assert (ret(x)-ret(x*x))/(1-p)==x*(1-x)
    print("vanishing mass, hidden static label and two-sided substitution control ok")


if __name__=="__main__":
    free_lift()
    rates()
    rare()
