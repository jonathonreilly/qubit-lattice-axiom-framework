"""Exact finite checks for CE43. No Wilson continuum simulation."""
from fractions import Fraction as F
from math import exp, log

# Treat a transfer on a uniform three-state space exactly.
def mul(a, b):
    return [[sum(x*y for x, y in zip(row, col))
             for col in zip(*b)] for row in a]

def tr(a):
    return sum(a[i][i] for i in range(len(a)))

def trans(a):
    return list(map(list, zip(*a)))

def power(a, n):
    r = [[F(i == j) for j in range(len(a))] for i in range(len(a))]
    while n:
        if n % 2:
            r = mul(a, r)
        a = mul(a, a)
        n //= 2
    return r

def signed(a, b, sign):
    return [[(x+sign*y)/2 for x, y in zip(r, s)] for r, s in zip(a, b)]

P = [[F(x, 12) for x in row] for row in ((9, 2, 1), (2, 7, 3), (1, 3, 8))]
mark = [[F(x, 5) for x in row] for row in ((4, -5, -1), (2, 0, 4), (-5, 1, -2))]
K = [[x*y for x, y in zip(r, s)] for r, s in zip(P, mark)]
n, h, d = 96, 2, 1
ell = 9
z = tr(power(P, n))
V = mul(power(P, ell), K)
hs = mul(V, power(P, n//2-d-ell))
sq = tr(mul(hs, trans(hs)))
raw = tr(mul(mul(mul(trans(K), power(P, 2*ell)), K), power(P, n-2*d-2*ell)))
vnorm = sum(sum(row)**2 for row in V)/3
assert raw == sq and vnorm <= sq
# In (2) itself an exact, saturated vacuum test uses a rank-one observable.
J = [[F(1, 3) for _ in row] for row in P]
K0 = [[x/4 for x in row] for row in J]
assert all(x <= y for r, s in zip(K0, P) for x, y in zip(r, s))
assert tr(mul(K0, trans(K0))) / z < F(1, 16)
print("HS identity and Perron price, including rank-one negative control: exact")

def corr(B, j):
    if not j:
        return tr(mul([[x*x/y for x, y in zip(r, s)] for r, s in zip(B, P)],
                      power(P, n-d))) / z
    return tr(mul(mul(mul(B, power(P, h*j-d)), B), power(P, n-h*j-d))) / z

odd = signed(K, trans(K), -1)
even = signed(K, trans(K), 1)
o = [corr(odd, j) for j in range(3)]
assert o[1] < o[2] < 0 < o[0]
assert 3*o[0]-4*o[1]+o[2] >= 3*o[0]
weights = (4096, -1344, 84, -1)
lags = (1, 2, 4, 8)
def moment(w, a):
    return sum(c*(j**a-(2*j)**a) for j, c in zip(lags, w))
assert all(not moment(weights, p) for p in (0, 2, 4, 6))
assert moment(weights, 8) and moment(weights[:-1], 2)
D = [corr(even, j)-corr(even, 2*j) for j in lags]
assert all(0 <= b <= 2*a for a, b in zip(D, D[1:]))
assert sum(a*b for a, b in zip(weights, D)) >= 1400*D[0] > 0
print("odd sign, 4th and 8th cancellations and deletion control: exact")
# Symmetrizing an odd insertion as if it were even gives a false sign.
assert corr(odd, 1) - corr(odd, 2) < 0
for m in (16, 32, 64, 128):
    S = [sum(F((2*j+1)**3-(2*j-1)**3, (1+j)**p)
             for j in range(1, m+1)) for p in (2, 4)]
    assert S[0] < 26*m and S[1] < 52
print("shell exponents 2 and 4: exact")
for b in (1., 1e-4):
    for L in (512, 8192, 131072):
        x = b/L
        rhs = (1+exp(-L*x/2))**2 * (x*x+(1+log(L))**3/L**2)
        print(f"bare b={b:g}, L={L}, scaled required constant {min(1,L*x)**2 / rhs:.6g}")
for L in (512, 8192, 131072):
    x = L**-2
    assert min(1,L*x)**2 <= (1+log(L))**3/L**2
print("bare L^-2 level survives order test")
