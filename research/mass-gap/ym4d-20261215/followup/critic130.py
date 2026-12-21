"""Finite controls for the entropy, reflected residual and density in CR130.

Use Python 3 with assertions enabled. No Wilson bound is evaluated.
"""
from fractions import Fraction as Q
from itertools import product
from math import exp, fsum, log, log1p


def entropy(ps):
    return fsum(-float(p)*log(float(p)) for p in ps if p)


def law(size, rate, bias):
    """Conditional iid binary marks with correlated latent signs at opposite times."""
    words = list(product((0, 1), repeat=size))
    def atom(x, z):
        p = bias + Q(1, 12)*z
        return p**sum(x)*(1-p)**(size-sum(x))
    w = {(x,y): sum((1+rate*z*t)*atom(x,z)*atom(y,t)/4
                     for z,t in product((-1,1), repeat=2))
         for x,y in product(words, repeat=2)}
    assert sum(w.values()) == 1
    marginal = {x: sum(w[x,y] for y in words) for x in words}
    probs = {}
    for i in range(size):
        for x,p in marginal.items():
            a = x[:i]
            probs.setdefault(a, [0,0])
            probs[a][x[i]] += p
    means = {a: q/(p+q) for a,(p,q) in probs.items()}
    pred = sum((means[x[:i]]-bias)**2*p for x,p in marginal.items()
               for i in range(size))
    deficit = size*entropy([bias,1-bias])-entropy(marginal.values())
    assert 0 < float(2*pred) <= deficit + 1e-12
    def res(x,i):
        return x[i]-means[x[:i]]
    residual = sum(res(x,i)*res(y,i)*p for (x,y),p in w.items()
                   for i in range(size))
    info = 2*entropy(marginal.values())-entropy(w.values())
    assert 0 < float(2*residual**2) <= size*info+1e-12
    raw = sum((x[i]-bias)*(y[i]-bias)*p for (x,y),p in w.items()
              for i in range(size))
    assert residual != raw
    assert raw == size*rate/144
    return len(w)


def main():
    cases = sum(law(n,r,b) for n in [2,3,4] for b in [Q(1,8),Q(1,2)]
                for r in [Q(1,3),Q(2,3)])
    # Exact rational lattice of scales. A cubic inverse-power tail lies
    # exactly at the failure boundary. Changing the power changes the sum.
    p = pitches()
    assert sum(u**3*Q(1,u**3) for u in p) == len(p)
    assert sum(u**3*Q(1,u**4) for u in p) == Q(2,3)*(1-Q(1,2**len(p)))
    # Product of one binary transfer per cell at physical energy g=1,
    # and a single rare two-state factor with stationary mass 1/L.
    for L in [4,8,16,32]:
        n=2*L
        p=Q(1,L)
        r=Q(L**2-1,L**2)
        aa,bb=p+(1-p)*r, 1-p+p*r
        assert aa+bb == 1+r
        assert (aa-p)/(1-p) == r
        assert r**n >= 1-Q(2,L)
        slow=log1p(float(r**n))
        assert 0 < slow <= log(2)
        density=log1p(exp(-n))
        assert 0 < density <= exp(-n)
        assert slow/L**3 <= log(2)/L**3
    print('binary pair atoms',cases,'dyadic scales',len(pitches()),'hidden controls',4)


def pitches():
    return [3*2**k for k in range(11)]


if __name__ == '__main__':
    main()
