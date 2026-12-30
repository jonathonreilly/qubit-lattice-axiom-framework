"""Exact finite overlap controls. No Wilson quadrature or physical extrapolation."""
from fractions import Fraction as F


def matrix(n, value):
    return [[F(value(i, j)) for j in range(n)] for i in range(n)]


def multiply(a, b):
    col = list(zip(*b))
    return [[sum(x*y for x, y in zip(row, v)) for v in col] for row in a]


def trace(a):
    return sum(row[i] for i, row in enumerate(a))


def resolvent(a):
    # Gauss-Jordan on [I-A | I] computes a finite centered resolvent.
    n = len(a)
    m = [[F(i == j)-x for j, x in enumerate(row)] +
         [F(i == j) for j in range(n)] for i, row in enumerate(a)]
    for i in range(n):
        assert m[i][i]
        m[i] = [x/m[i][i] for x in m[i]]
        for j in range(n):
            if j != i:
                m[j] = [x-m[j][i]*y for x, y in zip(m[j], m[i])]
    return [row[n:] for row in m]


def psd(a):
    # Schur complements, testing the full null row at any zero pivot.
    while a:
        assert a == [list(v) for v in zip(*a)]
        s = a[0][0]
        if s < 0 or (s == 0 and any(a[0])):
            return False
        a = [[x - (row[0]*y/s if s else 0) for x, y in zip(row[1:], a[0][1:])]
             for row in a[1:]]
    return True


def laplacian(pi, j):
    return matrix(len(pi), lambda x,y:
                  pi[x]*((sum(p*v for p,v in zip(pi,j[x])) if x == y else 0)
                         - pi[y]*j[x][y]))


def difference(a,b):
    return matrix(len(a), lambda i,j: a[i][j]-b[i][j])


def evaluate(pi,k):
    n = len(pi)
    assert sum(pi) == 1 and min(pi) > 0 and psd(k)
    p = matrix(n, lambda x,y: pi[y]*k[x][y])
    assert all(sum(row) == 1 and min(row) > 0 for row in p)
    r = matrix(n, lambda x,y: p[x][y]-pi[y])
    r2 = multiply(r,r)
    k2 = multiply(p,k)
    h = matrix(n, lambda x,y: 1-sum(abs(u-v) for u,v in zip(p[x],p[y]))/2)
    assert psd(difference(laplacian(pi,k2),laplacian(pi,h)))
    s, s2 = trace(r), trace(r2)
    g = trace(resolvent(r))-n
    u = trace(multiply(resolvent(r2),r))
    v = trace(multiply(r2,r))

    def cost(j,w):
        assert sum(a*b for a,b in zip(pi,w)) == 1
        return sum(pi[x]*pi[y]*((k[x][x]-1)*w[y]**2+(k[y][y]-1)*w[x]**2
                   -2*(k[x][y]-1)*w[x]*w[y])/j[x][y]
                   for x in range(n) for y in range(x))

    for w in [[F(1)]*n, [F(1)+(-1)**i*F(2) for i in range(n)]]:
        # Recenter to allow arbitrary nonuniform masses and signed weights.
        shift = sum(a*b for a,b in zip(pi,w))-1
        w = [v0-shift for v0 in w]
        c = cost(h,w)
        assert u <= min(c,cost(k2,w)) and g <= 2*c-s*s/(s+s2)
        assert 4*v <= c
    return cost(h,[F(1)]*n), k2, h, u


def ring(p):
    # Assemble the off-diagonal stationary flows first. Enforce row masses
    # by placing the unused mass on the diagonal, independently of a and b.
    d = F(1,8)-p
    pi = [d]*8 + [p]*8
    f = matrix(16,lambda i,j: 0)
    for i in range(8):
        for t in (1,2,3):
            j = (i+t)%8
            f[i][j] = f[j][i] = d*d*(p if t == 3 else F(1,2))
        j = (i+3)%8
        f[8+i][j] = f[j][8+i] = d*p*p
        j = (i+4)%8
        f[8+i][j] = f[j][8+i] = p-64*p*p-d*p*p
    for i,row in enumerate(f):
        row[i] = pi[i]-sum(row)
    k = matrix(16,lambda i,j: (1-p*p)*f[i][j]/(pi[i]*pi[j])+p*p)
    c,k2,h,_ = evaluate(pi,k)
    assert c <= 64*(20+160+64)
    for i in range(8):
        assert k[8+i][i] == p*p and k2[8+i][i] <= 3*p*p
        assert h[8+i][i] > p/10
        assert k[8+i][8+i]-1 > 3 and k[i][i]-1 > 3
    return c


def sign(p,r):
    pi = [p,1-p]
    k = matrix(2, lambda i,j: 1-r+(r/pi[i] if i == j else 0))
    c,_,_,u = evaluate(pi,k)
    assert c == r/(1-r) and u == r/(1-r*r)
    return c,u


for j in (10,14,20):
    p = F(1,2**j)
    c = ring(p)
    direct_lower = 2*(F(1,8)-p)/(3*p)
    if j == 20:
        assert c < direct_lower
    print(f'p = {p}, overlap cost {float(c):.6g}, direct/product lower {float(direct_lower):.6g}')
    assert sign(p,1-p)[0] > 1/(2*p)
    assert sign(p,F(1,5))[0] < F(3,8)  # q=2 threshold from (3)
    assert sign(p,F(1,2))[0] > F(3,8)
c,u = sign(F(1,2),F(1,1024))
assert u > F(999,1000)*c  # A smaller leading constant fails.

# Substituting E_K for E_{K^2} in the comparison fails on a lazy path.
pi = [F(1,3)]*3
k = [[F(9,4),F(3,4),F(0)],[F(3,4),F(3,2),F(3,4)],[F(0),F(3,4),F(9,4)]]
k = matrix(3,lambda i,j: F(99,100)*k[i][j]+F(1,100))
c,_,h,_ = evaluate(pi,k)
assert c == F(30195,10403)
assert c < trace(resolvent(difference(matrix(3,lambda i,j: k[i][j]/3),
                                     matrix(3,lambda i,j: pi[j]))))-3 == F(99594,31003)
assert not psd(difference(laplacian(pi,k),laplacian(pi,h)))
print('Exact overlap, resolvent and heat comparisons, rare and gapped signs, and two failed perturbations')
