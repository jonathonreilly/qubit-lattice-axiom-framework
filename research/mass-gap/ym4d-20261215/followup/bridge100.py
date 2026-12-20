"""Exact products in the conditional redraw used by LB100. No fitted constants."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product

if not __debug__:
    raise RuntimeError("Assertions required")


def marginal(density, axes):
    result = defaultdict(F)
    for key, value in density.items():
        result[tuple(key[a] for a in axes)] += value
    return result


def test(n):
    # x, y, h, u, message. All weights are strictly positive on this support.
    support = [(x, y, h, u, x // 2) for x, y, h, u
               in product(range(4), range(3), range(2), range(2))]
    # Central reference weights = x-only times mixed weight conditional on h,y.
    w, mixed, K, raw = {}, {}, {}, {}
    for key in support:
        x, y, h, u, _ = key
        mixed[key] = F((2+h)**(x*y))
        w[key] = mixed[key] * (n + 2*x + h + 1)
        K[key] = F(1+x+h if u else 6-x-h, 7)
        raw[key] = (1+n+x*y+3*h*y+x*x) * K[key]
    p = {key: v / sum(raw.values()) for key, v in raw.items()}
    yh = marginal(p, [1, 2])
    yhum = marginal(p, [1, 2, 3, 4])
    xhum = marginal(p, [0, 2, 3, 4])
    hum = marginal(p, [2, 3, 4])
    wx = marginal({k: v*K[k] for k,v in w.items()}, [1, 2])
    q, r = {}, {}
    for i in support:
        x, y, h, u, m = i
        q[i] = yh[y,h] * w[i] * K[i] / wx[y,h]
        r[i] = yhum[y,h,u,m] * xhum[x,h,u,m] / hum[h,u,m]
    assert sum(q.values()) == sum(r.values()) == 1
    assert marginal(r, [0, 2, 3, 4]) == xhum
    assert marginal(r, [1, 2, 3, 4]) == yhum
    # KL(p|q)-KL(p|r)-KL(r|q) = (p-r) log(r/q).
    # Test exact cancellation of pure terms by factoring r*mixed/q.
    for i in support:
        x, y, h, u, m = i
        left = r[i] * mixed[i] / q[i]
        a = yhum[y,h,u,m] * wx[y,h] / yh[y,h]
        b = xhum[x,h,u,m] / hum[h,u,m] / ((n+2*x+h+1) * K[i])
        assert left == a * b
    assert r != q  # Dropping the reverse KL would change the identity.
    # Replacing y by a redraw given h alone changes the mixed expectation.
    hh = marginal(p, [2])
    bad = {i: yh[i[1],i[2]]*xhum[i[0],i[2],i[3],i[4]]/hh[(i[2],)] for i in support}
    assert marginal(bad, [1,2,3,4]) != yhum
    assert any(sum((r[i]-bad[i])*i[0]*i[1] for i in support if i[2]==h)
               for h in range(2))


for n in range(1, 13):
    test(n)
print("12 exact redraws of 48 atoms, both marginals and mixed-term cancellation passed.")
print("Dropping reverse divergence and redrawing without the shared data both failed.")
