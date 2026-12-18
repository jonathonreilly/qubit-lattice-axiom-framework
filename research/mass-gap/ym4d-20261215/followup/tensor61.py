"""Finite diagnostics of TT61. Does not simulate a physical-period Wilson cube."""
from fractions import Fraction as F
from itertools import product
from math import prod
from math import log, expm1, sinh, asinh, sqrt
import numpy as np


def bridges():
    for i in (3, 7, 19):
        for lam in (0., .15, 1., 4., 12.):
            w = 2*asinh(sqrt(lam)/2)
            def column(length):
                n = length-1
                matrix = np.diag(np.full(n, 2+lam)) - np.eye(n, k=1) - np.eye(n, k=-1)
                return np.linalg.solve(matrix, np.eye(n)[:, 0])
            a, b = column(i), column(2*i)
            expected = sinh(w)/sinh(2*i*w) if w else .5/i
            assert abs(b[0]-a[0]-expected) < 1.e-13
            assert abs(b[-1]-expected) < 1.e-13
    print("bridge inverse columns passed")
    for i in (4, 8, 16, 32):
        # Fold signs in the lattice sum. The zero and Nyquist points are single.
        n = 8*i
        angle = np.arange(n//2+1) * np.pi/n
        u = np.sin(angle)**2
        multiplicity = np.full_like(u, 2.)
        multiplicity[[0, -1]] = 1.
        m2 = multiplicity[:, None]*multiplicity[None, :]
        assert m2.sum()*multiplicity.sum() == n**3
        j, change, radial_var = 0., 0., n**3-1
        for a, ua in enumerate(u):
            w = 2*np.arcsinh(np.sqrt(ua+u[:, None]+u[None, :]))
            weights = 2*m2*multiplicity[a]
            if a == 0:
                weights[0, 0] = 3
                w[0, 0] = 1.
            g = np.sinh((i-1)*w)/np.sinh(i*w)
            c = np.sinh(w)/np.sinh(2*i*w)
            if a == 0:
                g[0, 0], c[0, 0] = 1.-1./i, .5/i
            j += 3*(weights*(c/g)**2).sum()
            change += 6*(weights*c).sum()
            radial_var += (weights*g*g).sum()
        ratio = change**2/(12*radial_var*j)
        assert 0 < ratio < 1 and j >= 9/(4*i*i)
        print("Gaussian n=%d i^2 J=%.7f radial/J=%.9g N radial/J=%.6f" %
              (n, i*i*j, ratio, n**3*ratio))


def hyperinterpolation():
    # S^3 scalar density (2/pi) sqrt(1-x^2), orthonormal U_j(x).
    m = 8
    def grid(n):
        theta = np.arange(1, n+1)*np.pi/(n+1)
        weights = (2/(n+1))*np.sin(theta)**2
        basis = np.sin(np.outer(theta, np.arange(1, m+2))) / np.sin(theta)[:, None]
        return np.cos(theta), weights, basis
    def amplitudes(x):
        return np.stack([np.exp(-5*(3-x[:,None]-x[None,:]-s*np.outer(x,x)))
                         for s in (-1, 1)])
    x, w, basis = grid(m+1)
    y, v, fine = grid(80)
    ext = (fine @ basis.T)*w[None,:]
    assert np.max(np.abs((basis.T*w) @ basis-np.eye(m+1))) < 1.e-13
    f, g = amplitudes(y), ext @ amplitudes(x) @ ext.T
    weights = np.outer(v, v)
    def conditional(a):
        h = (a*a) @ v
        return (h[1]-h[0])/h.sum(axis=0), h.sum(axis=0)
    truth, marginal = conditional(f)
    z, _ = conditional(g)
    error = (weights*(f-g)**2).sum()/(weights*f*f).sum()
    mse = (v*marginal*(truth-z)**2).sum()/(v*marginal).sum()
    assert 0 < mse < 16*error
    print("two-link radial diagnostic amplitude_rel_sq=%.7g sign_MSE=%.7g" %
          (error, mse))


def score():
    # Exact finite innovation with nonoptimal control variates, including odds.
    rows = [(F(1,20), 1, F(-1,3)), (F(7,20), 1, F(3,4)),
            (F(9,20), -1, F(-1,3)), (F(3,20), -1, F(3,4))]
    expectation = lambda fn: sum(w*fn(s,z) for w,s,z in rows)
    mu = expectation(lambda s,z: s)
    target = lambda z: F(-4,5) if z < 0 else F(2,5)
    a, u = F(27,2), F(-1,7)
    L = sum(w*v*((s-t)*(z-y)-(z-y)**2/2)
            for w,s,z in rows for v,t,y in rows)
    loss = expectation(lambda s,z: (target(z)-mu)**2)
    err = expectation(lambda s,z: (target(z)-z)**2)
    assert loss-L == err-(mu-expectation(lambda s,z: z))**2
    upper = expectation(lambda s,z: (1+a)*(2*s*u-u*u)-a*(2*s*z-z*z))
    assert upper+(1+a)*(mu-u)**2 == mu*mu-a*loss+a*err
    print("exact conditional score identities passed")


def binary():
    d = 512
    alpha = 1/expm1(log(200)/(d-2))
    for b,t in ((.5,1/16), (1.e-12,1-1.e-6)):
        def kernel(steps):
            k = t**(steps/d)
            return k*np.eye(2)+(1-k)*np.tile([1-b,b], (2,1))
        def energy(i):
            k, l = kernel(i), kernel(2*(d-i))
            joint = np.einsum('ab,bc,ca->abc', k,l,k).reshape(2,4)/(1+t*t)
            assert abs(joint.sum()-1) < 1.e-12
            prod = np.outer(joint.sum(1), joint.sum(0))
            ok = (joint+prod) > 0
            return .5*np.sum((joint-prod)[ok]**2/(joint+prod)[ok])
        value = (200*energy(d-1)-energy(1))/199
        assert (value+16*(1+alpha)*1.e-6/d <= 1/199) == (b == .5)
        print("bit b=%g t=%.6f penultimate=%.8f terminal=%.8f score=%.8f" %
              (b,t,energy(d-1),energy(d),value))


def triangular_faces():
    # Build the whole plaquette incidence first, then eliminate free variables.
    for shape in ((4,4,4,4), (4,4,4,7), (5,5,5,4)):
        sites = list(product(*(range(s) for s in shape)))
        def move(x, j, step=1):
            return x[:j] + ((x[j]+step) % shape[j],) + x[j+1:]
        faces = {(x,j,k): {(x,j), (x,k), (move(x,j), k), (move(x,k),j)}
                 for x in sites for j in range(4) for k in range(j+1,4)}
        def wraps(x,j):
            return x[j] == shape[j]-1
        tree = {(x,j) for x in sites for j in range(4)
                if not wraps(x,j) and not any(x[j+1:])}
        axes = {(x,j) for x in sites for j in range(4)
                if wraps(x,j) and sum(x)==x[j]}
        size = prod(shape)
        assert len(tree)==size-1 and len(axes)==4
        processed = tree | axes
        selected = set()
        for wrap in (False, True):
            for x in sorted(sites, key=sum):
                for j in range(4):
                    if (x,j) in processed or wraps(x,j) != wrap:
                        continue
                    k = max(k for k in range(4) if k != j and x[k])
                    key = (move(x,k,-1), min(j,k), max(j,k))
                    assert faces[key]-processed == {(x,j)} and key not in selected
                    selected.add(key)
                    processed.add((x,j))
        assert len(processed)==4*size and len(selected)==3*size-3
        # Each period rectangle reduces to its two based axes in tree gauge.
        assert all((move((0,0,0,0),j,m),j) in tree | axes
                   for j in range(4) for m in range(shape[j]))
        print("tree shape=%s selected=%d independent wraps=%d" %
              (shape, len(selected), len(axes)))


if __name__ == '__main__':
    bridges()
    hyperinterpolation()
    score()
    binary()
    triangular_faces()
