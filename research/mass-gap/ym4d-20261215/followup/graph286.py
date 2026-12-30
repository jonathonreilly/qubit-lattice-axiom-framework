"""SG286 deterministic finite checks. No Wilson simulation."""
import sympy as s
from fractions import Fraction as F

T = s.diag(1, s.Rational(3, 5), s.Rational(2, 5))
X = s.zeros(6)
X[:3, 3:] = T
X[3:, :3] = T.T
z = s.Matrix([1, 0, 0, 1, 0, 0])/s.sqrt(2)
w = (s.eye(6)-X/2).inv()*s.ones(6, 1)+s.sqrt(3)*z
t = [int(s.ceiling(y**2)) for y in w]
assert sum(t) <= 24*3 and min(w) >= 1 and min(2*w-X*w) >= 0
U = s.zeros(sum(t), 6)
for j, width in enumerate(t):
    for i in range(sum(t[:j]), sum(t[:j+1])):
        U[i, j] = 1/s.sqrt(width)
assert U.T*U == s.eye(6)
A = U*X*U.T
assert max(A*s.ones(sum(t), 1)) <= 2*s.sqrt(2)
assert sum(A) >= 3 and (U.T*A*U-X).is_zero_matrix
# Without square-root normalization the map changes the unit edge's norm.
assert t[0]*t[3] > 1
for n in (5, 12):
    G = s.eye(n)
    for i in range(n):
        G[i, (i+1) % n] = 1
    B = G*G.T
    for k in (4, 6, 8):
        raw = (B**(k//2)).trace()
        assert raw >= n*2**(k//2)
        assert raw == n*s.binomial(k, k//2) > 0  # no simple k-cycles
for k in (16, 32, 64):
    N = k**3
    for sign in (-1, 1):
        logdegree = (2 + sign*F(1, 3))*N/k
        assert N-k*logdegree/2 == -sign*F(N, 6)
    # Many tiny levels can defeat uniform accuracy for the trace.
    assert 2**N > k**(3*k) and F(1, k**(3*k)) < F(1, k**2)
for p in (F(1, 3), F(1, 10**50)):
    for r in (F(1), F(999, 1000), F(1, 2)):
        T00, T11 = 1-p+p*r, p+(1-p)*r
        assert T00+T11 == 1+r
        assert T00*T11 - p*(1-p)*(1-r)**2 == r
print("SG286 split, degree, reversal, multiplicity and rare-state checks passed")
