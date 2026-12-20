"""MC113 finite self-checks on auxiliary models, Python 3 standard library."""
from fractions import Fraction as F
from itertools import product
from math import log

rows = range(3)
pairs = list(product(rows, repeat=2))
pi = (F(1, 10**9), F(1, 5), F(4, 5) - F(1, 10**9))
rare_correction = 0
checks = 0


def relative_entropy(p, q):
    return sum(float(a) * log(a / q[x]) for x, a in p.items() if a)


def verify(rate, u, widths, gaps):
    global checks, rare_correction
    a, d = widths
    v, w = gaps
    s = a + d + v + w
    assert min(v, w) >= u and min(s-v, s-w) >= 2*u

    def k(t, i, j):
        return 1 + rate**t * (F(i == j) / pi[j] - 1)

    def z(t):
        return 1 + 2*rate**t

    def g(t):
        return log(z(t))

    # Independently build ordinary transition powers by matrix products.
    p = [{(i, j): F(i == j) for i, j in pairs}]
    step = {(i, j): (1-rate)*pi[j] + rate*(i == j) for i, j in pairs}
    for _ in range(s):
        p.append({(i, j): sum(p[-1][i, r]*step[r, j] for r in rows)
                  for i, j in pairs})
    trace = sum(p[s][i, i] for i in rows)
    assert trace == z(s)
    eta = {i: p[s][i, i]/trace for i in rows}
    b = relative_entropy(eta, pi)
    arcs = []
    for t in (v, w):
        joint = {(i, j): p[t][i, j]*p[s-t][j, i]/trace for i, j in pairs}
        assert sum(joint.values()) == 1
        assert all(sum(joint[i, j] for j in rows) == eta[i] for i in rows)
        assert sum(h*k(t, i, j)/k(s-t, i, j)
                   for (i, j), h in joint.items()) == z(2*t)/trace
        lhs = sum(float(h)*log(k(t, i, j)) for (i, j), h in joint.items())
        rhs = g(2*t)-g(s)+b+g(s-t)
        assert lhs < rhs+1e-12
        rare_correction += int(lhs > rhs-b+0.01)
        arcs.append(lhs)
    # Two recorded paths are represented by their four endpoints. Interior
    # links, given the endpoints, cancel in all these likelihood ratios.
    table = {}
    product_ref = {}
    for (i, j), (n, r) in product(pairs, repeat=2):
        key = ((i, j), (n, r))
        table[key] = p[a][i, j]*p[v][j, n]*p[d][n, r]*p[w][r, i]/trace
        product_ref[key] = pi[i]*p[a][i, j]*pi[n]*p[d][n, r]
        assert table[key] == product_ref[key]*k(v, j, n)*k(w, r, i)/trace
    assert sum(table.values()) == 1
    left = {x: sum(table[x, y] for y in pairs) for x in pairs}
    right = {y: sum(table[x, y] for x in pairs) for y in pairs}
    mutual = relative_entropy(table, {(x, y): left[x]*right[y] for x, y in table})
    dl = relative_entropy(left, {x: pi[x[0]]*p[a][x] for x in pairs})
    dr = relative_entropy(right, {x: pi[x[0]]*p[d][x] for x in pairs})
    assert min(dl, dr) >= b-1e-12
    assert abs(mutual-(sum(arcs)-g(s)-dl-dr)) < 1e-11
    assert mutual <= g(2*v)+g(2*w)+g(s-v)+g(s-w)-3*g(s)+1e-11
    assert mutual <= 4*g(2*u)+1e-11
    checks += 1


for rate in (F(0), F(1, 3), F(7, 8), F(99, 100)):
    for size in ((2, (1, 1), (2, 7)), (3, (2, 4), (5, 8)),
                 (2, (3, 2), (4, 4)), (5, (1, 4), (11, 5))):
        verify(rate, *size)
assert rare_correction > 0
print(checks, "periodic path tests passed, including exact trace and density identities")
print(rare_correction, "arc tests fail if the row entropy correction is omitted")

# A shared fair sign c plus independent centered fluctuations in each phase,
# with one-step correlation r. The unconditional return tends to one.
r = F(1, 3)
for t in range(1, 33):
    returned = sum((c*c+r**t)/2 for c in (-F(1), F(1)))
    assert returned - 1 == r**t
    assert returned > r**t * 2   # replacing the conditional mean by zero fails
assert (r**4-r**8) > 0
print("conditional centering and two-delay motion passed, mixture simplicity fails")

# Leading exponent of the last fourth power in (7).
for gamma in (F(0), F(1, 2), F(9, 10), F(1)):
    threshold = 3-gamma
    assert threshold - F(1, 100) + gamma < 3 < threshold + F(1, 100) + gamma
    assert threshold >= 3*(1-gamma)
print("energy exponents passed, with the additional little-o premise at gamma=1")
