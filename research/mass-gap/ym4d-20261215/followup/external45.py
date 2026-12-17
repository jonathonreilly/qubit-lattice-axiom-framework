"""EL45 finite identities and controls. No Wilson sampling."""
from fractions import Fraction as F
from itertools import product
from math import exp, log
from statistics import pvariance


def qmul(q, r):
    a, b, c, d = q
    e, f, g, h = r
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)


def conj(q):
    return (q[0], -q[1], -q[2], -q[3])


def divergence(p, q):
    return sum(x*log(x/y) for x, y in zip(p, q))


def mix(a, p, q):
    return tuple(a*x+(1-a)*y for x, y in zip(p, q))


def observation_checks():
    # Finite Q8 conjugation is an exact first-order twirl.
    group = tuple(tuple(s*int(j == i) for j in range(4))
                  for i in range(4) for s in (1, -1))
    x = (F(3, 5), F(4, 5), 0, 0)
    orbit = [qmul(qmul(g, x), conj(g)) for g in group]
    assert tuple(sum(c)/8 for c in zip(*orbit)) == (x[0], 0, 0, 0)
    assert 2*(1-x[0]) == sum((a-b)**2 for a, b in zip(group[0], x))
    # Gauge-randomized directed chain on three sites. Tree outputs are
    # independent uniform. Closing the cycle recovers a holonomy.
    pairs = set()
    cycle = set()
    for a, b, c in product(group, repeat=3):
        p = qmul(a, conj(b))
        q = qmul(b, conj(c))
        pairs.add((p, q))
        cycle.add(qmul(qmul(p, q), qmul(c, conj(a))))
    assert len(pairs) == 64 and cycle == {group[0]}
    # Small-channel contraction against a noisy open experiment.
    uni = (0.25,)*4
    p, q = (.32, .34, .17, .17), (.18, .24, .34, .24)
    tested = 0
    for a, b in product(range(11), repeat=2):
        if a == b:
            continue
        left, right = mix(a/10, p, q), mix(b/10, p, q)
        for w in (.01, .05, .1):
            weak = divergence(mix(w, left, uni), mix(w, right, uni))
            strong = divergence(left, right)
            assert 0 < weak <= 4*w*w*strong
            tested += 1
    # Independent Gaussian radius transform: complete the square
    # separately on 4 axes, then compare to scalar formula.
    for t in (.01, .25, 1.):
        mean = 1
        for v in x:
            mean *= 2**(-.5)*exp(-t*float(v*v)/4)
        assert abs(mean-exp(-t/4)/4) < 1.e-14
        ds = [0, .4, 1., 3., 4.]
        vals = [exp(-t*d/4)/4 for d in ds]
        assert pvariance(vals) >= (t/(16*exp(1)))**2*pvariance(ds)
    assert F(12, 48) + F(24, 100) < 1   # rare star probability dominates beta^{-1}
    assert F(2, 5)/48 > F(1, 1000)
    print("Gauge orbit, tree and cycle, radial variance, star exponents OK")
    print("Noisy channel comparisons", tested)


def transfer_checks():
    for r in (F(1, 8), F(1, 2), F(31, 32), F(4095, 4096)):
        beta = 17
        sigma = r/(beta*(1-r*r))
        v = 2*sigma*(1+r)
        # Precision matrix after observing the sum has zero off diagonal.
        assert -r/(sigma*(1-r*r)) + beta == 0
        terminal = 1/(1/v+beta)
        assert terminal/v == (1-r)/(1+r)
        assert terminal/4 == sigma*(1-r)/2
    # Any common wait reweights the squared overlaps. A tiny positive
    # slow mass eventually dominates the observed return.
    c = lambda j: exp(-j)+1.e-12*exp(-j/1000)
    assert c(1)/c(0) < 0.4 and c(101)/c(100) > .998
    # Hidden static sign contributes neither observation nor endpoint
    # loss. Replacing its two endpoints by iid signs would be wrong.
    true_pairs = [(1, 1), (-1, -1)]
    fake_pairs = list(product((-1, 1), repeat=2))
    square = lambda pairs: sum(F((x+y)**2, 4) for x,y in pairs)/len(pairs)
    assert square(true_pairs) == 1 and square(fake_pairs) == F(1, 2)
    print("Gaussian factorization, late return and hidden sign OK")


if __name__ == "__main__":
    observation_checks()
    transfer_checks()
