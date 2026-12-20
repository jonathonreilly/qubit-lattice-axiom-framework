"""Finite controls for GN107 and NP107. Probability Haar on the quaternion group."""
from fractions import Fraction as Q
from itertools import product
from math import isqrt, prod

group = (1, 2, 3, 4, -1, -2, -3, -4)  # 1, i, j, k and their negatives
table = ((1, 2, 3, 4), (2, -1, 4, -3), (3, -4, -1, 2), (4, 3, -2, -1))


def mul(*args):
    a = 1
    for b in args:
        a = table[abs(a)-1][abs(b)-1] * (1 if a*b > 0 else -1)
    return a


def inv(a):
    return a if abs(a) == 1 else -a


# k proportional to 4^(real part). Center it with denominator 41.
f = {a: 8*{1: 16, -1: 1}.get(a, 4)-41 for a in group}
assert sum(f.values()) == 0
conv = [None, f]
for length in range(2, 22):
    prev = conv[-1]
    conv.append({a: sum(prev[g]*f[mul(inv(g), a)] for g in group) for a in group})


def arg(x, y, u, v):
    return mul(x, v, inv(y), inv(u))


def direct(xs, ys, u, v, omitted=None):
    # Numerator in units 1/(8^(l-1)*41^l).
    total = 0
    for middle in product(group, repeat=len(xs)-1):
        h = (u, *middle, v)
        total += prod(41 if i == omitted else f[arg(x, y, h[i], h[i+1])]
                      for i, (x, y) in enumerate(zip(xs, ys)))
    return total


xs, ys = (2, 3, 1), (3, 4, 2)
x, y = mul(*xs), mul(*ys)
distinct = reverse = 0
for u, v in product(group, repeat=2):
    a = direct(xs, ys, u, v)
    assert a == conv[3][arg(x, y, u, v)]
    assert direct(xs, ys, u, v, 1) == 0
    distinct += a != conv[3][arg(x, y, u, u)]
    reverse += a != conv[3][arg(mul(*xs[::-1]), y, u, v)]
assert distinct and reverse
print("three edges, 64 endpoint pairs, missing middle kills all")
print("detected collapsed terminals", distinct, "and reversed spatial order", reverse)


def pinned_loop(x, y):
    # Direct four-side integration at each pin. All proper nonempty subsets
    # vanish by the free leaf rule. Omit the common positive denominator.
    return {u: 8**3*41**4 + direct((1, 1, 1, x), (1, 1, 1, y), u, u)
            for u in group}


loops = {(x, y): pinned_loop(x, y) for x, y in product((1, 2, 3), repeat=2)}
for (x, y), a in loops.items():
    assert all(a[u] == 8**3*41**4 + conv[4][arg(x, y, u, u)] for u in group)


def entry(a, b, length):
    # Masked path between two independently integrated square pins.
    left, right = loops[a[0], b[0]], loops[a[1], b[1]]
    den = 8**(length-1)*41**length
    correction = sum(left[u]*right[v]*conv[length][mul(v, inv(u))]
                     for u, v in product(group, repeat=2))
    if length == 2:
        assert correction == sum(left[u]*right[v]*direct((1, 1), (1, 1), u, v)
                                 for u, v in product(group, repeat=2))
    return sum(left.values())*sum(right.values())*den, correction


def pair(rows, length):
    data = [entry(x, y, length) for x, y in product(rows, repeat=2)]
    return tuple(zip(*data))


rows = ((2, 2), (3, 1))
short = pair(rows, 2)
assert any(short[1]) and short[1][0] and not short[1][3]
print("two squares with two joining edges, exact correction survives")


def mm(a, b):
    return tuple(a[2*i]*b[j] + a[2*i+1]*b[2+j] for i, j in product(range(2), repeat=2))


def tr(a):
    return a[0]+a[3]


def det(a):
    return a[0]*a[3]-a[1]*a[2]


def mobius(values):
    a = list(values)
    for i in range(4):
        for m in range(16):
            if m & (1 << i):
                a[m] -= a[m ^ (1 << i)]
    return a


# Four masks shared between periods. Direct traces against the product
# of local exterior squares. Check the idempotent square term separately.
steps = [pair(cases, 18+i) for i, cases in enumerate(
    (rows, rows[::-1], ((2, 2), (3, 3)), rows))]
assert mm(steps[0][0], steps[1][0]) != mm(steps[1][0], steps[0][0])
dets = [(det(a), det(tuple(x+y for x, y in zip(a, b)))-det(a)) for a, b in steps]
assert any(det(b) for a, b in steps)
ratios, diffs = [], []
for m in range(16):
    word = [tuple(x+((m >> i) & 1)*y for x, y in zip(a, b))
            for i, (a, b) in enumerate(steps)]
    one = (1, 0, 0, 1)
    for a in word:
        one = mm(one, a)
    two = one
    for a in word:
        two = mm(two, a)
    diffs.append(tr(one)**2-tr(two))
    ratios.append(Q(diffs[-1], tr(one)**2))
expected = [2*prod(ab[(m >> i) & 1] for i, ab in enumerate(dets)) for m in range(16)]
assert mobius(diffs) == expected
assert expected[-1] != 2*prod(ab[1]-det(b) for ab, (_, b) in zip(dets, steps))
u = mobius(ratios)
assert u[-1] != 0
assert sum(10**(6*bin(m).count("1"))*abs(b) for m, b in enumerate(u)) < Q("3.125")*Q(".14")**4
print("16 folded masks, noncommuting crossing kernels, fourth difference nonzero")
print("wrong omission of the repeated monomial detected")


# Rational enclosures and the complete constants of the two-square bound.
def root(p, q):
    n = isqrt(p*10**24//q)
    assert n*n*q <= p*10**24 < (n+1)**2*q
    return Q(n, 10**12), Q(n+1, 10**12)


a = Q(3, 4)*root(3, 4)[0]
t = 3*(1-root(3, 5)[0])
b = Q(15, 16)*t*t + Q(9, 16)*(2*root(5, 3)[1]-root(7, 3)[0]-1)
assert max(t/a, b/a**2) < Q("1.09")
eps = Q("1.09")/10**5
assert Q("1.09")*Q(".09")+Q(".09")**2/2+(2*Q("1.09")+eps)*eps < Q(".103")
eta = Q(".878")
assert 1-Q(".001")-Q(".301")*Q(".4") > eta
assert Q(".301")+Q(".091")*Q(".4") < Q(".4")*eta
assert Q(".301")*Q(".4")+Q(".091")*Q(".2") < Q(".2")*eta
assert Q(".103")/eta**2 < Q(".14")
assert Q("3.125")*Q(".14")**4 < Q(1, 2)
assert Q(".14")*(5+2*Q(3**8, 10**6)) < Q(".71")
print("rational intervals, scalar inverse, exterior square, per-step cost < 71/100")
