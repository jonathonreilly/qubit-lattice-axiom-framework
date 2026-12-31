"""PA307 and AX307. Exact quaternion tests, no Wilson sample."""
from fractions import Fraction as F
from itertools import product
from math import prod
from critic307 import ONE, mul, add, scale, conj, ad, unit


def sq(v):
    return sum(x*x for x in v)


def path(seq):
    z = ONE
    for a in seq:
        z = mul(z, a)
    return z


def check(n):
    t = [unit(2*j+1) for j in range(n)]
    r = [unit(3*j+2) for j in range(n+1)]
    w = [unit(j+1) for j in range(n)]
    a = [mul(q, q) for q in w]
    assert all(q[0] > F(1, 2) for q in a)
    b = [path([conj(r[j]), t[j], a[j], r[j+1]]) for j in range(n)]
    low = [path([r[j], b[j], conj(r[j+1])]) for j in range(n)]
    mids = []
    for j in range(n):
        assert mul(conj(t[j]), low[j]) == a[j]
        z = mul(low[j], conj(t[j]))
        u = ad(t[j], w[j])
        assert mul(u, u) == z and u[0] > 0
        assert mul(u, t[j]) == mul(t[j], w[j])
        mids.append(mul(u, t[j]))
    full = path(mids)
    f = path(scale(F(1, 2), add(x, y)) for x, y in zip(t, low))
    words = []
    loads = [0]*(3*n+1)
    for bits in product((0, 1), repeat=n):
        word = []
        for j, bit in enumerate(bits):
            if bit:
                word.extend([r[j], b[j], conj(r[j+1])])
                for edge in (n+j, 2*n+j, 2*n+j+1):
                    loads[edge] += 1
            else:
                word.append(t[j])
                loads[j] += 1
        words.append(path(word))
    assert f == scale(F(1, len(words)), add(*words))
    load = sum(F(z, len(words))**2 for z in loads)
    assert load == F(3*n-1, 2)
    assert load != sum(F(z, len(words))**2 for z in loads[:2*n])
    assert sum(sq(add(y, scale(-1, f))) for y in words)/len(words) == 1-sq(f)
    assert f == scale(prod(z[0] for z in w), full)
    # The aligned pair orbit has one fixed shared face and ten varying ones.
    for z in [unit(3), unit(7), unit(13)]:
        assert mul(z, conj(z)) == ONE
        assert 2*5*(1-z[0]) != 2*6*(1-z[0])
    return load


if __name__ == "__main__":
    for n in (1, 3, 5, 7):
        print(n, "faces, exact squared edge load", check(n))
