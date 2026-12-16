"""Finite algebra for CT34, not Wilson simulations. Run python3 -E collar34.py with NumPy."""
from fractions import Fraction as Q
from itertools import combinations
import numpy as np


def powers():
    a = Q(71,155)
    assert 4*a - 2 + Q(26,9)*(a-Q(2,5)) == 0
    assert a > Q(4,9) and 3*a/2 == Q(213,310)
    assert (65**9) < 2**22 * 12**9
    r = Q(12431,19832)
    assert Q(24,5)*a*r == Q(401,200)-r == Q(85413,61975)
    assert r > Q(5,8)
    assert 6 + 4*Q(1,2) + 120*(Q(3,4)-1) == -22
    print('rational checks including the square-root chart tail passed')


def seams():
    def scales(lengths,H):
        positions = []
        for j, size in enumerate(lengths):
            if j:
                positions.append(H)
            positions += [1 << (i ^ (i+1)).bit_length() for i in range(size-1)]
        return np.array(positions)
    for h in (11,60,257,4096):
        H = 1 << (2*h).bit_length()
        grids = ((1,h//2,h,1,h//2,1), (1,h//2,2*h,h//2,1),
                 (1,h//2+2,h+3,h//2,1), (1,h//2,1,h//2,1))
        edge = [scales(g,H) for g in grids]
        lengths = [sum(g) for g in grids]
        bulk = wall = 0
        for i,j in combinations(range(4),2):
            for e in [edge[i],edge[j]]:
                for side in set(e):
                    assert np.count_nonzero(e>=side)*side <= 25*h
            other = [k for k in range(4) if k not in (i,j)]
            bulk += int(sum(edge[i])) * int(sum(edge[j])) * lengths[other[0]] * lengths[other[1]]
            wall += int(sum(edge[i])) * lengths[other[0]] * lengths[other[1]]
        print(h, 'pair sum / h^4, tangential sum / h^3: %.2f %.2f' % (bulk/h**4,wall/h**3))


def product(a,b):
    return np.r_[a[0]*b[0]-a[1:]@b[1:], a[0]*b[1:]+b[0]*a[1:]+np.cross(a[1:],b[1:])]


def inv(a):
    return a*np.array([1,-1,-1,-1])


def expv(v):
    r = np.linalg.norm(v)
    return np.r_[np.cos(r),np.sinc(r/np.pi)*v]


def logv(a):
    r = np.linalg.norm(a[1:])
    return np.arctan2(r,a[0])/r*a[1:]


def words():
    one = np.array([1.,0,0,0])
    # Tree 0 <- 1 -> 2 <- 3 -> 4 with chords 0 -> 4 and 2 -> 0.
    edges = [(1,0),(1,2),(3,2),(3,4),(0,4),(2,0)]
    def paths(U):
        P = [one]
        for i in range(4):
            P.append(product(P[-1], U[i] if i%2 else inv(U[i])))
        return P
    def frame(U):
        P = paths(U)
        return np.array([product(product(P[x],g),inv(P[y])) for (x,y),g in zip(edges,U)])
    rng = np.random.default_rng(71434)
    err = mixed = 0
    for _ in range(60):
        U = [expv(v) for v in .13*rng.normal(size=(len(edges),3))]
        P = paths(U)
        k = np.c_[np.zeros(len(edges)),rng.normal(size=(len(edges),3))]
        left = [product(product(inv(P[x]),b),P[x]) for (x,_),b in zip(edges,k)]
        for j in (0,2):
            y = edges[j][1]
            right = product(product(inv(P[y]),k[j]),P[y])
            assert np.linalg.norm(product(left[j],U[j])-product(U[j],right)) < 1.e-12
        def evolve(t):
            return frame([product(expv(t*a[1:]),u) for a,u in zip(left,U)])
        step = 2.e-6
        numeric = (evolve(step)-evolve(-step))/(2*step)
        q = [np.zeros(4)]
        for j in range(4):
            q.append(q[-1] + (1 if j%2 else -1)*k[j])
        V = frame(U)
        exact = np.array([product(q[x]+b,g)-product(g,q[y])
                          for (x,y),g,b in zip(edges,V,k)])
        assert np.max(abs(exact[:4])) < 1.e-12
        err = max(err,np.max(abs(numeric-exact)))
        for t in (1.e-2,1.e-4,1.e-6):
            a,b,d,w = [expv(r*v) for r,v in zip((.08,t,t,t),rng.normal(size=(4,3)))]
            c = product(product(product(inv(b),inv(a)),w),inv(d))
            discrepancy = sum(logv(z) for z in (a,b,c,d))-w[1:]
            small = sum(np.linalg.norm(one-z) for z in (b,d,w))
            mixed = max(mixed,np.linalg.norm(discrepancy)/((np.linalg.norm(one-a)+small)*small))
    assert err < 3.e-9 and mixed < 5
    print('signed tree variation max error %.3g, largest Taylor ratio %.4g' % (err,mixed))


if __name__=='__main__':
    powers()
    seams()
    words()
