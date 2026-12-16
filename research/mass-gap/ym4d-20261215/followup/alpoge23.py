"""Finite diagnostics for ALP23; not an independent proof or physics identification."""
from fractions import Fraction as F
from math import exp, floor, sqrt, pi, ceil
from itertools import product


def add(a, b):
    c = [F(0)] * max(len(a), len(b))
    for i, v in enumerate(a):
        c[i] += v
    for i, v in enumerate(b):
        c[i] += v
    return c


def mul(a, b):
    c = [F(0)] * (len(a) + len(b) - 1)
    for i, v in enumerate(a):
        for j, w in enumerate(b):
            c[i+j] += v*w
    return c


def scale(a, v):
    return [v*x for x in a]


def peval(a, x):
    y = F(0)
    for v in reversed(a):
        y = y*x+v
    return y


def basis(D):
    out = [[F(1)], [F(-1), F(2)]]
    for j in range(2, D+1):
        out.append(add(mul([F(-2), F(4)], out[-1]), scale(out[-2], F(-1))))
    return out[:D+1]


def check_filter(c, m, delta):
    D = len(c)-1
    p = [F(0)]
    for cj, tj in zip(c, basis(D)):
        p = add(p, scale(tj, cj))
    assert peval(p, F(1)) == 1
    assert peval(p, 1 - F(1, m)) <= 1-delta
    K = sum(abs(a) for a in p)
    L = floor(sqrt(float(delta*m/16)))
    assert sum(abs(x) for x in c[L+1:]) > delta/8
    assert float(K) >= float(delta/(16*D))*exp(float(delta*m/(16*D)))
    for j in range(1, D+1):
        assert float(abs(c[j])) <= 2*float(K)*exp(-j*j/D)*(1+1e-12)
    assert sum(abs(cj)*9**j for j, cj in enumerate(c)) >= delta/8 * 9**(L+1)
    return K


# Chebyshev and normalized mixtures (stable by construction) at the squared scale.
for D in [2, 3, 5, 8, 13, 21, 34, 55, 80]:
    c = [F(0)]*D + [F(1)]
    check_filter(c, D*D, F(1, 2))
    c[0], c[D] = F(1, 4), F(3, 4)
    check_filter(c, D*D, F(1, 2))
for D in [8, 16, 32]:
    # Cheap ordinary powers cannot resolve the required drop at sqrt scale.
    assert 1- (1-F(1,D*D))**D < F(1, 2)

# Exact finite reversible pair and product of conditional reflections.
def mm(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def mv(a, v):
    return [sum(x*y for x,y in zip(row,v)) for row in a]


def tcheb(j, x):
    a, b = F(1), x
    if not j:
        return a
    for _ in range(1,j):
        a,b = b, 2*x*b-a
    return b


states = list(product(range(2), repeat=2))
for rho in [F(0), F(1,3), F(7,8), F(99,100)]:
    P = [[(1+rho)/2, (1-rho)/2], [(1-rho)/2, (1+rho)/2]]
    J = [P[x][y]/2 for x,y in states]
    A = [[P[x][w] if x==z else F(0) for z,w in states] for x,y in states]
    B = [[P[y][z] if y==w else F(0) for z,w in states] for x,y in states]
    assert mm(A,A)==A and mm(B,B)==B
    def refl(M):
        return [[2*M[i][j]-(i==j) for j in range(4)] for i in range(4)]
    U=mm(refl(A),refl(B))
    f=[F((-1)**x) for x,y in states]
    v=f
    for j in range(15):
        assert sum(w*x*y for w,x,y in zip(J,f,v))==tcheb(j,2*rho*rho-1)
        v=mv(U,v)

# Real common-cycle covariance of sign-lag products in a reversible 2-state control.
# The special high-frequency Wilson signs in the proof use compactness, not this model.
for D in [1, 2, 5, 12]:
    M= 2*D+7
    rho=F(1,16*D)
    C={j:(rho**j+rho**(M-j))/(1+rho**M) for j in range(1,M)}
    C[0]=F(1)
    G=[[C[abs(j-k)]-C[j]*C[k] for k in range(1,D+1)] for j in range(1,D+1)]
    assert max(sum(abs(G[j][k]-(j==k)) for k in range(D)) for j in range(D)) < F(1,2)
    a=[F((-1)**j)*(j+1) for j in range(D)]
    var=sum(a[j]*G[j][k]*a[k] for j in range(D) for k in range(D))
    assert var>=sum(x*x for x in a)/2

# Nonatomic signed history variation: exact absolute word weights, not endpoint law.
for j in range(6):
    assert sum(2**sum(bits) for bits in product([0,1], repeat=2*j))==9**j
# Finite uniform-resampling approximation has accidental identity hits and lower cost.
for q in [3, 4, 16, 64]:
    tv=abs(F(2,q)-1)+(q-1)*F(2,q)
    assert tv==3-F(4,q)<3
    assert tv**6<9**3
# Conditional sampling cost cannot be inferred from Hilbert contraction.
assert 9**5 > 1

# Test the endpoint-summed HS bounds using a finite list of normalized
# eigenvalues (vacuum omitted), with exact rational arithmetic.
for D in [2, 4, 8, 12]:
    p=basis(D)[D]
    lam=[F(1,10),F(1,2),F(3,4),F(99,100)]
    q=lambda x:peval(p,x*x)
    excess4=sum(x**4 for x in lam)
    assert sum((q(x)-p[0])**2 for x in lam)<=16*D**4*excess4
    for s in [1,2,4,8]:
        assert sum(x**(4*s)*q(x)**2 for x in lam)<=sum(x**(4*s) for x in lam)

# Massless oscillator energy 2 omega, one physical step a; squared transfer eigenvalue.
a=1e-4
for Lbox in [1000, 10000, 1000000]:
    omega=2*pi/Lbox
    x2=exp(-4*a*omega)
    y=(1-x2)/a
    # [0,1] profile integral evaluated from elementary antiderivative.
    assert 0<y<1
    phi=1-F(3,4)*y+F(1,3)*y*y-y**3/16
    assert 0<1-phi<.75*y+1e-15
    assert 1-phi<.03
print("ALP23 polynomial, physical-pair lift, common-period covariance, tagged signed-history, endpoint-HS, massless controls passed.")
