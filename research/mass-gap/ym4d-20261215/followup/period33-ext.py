"""P33E finite self-tests. Does not simulate Wilson fields."""
from itertools import product
import numpy as np

rng = np.random.default_rng(152)

def check(a,b,eps=1e-9):
    assert np.max(abs(a-b)) < eps

def inc(x,j):
    return tuple(v+int(i==j) for i,v in enumerate(x))

def cube(h):
    points = list(product(range(h),repeat=4))
    edges = [(x,i) for x in points for i in range(4) if x[i]<h-1]
    faces = [(x,i,j) for x,i in edges for j in range(i+1,4) if x[j]<h-1]
    n,m,f = len(points),len(edges),len(faces)
    grad, curl = np.zeros((m,n)),np.zeros((f,m))
    for k,(x,i) in enumerate(edges):
        grad[k,points.index(x)] = -1
        grad[k,points.index(inc(x,i))] = 1
    for k,(x,i,j) in enumerate(faces):
        for e,sgn in [((x,i),1),((inc(x,i),j),1),((inc(x,j),i),-1),((x,j),-1)]:
            curl[k,edges.index(e)] = sgn
    def tree(x):
        row = np.zeros(m)
        z = (0,0,0,0)
        for i in range(4):
            for _ in range(x[i]):
                row[edges.index((z,i))] = 1
                z = inc(z,i)
        return row
    cycles = np.eye(m)-grad@np.array([tree(x) for x in points])
    piv = np.where(np.diag(cycles)>0)[0]
    C = cycles[piv]
    F = curl[:,piv]
    check(F@C,curl)
    G0 = rng.normal(size=(m,m))
    G = np.linalg.inv(np.eye(m)+G0.T@G0/m)
    chi = np.diag(rng.uniform(.3,1,size=m))
    H = C@G@chi
    # The finite-domain cutoff need not be one on the toy graph, so subtract HC*.
    deriv = C+rng.normal(size=C.shape)/20
    D = H@(deriv-C).T
    lhs = D@F.T
    rhs = H@(F@deriv-curl).T
    check(lhs,rhs)
    assert np.linalg.norm(D.T@F.T-rhs)>1e-4
    y = rng.normal(size=len(piv))
    field = np.zeros(m)
    field[piv] = y
    a = field-grad@np.linalg.lstsq(grad,field,rcond=None)[0]
    check(grad.T@a,np.zeros(n))
    check(C@a,y)
    energy = 0.
    for k,(x,i) in enumerate(edges):
        for j in range(4):
            edge = (inc(x,j),i)
            if edge in edges:
                energy += (a[k]-a[edges.index(edge)])**2
        energy += (int(x[i]==0)+int(x[i]==h-2))*a[k]**2
    check(energy,np.linalg.norm(F@y)**2)
    # Omitting endpoint penalties fails on the same co-closed field.
    boundary = sum((int(x[i]==0)+int(x[i]==h-2))*a[k]**2 for k,(x,i) in enumerate(edges))
    assert boundary > 1e-3
    print("4D side",h,"edges",m,"cycles",len(piv),"Hodge and second-index curl")

def kl(p,q):
    return p@np.log(p/q)

def unsmoothing():
    # Include examples in which the divergence increases after unsmoothing.
    more = 0
    for _ in range(100):
        p,q = rng.dirichlet(np.ones(10),2)
        w = rng.random()/8
        pp = (1-w)*p+w*np.roll(p,1)
        d = np.max(abs(np.log(pp/p)))
        bound = d+np.exp(d)*kl(pp,q)+2*np.sinh(d)/np.e
        assert kl(p,q)<=bound+1e-12
        more += int(kl(p,q)>kl(pp,q)+1e-8)
    assert more > 0
    print("unsmoothing needs its correction")

def exponents():
    from fractions import Fraction as Fr
    for x in [Fr(0),Fr(1,4),Fr(1,2)]:
        assert x+Fr(1,2)-2 <= -1 # R h / lambda^2
        assert 24+80*(x-1) <= -1
        assert 24-2+max(-96+2*x,-48+x) <= -1
        assert 4*x+2-12 < 0
    assert 4*Fr(1,4)-1==0
    print("powers including chart tail, noise and geometric endpoint")

if __name__=='__main__':
    for h in (2,3):
        cube(h)
    unsmoothing()
    exponents()
