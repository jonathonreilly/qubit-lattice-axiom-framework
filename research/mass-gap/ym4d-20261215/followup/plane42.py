"""PL42 finite geometry, exact shared-bit risks and non-Wilson controls."""
from fractions import Fraction as Q
from itertools import product
from math import exp, log, log1p, sqrt


def dist(x, n):
    return min(x % n, -x % n)


def slots(n, y, s, w):
    assert n % 2 == 0 and 1000*w <= s <= dist(y, n)
    used = []
    # Always start with the first unremoved candidate.
    for t in range(0, n//4+1, 2):
        if all(dist(t-v-z, n) >= s for v in used for z in (0, y, -y)):
            used.append(t)
    assert len(used)*s*64 >= n
    assert used[-1] + w <= n//2
    p = 1 << ((n//(8*w)).bit_length()-1)
    pad = Q(n, 2*p)-4*w
    assert 0 <= pad < 4*w
    for sign in (1, -1):
        levels = sorted(2*((t+sign*z)//2) % n for t in used for z in (0, y))
        gaps = [b-a for a, b in zip(levels, levels[1:]+[levels[0]+n])]
        assert min(gaps) >= s-1
        # Even with both neighboring shifts at their extreme.
        assert Q(min(gaps), 2)-4*w-Q(s, 4) > pad
        assert sum(Q(g, 2)-4*w-pad for g in gaps) / Q(n, 2) + Q(len(gaps), p) == 1
    return len(used)


def risks(k):
    # B is in the distant slab. Private readings use distinct iid noises.
    # Means f_i/2 encoded by distinct or by a common uniform coin.
    V = (-1, 1)
    total = [Q(0), Q(0), Q(0)]
    for state in product(V, repeat=k+1):
        B, *noise = state
        f = [Q(B+q, 2) for q in noise]
        target = Q(B, 2)
        total[0] += (sum(f)/k-target)**2
        for sig in product(V, repeat=k):
            pr = Q(1)
            for x, z in zip(f, sig):
                pr *= (1+z*x/2)/2
            total[1] += pr*(Q(2*sum(sig), k)-target)**2
        for t in range(4):
            sig = [1 if t < 2+x else -1 for x in f]
            total[2] += (Q(2*sum(sig), k)-target)**2/4
    a, b, c = (r/(2**(k+1)) for r in total)
    assert a == Q(1, 4*k) and b-a == Q(7, 2*k)
    assert c-b == Q(11*(k-1), 4*k)
    return a, b, c


def ratios(x):
    # x = log L. A tiny slow overlap is visible after a long wait.
    r = 1/sqrt(x)
    log_heat = log1p(exp(-x*r))
    slow = exp(-x/4)
    fast = 1-slow
    early = fast*exp(-1)+slow*exp(-r)
    # Divide by slow component before adding the exponential at large waits.
    q = fast*exp(-2*x*(1-r)+x/4)
    late = (q*exp(-1)+exp(-r))/(1+q)
    response = 1-exp(-2*r*sqrt(x))
    assert log_heat < .001 and late > early and response > .85
    return log_heat, early, late, response


if __name__ == "__main__":
    trials = [slots(n, y, s, w) for n, s, w in
              [(65536, 3000, 3), (98314, 5011, 5), (131072, 4096, 4)]
              for y in (s, s+1, n//4, n//2-1, n//2, n-s)]
    print("separated layouts", len(trials), "range of slot counts", min(trials), max(trials))
    # Omitting the exclusions at both offsets can place two slabs together.
    assert len(set(t+z for t in (0, 4000) for z in (0, 4000))) < 4
    print("unpaired grid collision detected")
    for k in range(1, 5):
        print("k, raw / private / reused risks", k, *(str(r) for r in risks(k)))
    for x in (64, 256, 1024):
        print("log L, log heat, initial ratio, late ratio, lag response", x,
              *("%.8g" % a for a in ratios(x)))
    print("unit-rate-only ratio after every wait %.8g" % exp(-1))
    # A normalized spectrum with large multiplicity can arrest the update.
    # Write log multiplicity D = sqrt L and excitation rate 4D/L.
    # This is a spectral illustration only.
    for D in (32, 128, 512):
        L = D**2
        short = log1p(exp(D-4*D/L*(2*log(D))))
        middle = log1p(exp(D-4*D/L*(L/(1+short))))
        long = log1p(exp(-D))
        assert middle > .8*short and long < .001
        print("D, short / middle / half-period log heats", D,
              *("%.8g" % a for a in (short, middle, long)))
