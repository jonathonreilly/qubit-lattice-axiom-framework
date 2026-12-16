"""Finite structural controls for SY37. No Wilson simulation."""
from fractions import Fraction as F
from itertools import product
from collections import defaultdict


def multiply(p, q):
    a, b, c, d = p
    x, y, z, w = q
    return (a*x-b*y-c*z-d*w, a*y+b*x+c*w-d*z,
            a*z-b*w+c*x+d*y, a*w+b*z-c*y+d*x)


def power(p, m):
    r = (1, 0, 0, 0)
    for _ in range(m):
        r = multiply(r, p)
    return r


def unit(x, y, z):
    t = x*x + y*y + z*z
    return tuple(F(a, 1+t) for a in (1-t, 2*x, 2*y, 2*z))


def readings(u, v, m):
    u, v = power(u, m), power(v, m)
    c = multiply(u, v)[0]
    d = multiply(u, (v[0], -v[1], -v[2], -v[3]))[0]
    return u[0], v[0], c, d


for m in (1, 2, 9):
    samples = [readings(unit(1, 2, 3), unit(1, 0, 2), m),
               readings(unit(3, 1, 1), unit(-2, 4, 0), m)]
    assert all(c+d == 2*a*b and c+d != a*b for a,b,c,d in samples)
    residuals = [abs(2*samples[i][0]*samples[1-i][1] -
                     samples[k][2] - samples[l][3])
                 for i,k,l in product((0,1), repeat=3)]
    assert min(residuals) > F(6, 10**6)
    print('power', m, 'all mixed assignments separated at mesh 1e-6')
# Lost orientation distinguishability if two vertex values coincide.
u, v, w = unit(1, 2, 3), unit(1, 0, 2), unit(-2, 4, 0)
r1, r2 = readings(u,v,1), readings(u,w,1)
assert 2*r1[0]*r2[1] == r2[2]+r2[3]


def cut_test(dims, period):
    # Nonperiodic spatial grids suffice for testing the strip identity.
    vertices = list(product(*(range(n) for n in (*dims, period+1))))
    def shift(v, i):
        return tuple(x + (i == j) for j, x in enumerate(v))
    edges = {(v, i) for v in vertices for i, n in enumerate((*dims,period+1))
             if v[i]+1 < n}
    adj = defaultdict(set)
    for v, i in edges:
        for j in range(i):
            if (v, j) in edges:
                face = {(v, i), (v, j), (shift(v,i), j), (shift(v,j), i)}
                for e in face:
                    adj[e].update(face-{e})
    mid = [v for v in vertices if 0 < v[-1] < period]
    columns = set(v[:-1] for v in vertices)
    trials = 0
    for row in product((0,1), repeat=len(mid)):
        bits = {v:int(v[-1]==period) for v in vertices}
        bits.update(zip(mid,row))
        cut = {(v,i) for v,i in edges if bits[v]!=bits[shift(v,i)]}
        # Removing square adjacency would leave singletons.
        assert len(columns)>1
        found = False
        while cut:
            todo = [cut.pop()]
            parity = set()
            for e in todo:
                v,i = e
                if i==len(dims):
                    parity.symmetric_difference_update({v[:-1]})
                new = adj[e] & cut
                cut.difference_update(new)
                todo.extend(new)
            assert not parity or parity == columns
            # Rebuild the coboundary of this single component alone.
            chosen = set(todo)
            labels = {}
            for v in vertices:
                if not v[-1]:
                    labels[v] = 0
                else:
                    below = (*v[:-1],v[-1]-1)
                    labels[v] = labels[below] ^ ((below,len(dims)) in chosen)
            assert {(v,i) for v,i in edges if labels[v]!=labels[shift(v,i)]} == chosen
            if parity:
                assert len(todo) >= len(columns)
                found = True
        assert found
        trials += 1
    print('spatial grid', dims, 'height', period, 'cuts', trials)


cut_test((2,2,2), 2)
cut_test((3,2), 3)
# Hidden fair sign. Check the swap affinity by summing all 16 endpoints.
for L in (2, 8, 32):
    lam = F(L**3, L**3+1)  # rational surrogate, a=1/L
    power_lag = lam**L
    z = 1 + power_lag**2
    def kernel(x, y):
        return (1+x*y*power_lag)/2
    aff = sum(kernel(x,y)*kernel(u,v)*kernel(x,v)*kernel(u,y)
              for x,y,u,v in product((-1,1),repeat=4))/z**2
    assert aff == (1+power_lag**4)/z**2 < 1
    assert z <= 2
    for wait in (0, L, L*L):
        assert lam**(wait+L)/lam**wait == power_lag
    assert 0 < 1-power_lag <= F(1,L**2)
print('fair sign extra heat <= 2, surviving loss <= 1/L^2 at every tested wait')
