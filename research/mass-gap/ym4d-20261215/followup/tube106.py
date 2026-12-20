"""TC106. Finite algebra and adversarial checks, not a simulation of the vacuum."""
from fractions import Fraction as Q
from itertools import product
import numpy as np

I = np.eye(2, dtype=complex)
rng = np.random.default_rng(106)


def unit():
    a, b, c, d = rng.normal(size=4)
    return np.array([[a+1j*b, c+1j*d], [-c+1j*d, a-1j*b]]) / np.linalg.norm([a,b,c,d])


def inv(x):
    return x.conj().T


def angle(t):
    return np.diag([np.exp(1j*t), np.exp(-1j*t)])


def sq(x):
    return np.linalg.norm(x-I)**2/2


def add(v, i, d=1):
    return tuple(z + d*(k == i) for k,z in enumerate(v))


def frames(x, L, b):
    T = {}
    root = I
    for k in range(L, -1, -1):
        if k < L:
            root = root @ inv(x[(k,0,0,0),0])
        for y,z in product(range(b), repeat=2):
            v = (k,y,z,0)
            if y == z == 0:
                T[v] = root
            else:
                d = 2 if z else 1
                u = add(v,d,-1)
                T[v] = T[u] @ x[u,d]
    return T


def face(x, v, i, j):
    return x[v,i] @ x[add(v,i),j] @ inv(x[add(v,j),i]) @ inv(x[v,j])


def block(L, b, theta):
    vertices = list(product(range(-1,L+2),range(-1,b+1),range(-1,b+1),range(-1,2)))
    x = {(v,d):unit() for v in vertices for d in range(4)}
    vs = set(product(range(L+1),range(b),range(b),[0]))
    free = {(v,d) for v in vs for d in range(3)
            if add(v,d) in vs and (d == 0 or 0 < v[0] < L)}
    allfaces = set()
    for v,i in free:
        for j in range(4):
            if i != j:
                for u in (v,add(v,j,-1)):
                    allfaces.add((u,min(i,j),max(i,j)))
    interior = [(v,i,j) for v in vs for i in range(3) for j in range(i+1,3)
                if add(add(v,i),j) in vs]
    T = frames(x,L,b)
    Y = {(v,d):T[v]@x[v,d]@inv(T[add(v,d)]) for v,d in free}
    M = sum(sq(z) for z in Y.values())
    S = sum(sq(face(x,*p))/2 for p in interior)
    assert M <= 12*b**3*S+1e-10
    alpha = angle(theta)
    J = dict(x)
    for v,d in free:
        w = add(v,d)
        if d == 0 and w[0] == L:
            J[v,d] = x[v,d] @ inv(T[w]) @ inv(alpha) @ T[w]
    U = frames(J,L,b)
    for v,d in free:
        actual = U[v] @ J[v,d] @ inv(U[add(v,d)])
        assert np.allclose(actual, alpha @ Y[v,d] @ inv(alpha))
    vals = []
    for t in (theta, theta-2*np.pi):
        H = {v:inv(T[v])@angle(t*v[0]/L)@T[v] for v in vs}
        y = dict(x)
        for v,d in free:
            w = add(v,d)
            y[v,d] = H[v] @ x[v,d] @ inv(H[w])
            g = lambda q: H[q] if 0 < q[0] < L else I
            assert np.allclose(y[v,d], g(v)@J[v,d]@inv(g(w)))
        U = frames(y,L,b)
        for v in vs:
            assert np.allclose(U[v], alpha@angle(-t*v[0]/L)@T[v])
        vals.append(sum((sq(face(y,*p))-sq(face(x,*p)))/2 for p in allfaces))
    q = theta/(2*np.pi)
    assert (1-q)*vals[0]+q*vals[1] <= 6*(32*np.pi**2*len(free)/L**2+
                                              2*sum(np.sqrt(sq(z)) for z in Y.values()))
    print("L b free all_incident internal",L,b,len(free),len(allfaces),len(interior))


def discrete():
    # The Q8 subgroup, one spine with two links and a central twist.
    axes = [I,angle(np.pi/2),np.array([[0,1],[-1,0]]),
            np.array([[0,1j],[1j,0]])]
    G = [s*x for x in axes for s in (1,-1)]
    def key(z):
        return int(np.argmin([np.linalg.norm(z-x) for x in G]))
    for B in (G[1],G[5]):
        images = set()
        for x,y in product(G,repeat=2):
            H = y@B@inv(y)
            u,v = x@inv(H), -H@y
            assert np.allclose(u@v,-x@y)
            images.add((key(u),key(v)))
        assert len(images)==64
    print("Q8 images per path",len(images))


def signs():
    # Choose the decoder using products from different tubes.
    d = Q(1,3)
    law = {1:1-d/2,-1:d/2}
    rows = list(product(law,repeat=6))
    def test(x):
        z = [x[2*i]*x[2*i+1] for i in range(3)]
        return 1 if z[0]*z[1]+z[1]*z[2]+z[2]*z[0] > 1 else -Q(1,3)
    def mean(f):
        return sum(f(x)*np.prod([law[z] for z in x]) for x in rows)
    for x in rows:
        assert sum(test([x[i]*(s[i//2] if i%2 else 1) for i in range(6)])
                   for s in product((-1,1),repeat=3)) == 0
    miss = 1-(1-(1-d)**2)**3
    assert mean(test)**2 <= miss*mean(lambda x:test(x)**2)
    assert mean(lambda x:1)**2 > miss
    print("correction mean / second moment / exact miss",mean(test),
          mean(lambda x:test(x)**2),miss)
    # Dropping the second angular path breaks the L^{-2} cost.
    L = 10000
    t = np.pi/3
    assert np.sin(t/L) > 1000/L**2
    assert abs((1-t/(2*np.pi))*np.sin(t/L)+
               (t/(2*np.pi))*np.sin((t-2*np.pi)/L)) < 1/L**2


if __name__ == "__main__":
    for L,b,t in [(2,1,np.pi),(3,2,0.8),(5,3,1.43),(6,4,np.pi)]:
        block(L,b,t)
    discrete()
    signs()
