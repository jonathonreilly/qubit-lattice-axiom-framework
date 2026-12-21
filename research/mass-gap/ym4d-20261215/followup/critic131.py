"""CR131. Exact controls for pressure interpolation, outside Wilson theory."""
from fractions import Fraction as Q
from itertools import combinations
from math import prod


def pressure(kind, *lengths):
    # Synthetic symmetric, separately convex pressures. Zero denotes infinity.
    x = tuple(Q(1, n) if n else Q(0) for n in lengths)
    if kind == "power":
        return sum(t**4 for t in x)
    return sum(prod(z) for z in combinations(x, kind))


def test(kind):
    def f(*ns):
        return pressure(kind, *ns)

    def heat(n, s):
        return n*s**3*(f(n, s, s, s)-f(0, s, s, s))

    def diagonal(q):
        return heat(q//2, q)

    cases = 0
    for s in [4096, 8192, 16384]:
        ds = s**3*f(0, s, s, s)
        assert 0 <= s*ds <= 14*diagonal(s)
        for d in [8, 9, 15, 19]:
            p, used, total, cost = d, set(), Q(0), Q(0)
            while p < s//64:
                n = 2*p
                q = 1 << (n.bit_length()-1)
                assert q not in used
                used.add(q)
                r = Q(n, s)
                a = n*f(n, 0, 0, 0)
                cube = f(q, q, q, q)
                assert q**4*cube <= 15*diagonal(q)
                assert f(n, s, s, s) <= a/n+3*r*cube
                value = Q(p*p, s**3)*(heat(n, s)+3*p*ds)
                # n^4/(4q^4) < 4, hence 3*4*15 = 180.
                bound = p*p*a+Q(180, s)*diagonal(q)+14*Q(p, s)**3*diagonal(s)/s
                assert value <= bound
                total += value-p*p*a
                cost += Q(p, s)**3
                p = min(2*p, s//64)
                cases += 1
            assert cost < 1
            assert total <= Q(180, s)*sum(diagonal(q) for q in used | {s})
    if kind == 3:
        # Density vanishes, but a term of order side survives. Dropping
        # the diagonal from the proposed upper must fail here.
        assert f(16, 0, 0, 0) == 0
        assert heat(16, s) == 3*s and total > 0
    if kind == 4:
        assert all(diagonal(q) == 1 for q in used)
    return cases


def main():
    cases = sum(test(k) for k in [1, 2, 3, 4, "power"])
    # An actual product spectrum with one massive excitation per site
    # and a single hidden two-level factor of arbitrary lifetime.
    from math import log, log1p
    for s in [16, 32, 64]:
        n = s//2
        for r in [Q(1, 2), 1-Q(1, s*s), Q(1)]:
            # Enumerate a site and the global component independently.
            tr = sum(z**n for z in [Q(1), Q(1, 2), r, r/2])
            assert tr == (1+Q(1, 2)**n)*(1+r**n)
            assert 0 < log1p(float(r**n)) <= log(2)
            if r > Q(1, 2):
                assert r**n >= 1-Q(1, 2*s)
    d = 13
    ladder = [d*2**k for k in range(24)]
    assert sum(Q(p*p, (2*p)**3) for p in ladder) == (1-Q(1, 2**24))/(4*d)
    assert sum(Q(p**3, (2*p)**3) for p in ladder) == 3
    print("secant cases", cases, "product checks", 9, "ladder", len(ladder))


if __name__ == "__main__":
    main()
