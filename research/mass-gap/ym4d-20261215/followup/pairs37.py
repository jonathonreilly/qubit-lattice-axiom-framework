"""Small deterministic controls for PA37. No Wilson trajectory or fitted inputs."""
from collections import Counter
from itertools import combinations, product
import numpy as np


def tree_check(m=32):
    # Each edge is its tail and axis. Build the dyadic paths from the root.
    sites = list(product(range(m), repeat=3))
    edges = set()
    for x in sites:
        t = [0, 0, 0]
        for k in reversed(range(m.bit_length()-1)):
            for i in (1, 0, 2):
                for _ in range(x[i] & (1 << k)):
                    edges.add((*t, i))
                    t[i] += 1
        assert tuple(t) == x
    assert len(edges) == m**3 - 1

    def face(x):
        a, b, d = x
        return [(a, b, d, 0), (a+1, b, d, 1),
                (a, b+1, d, 0), (a, b, d, 1)]
    r = m//2
    free = {x: [e for e in face(x) if e not in edges]
            for x in product(range(m//4, m//4+r), repeat=3)}
    good = [x for x, links in free.items() if len(links) >= 2]
    assert 3*len(good) >= 3*r**3-2*(r+1)**3
    residue = lambda x: tuple(t % 3 for t in x)
    keep = Counter(map(residue, good)).most_common(1)[0][0]
    pairs = {x: free[x][:2] for x in good if residue(x) == keep}
    assert pairs and 27*len(pairs) >= len(good)
    owner = {e: x for x, pair in pairs.items() for e in pair}
    assert len(owner) == 2*len(pairs) and not (set(owner) & edges)
    for x in sites:
        hits = [owner[e] for e in face(x) if e in owner]
        assert len(set(hits)) <= 1
        assert (len(hits) == 2) == (x in pairs)
    print('interior faces, usable faces, separated pairs:', r**3, len(good), len(pairs))


def mul(q, r):
    t, x, y, z = q
    return np.array([[t,-x,-y,-z],[x,t,-z,y],[y,z,t,-x],[z,-y,x,t]]) @ r


def pair_check():
    basis = np.eye(4)
    fixed = np.array([[1,1,1,1],[1,-1,1,-1],[1,1,-1,-1],[1,-1,-1,1]]) / 2
    p = np.array([0., 2/3, -1/3, 2/3])
    # Actual coefficients of all six choices of two links in a 12-face.
    def scalar(i, j, u, v):
        links = fixed.copy()
        links[i], links[j] = u, v
        links[2:, 1:] *= -1
        return p @ mul(mul(links[0], links[1]), mul(links[2], links[3]))

    U, V = basis[0], basis[1]
    P, Q = np.eye(4)-np.outer(U,U), np.eye(4)-np.outer(V,V)
    # Finite orbits about two distinct inputs. Copy differences have known
    # covariance because the six tangent directions have equal weights.
    def law(i):
        tri = np.delete(basis, i, axis=0)
        return 0.8*basis[i]+0.6*np.vstack((tri, -tri))
    X, Y = law(0), law(1)
    dx = (X[:,None]-X[None,:]).reshape(-1,4)
    dy = (Y[:,None]-Y[None,:]).reshape(-1,4)
    a = 1.25
    lhs, rhs, traces = [], [], []
    for i,j in combinations(range(4), 2):
        O = np.array([[scalar(i,j,u,v) for v in basis] for u in basis])
        assert np.allclose(O.T @ O, np.eye(4))
        assert np.isclose(scalar(i,j,X[0],Y[3]), X[0] @ O @ Y[3])
        tr = np.trace(P @ O @ Q @ O.T)
        assert tr >= 2-1e-13
        D = dx @ O @ dy.T
        assert np.isclose(np.mean(D**2), tr*(2*0.6**2/3)**2)
        G = a*X @ O @ Y.T + (X[:,2]**2)[:,None] - 0.4*Y[:,3]
        l = abs(np.exp(1j*G).mean())**4
        r = np.cos(a*D).mean()
        assert l <= r+1e-13 and r < 1-1e-3
        # Dropping the actual mixed term with zero one-link phases would
        # give unit modulus, incompatible with this same right-hand side.
        assert abs(np.exp(1j*np.zeros_like(G)).mean())**4 > r
        lhs.append(l)
        rhs.append(r)
        traces.append(tr)
    print(f'six edge choices, minimum tangent trace {min(traces):.8f}')
    print(f'minimum P2 slack {min(r-l for l,r in zip(lhs,rhs)):.8f}, largest RHS {max(rhs):.8f}')


if __name__ == '__main__':
    tree_check()
    pair_check()
