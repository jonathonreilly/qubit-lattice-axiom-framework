"""PB36 finite coefficient and projection diagnostics. Pure Python."""
from math import cos, pi, sin, sqrt, tan


def sine_counts():
    cases = defects = 0
    for s in range(3, 98):
        a = pi / (s+1)
        row = [sin((i+1)*a) for i in range(s)]
        norm = sum(t*t for t in row)
        assert abs(sum(row) - 1/tan(a/2)) < 1e-12
        for d in range(s+1):
            kept = sum(row[:s-d])/sum(row)
            corr = sum(x*y for x, y in zip(row, row[d:]))/norm
            formula = (1-d/(s+1))*cos(d*a) + sin(d*a)/(tan(a)*(s+1))
            assert abs(formula-corr) < 1e-12
            assert kept + 1e-12 >= corr
            # A flat instead of sine-weighted row in the exterior cost fails.
            defects += (s-d)/s + 1e-12 < corr
            cases += 1
    assert defects
    print("shift comparisons", cases, "flat-row defects", defects)


def cofaces():
    x = (0, 0, 0, 0)
    unit = [tuple(int(i == j) for i in range(4)) for j in range(4)]

    def add(a, b):
        return tuple(u+v for u, v in zip(a, b))

    partners = set()
    for j in range(1, 4):
        for base in (x, tuple(-v for v in unit[j])):
            square = {(base, 0), (base, j), (add(base, unit[j]), 0),
                      (add(base, unit[0]), j)}
            partners.update(square - {(x, 0)})
    counts = [sum(sum(map(abs, site)) == k for site, _ in partners)
              for k in range(3)]
    assert counts == [3, 12, 3]
    print("cofacial counts by base distance", counts)


def product_test():
    # Product fair-sign heat bath, one parity character on three active sites.
    # Each active Q is 1 there. A refresh toggles one sign with probability 1/2.
    ell, n = 11, 29
    a = pi/(ell-1)
    row = [sin(a*i) if 0 < i < ell-1 else 0.0 for i in range(n)]
    sites = (0, 4, 12)
    s1, s2 = sum(row), sum(x*x for x in row)
    squares = exterior_loss = total_w = 0.0
    for z in range(n):
        weights = [row[(i-z) % n] for i in sites]
        total_w += sum(weights)
        squares += sum(weights)**2
        outside = [i for i in sites if (i-z) % n >= ell]
        # Event: refreshed sign at first active exterior site equals +1.
        # Replace Q_i parity(x) by Q_i parity(y), with both signs enumerated.
        if outside:
            change = sum((old-new)**2*(new == 1) for old in (-1, 1)
                         for new in (-1, 1))/4
            exterior_loss += sum(weights)*change
    slack = sum(1-sum(row[(i-z) % n]*row[(j-z) % n] for z in range(n))/s2
                for i in sites for j in sites if i != j)/len(sites)
    assert abs(squares/(s2*len(sites))+slack-len(sites)) < 1e-12
    assert 0 < exterior_loss/total_w <= 2*slack
    print("parity refresh has positive cost covered by commuting terms", True)


if __name__ == "__main__":
    sine_counts()
    cofaces()
    product_test()
    A = (8/pi**2)**4
    kappa = 9*pi**2
    lower = min(256*A, 1e4*(sqrt(.75)-sqrt(.5))**2)-kappa
    bad = (sqrt(sqrt(kappa/(1024*A))) + sqrt(1e-4*kappa))**2
    assert lower > 0 and bad < .75
    print("limiting lower coefficient %.6f, refreshed upper fraction %.6f"
          % (lower, bad))
