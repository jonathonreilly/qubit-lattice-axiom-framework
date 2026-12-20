"""TS112 deterministic algebra controls. Python 3, NumPy. No Monte Carlo claims."""
from itertools import product
from math import ceil, exp, log, sqrt
import numpy as np
from numpy.polynomial.legendre import leggauss

def close(x, y):
    np.testing.assert_allclose(x, y, atol=8e-11, rtol=8e-11)

def mesh(J, W):
    times = list(np.arange(J - 2) / J)
    while 1 - times[-1] > 1 / W:
        times.append(times[-1] + (1 - times[-1]) / 4)
    times.append(1.)
    return times

def finite():
    # Positive Gram transfer with a nonuniform diagonal. A finite control only.
    beta, B = 2.1, 6
    a = np.array([0., .48, 1.8, 3.5, 4.1])
    v = np.stack([np.cos(a), np.sin(a)], axis=1)
    d = v @ v.T
    m = np.array([.7, .92, .85, 1., .77])
    T = np.outer(m,m) * np.exp(beta * (d - 1))
    assert np.linalg.eigvalsh(T).min() > 0
    K = np.linalg.matrix_power(T, B//2)
    A = K @ K
    l = np.diag(A)
    pi = l / l.sum()
    h = A / np.sqrt(np.outer(l,l))
    rho = A / l.sum()
    purity = np.trace(rho @ rho)
    close(purity, pi @ (h*h) @ pi)
    close(np.linalg.eigvalsh(h * np.sqrt(np.outer(pi,pi))),
          np.linalg.eigvalsh(rho))
    labels = np.array([0,0,0,1,1])
    amplified, movement = 0., 0.
    for z in [0,1]:
        q = pi*(labels == z)
        w = q.sum()
        q /= w
        rv = K @ np.diag(q/l) @ K
        close(np.trace(rv@rv), q @ (h*h) @ q)
        amplified += w * np.trace(rv@rv)
        movement += w * np.square(rv-rho).sum()
    close(amplified, purity + movement)
    assert amplified > purity+.01
    U = np.linalg.matrix_power(T, B-1)
    # x,y independent ordinary anchors, r,s last interior links.
    u = U * T
    wt = u[:,None,:,None]*u[None,:,None,:]
    D = beta*(d[None,:, :,None] - d[:,None,:,None]
              +d[:,None,None,:] - d[None,:,None,:])
    W = 4*beta
    assert abs(D).max() <= W
    def bridge(t):
        w = wt*np.exp(t*D)
        f = np.log(w.sum())
        mu = (w*D).sum()/w.sum()
        var = (w*(D-mu)**2).sum()/w.sum()
        return f, mu, var
    xy = (wt*np.exp(D)).sum(axis=(2,3))/wt.sum(axis=(2,3))
    close(xy, h*h)
    f0,m0,_ = bridge(0.)
    f1,m1,_ = bridge(1.)
    close(f1-f0, log(purity))
    assert m0 < f1-f0 < m1
    r,weights = leggauss(64)
    curvature = sum(c*(1-t)*bridge(t)[2]/2
                    for t,c in zip((1+r)/2, weights))
    close(-log(purity), -m0-curvature)
    # The integrated tilt reweights anchors by the fixed-pair conditional ratio.
    for t in np.linspace(0.,1.,29):
        cond = (wt*np.exp(t*D)).sum(axis=(2,3))/wt.sum(axis=(2,3))
        assert cond.max() <= 1+1e-11
        assert (cond/exp(bridge(t)[0]-f0)).max() <= exp(-t*m0)+1e-11
    # Conditional exponential bound of (4).
    p = 1/12
    Z = (U @ (T*np.exp(p*beta*(1-d))))/A
    L = np.diag(U @ (T*np.exp(2*p*beta*(1-d))))/l
    assert np.max(Z*h-np.sqrt(L)[None,:]) < 1e-11
    for J in [5,9,37]:
        for cap in [W,100*W]:
            grid = mesh(J, cap)
            f = lambda t: bridge(t)[0]
            p4 = 0.
            for j,(x,y) in enumerate(zip(grid, grid[1:])):
                if j != len(grid)-2:
                    assert x+4*(y-x) <= 1+1e-12
                p4 += f(x+4*(y-x))-4*f(y)+3*f(x)
            assert -1e-10 <= p4 <= 28*(m1-m0)/J+8
    # Unbiased dyadic square root telescope with a two-point U of unit mean.
    from math import comb
    def half(n):
        return sum(sqrt(2*i/n)*comb(n,i)*2.**(-n) for i in range(n+1))
    for n in [1,2,4,8,16]:
        diff = lambda i,j: sqrt((i+j)/n)-(sqrt(2*i/n)+sqrt(2*j/n))/2
        e1,e2 = [sum(diff(i,j)**k*comb(n,i)*comb(n,j)*2.**(-2*n)
                      for i,j in product(range(n+1),repeat=2)) for k in (1,2)]
        close(e1, half(2*n)-half(n))
        assert n*n*e2 <= 1
    print('finite Gram, shared conditioning, crossed moment, mesh, dyadic checks passed')
    print('purity %.9f  shared %.9f  negative slope %.9f  weighted curvature %.9f'
          %(purity,amplified,-m0,curvature))

def mult(a,b):
    return np.r_[a[0]*b[0]-a[1:]@b[1:],a[0]*b[1:]+b[0]*a[1:]+np.cross(a[1:],b[1:])]
def conj(a):
    return a*np.array([1,-1,-1,-1])

def local():
    rng = np.random.default_rng(112)
    def unit():
        z=rng.normal(size=4)
        return z/np.linalg.norm(z)
    for j in range(12):
        x,y,u,v,g,k = [unit() for _ in range(6)]
        d = y-x
        r = mult(mult(conj(g),u),k)
        s = mult(mult(conj(g),v),k)
        for t in [0.,.17,.7,1.]:
            close(r@((1-t)*x+t*y)+s@((1-t)*y+t*x)-r@x-s@y,
                  t*((r-s)@d))
        for edge in (lambda a,b: mult(mult(conj(a),u),b),
                     lambda a,b: mult(mult(conj(b),u),a)):
            M = np.array([[edge(a,b)@d for b in np.eye(4)] for a in np.eye(4)])
            close(M.T@M,(d@d)*np.eye(4))
            close(edge(g,k)@d,g@M@k)
    # A full even spatial torus. Color by (direction, parity of origin).
    n=4
    vertices=list(product(range(n),repeat=3))
    def shift(z,j):
        return tuple((t+(i==j))%n for i,t in enumerate(z))
    def square(z,i,j):
        return ((z,i),(shift(z,i),j),(shift(z,j),i),(z,j))
    packed=set()
    for z in vertices:
        for i,j in ((0,1),(1,2),(0,2)):
            corners=square(z,i,j)
            assert len({(k,sum(x)%2) for x,k in corners})==4
            if (i,j)==(0,1) and z[0]%2==z[1]%2==0:
                assert not packed.intersection(corners)
                packed.update(corners)
    assert len(packed)==n**3
    for _ in range(60):
        x=unit()
        y=unit()
        d=y-x
        for z in [x,y]:
            close(abs(d@z),(d@d)/2)
            u=z+.1*unit()
            u=u/np.linalg.norm(u)
            if np.linalg.norm(d)<=1:
                assert abs(u@d)<=.75*np.linalg.norm(d)
    # Check the polar transverse variance lower and angular normalization.
    xx,ww=leggauss(512)
    th=(xx+1)*np.pi/2
    for k in [1.,10.,100.,1000.]:
        weights=ww*np.sin(th)**2*np.exp(k*(np.cos(th)-1))
        weights/=weights.sum()
        var1=weights@np.square(np.cos(th)-weights@np.cos(th))
        vart=weights@np.square(np.sin(th))/3
        assert k**2*var1>.1 and k*vart>.1
        if k>=1000:
            assert weights[np.cos(th)>1-1/128].sum()>.5
    print('SU(2) orientations, 4^3 colors, packing and one-link checks passed')

def adverse():
    for S in (10.,100.,1000.):
        v = exp(-log(S)/S**2)
        p = (1+v*v)/(1+v)**2
        assert .5<p<.501
        assert p**3 < .126
        assert 1.-v < .03
    print('slow sign, triple copy and log heat checks passed')
finite()
local()
adverse()

