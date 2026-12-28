"""Finite controls for the face operator, using NumPy on one ordinary cube."""
from itertools import combinations, product
import numpy as np


def same(x, y):
    np.testing.assert_allclose(x, y, atol=3e-11, rtol=3e-11)


E = np.eye(4)
one = E[0]


def times(x, y):
    return np.r_[x[0]*y[0]-x[1:]@y[1:],
                 x[0]*y[1:]+y[0]*x[1:]+np.cross(x[1:], y[1:])]


def word(*args):
    out = one
    for v in args:
        out = times(out, v)
    return out


def bar(x):
    return x*np.array([1, -1, -1, -1])


def point(axes):
    return tuple(int(i in axes) for i in range(3))


def block(j, n=4):
    return slice(n*j, n*(j+1))


def cube():
    # One three-cube with all twelve positive links.
    keys = [(x, i) for x in product(range(2), repeat=3)
            for i in range(3) if x[i] == 0]
    u = {}
    for l, key in enumerate(keys):
        a = np.array([3+l, 4-l, (l*l % 7)-3, (2*l % 5)-3], float)
        u[key] = a/np.linalg.norm(a)
    D, broken = np.zeros((4, 24)), np.zeros((4, 24))
    F, S = np.zeros(24), np.zeros((6, 24))
    Q, h, J = np.zeros((96, 24)), np.zeros(96), np.zeros((96, 36))
    for i in range(3):
        j, k = (i+1) % 3, (i+2) % 3
        for t in [0, 1]:
            n = 2*i+t
            b = [i] if t else []
            a, a1 = (point(b), j), (point(b+[j]), k)
            c, c1 = (point(b), k), (point(b+[k]), j)
            A, B = times(u[a], u[a1]), times(u[c], u[c1])
            F[block(n)] = A-B
            S[n, block(n)] = (A+B)/2
            for r in range(4):
                if t:
                    D[:, 4*n+r] = times(u[point([]), i], E[r])
                    broken[:, 4*n+r] = D[:, 4*n+r]
                else:
                    D[:, 4*n+r] = -times(E[r], u[point([j, k]), i])
                    broken[:, 4*n+r] = -times(E[r], u[point([]), i])
            edges = [a, a1, c1, c]
            loop = [u[a], u[a1], bar(u[c1]), bar(u[c])]
            for s in range(4):
                rows = block(4*n+s)
                h[rows] = (word(*(loop[s:]+loop[:s]))-one)/2
                prefix = word(*loop[:s])
                for r in range(4):
                    Q[rows, 4*n+r] = word(bar(prefix), E[r], bar(B), prefix)/2
                for l, edge in enumerate(edges):
                    for a0 in range(3):
                        moved = loop.copy()
                        y = times(E[a0+1], u[edge])
                        moved[l] = y if l < 2 else bar(y)
                        J[rows, 3*keys.index(edge)+a0] = word(
                            *(moved[s:]+moved[:s]))/2
    same(D@F, 0)
    assert np.linalg.norm(broken@F) > .1
    same(Q.T@Q, np.eye(24))
    same(Q@F, h)
    same(S@F, 0)
    G = J@J.T
    A = G+Q@(D.T@D+S.T@S)@Q.T+np.eye(96)-Q@Q.T
    same(A@h, G@h)
    eig = np.linalg.eigvalsh(A)
    assert eig.min() > -1e-10 and eig.max() < 64
    assert np.linalg.norm(A@G-G@A) > .1
    z = np.cos(np.arange(96))
    p = np.eye(96)-A/7+A@A/53
    same(h@A@p@z, (J.T@h)@(J.T@p@z))
    assert abs(h@A@p@z-h@p@G@z) > 1e-5
    # The Chebyshev derivative must retain the noncommuting order.
    M = A/32-np.eye(96)
    V = G/11
    T, U = [np.eye(96), M], [np.eye(96), 2*M]
    Y = [np.zeros_like(M), V]
    for n in range(2, 10):
        T.append(2*M@T[-1]-T[-2])
        U.append(2*M@U[-1]-U[-2])
        Y.append(2*V@T[-2]+2*M@Y[-1]-Y[-2])
        same(Y[n], U[n-1]@V+2*sum(U[n-1-j]@V@T[j] for j in range(1, n)))
    assert np.linalg.norm(Y[-1]-9*U[8]@V) > .01


def flat():
    g = 1-np.exp(1j*np.array([.2, -.7, 1.3, -2.]))
    pairs = list(combinations(range(4), 2))
    T, D = np.zeros((6, 4), complex), np.zeros((4, 6), complex)
    for r, (i, j) in enumerate(pairs):
        T[r, i], T[r, j] = g[j], -g[i]
    for r, triple in enumerate(combinations(range(4), 3)):
        for l, i in enumerate(triple):
            ind = pairs.index(tuple(j for j in triple if j != i))
            D[r, ind] = (-1)**(l+1)*g[i]
    same(D@T, 0)
    same(T@T.conj().T+D.conj().T@D, np.vdot(g, g)*np.eye(6))
    assert np.linalg.matrix_rank(T@T.conj().T) == 3


if __name__ == '__main__':
    cube()
    flat()
    print('Cube, flat two-forms and Chebyshev derivative agree. '
          'Wrong endpoint and false commutations detected.')
