"""P34 finite algebra only. Run OPENBLAS_NUM_THREADS=1 python3 -E period34.py."""
from fractions import Fraction as F
from itertools import product
import numpy as np


def aperture():
    # Two disconnected earlier slabs and a new two-vertex tile joining them.
    shape = (5, 6, 5, 5)
    X = list(product(*(range(n) for n in shape)))
    index = {x: i for i, x in enumerate(X)}
    N = len(X)
    old = {i for i, x in enumerate(X) if x[3] == 2 and x[0] != 2}
    tile = {index[(2, y, 2, 2)] for y in (2, 3)}
    wall = {i for i, x in enumerate(X) if any(a in (0, n-1) for a, n in zip(x, shape))}
    V, A, U, S, rest = {}, [], [], [], []
    lap = np.eye(N) * 8
    for i, x in enumerate(X):
        for k in range(4):
            if x[k]+1 == shape[k]:
                continue
            j = index[x[:k] + (x[k]+1,) + x[k+1:]]
            lap[i, j] = lap[j, i] = -1
            e = k*N + i
            V[e] = i, j
            J = A if {i,j} <= old else U if {i,j} <= old | tile else (
                S if {i,j} <= wall else rest)
            J.append(e)

    roots = [index[(x, 2, 2, 2)] for x in (1, 3)]

    class Forest:
        def __init__(self):
            self.p = list(range(N))

        def get(self, i):
            while self.p[i] != i:
                self.p[i] = self.p[self.p[i]]
                i = self.p[i]
            return i

        def join(self, i, j):
            a, b = self.get(i), self.get(j)
            if a == b:
                return False
            self.p[b] = a
            return True

    forest, anchors, tree = Forest(), Forest(), set()
    for e in A:
        if forest.join(*V[e]):
            tree.add(e)
            anchors.join(*V[e])
    assert anchors.join(*roots)  # one dummy connection protects the anchors
    for e in U:
        if forest.join(*V[e]):
            tree.add(e)
    assert forest.get(roots[0]) == forest.get(roots[1])
    for e in S:
        if anchors.join(*V[e]):
            assert forest.join(*V[e])
            tree.add(e)
    for e in rest:
        if forest.join(*V[e]):
            tree.add(e)
    assert len(tree) == N-1
    arcs = [[] for _ in X]
    as_only = Forest()
    for e in tree:
        i,j = V[e]
        arcs[i].append((j,e,1))
        arcs[j].append((i,e,-1))
        if e in A or e in S:
            as_only.join(i,j)
    # Revealing roots to U would reveal their exact relative rotation.
    assert as_only.get(roots[0]) != as_only.get(roots[1])
    paths = {0: []}
    stack = [0]
    while stack:
        i = stack.pop()
        for j,e,sgn in arcs[i]:
            if j not in paths:
                paths[j] = paths[i] + [(e,sgn)]
                stack.append(j)
    def cycles(J):
        chords = [e for e in J if e not in tree]
        c = np.zeros((len(chords), 4*N))
        for row,e in zip(c,chords):
            i,j = V[e]
            row[e] = 1
            for f,sgn in paths[i]:
                row[f] += sgn
            for f,sgn in paths[j]:
                row[f] -= sgn
        return c
    CA, CU = cycles(A), cycles(U)
    assert len(CU) == 2 and not np.any(CU[:, S+rest])
    G = np.linalg.inv(lap)
    def green(v):
        return (v.reshape(-1, N) @ G).reshape(v.shape)
    # One wall plaquette near the left slab. The other orientations are spectators.
    src = np.zeros(4*N)
    for x,k,sgn in [((1,2,2,4),0,1), ((2,2,2,4),1,1),
                    ((1,3,2,4),0,-1), ((1,2,2,4),1,-1)]:
        e = index[x] + k*N
        assert e in S
        src[e] = sgn
    b = np.linalg.solve(CA @ green(CA).T, CA @ green(src))
    j = src-CA.T@b
    y = green(j)
    assert np.max(abs(CA@y)) < 1e-11
    assert np.linalg.norm(CU@y) > 1e-8
    assert np.max(abs((y.reshape(4,N)@lap).ravel()-j)) < 1e-11
    d = np.zeros((len(A),N))
    for row,e in zip(d,A):
        u,v = V[e]
        row[u],row[v] = -1,1
    phi = np.linalg.lstsq(d, y[A], rcond=None)[0]
    assert np.max(abs(d@phi-y[A])) < 1e-11
    f = np.array([0 if i in wall else .5+.1*np.sin(i) for i in range(N)])
    plain = np.tile(f*f,4)*y
    corrected = plain.copy()
    for e,(u,v) in V.items():
        corrected[e] += phi[v]*(f[v]**2-f[u]**2)
    defect = abs(j@plain)
    assert defect > 1e-12 and abs(j@corrected)<1e-15
    print("two earlier components, protected wall roots, new chords",len(CU))
    print("uncorrected pairing %.4g, corrected < 1e-15" % defect)


def collider():
    # U,S independent signs, A their product. Conditioning A creates one bit.
    p = np.array([[[int(a==u*s)/4 for s in (-1,1)] for u in (-1,1)]
                  for a in (-1,1)])
    assert np.all(p.sum(axis=0)==.25)
    q = p.sum(axis=2)[:,:,None]*p.sum(axis=1)[:,None,:]/.5
    assert np.log2(p[p>0]/q[p>0]) @ p[p>0] == 1
    print("conditioning the shared label costs one bit despite marginal independence")


def powers():
    for a in (F(1,4), F(5,16), F(1,3)):
        assert 4*a+2*a-2 <= 0              # Hessian and uncut faces
        assert 3*a+2*(F(3,2)*a-1) <= 0     # one cut
        assert 2*a+2*(2*a-1) <= 0          # two cuts
        assert 4*a+F(1,2)-2 <= 0           # simultaneous prefix
        assert 4*a+120*(2*a-1)+6 < -1      # chart tails
        assert (3*a+2*(2*a-1)>0) == (a>F(2,7))  # naive single seam
    assert 3*F(5,16)/2==F(15,32)
    r = F(401,520)
    assert F(8,5)*r == F(401,200)-r == 2*F(401,650)
    print("cell powers, chart tails, naive single-seam loss and beta exponent 15/32")


if __name__ == '__main__':
    aperture()
    collider()
    powers()
