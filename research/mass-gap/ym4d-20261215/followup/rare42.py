"""RF42 diagnostics. Stationary bit controls only."""
from fractions import Fraction as Q
from math import log, log1p, expm1


def event(j, k, reverse=False):
    # Encode a change by 1 at index i for B_{i-1} != B_i
    if reverse:
        # Reflection at the half-site before the block, then shift by -j
        return {-2*j: 1, **{-2*j+t: 0 for t in range(1, k)}}
    return {j: 1, **{j-t: 0 for t in range(1, k)}}


def incompatible(a, b):
    return any(i in b and v != b[i] for i, v in a.items())


def geometry(k):
    # Every reflected partner excludes a flip for the following k-1 bonds.
    offsets = range(2*k, 2*k+k//2)
    for r in (False, True):
        events = [event(j, k, r) for j in offsets]
        assert all(incompatible(a, b) for i, a in enumerate(events) for b in events[i+1:])
    if k % 2 == 0:
        assert not incompatible(event(2*k, k, True), event(2*k+k//2, k, True))


def entropy(q):
    return -q*log(q)-(1-q)*log1p(-q)


def markov(m, k, q):
    d = k//2
    pstar = q*(1-q)**(k-1)
    # The event depends only on disjoint future independent flip increments.
    assert d*pstar*pstar <= pstar
    assert d*pstar*log(d) <= 4*k*entropy(q)
    mismatch = -.5*expm1(m*log1p(-2*q))
    assert mismatch <= k*q+m*pstar
    return (m*entropy(q), m*pstar*log(m), mismatch*log(m))


def periodic(m, k):
    # Random phase of a binary square wave. Two past periods determine the future.
    d = k//2
    def bit(i, t):
        return ((i+t)//m) % 2
    seen = {}
    reflected = posterior = 0
    for t in range(2*m):
        past = tuple(bit(i, t) for i in range(-2*m, 0))
        assert past not in seen
        seen[past] = t
        for j in range(2*k, 2*k+d):
            hit = all(bit(j-r, t) != bit(j, t) for r in range(1, k+1))
            mirror = all(bit(-1-j+r, t) != bit(-1-j, t) for r in range(1, k+1))
            posterior += hit
            reflected += hit and mirror
    posterior, reflected = Q(posterior, 2*m), Q(reflected, 2*m)
    assert posterior == Q(d, m) > Q(1, m) >= reflected
    return posterior, reflected, Q(1, m)


if __name__ == "__main__":
    for k in range(4, 81):
        geometry(k)
    print("disjointness for k=4..80; widening fails at even k")
    print("periodic posterior squares, reflected sum, single-event bound",
          *(str(v) for v in periodic(64, 8)))
    for j in (8, 12, 16, 20):
        m, k = 2**j, 2**(j//2)
        for label, q in [('fast', 1/m), ('saturating', 1/(m*log(m)))]:
            print("log2 m, case, m h, m p* log m, endpoint prob times log m",
                  j, label, *("%.7g" % x for x in markov(m, k, q)))
