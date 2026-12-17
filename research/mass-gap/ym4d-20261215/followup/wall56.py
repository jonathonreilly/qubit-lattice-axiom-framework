"""SW56 diagnostics. Python 3, NumPy. No Wilson sampling or premise of a gap."""
from itertools import product, combinations
from functools import reduce
import numpy as np
from numpy.linalg import norm

rng = np.random.default_rng(1461)


def delta(x, i):
    return tuple(z + (i == k) for k,z in enumerate(x))


def corners(v, i, j):
    return [(v,i), (delta(v,i),j), (delta(v,j),i), (v,j)]


def geometry(b):
    # Time coordinate last. Check endpoints containing seams.
    n, p = 2*b, 4
    lengths = (n, n, n, p)

    def wrap(x):
        return tuple(u % l for u,l in zip(x, lengths))

    def owner(x,i):
        x = wrap(x)
        if any(x[j] % b == 0 for j in range(3) if j != i):
            return None
        return tuple(c//b for c in x[:3])

    def locations():
        return product(*map(range,lengths))

    count = sum(owner(v,i) is not None for v in locations() for i in range(4))
    assert count == 8*p*(3*b*(b-1)**2+(b-1)**3)
    tests = 0
    for v in locations():
        for i,j in combinations(range(4),2):
            labels = {owner(q,d) for q,d in corners(v,i,j)}-{None}
            assert len(labels) <= 1
            tests += 1
    print('step, faces checked, interior links', b, tests, count)


def mul(a,b):
    w,x,y,z = a
    r,s,t,u = b
    return np.array([w*r-x*s-y*t-z*u, w*s+x*r+y*u-z*t,
                     w*t+y*r+z*s-x*u, w*u+z*r+x*t-y*s])


def inv(a):
    return a*np.array([1,-1,-1,-1])


def haar():
    a = rng.standard_normal(4)
    return a/norm(a)


one = np.array([1.,0.,0.,0.])


def box(b):
    verts = list(product(range(b+1),repeat=3))
    edges = [(v,i) for v in verts for i in range(3) if v[i]<b]
    faces = [(v,i,j) for v in verts for i,j in combinations(range(3),2)
             if v[i]<b and v[j]<b]
    inside = {v for v in verts if all(0<z<b for z in v)}
    active = [(v,i) for v,i in edges if v in inside or delta(v,i) in inside]
    assert len(active) == 3*b*(b-1)**2

    def curl(U,p):
        a,c,d,e = (U[key] for key in corners(*p))
        return mul(mul(a,c),inv(mul(e,d)))

    def fix(U):
        g = {v:one for v in verts}
        for x,y in product(range(1,b),repeat=2):
            for k in range(1,b):
                v = x,y,k-1
                g[delta(v,2)] = mul(g[v],U[v,2])
        B = {(v,i):mul(mul(g[v],U[v,i]),inv(g[delta(v,i)])) for v,i in edges}
        for v,i in active:
            if i==2 and v[i]<b-1:
                assert norm(B[v,i]-one) < 1.e-13
        for p in faces:
            assert abs(curl(B,p)[0]-curl(U,p)[0]) < 1.e-13
        return B,g

    def rows():
        A = {e:haar() for e in edges}
        D = dict(A)
        D.update({e:haar() for e in active})
        B,g = fix(A)
        F,j = fix(D)
        S = sum(2-curl(B,p)[0]-curl(F,p)[0] for p in faces)
        d = sum(norm(B[e]-F[e])**2 for e in active)
        assert d <= 8*b**3*S
        return (A,D), (B,F), (g,j), d

    a,u,g,d = rows()
    f,h,l,ds = rows()
    V = {v:haar() for v in verts}
    W = []
    M = 0.
    for i in range(2):
        w = {v:haar() if v in inside else V[v] for v in verts}
        wt = {v:mul(mul(g[i][v],w[v]),inv(l[i][v])) for v in verts}
        Z = {}
        for v,k in active:
            y = delta(v,k)
            z = mul(mul(inv(w[v]),a[i][v,k]),w[y])
            Z[v,k] = mul(mul(inv(wt[v]),u[i][v,k]),wt[y])
            score = np.dot(Z[v,k],h[i][v,k])
            assert abs(score - np.dot(z, f[i][v,k])) < 1.e-13
            M += 1-score
        W.append(Z)
    assert sum(norm(W[0][e]-W[1][e])**2 for e in active) <= 3*ds+6*M
    print('frame and crossing test', b,len(active))


def memory(mats,L):
    size = mats[0].shape[0]
    z = np.trace(reduce(np.matmul,mats))
    log_reset = price = 0.
    for i,step in enumerate(mats):
        A = reduce(np.matmul, [mats[j%len(mats)] for j in range(i-L,i)])
        log = np.log(A)
        o = max(np.ptp(u-v) for u in log for v in log)
        row = np.sum(A,axis=0)
        log_reset += np.log((row @ step).sum()/row.sum())
        price += o
    lo = log_reset - 2*price
    assert -1.e-11 <= np.log(z)-lo <= 4*price+1.e-11
    return np.log(z),lo,price


def pressure():
    worst = 0.
    above = below = 0
    for _ in range(80):
        mats = [np.exp(rng.uniform(-4,0,(4,4))) for i in range(11)]
        assert norm(mats[0]@mats[1]-mats[1]@mats[0]) > 1.e-10
        for L in (2,7):
            z,w,o = memory(mats,L)
            v,t,p = memory(mats*2,L)
            assert abs(p-2*o)<1.e-10
            assert abs((v-2*z)-(t-2*w)) <= 8*o+1.e-10
            worst = max(worst, abs((v-2*z)-(t-2*w))/(8*o))
            above += int(z < w+2*o)
            below += int(z > w+2*o)
    assert above and below
    print('unpenalized signs, max fraction of purity budget',
          above, below, format(worst,'.5g'))
    # A scalar per slice changes raw partition and Perron mass, never true heat.
    t = .77
    R = np.array([[1+t,1-t],[1-t,1+t]])/2
    N = 20
    for c in (.5,1.,2.):
        Z = np.trace(np.linalg.matrix_power(c*R,N))
        assert abs(Z/c**N-(1+t**N)) < 1.e-12
        if c != 1:
            assert abs(Z-(1+t**N)) > .5
    print('wrong shared normalization detected')
    # The approximate normalized wall trace need not be >= 1.
    A = np.array([[.2,.8],[.8,.2]])
    assert np.trace(np.linalg.matrix_power(A,3)) < 1
    print('positive nonsymmetric or indefinite transfers need not have log heat >= 0')


for b in (2,3,5):
    geometry(b)
    box(b)
pressure()
