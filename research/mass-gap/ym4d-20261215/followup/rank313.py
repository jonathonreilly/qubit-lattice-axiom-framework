"""ER313. Exact finite controls only. Run with python3 rank313.py."""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import prod, factorial


def elementary(values, k):
    return sum(prod(subset) for subset in combinations(values, k))


def newton(moments):
    e = [F(1)]
    for k in range(1, len(moments) + 1):
        e.append(sum((-1) ** (j + 1) * moments[j - 1] * e[k - j]
                     for j in range(1, k + 1)) / k)
    return e[-1]


def determinant(a):
    n = len(a)
    return sum((-1) ** sum(p[i] > p[j] for i in range(n) for j in range(i+1, n))
               * prod(a[i][p[i]] for i in range(n))
               for p in permutations(range(n)))


# Positive matrix with nonconstant thermal diagonal and known spectrum.
basis = [(1, 1, 1, 1), (1, -1, 0, 0), (1, 1, -2, 0), (1, 1, 1, -3)]
a = [F(1), F(1, 3), F(1, 4), F(1, 5)]
D = [[sum(F(7, 3) * z * v[i] * v[j] / sum(x*x for x in v)
          for z, v in zip(a, basis)) for j in range(4)] for i in range(4)]
assert min(map(min, D)) > 0
diag = [D[i][i] for i in range(4)]
assert sum(diag) == F(7, 3) * sum(a)
for k in (2, 3, 4):
    mean = wrong = F(0)
    for rows in product(range(4), repeat=k):
        normalized = determinant([[D[i][j] for j in rows] for i in rows]) / prod(
            diag[i] for i in rows)
        assert 0 <= normalized <= 1
        mean += normalized * prod(diag[i]/sum(diag) for i in rows)
        wrong += normalized / 4**k
    moments = [sum(x**j for x in a) for j in range(1, k+1)]
    assert elementary(a, k) == newton(moments)
    assert mean == factorial(k)*elementary(a, k)/sum(a)**k
    assert mean != wrong  # Uniform sampling instead of the diagonal law.


def purity(w):
    return sum(x*x for x in w) / sum(w)**2


w = [F(1)] + [F(1, 2)] * 3
assert elementary(w, 5) == 0 and elementary(w, 4) > 0
assert newton([sum(x**j for x in w) for j in range(1, 6)]) == 0
assert sum(w) / (1+3*F(1, 2))**2 < F(1, 2)  # sqrt(1/2) >= 1/2
late = [x**4 for x in w]
assert purity(late) > F(1, 2) >= purity(late+late)
assert purity(late+late) == purity(late)/2
# Finite crossed shape. The same unit list describes every orientation.
for sides in product((1, 2, 3), repeat=4):
    target = sum(x**prod(sides) for x in w)
    for i, t in enumerate(sides):
        spectator = prod(sides)//t
        assert target == sum((x**spectator)**t for x in w)
for L in (2, 3, 4):
    full = sum(x**(2*L**4) for x in w)
    half = sum(x**(L**4) for x in w)
    assert 1 <= full <= (half**2/full)**15 <= len(w)**15
# Dust in the half-period bound need not persist at a unit period.
for N in (7, 23, 53):
    y = [F(1)] + [F(1, N)]*N
    assert sum(y) == 2 and sum(z*z for z in y) == 1 + F(1, N)
    for h in (1, 5, N):
        for j in (2, 3, 6):
            assert sum(z**j for z in y[h:]) <= 2 * F(2, h+1)**(j-1)
# Rare state with prescribed survival. Full trace independent of rare mass.
p = F(1, 2**160)
for b in (F(1, 2), 1-p):
    R = [[b*(i == j)+(1-b)*q for j,q in enumerate((1-p,p))] for i in range(2)]
    assert all(sum(row) == 1 for row in R)
    assert (1-p)*R[0][1] == p*R[1][0]
    assert R[0][0]+R[1][1] == 1+b and determinant(R) == b
assert purity([F(1),1-p]) - F(1, 2) < p*p
# Energy log(2)/l on side L=l^2. Exact ratios at multiples of l.
l = 256
assert (1-F(1,l))**l < F(1,2)
assert purity([F(1), F(1,2)**(l//2)]) > F(99,100)
slow = p*p * F(1,2)**4
fast = F(1,2)**(4*l)
assert slow/(slow+fast) > 1-F(1,2)**600
# Shell sum in the massless diagnostic, using sums of h^2 z^h and z^h.
z = F(1, 2**10)
assert 24*z*(1+z)/(1-z)**3+2*z/(1-z) < F(1, 32)
print('ER313 finite determinant, crossed powers, tail, rare and gapless controls passed')
