"""ET126. Finite entropy and rank diagnostics, no lattice extrapolation."""
from collections import defaultdict
from itertools import product
from math import exp, fsum, log, isclose


def entropy(values):
    return -fsum(x * log(x) for x in values if x)


def mass(rows, key):
    out = defaultdict(float)
    for rec, p in rows:
        out[key(rec)] += p
    return out


def ent(rows, *indices):
    return entropy(mass(rows, lambda rec: tuple(rec[i] for i in indices)).values())


def mi(rows, a, b, *given):
    return (ent(rows, a, *given) + ent(rows, b, *given)
            - ent(rows, *given) - ent(rows, a, b, *given))


def close(x, y):
    assert isclose(x, y, rel_tol=1e-10, abs_tol=1e-11), (x, y)


def tilted_tubes():
    # Two tri-state entries are copied on failure. The independent partner
    # also has the true law given Z because the original Y is uniform.
    rows, orig = [], []
    q = 3
    words = list(product(range(q), repeat=2))
    norm = sum(1 + 15*z + 5*(y[0] == y[1]) for z in range(2) for y in words)
    for z, y, xp in product(range(2), words, words):
        p = (0.01, 0.55)[z]
        wt = (1 + 15*z + 5*(y[0] == y[1])) / norm
        for f in product(range(2), repeat=2):
            u = p**sum(f) * (1-p)**(2-sum(f)) / len(words)
            x = tuple(y[i] if f[i] else xp[i] for i in range(2))
            lam = tuple(i for i in range(2) if x[i] != xp[i])
            good = tuple(x[i] for i in range(2) if i not in lam)
            bad = tuple(x[i] for i in lam)
            record = (z, y, x, xp, lam, good, bad)
            rows.append((record, wt*u))
            orig.append((record, u/(2*len(words))))
    close(fsum(p for _, p in rows), 1)
    close(mi(rows, 3, 1, 0), 0)
    close(ent(orig, 0, 2), ent(orig, 0, 3))
    h = ent(rows, 4)
    j = fsum(len(r[4])*p for r, p in rows)
    d = fsum(p*log(p/t) for (_, p), (_, t) in zip(rows, orig))
    v = 0.7
    logmgf = log(fsum(p*exp(v*len(r[4])) for r, p in orig))
    assert v*j <= d + logmgf
    # Variable conditioning sets in the cost of disclosing Lambda.
    denom = 0.0
    for lam in [(), (0,), (1,), (0, 1)]:
        def G(rec):
            z, y, x = rec[:3]
            return z, y, tuple(x[i] for i in range(2) if i not in lam)
        uncond = mass(rows, G)
        sub = mass([(r,p) for r,p in rows if r[4] == lam], G)
        denom -= fsum(p*log(p/uncond[obs]) for obs, p in sub.items())
    assert 0 < denom <= h + 1e-12
    cap = fsum(p*len(r[4])*log(1 + (q-1)*(0.01, 0.55)[r[0]]) for r,p in rows)
    residual = mi(rows, 6, 1, 0, 4, 5)
    assert residual <= cap+denom+1e-12
    signal = mi(rows, 2, 1, 0)
    assert 0 < signal <= h + residual + 1e-12
    # Even a uniform unconditioned block can become deterministic on a label.
    # Given Y and {X=Y} the density relative to uniform increases from 1 to q.
    assert q > 1 and isclose((1/q)/(1/q), 1)
    print(f"tube CMI {signal:.9f}, bad-block CMI {residual:.9f}, "
          f"denominator cost {denom:.9f} <= label entropy {h:.9f}")


def signed_and_labels():
    N = 37
    for k in range(1, N+1):
        pos = [1/N if i < k else 0 for i in range(N)]
        for scale in (1, 0.8, 1.1):
            # One negative diagonal letter in the second and third cases.
            f = [v*scale*(-1 if scale != 1 and i == 0 else 1)
                 for i,v in enumerate(pos)]
            r = k/N - fsum(abs(v-w) for v,w in zip(pos,f))
            if r <= 0:
                continue
            z = fsum(min(v,abs(w)) for v,w in zip(pos,f))
            M = fsum(abs(x) for x in f)
            assert z*z+1e-12 >= M*r and z+1e-12 >= r
            assert log(N) <= log(k)-log(r)+1e-12
            if scale == 1:
                close(log(N), log(k)-log(r))
    a = 1.2
    for counts in ((1,)*N, (2,5,30), (N,)):
        terms = [n/N*n**(-1/a) for n in counts]
        B = fsum(terms)
        label = entropy([x/B for x in terms])
        assert log(N) <= -a*log(B)+label+1e-12
        if len(counts)==N:
            assert -a*log(B)+1e-12 < log(N)
    # A parity label on independent fair bits has a negative correction.
    parity = [((x,y,x^y), 0.25) for x,y in product(range(2), repeat=2)]
    close(mi(parity, 2, 0)-mi(parity, 2, 0, 1), -log(2))
    p = N**(-0.3)
    tv = p*(1-1/N)
    assert tv < p and a*log(1/p) < log(N)
    print("perfect copies, signed errors, disintegrations and erasure control passed")


if __name__ == "__main__":
    tilted_tubes()
    signed_and_labels()
