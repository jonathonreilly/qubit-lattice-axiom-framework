"""CR141. Exact finite tests of Fourier selection, growth and the signed score."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import factorial

if not __debug__:
    raise RuntimeError("enable assertions")

bits = list(product(range(2), repeat=3))
zero = bits[0]
edges = list(combinations(range(4), 2))
graphs = list(product(range(2), repeat=6))


def sign(z):
    return (-1) ** (z[0]*z[5] + z[1]*z[4] + z[2]*z[3])


def reading(z, i):
    other = [j for j in range(4) if i != j]
    ends = dict(zip(edges, z))
    e = tuple(ends[tuple(sorted([i, j]))] for j in other)
    b = tuple(ends[tuple(k for k in other if k != j)] for j in other)
    return b, e


def char(q, e):
    return (-1) ** sum(x*y for x, y in zip(q, e))


def transform(weight, i):
    field = {reading(z, i): weight[z] for z in graphs}
    assert len(field) == 64
    return {(b, q): sum(char(q, e)*field[b, e] for e in bits)*Q(1, 8)
            for b in bits for q in bits}


s = {z: sign(z) for z in graphs}
for i in range(4):
    assert transform(s, i) == {(b, q): int(q == b) for b in bits for q in bits}
assert sum(s.values()) == 8
# A single flipped coefficient violates crossed positivity.
wrong = dict(s)
wrong[graphs[-1]] *= -1
assert min(transform(wrong, 1).values()) < 0
# Omitting all magnetic sectors keeps only a quarter of the crossed top.
plain = {z: int(reading(z, 0)[0] == zero) for z in graphs}
assert all(transform(plain, i)[zero, zero] == Q(1, 4) for i in (1, 2, 3))

# Propagate the equality cases of character positivity, without the sign table.
forced = {z: 1 for z in graphs if any(reading(z, i)[0] == zero for i in range(4))}
while True:
    n = len(forced)
    for i in range(4):
        for b in bits:
            group = {e: z for z in graphs for bb, e in [reading(z, i)] if bb == b}
            if forced.get(group[zero]) != 1:
                continue
            allowed = [q for q in bits if not (i == 0 and sum(b) == 1 and q == zero)
                       and all(z not in forced or char(q, e) == forced[z]
                               for e, z in group.items())]
            assert allowed
            for e, z in group.items():
                values = {char(q, e) for q in allowed}
                if len(values) == 1:
                    forced[z] = values.pop()
    if len(forced) == n:
        break
assert forced == s

for r in (Q(1, 100), Q(1, 2), Q(999, 1000)):
    tables = [{z: 1 if sign(z) == 1 else r for z in graphs},
              {z: r if any(z) else 8-7*r for z in graphs}]
    for j, raw in enumerate(tables):
        D = sum(raw[z]*s[z] for z in graphs)/8
        assert D == (1 if j else 1+7*(1-r)/2)
        for i in range(4):
            w = transform(raw, i)
            assert min(w.values()) >= 0 and w[zero, zero] == 1
            assert all(w[zero, q] == (1-r if j else 0) for q in bits[1:])
            assert D == sum(w[b, b] for b in bits)
            assert all(w[b, zero] <= 1 for b in bits)
            assert D*8 >= sum(w[b, zero] for b in bits)
            for k, a, b in product(range(3), range(2), bits):
                u = tuple(c if l == k else 0 for l, c in enumerate(b))
                assert sum(w[b, q] - w[u, q] for q in bits if q[k] == a) <= 0


def expupper(x):
    assert 0 <= x < 8
    return sum(x**j/factorial(j) for j in range(36)) + x**36/factorial(36)/(1-x/37)


rows = [(64, 50, '.022', '1.25', '3.795', '.055', '.962'),
        (1024, 44, '.023', '1.241', '3.767', '.012', '.957'),
        (64, 625, '.002', '1.045', '3.14', '3.24', '.997')]
for M, n, *columns in rows:
    D0, C, K, rate, purity = map(Q, columns)
    d = Q(1, n)
    assert D0**(3*M//4-1) <= ((C-1)*(1-D0/2)/4)**M
    # Alternating bounds for log(1+x).
    assert (1+C/M)**3 * (d-d*d/2+d**3/3) < D0-D0**2/2
    assert 3*C/(1-D0/2) <= K
    assert expupper(rate+K*(1+Q(1, M))) < n
    assert purity > (1+d*d)/(1+d)**2 > Q(1, 2)
    assert 21*n > expupper(Q(44, 7))  # pi < 22/7
    for U in (0, 2):
        assert abs(d-(1+d)**2*(1-U)/2) <= 1
assert 54/(1-Q(1, 16)) < 58
# A single occupation at exactly 2*pi/M can pass the relaxed bounds.
assert sum(Q(6)**k/factorial(k) for k in range(6)) > 50


def trial(height, a, loss):
    # A strictly positive half-time kernel. The rare stationary weight is
    # 1/(1+height**2), independent of the second eigenvalue a.
    x = (1, height)
    K = [[a*int(i == j) + (1-a)*x[i]*x[j]/(1+height**2)
          for j in range(2)] for i in range(2)]
    Y = sum(v*v for row in K for v in row)
    direct = swap = wrong = Q(0)
    for i, j, k, l in product(range(2), repeat=4):
        L = K[i][j]*K[k][l]
        V = K[i][l]*K[k][j]
        direct += K[i][j]*K[j][k]*K[k][l]*K[l][i]
        swap += 2*L**2*V/(L+V)
        wrong += 2*L**2*V**2/(L**2+V**2)
    assert wrong < swap == direct == 1+a**4
    assert Y == 1+a*a
    # Synthetic label law only, with the endpoint pair law used on b=0.
    raw = {z: Y*(1-loss*int(s[z] == -1)) for z in graphs}
    plain_value = sum(raw[z] for z in graphs if reading(z, 0)[0] == zero)/8
    signed_value = sum(s[z]*raw[z] for z in graphs)/8
    assert plain_value == Y and signed_value == Y*(1+7*loss/2)
    d = Q(1, 50)
    base = (1+d)*Y - (1+d)**2*(Y-swap/Y)/2
    score = base - signed_value
    if score >= 0:
        assert signed_value <= 1+d
    return score, base-Y, signed_value


for height in [1, 10**16]:
    assert trial(height, Q(1, 20), Q(1, 1000))[0] > 0
    assert trial(height, Q(9999, 10000), Q(0))[0] < 0
    score, erased, D = trial(height, Q(1, 20), Q(1, 100))
    assert score < 0 < erased and D > Q(51, 50)
print("CR141: crossed characters, rigidity, pressure, thresholds, rare and adverse controls passed")
