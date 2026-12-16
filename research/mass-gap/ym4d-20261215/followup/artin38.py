"""AR38. Fourier and trace tests and the two-arm comparison."""
import numpy as np
from scipy.linalg import eigvalsh_tridiagonal


def chars(n):
    return np.array([[(-1)**((x & y).bit_count()) for y in range(1<<n)]
                     for x in range(1<<n)],dtype=float)


def test_fourier():
    X=chars(3)
    counts=np.array([v.bit_count() for v in range(8)])
    rates=np.array([0.,.021,.009,.001])[counts]
    loss=(1-X)@rates
    assert np.allclose(-X[1:]@loss/8,rates[1:])
    a,b,c=loss[[1,3,7]]
    assert np.allclose(np.array([b-a+c,b+a-c,c+3*a-3*b])/8,rates[[1,3,7]])
    print("inversion by weight", *(f"{x:.3f}" for x in (a,b,c)))
    for h in (1.e-1,1.e-3,1.e-5):
        d=-np.expm1(-2*h*counts)
        assert np.max(X[1:]@d)<1.e-13
        assert -np.expm1(-np.sqrt(h)) < -np.expm1(-1.)


def arms(N):
    x=np.arange(-N,N+1)
    mu=2.**(-abs(x))
    mu/=sum(mu)
    q=np.where(x[:-1]<0,2.,1.)
    conductance=mu[:-1]*q
    diag=(np.r_[0.,conductance]+np.r_[conductance,0.])/mu
    off=-conductance/np.sqrt(mu[1:]*mu[:-1])
    return mu,diag,off,conductance


def first_return(N=5):
    mu,d,e,C=arms(N)
    X=chars(2)
    L0=np.diag(d)+np.diag(e,1)+np.diag(e,-1)
    L0=L0*np.sqrt(mu[None,:]/mu[:,None])
    L=np.kron(L0,np.eye(4))
    for slot,bit in ((0,1),(-1,2)):
        loc=np.arange(4)+4*(slot%len(mu))
        L[loc,loc]+=.5
        L[loc,loc^bit]-=.5
    P=np.eye(len(L))-L/10
    pi=np.repeat(mu/4,4)
    assert np.allclose(pi@P,pi)
    assert np.allclose(P@np.ones(len(L)),1)
    A=np.repeat(np.abs(np.arange(-N,N+1))<=1,4)
    S=np.tile(X.T,(len(mu),1))
    Q=np.linalg.matrix_power(P,17)
    V=np.linalg.solve(np.eye(sum(~A))-Q[~A][:,~A],Q[~A][:,A])
    T=Q[A][:,A]+Q[A][:,~A]@V
    assert np.allclose(T.sum(axis=1),1)
    U=S.copy()
    U[~A]=V@S[A]
    energy=(pi[:,None]*U*(U-Q@U)).sum(axis=0)
    labels=np.arange(len(pi))[A]%4
    alpha=np.bincount((labels[:,None]^labels[None,:]).ravel(),
                      weights=(pi[A,None]*T).ravel())
    assert np.allclose(energy,(1-X)@alpha,atol=1.e-13)
    print("first-return energies",*(f"{z:.7f}" for z in energy))


def test_log():
    for n in (6,9,12,15,18):
        mu,d,e,C=arms(n)
        def low(a):
            return eigvalsh_tridiagonal(a,e,select="i",select_range=(0,1))
        assert low(d)[1]>.1
        d[0]+=1
        single=low(d)[0]
        d[-1]+=1
        double=low(d)[0]
        F=np.cumsum(mu)[:-1]
        c0=-mu[-1]*np.sum(F*(1-F)/C)
        scale=(double-2*single)/(n*mu[-1]**2)
        assert .05<scale<10 and c0<0
        print("N=%2d -c0/(Np)=%.5f (E2-2E1)/(Np^2)=%.5f"%
              (n,-c0/(n*mu[-1]),scale))


if __name__=="__main__":
    test_fourier()
    first_return()
    test_log()
