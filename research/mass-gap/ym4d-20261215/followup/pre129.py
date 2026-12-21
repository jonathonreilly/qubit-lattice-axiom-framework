"""Finite arithmetic checks for independent-prefix selection. No Wilson simulation."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import comb

# Replace the common exp(-2n/h) by 1/D in this finite instance.
h, n, ell, D = 4, 4, 4, 128
positions = range(h + 1)
words = range(2**n)
states = list(product(positions, words))
masks = [0, 3, 12, 0]


def position_weight(a, b):
    d = abs(a-b)
    return comb(ell, d)**2 * D**(2*(ell-d))


def step(a, z, b, w):
    """Integer entries of 2D times the one-step matrix."""
    if a == b:
        return 2*D*int(z == w)
    if abs(a-b) != 1:
        return 0
    mask = masks[min(a, b)]
    if (z ^ w) & ~mask:
        return 0
    return 1 if mask else 2


def check_transfer():
    trans = [[(j, step(a, z, b, w)) for j, (b, w) in enumerate(states)
              if step(a, z, b, w)] for a, z in states]
    paths = []
    for root in range(len(states)):
        r = [int(j == root) for j in range(len(states))]
        for _ in range(ell):
            out = [0]*len(states)
            for k, entry in enumerate(r):
                for j, weight in trans[k]:
                    out[j] += entry * weight
            r = out
        paths.append(r)
    radius = 3**ell * F(2, D)**2
    outside = missing_cancellation = 0
    for a, b in product(positions, repeat=2):
        block = [[paths[a*16+z][b*16+w] for w in words] for z in words]
        d = abs(a-b)
        crossed = masks[min(a, b):max(a, b)]
        mask = sum(crossed)
        redrawn = mask.bit_count()
        scale = comb(ell, d) * (2*D)**(ell-d) * 2**(d-redrawn//2)
        mono = [[scale * int(not ((z ^ w) & ~mask)) for w in words] for z in words]
        err = sum((block[z][w]-mono[z][w])**2 for z, w in product(words, repeat=2))
        base = sum(x*x for row in mono for x in row)
        mass = sum(x*x for row in block for x in row)
        assert base == (2**(n+2*ell)) * position_weight(a, b)
        assert err <= radius**2 * base
        assert base <= mass <= (1+radius)**2 * base
        assert len({sum(t*t for t in row) for row in block}) == 1
        if a <= h//4 and b >= 3*h//4:
            assert len({t for row in block for t in row}) == 1
        outside += sum(block[z][w] > 0 and mono[z][w] == 0
                       for z, w in product(words, repeat=2))
        # Omitting the 2^(batch size/2) edge compensation.
        if redrawn:
            missing_cancellation += mass > (1+radius)**2 * F(base, 2**redrawn)
    assert outside and missing_cancellation
    print("block masses OK, detour-only entries", outside,
          "incorrectly weighted blocks rejected", missing_cancellation)


@lru_cache(None)
def likelihood(a, bits):
    """Three noisy repetitions of one extra bit and one unary observation."""
    pins = bits[:3]
    u = F(1, 4) + F(a, 2*h)
    s = sum((u if hidden else 1-u)
            * F(15**pins.count(hidden), 16**len(pins)) for hidden in (0, 1))
    if len(bits) > 3:
        s *= F(15 if bits[3] == int(a >= 2) else 1, 16)
    return s


@lru_cache(None)
def joint(x, y):
    return sum(position_weight(a, b)*likelihood(a, x)*likelihood(b, y)
               for a, b in product(positions, repeat=2))


def xpred(x, y):
    return joint(x+(1,), y)/joint(x, y)


def ypred(x, y):
    return joint(x, y+(1,))/joint(x, y)


def check_drift():
    js = [F(0)]*4
    ix = [F(0)]*4
    drift_sign_control = 0
    for i, j in product(range(4), repeat=2):
        for x in product((0, 1), repeat=i):
            for y in product((0, 1), repeat=j):
                p, q = xpred(x, y), ypred(x, y)
                t = joint(x+(1,), y+(1,))/joint(x, y)
                c = t-p*q
                p0 = likelihood(0, x+(1,))/likelihood(0, x)
                qh = likelihood(h, y+(1,))/likelihood(h, y)
                assert 0 <= c <= (p-p0)*(qh-q)
                dx = (1-qh)*xpred(x, y+(0,))+qh*xpred(x, y+(1,))-p
                dy = (1-p0)*ypred(x+(0,), y)+p0*ypred(x+(1,), y)-q
                assert dx == c*(qh-q)/(q*(1-q))
                assert dy == -c*(p-p0)/(p*(1-p))
                drift_sign_control += dx > 0 and dy < 0
                mass = likelihood(0, x)*likelihood(h, y)
                ix[i] += mass*c*(qh-q)
                js[j] += mass*c*(p-p0)
    assert max(ix+js) <= F(1, 4)
    assert drift_sign_control
    # An even tie destroys curvature. Odd groups retain it at every history.
    assert len({likelihood(a, (0, 1)) for a in positions}) == 1
    for length in (1, 3):
        for x in product((0, 1), repeat=length):
            for a in range(1, h):
                assert likelihood(a, x)**2 > likelihood(a-1, x)*likelihood(a+1, x)
    print("opposite signed drifts", drift_sign_control, "odd group and tie controls OK")


def check_replication():
    p, q = xpred((), ()), ypred((), ())
    t = joint((1,), (1,))/joint((), ())
    law = {(0, 0): 1-p-q+t, (0, 1): q-t, (1, 0): p-t, (1, 1): t}
    mean = reused = 0
    for (x, y), (u, v) in product(law, repeat=2):
        statistic = F((x-u)*(y-v), 2)
        mass = law[x, y]*law[u, v]
        mean += statistic*mass
        reused += statistic**2*mass
    assert mean == t-p*q and reused > mean**2
    print("posterior covariance OK, reused square rejected")


if __name__ == "__main__":
    check_transfer()
    check_drift()
    check_replication()
