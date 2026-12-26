"""OS204b. Finite diagnostics in standard Python 3. No Wilson samples."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, factorial, pi, prod

# Mixed seam comparison on noncommuting positive matrices R P R^t <= R R^t,
# with R = ((2,1),(1,1)), P one of two rank-one coordinate projections.
def mul(x, y):
    a, b, c, d = x
    e, f, g, h = y
    return a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h


def trace_product(word):
    a = (1, 0, 0, 1)
    for x in word:
        a = mul(a, x)
    return a[0]+a[3]


p, q = (4, 2, 2, 1), (1, 1, 1, 1)
t = tuple(x+y for x, y in zip(p, q))
assert mul(p, q) != mul(q, p)
n = 6
norms = {x: trace_product([x]*n) for x in (p, q, t)}
for word in product(norms, repeat=n):
    assert abs(trace_product(word))**n <= prod(norms[x] for x in word) <= norms[t]**n


# Exact log expansion on correlated, centered star records. The coefficient
# of fixed total degree j is checked against the moment-cumulant recurrence.
samples = ((1, -2), (2, 1), (-3, 1))


def moment(a, b):
    return F(sum(x**a*y**b for x, y in samples), len(samples))


def cumulants(mom, degree):
    out = [0]
    for j in range(1, degree+1):
        out.append(mom(j)-sum(comb(j-1, i-1)*out[i]*mom(j-i) for i in range(1, j)))
    return out


def matrices(total, rows):
    if rows == 0:
        if total == 0:
            yield ()
        return
    for j in range(2, total-2*(rows-1)+1):
        for i in range(j+1):
            for tail in matrices(total-j, rows-1):
                yield ((i, j-i),) + tail


targets = cumulants(lambda j: F(sum((x+y)**j for x, y in samples), len(samples)), 8)
for j in range(2, 9):
    log_term = F()
    for ell in range(1, j//2+1):
        counts = {}
        for matrix in matrices(j, ell):
            occupied = sum(int(v != 0) for row in matrix for v in row)
            counts[occupied] = counts.get(occupied, 0)+1
            log_term += F((-1)**(ell-1), ell) * prod(
                moment(a, b)/(factorial(a)*factorial(b)) for a, b in matrix)
        for b, number in counts.items():
            assert number <= comb(2*ell, b)*comb(j-1, b-1)
    assert log_term * factorial(j) == targets[j]


# Forest weight equals a maximum tree product with each edge floored
# at 1/M. Test the support sum on a one-dimensional ring.
M = 40


def weight(a, b):
    delta = min((a-b) % M, (b-a) % M)
    return max(F(1, M), F(1, (1+delta)**5))


def tree_weight(vertices):
    active = {vertices[0]}
    result = F(1)
    while len(active) < len(vertices):
        w, v = max((weight(i, j), j) for i in active for j in vertices if j not in active)
        active.add(v)
        result *= w
    return result


for d in (1, 2, 3):
    total = sum(tree_weight(vertices) for vertices in combinations(range(M), d))
    assert total <= M*4**d*(1+sum(weight(0, j) for j in range(1, M)))**(d-1)

# Distinct labels on a single sign. For k=6, the ell=1,2,3 sums
# are 1,-15,30, respectively. Independent signs give zero.
sign = cumulants(lambda j: (j+1) % 2, 42)
assert sign[6] == 1-15+30
for k in (10, 18, 26, 42):
    ratio = sign[k] / (2*factorial(k-1)*(2/pi)**k)
    assert 1-1e-12 < ratio < 1+2e-5
print('OS204b finite checks passed. Sign cumulant at order 42:', sign[42])
