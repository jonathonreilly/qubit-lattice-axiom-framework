"""Exact finite diagnostics for CM97c. No Wilson simulation."""
from fractions import Fraction as Q
from itertools import product
from math import prod

I = (0, 1)
b = (Q(1, 2), Q(1, 4))

def matrix(f):
    return [[f(i, j) for j in I] for i in I]

def mul(A, B):
    return matrix(lambda i, j: sum(A[i][k]*B[k][j] for k in I))

def dot(A, B):
    return sum(A[i][j]*B[i][j] for i, j in product(I, repeat=2))

def layer(z):
    return matrix(lambda i, j: b[i]*b[j]*z**(i != j))

def gram(A, B):
    return dot(A, A)*dot(B, B)/dot(A, B)**2

z0 = Q(5, 16)
lam = Q(33, 128)
P = [matrix(lambda i, j: Q(i == j))]
for _ in range(45):
    P.append(mul(P[-1], layer(z0)))
assert P[1][0][0]+P[1][1][1] == lam + Q(7, 128)
assert P[1][0][0]*P[1][1][1]-P[1][0][1]**2 == lam*Q(7, 128)

for d in (3, 4, 5):
    B = 2*d
    p, q = (d-1)//2, d//2
    def D(z):
        return mul(mul(P[p], layer(z)), P[q])
    z = Q(1, 2)
    Tdot = matrix(lambda i, j: -layer(z)[i][j]*(i != j))
    M, A = D(z), mul(mul(P[p], Tdot), P[q])
    J = dot(A, A)/dot(M, M) - (dot(M, A)/dot(M, M))**2
    # Independently sum the actual weighted paths of a finite two-state model.
    W = [[Q(0) for _ in I] for _ in I]
    for word in product(I, repeat=B):
        change = [word[i] != word[(i+1) % B] for i in range(B)]
        i, j = change[0], change[2*p+1]
        W[i][j] += prod(b[a]**2 for a in word)*z**(i+j)*z0**(sum(change)-i-j)
    total = sum(map(sum, W))
    assert total == dot(M, M)
    assert J == (W[0][0]*W[1][1]-W[1][0]*W[0][1])/total**2 > 0
    assert J != sum(W[1])/total*(1-sum(W[1])/total)  # copied history
    Z = 1+(Q(7, 33))**B
    # Direct whole-circle change. At a cut the long partition must factor.
    def single(z):
        U = mul(layer(z), P[B-1])
        return U[0][0]+U[1][1]
    def double(z):
        U = mul(layer(z), P[B-1])
        V = mul(U, U)
        return V[0][0]+V[1][1]
    assert double(1) == single(1)**2
    assert single(z0)**2/double(z0) == Z**2/(1+Q(7, 33)**(2*B))
    assert double(z) != single(z)**2
    for t in (1, z0):
        S = mul(layer(t), P[B-1])
        C3 = mul(S, mul(S, S))
        trace = sum(C3[i][i] for i in I)
        if t == 1:
            assert trace == single(t)**3
        else:
            assert single(t)**3/trace == Z**3/(1+Q(7, 33)**(3*B))
    assert gram(D(1), D(z0)) >= Z
    for k in (1, 2, 4):
        m = k*d
        y = 2*m+d
        mass = sum(P[y][i][i] for i in I)
        avg = Q(0)
        for x in I:
            def arm(z, a):
                T = mul(mul(P[a], layer(z)), P[m-a-1])
                return [T[i][x] for i in I]
            def E(z):
                a, c = arm(z, p), arm(z, q)
                return matrix(lambda i, j: a[i]*c[j])
            ratio = P[2*m][x][x]*lam**d/P[y][x][x]
            avg += P[y][x][x]*ratio/mass
            r = P[y][x][x]/lam**y
            DD, DE, ED, EE = [dot(U(1), V(z0))/dot(U(z0), V(z0))
                              for U, V in product((D, E), repeat=2)]
            cost = gram(D(z0), E(z0))
            assert cost == Z*ratio**2 == DE*ED/(DD*EE) >= Z
            assert DE**2 != cost*DD*EE  # two orientations have distinct costs
            assert DD <= 1/lam and DE <= 1/(lam**3*r)
            assert ED <= 1/(lam**4*r) and EE <= 1/(lam**6*r*r)
        assert avg == (1+Q(7, 33)**(2*m))/(1+Q(7, 33)**y)
    print(f"B={B}  seam covariance={J}  pin and cost identities exact")

# Independent quaternion axes with signs have Haar first and second moments.
# Exact for each selected vertex of a simple path or cycle at trivial rows.
axes = tuple(product(range(4), (-1, 1)))
def moment(n, closed):
    return Q(sum(prod(a[1]*b[1]*(a[0] == b[0])
                      for a, b in zip(t, t[1:]+(t[:1] if closed else ())))
                 for t in product(axes, repeat=n)), len(axes)**n)
assert moment(4, False) == 0
assert moment(4, True) == Q(1, 64)
print("Open path 0, four-cycle 1/64. Copied histories and collapsed orientations rejected.")
