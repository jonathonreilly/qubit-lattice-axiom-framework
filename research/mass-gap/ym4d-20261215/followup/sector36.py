"""Finite tests of ES36. Synthetic covers and Haar integrals, no continuum inference."""
from itertools import product
from math import log, pi, sin, sqrt
import numpy as np

rng = np.random.default_rng(36021)


def covers():
    # Positive reversible lifts with arbitrary nonuniform base measure.
    checks = 0
    for k in [3, 5, 11]:
        for trial in range(20):
            A, B = rng.random((2, k, k))
            H = np.block([[A,B],[B,A]])
            W = H @ H.T
            W += np.diag(np.tile(10**rng.uniform(-2, 5, k), 2))
            W /= W.sum()
            p = W.sum(axis=1)
            R = W / np.sqrt(p[:,None]*p)
            for b in [1, 2, 8]:
                P = np.linalg.matrix_power(R,b)
                J = P * np.sqrt(p[:,None]*p)
                pos = P[:k,:k]+P[:k,k:]
                neg = P[:k,:k]-P[:k,k:]
                gap = 1-np.linalg.eigvalsh(pos)[-2]
                loss, vec = np.linalg.eigh(np.eye(k)-neg)
                ov = np.minimum(J, np.roll(J,k,axis=1)).sum()
                assert loss[0]+1e-11 >= gap*ov/(1+gap+2*sqrt(gap*(1-ov)))
                for m in [2,k]:
                    X = np.vstack([vec[:,:m],-vec[:,:m]])/np.sqrt(2*p[:,None])
                    T = np.einsum('ij,ik->ijk', X, X)
                    T /= np.linalg.norm(X,axis=1)[:,None,None]
                    mean = np.einsum('i,ijk->jk',p,T)
                    var = m-np.sum(mean**2)
                    E = m-np.einsum('ij,iab,jab->',J,T,T)
                    assert var+1e-10 >= m-1
                    assert E+1e-10 >= var*gap
                    assert E <= 2*sum(loss[:m])+1e-10
                    checks += 1
    print("reversible projective and endpoint overlap checks", checks)
    # A half-lazy walk has a sharp antipodal obstruction.
    for N in [4, 13, 80, 1000]:
        ratio = (sin(pi/(2*N))/sin(pi/N))**2
        assert .25 < ratio <= .3
    print("cycle ratio at N=1000 %.9f" % ratio)


def angle():
    # Check both one-variable Lipschitz estimates, including very large tails.
    def U(x,y,M):
        t = np.zeros_like(x)
        ok = (x!=0)&(y!=0)
        t[ok] = np.clip(np.log(M*M*np.abs(x[ok]/y[ok]))/log(M),0,1)*pi/2
        return np.stack([abs(y)*np.sign(x*y)*np.sin(t), abs(y)*np.cos(t)],axis=1)
    a,b,c,d = rng.normal(size=(4,20000))*10**rng.uniform(-6,6,size=(4,20000))
    for x in [a,b,c,d]:
        x[::71] = 0.
    norm = lambda x: np.linalg.norm(x,axis=1)
    for M in [1.1, 2, 8, 100]:
        A = pi/(2*log(M))
        f = U(a,b,M)
        assert np.allclose(norm(f),abs(b))
        assert np.allclose(f,U(-a,-b,M))
        assert (norm(f-U(c,b,M)) <= M*M*A*abs(a-c)+2e-8).all()
        assert (norm(f-U(a,d,M)) <= sqrt(1+A*A)*abs(b-d)+2e-8).all()
    print("angular transfer norms and Lipschitz constants OK")


def fields():
    # Gauss--Chebyshev II for the quaternion sphere marginal.
    theta = (np.arange(160)+1)*pi/161
    def I(t):
        return (2/161)*np.sum(np.sin(theta)**2*np.exp(t*np.cos(theta)))
    assert abs(I(0)-1)<1e-14
    for beta in [.02,.1,.5,1.,3.,10.,30.]:
        r = I(4*beta)/I(6*beta)
        for h in np.linspace(0.,5.,40):
            for c in np.linspace(-1.,1.,13):
                w = [I(beta*sqrt(max(0,1+h*h+2*s*h*c))) for s in [-1,1]]
                assert min(w)/max(w)+1e-13 >= r
        assert r > np.exp(-2*beta)
        # Compare exponential rates stably for a large area.
        if beta>=1:
            print("beta=%g, improvement in log ratio per link %.6f" %
                  (beta,log(r)+2*beta))
    # Parallel fields at H=5 attain the bound.
    assert abs((log(r)+2*beta)-1.5*log(1.5))<.01


def planes():
    # Integrate a two-spin plane over a finite quaternion grid. This checks
    # factorization algebra only. The continuous Haar bound is tested above.
    grid = np.vstack([np.eye(4),-np.eye(4)])
    n = 4
    signs = np.array(list(product([-1,1], repeat=n)))
    def spherical(k):
        a = rng.normal(size=(k,4))
        return a/np.linalg.norm(a,axis=1,keepdims=True)
    weights = np.empty((n,2))
    for p in range(n):
        X, Z = spherical(2), spherical(2)
        H = rng.normal(size=(4,4))
        O = np.linalg.qr(H)[0]
        across = grid@O@grid.T
        for j,s in enumerate([-1.,1.]):
            A = (X+s*Z)@grid.T
            weights[p,j] = np.exp(.8*(A[0,:,None]+A[1,None,:]+across)).mean()
    raw = np.prod(np.where(signs==1,weights[:,1],weights[:,0]),axis=1)
    P = raw/raw.sum()
    parity = signs.prod(1)
    means = P@signs
    assert abs(P@parity-means.prod()) < 1e-13
    altered = P*np.exp(.7*signs[:,0]*signs[:,1])
    altered /= altered.sum()
    assert abs(altered@parity-(altered@signs).prod()) > 1e-10
    print("conditional plane parity OK, extra inter-plane coupling detected")


if __name__ == "__main__":
    covers()
    angle()
    fields()
    planes()
