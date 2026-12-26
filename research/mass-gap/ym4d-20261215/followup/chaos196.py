"""Finite controls on quaternion one-link identities and the conjugation sign."""
import numpy as np
from numpy.polynomial.legendre import leggauss


def sphere_rule(n):
    # Haar: x=(cos(theta),sin(theta)*u), u uniform on the two-sphere.
    # Second-kind Chebyshev in x0, Legendre in u3, periodic rule in azimuth.
    theta = np.arange(1,n+1)*np.pi/(n+1)
    heights, weights = leggauss(7)
    angles = np.arange(16)*np.pi/8
    t,z,phi = np.meshgrid(theta, heights, angles, indexing="ij")
    r = np.sqrt(1-z*z)*np.sin(t)
    x = np.stack((np.cos(t),r*np.cos(phi),r*np.sin(phi),z*np.sin(t)),axis=-1)
    w = np.sin(t)**2*weights[None,:,None]/((n+1)*len(angles))
    assert abs(w.sum()-1) < 1.e-13
    return x.reshape(-1,4),w.ravel()


def one_link(n,kappa):
    x,haar = sphere_rule(n)
    w = haar*np.exp(kappa*(x[:,0]-1))
    w /= w.sum()
    m = w@x[:,0]
    z = x[:,1:]
    # F = linear + one mixed quadratic + one pure cubic.
    h = np.array([.35,.75,-1.125,.62])
    c = np.array([.4,-.3,.25,.31])
    f = x@h+x[:,1]*x[:,0]+x[:,2]**3
    df = np.broadcast_to(h,x.shape).copy()
    df[:,0] += x[:,1]
    df[:,1] += x[:,0]
    df[:,2] += 3*x[:,2]**2
    # Frame velocity e*x=(-e dot z, t e + e cross z).
    v = -df[:,0,None]*z+x[:,0,None]*df[:,1:]+np.cross(z,df[:,1:])
    a = w@v
    assert np.linalg.norm(a-kappa*((f*w)@z))<3.e-12
    assert np.linalg.norm(a+kappa*((f*w)@z))>.1
    u = f-w@f
    ell = z@(a/m)
    assert np.linalg.norm((w*(u-ell))@z)<1.e-12
    assert abs(w@(u*u)-w@((u-ell)**2)-a@a/(kappa*m))<1.e-12
    cov = w@(u*(x@c))
    radial = c[0]*(w@(u*x[:,0]))
    assert abs(cov-radial-c[1:]@a/kappa)<1.e-12
    assert abs(radial)>1.e-8
    # V=-x0, beta=kappa. Compute derivative of the density-transformed
    # function directly in tangent coordinates, then integrate by parts.
    dx0 = -z
    lhs = w@np.sum((v+.5*kappa*f[:,None]*dx0)**2,axis=1)
    pot = 1.5*kappa*x[:,0]-.25*kappa**2*(1-x[:,0]**2)
    rhs = w@(np.sum(v*v,axis=1)+pot*f*f)
    bad = w@(np.sum(v*v,axis=1)-pot*f*f)
    assert abs(lhs-rhs) < 1.e-10 and abs(lhs-bad) > .001
    return np.array([m,w@(ell**2),w@((u-ell)**2),cov,radial,lhs])


def two_directions():
    # Worst upper diagonal pair blocks, with orthogonal x,y in R^4.
    X, Y = np.eye(4)[:,[1,2,3]], np.eye(4)[:,[0,2,3]]
    H = np.block([[np.eye(3)/12,-X.T@Y],[-Y.T@X,6*np.eye(3)]])
    vals = np.linalg.eigvalsh(H)
    assert vals[1] <= -(1/12)/(1+1/36)
    assert vals[2] > 0  # the same test cannot supply three directions
    H[1,4] = H[4,1] = 0.
    assert np.linalg.eigvalsh(H)[1] > 0


if __name__ == '__main__':
    for kappa in (.5,5.,40.):
        a, b = one_link(64,kappa), one_link(96,kappa)
        assert np.max(np.abs(a-b)) < 1.e-10
    two_directions()
    print("FC196 finite checks passed")
