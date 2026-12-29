"""Finite structural checks for likelihood279. No Wilson data or asymptotic inference."""
from itertools import product
from math import prod
from fractions import Fraction as F


def open_faces(dims):
    edges = [(p, i) for p in product(*(range(k) for k in dims))
             for i in range(4) if p[i] + 1 < dims[i]]
    tree = [(p, i) for p, i in edges if not any(p[i+1:])]
    assert len(tree) == prod(dims)-1
    # Each vertex except the origin has one incoming tree edge.
    def move(p, i, step):
        return p[:i] + (p[i]+step,) + p[i+1:]
    assert len({move(p, i, 1) for p, i in tree}) == len(tree)
    outside = set(edges)-set(tree)
    assert len(outside) == 3*prod(dims)+1-sum(prod(dims)//v for v in dims)
    order = sorted(outside, key=lambda edge: (edge[1], -sum(edge[0])))
    pos = {edge: n for n, edge in enumerate(order)}
    checks = []
    for p, i in order:
        for k in range(i+1, 4):
            if not p[k]:
                continue
            q = move(p, k, -1)
            checks += [(pos[p, i], pos[e]) for e in
                       [(q, i), (q, k), (move(q, i, 1), k)] if e in pos]
    assert all(a < b for a, b in checks)
    assert not all(a > b for a, b in checks)  # wrong integration order


def mul(a, b):
    w, x, y, z = a
    r, s, t, u = b
    return (w*r-x*s-y*t-z*u, w*s+x*r+y*u-z*t,
            w*t-x*u+y*r+z*s, w*u+x*t-y*s+z*r)


def anticommutator():
    basis = [tuple(int(i == j) for j in range(4)) for i in range(4)]
    for q, a, b in product(basis, basis[1:], basis[1:]):
        l, r = mul(a, mul(b, q)), mul(b, mul(a, q))
        assert tuple(i+j for i, j in zip(l, r)) == tuple(-2*(a == b)*x for x in q)
        if a != b:
            assert l != r  # unsymmetrized Hessian does not work


def adjoint():
    # Exact one-link Haar integral on S^3. For t=Re(u) and W=chi=1,
    # f=1-t, a=identity, sum D_ii f=3t, D_ik f=t delta_ik.
    # Check beta^2 times (3) against its integrated expression via
    # independent spherical moments, coefficient by coefficient in exp(beta*t).
    from math import factorial
    def moment(n):
        if n % 2:
            return F(0)
        return prod((F(k-1, k+2) for k in range(2, n+1, 2)), start=F(1))
    def integral(poly, n):
        return sum(c*moment(n-r+s)/factorial(n-r) for r, s, c in poly if n >= r)
    left = [(2, 0, 1), (2, 1, -1), (1, 1, -3), (0, 1, F(-3, 2)), (1, 1, F(3, 2))]
    right = [(2, 0, 1), (2, 1, -1), (2, 0, -1), (2, 2, 1),
             (2, 1, F(1, 2)), (2, 3, F(-1, 2)), (1, 1, F(3, 2)), (1, 2, F(-3, 2))]
    assert all(integral(left, n) == integral(right, n) for n in range(16))
    assert any(integral(left[:-1], n) != integral(right, n) for n in range(16))


def bit():
    # Conditional two-candidate affinity versus the single-redraw affinity.
    from math import sqrt
    p = [[.55, .45], [.05, .95]]
    z = [.2, .8]
    y = [sum(z[i]*p[i][j] for i in range(2)) for j in range(2)]
    a = sum(z[i]*sqrt(y[j]*p[i][j]) for i, j in product(range(2), repeat=2))
    b = sum(z[i]*z[k]*sqrt(p[i][j]*p[k][j])
            for i, j, k in product(range(2), repeat=3))
    assert a*a < b < a < 1  # omitting the square gives the wrong inequality


if __name__ == '__main__':
    open_faces((3, 4, 5, 6))
    anticommutator()
    adjoint()
    bit()
    print("Open-face ordering, quaternion Hessian, Haar adjoint and affinity controls passed.")


def channel():
    # Joint vs conditional product under two independent observation noises.
    g = [F(1, 20), F(19, 20)]
    J = [[F(9,200),F(1,200)], [F(1,200),F(189,200)]]
    Q = [[x*y for y in g] for x in g]
    R = [[J[i][k]/Q[i][k] for k in range(2)] for i in range(2)]
    K = F(4)
    for i in range(2):
        assert sum(g[k]*R[i][k] for k in range(2)) == 1
        assert sum(g[k]*R[i][k]**2 for k in range(2) if R[i][k] <= K) <= K
    lost = sum(J[i][k] for i,k in product(range(2), repeat=2) if R[i][k] > K)
    assert lost == F(9,200)
    def pushed(M, a, b):
        def noise(i,h):
            return F(99 if i == h else 1,100)
        return sum(M[i][k]*noise(i,a)*noise(k,b) for i,k in product(range(2),repeat=2))
    post = [(pushed(J,a,b),pushed(Q,a,b)) for a,b in product(range(2),repeat=2)]
    assert sum(max(0,p-K*q) for p,q in post) <= lost
    assert 0 < sum(p for p,q in post if p>2*K*q) <= 2*lost
    # Sharing the same biased observation in both slots breaks the product.
    assert sum(q for p,q in post) == 1 and post[1][1] > 0


if __name__ == '__main__':
    channel()
    print("Conditional truncation cost and projected tail bound passed.")
