"""Exact finite self-tests for MC105, Python 3 standard library."""
from fractions import Fraction as Q
from itertools import product
from math import factorial


def plus(a, b):
    return tuple(x + y for x, y in zip(a, b))


def mul(k, a):
    return tuple(k * x for x in a)


def minus(a, b):
    return plus(a, mul(-1, b))


def rotate(g, a):
    for _ in range(g % 4):
        a = (-a[1], a[0])
    return a


def martingale():
    # Reversible chain with symmetric integer edge weights. Quarter turns
    # are rotations in a two-plane of the open color. The edge connection
    # has nonzero holonomy on 0->1->2->0.
    def weight(x, y):
        return 4 + 3 * (x == y) + x + y

    def rot(x, y):
        return (1 if x < y else -int(y < x))

    def current(x, y):
        if x == y:
            return (0, 0)
        if x < y:
            return (1 + 2 * x, 2 + y)
        return mul(-1, rotate(rot(x, y), current(y, x)))

    zero = (0, 0)
    sites = range(3)
    d = {}
    for x in sites:
        acc = zero
        for y in sites:
            acc = plus(acc, mul(weight(x, y), current(x, y)))
        d[x] = mul(Q(1, sum(weight(x, y) for y in sites)), acc)
    for y in sites:
        rev = zero
        for x in sites:
            term = plus(rotate(-rot(x, y), current(x, y)), d[y])
            rev = plus(rev, mul(weight(x, y), term))
        assert rev == zero
    q = (3, 2, -1, 5)
    count = wrong_sign = 0
    for seq in product(sites, repeat=len(q)+1):
        p = [0]
        for x, y in zip(seq, seq[1:]):
            p.append(p[-1]+rot(x, y))
        f = b = total = zero
        for i, (x, y) in enumerate(zip(seq, seq[1:])):
            j = current(x, y)
            f = plus(f, mul(q[i], rotate(p[i], minus(j, d[x]))))
            rev = plus(rotate(-rot(x, y), j), d[y])
            b = plus(b, mul(q[i], rotate(p[i+1]-p[-1], rev)))
            total = plus(total, mul(q[i], rotate(p[i], j)))
        drift = zero
        for i, x in enumerate(seq):
            coeff = (0, *q)[i] - (*q, 0)[i]
            drift = plus(drift, mul(coeff, rotate(p[i], d[x])))
        assert plus(f, rotate(p[-1], b)) == plus(mul(2, total), drift)
        wrong_sign += plus(f, rotate(p[-1], b)) != minus(mul(2, total), drift)
        count += 1
    assert wrong_sign > 0
    return count, wrong_sign


def grid():
    # All ends in one four-dimensional dyadic tree.
    def path(z):
        x = [0]*4
        out = [tuple(x)]
        for bit in (8, 4, 2, 1):
            for a in range(4):
                if z[a] & bit:
                    for _ in range(bit):
                        x[a] += 1
                        out.append(tuple(x))
        return tuple(out)

    parents = {}
    count = 0
    for z in product(range(16), repeat=4):
        walk = path(z)
        assert walk[-1] == z
        for x, y in zip(walk, walk[1:]):
            assert parents.setdefault(y, x) == x
        count += 1
    assert len(parents) == count-1
    return count


def labels():
    # Enumerate admissible local multiplicities rather than demand that
    # different labels always have distinct centers. The dyadic shell
    # volume exponent in dimension four is 4.
    for k in range(1, 81):
        for nk, nb in product(range(3), range(min(2, k-1)+1)):
            if nk+nb > 2:
                continue
            h = 3*nk + 2*nb
            exponent = 2*k+4 - max(h, 4)
            assert exponent >= 2*(k-1)
            if nk+nb <= 1:
                assert exponent >= 2*k
        for nk, nb in product(range(2), range(min(2,k)+1)):
            if nk+nb > 2:
                continue
            h = 6*nk + 4*nb
            exponent = Q(4*k+6 - max(h,4), 2)
            assert exponent >= 2*(k-1)
            if nk+nb <= 1:
                assert exponent >= 2*k
        # lambda exponents at m = lambda^(1/2), ignoring logarithms.
        if k >= 3:
            assert (k+1) + 1-k - (k-1) == 3-k <= 0
        assert (k+2) - k + 2-max(4,k) <= 0
    # At the lowest omitted derivative, loss of the three-color
    # cancellation leaves a positive exponent.
    assert 3 - 1 - 1 == 1
    return 80


def real_quaternion(a, b):
    t, x, y, z = a
    s, u, v, w = b
    return (t*s-x*u-y*v-z*w, t*u+x*s+y*w-z*v,
            t*v+y*s+z*u-x*w, t*w+z*s+x*v-y*u)


def color():
    e = [(0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]
    nonzero = 0
    for a, b, c in product(e, repeat=3):
        ab, ba = real_quaternion(a,b), real_quaternion(b,a)
        triple = real_quaternion(ab,c)[0]
        assert real_quaternion(minus(ab,ba),c)[0] == 2*triple
        assert (triple == 0) == (len({a,b,c}) < 3)
        nonzero += bool(triple)
    return nonzero



def words():
    # Compute every oriented area in two ways. Each adjacent swap of
    # different axes is an oriented plaquette, even across inverse links.
    from itertools import permutations

    axes = tuple((j, k) for j in range(1, 5) for k in range(j+1, 5))
    count = 0
    for walk in permutations((1, -1, 2, -2, 3, -3, 4, -4)):
        area = dict.fromkeys(axes, 0)
        location = [0]*5
        for step in walk:
            sign = 1 if step > 0 else -1
            k = abs(step)
            for j in range(1, k):
                area[j,k] += sign*location[j]
            location[k] += sign
        assert not any(location)
        swaps = dict.fromkeys(axes, 0)
        w = list(walk)
        for last in range(7, 0, -1):
            for i in range(last):
                a, b = w[i], w[i+1]
                if abs(a) > abs(b):
                    swaps[abs(b), abs(a)] -= 1 if a*b > 0 else -1
                    w[i], w[i+1] = b, a
        assert all(w[i]+w[i+1] == 0 for i in range(0, 8, 2))
        assert area == swaps
        count += 1
    return count


if __name__ == "__main__":
    print("reversible paths, failed reversed drift", *martingale())
    print("tree endpoints", grid())
    print("maximum derivative order", labels())
    print("nonzero imaginary triples", color())
    print("oriented walks", words())
    assert 3 * 6 * Q(2,4) == 9
    assert factorial(7) == 5040
