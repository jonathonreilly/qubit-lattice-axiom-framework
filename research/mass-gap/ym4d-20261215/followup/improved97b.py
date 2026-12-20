"""Finite exact controls for period-sharp. No Wilson quadrature or constants."""
from fractions import Fraction as F
from itertools import product

def inverse(A):
    n = len(A)
    rows = [row + [F(i == j) for j in range(n)] for i,row in enumerate(A)]
    for i in range(n):
        h = rows[i][i]
        assert h > 0
        rows[i] = [x / h for x in rows[i]]
        for j in range(n):
            if j == i:
                continue
            b = rows[j][i]
            rows[j] = [x-b*y for x,y in zip(rows[j],rows[i])]
    return [row[n:] for row in rows]

count = 0
for K in range(1, 15):
    for s in map(F, ('0','1/10','1/3','1','3/2','4')):
        w = [F(1)]*(K-1)+[F(1,2)]
        Q = [[F(-1) if abs(i-j) == 1 else
              (F(2-(i==K-1))+s*s*w[i] if i==j else F(0))
              for i in range(K)] for j in range(K)]
        G = inverse(Q)
        for l in range(K):
            col = [row[l] for row in G]
            assert min(col) >= 0 and max(col) <= K
            assert max(s*x for x in col) <= 2
            if not s:
                assert col == [1+min(i,l) for i in range(K)]
            D = [b-a for a,b in zip([0]+col,col)] + [0]
            assert all(abs(x) <= 1 for x in D)
            assert all(D[i]-D[i+1]+s*s*w[i]*col[i] == (i==l)
                       for i in range(K))
            count += 1
            if s and K > 1:
                # Giving the last spatial row full weight changes the inverse.
                assert D[K-1]+s*s*col[-1] != (K-1==l)
print('Mixed covariance columns checked',count,'full-terminal perturbation rejected')

# CB66 rotation algebra at total degree three. ±1 has the first three moments
# of a standard Gaussian. y is centered but asymmetric, E[y^3] = 2.
# Rows of the rotation scaled by sqrt(3) have columns
# (1,1,1), (sqrt(3/2), -sqrt(3/2), 0), (1,1,-2)/sqrt(2).
# Averaging over the first noise turns the first two factors into
# (y+g3/sqrt(2))^2 - 3/2. Averaging the final product over g3
# gives y^3 - 3y. Repeat after centering and with a deliberate offset.
Y = [-1,-1,2]
for offset in [0,1]:
    ys = [F(y+offset) for y in Y]
    cubic = sum(y**3 for y in ys)
    rotated = sum(y**3-3*y for y in ys)
    assert (cubic == rotated) == (offset == 0)
    mixed = sum((y+g)*(y-g)/2 for y,g in product(ys,[-1,1]))
    assert sum(y*y for y in ys) == mixed + len(ys)
    assert sum(y*y for y in ys) != mixed
print('Centered three-copy and mixed two-copy identities checked. Shift and omitted contraction detected.')

# Exact balance for integer t = beta/J, independently of the analytic
# choice of the logarithm. Check the floor losses and reject oversized K.
for k in range(2,100):
    for t in (k**3,k**3+1,(k+1)**3-1):
        assert k**3 <= t < 8*k**3
        assert F(k**3,t) <= 1 and F(t,k**3) <= 8
        assert F((k+1)**3,t) > 1
print('Cubic scale and both floor losses checked.')
# Free covariance, degree count and gauge-accounting checks for sections 8 and 9.
# Symbol on a four-torus in three spatial axes, using real integer pairs for i.
def curl_rank(ps):
    # Complexified cross product. Integer real and imaginary parts of exp(ip)-1.
    roots = (0j, -1+1j, -2+0j, -1-1j)
    a,b,c = (roots[h] for h in ps)
    C = ((0,-c,b),(c,0,-a),(-b,a,0))
    assert all(sum(t*u for t,u in zip(row,(a,b,c))) == 0 for row in C)
    if any(abs(z) for z in (a,b,c)):
        assert any(C[i][j]*C[j][i] != 0 for i,j in product(range(3), repeat=2))
        return 2
    assert not any(any(row) for row in C)
    return 0

d = 3*sum(3-curl_rank(ps) for ps in product(range(4),repeat=3))
assert d == 3*(4**3+2) and d != 3*4**3
for V in [4**3, 8**3, 11**3, 10**9]:
    N = 3*V
    d0 = 3*(V+2)
    # Powers of b_beta and length k after Dirichlet restriction and end rotation.
    cap = (-N+V, -F(d0,2)+F(3*V,2))
    assert cap == (-2*V,-3)
    assert cap[0]+N-V+1 == 1 and -N+N-V+1 == 1-V
    assert V-1+N-2*N == cap[0]-1
    assert -F(d0,2) < -V
print('Free curl nullity',d,'on the side-four symbol. Omitted gauge caps leave an extensive power.')

for k in range(2,15):
    for lam in (F(0),F(1,64),F(1,3),F(1),F(4),F(12)):
        diag = [2+lam]*(k-1)+[1+lam/2]
        det = [F(1), diag[0]]
        for x in diag[1:]:
            det.append(x*det[-1]-det[-2])
        # Cofactor quotient versus independent matrix inversion.
        Q = [[F(-1) if abs(i-j)==1 else (diag[i] if i==j else F(0))
              for j in range(k)] for i in range(k)]
        z = inverse(Q)[-1][-1]
        assert z == det[-2]/det[-1] and z >= F(1,7)
        assert (z==k if not lam else lam*z <= 2)
print('Free/Dirichlet cofactor and terminal covariance agree, including zero modes.')

for k in range(1,36):
    for r in (F(1,100), F(1,7), F(3,10), F(4,5), F(1)):
        a = [max(F(0),1-F(j,k)/r) for j in range(k+1)]
        delta = [x-y for x,y in zip(a,a[1:])]
        assert sum(delta)==1 and min(delta)>=0
        assert sum(t*t for t in delta) <= 1/(k*r)
        assert sum(t>0 for t in a[1:]) <= k*r
        if k*r < 1:
            assert sum(t>0 for t in a) > k*r
print('Variable-duration cost checked. Including time zero in the positive-time count fails.')
