"""Finite controls for BC201. Positive symmetric matrices, no Wilson simulation."""
import math
import numpy as np


def ent(x):
    return -x*math.log(x)-(1-x)*math.log1p(-x)


def gapcheck(p):
    R = np.array([[1-p,p],[p,1-p]])
    power = lambda k: np.linalg.matrix_power(R,k)
    G = lambda k: math.log(np.trace(power(k)))
    pair = lambda k: power(k)*power(4-k)/np.trace(power(4))
    c = lambda k: (pair(k)*np.log(power(k))).sum()
    info = c(1)+c(3)-2*c(2)
    assert abs(info-(ent(2*pair(2)[0,1])-ent(2*pair(1)[0,1]))) < 2e-13
    return info/(G(2)+G(6)-2*G(4))


def test():
    rng = np.random.default_rng(20261226)
    U = rng.random((9,9))
    R = U@U.T + np.diag(2+rng.random(9))
    R /= np.linalg.eigvalsh(R)[-1]
    vals,O = np.linalg.eigh(R)
    E = -np.log(vals/vals[-1])  # make the Perron energy exactly zero
    Z = lambda t: np.exp(-t*E).sum()
    G = lambda t: np.log(Z(t))
    H = lambda t: np.linalg.matrix_power(R,t)
    u,b,l = 11,2,2
    A = H(b)*rng.uniform(-1,1,size=R.shape)
    B = O.T @ A @ O
    law = lambda t,B: np.exp(-(t-2*b)*E[:,None])*B.T**2/Z(t)
    for t in [u-l,u,u+l]:
        P = law(t,B)
        assert P.sum() <= 1 and abs(P.sum()-np.trace(H(t-2*b)@A.T@A)/Z(t)) < 1e-13
    P = law(u,B)
    D = E[None,:]-E[:,None]
    s = 5
    ordinary = np.trace(H(u-2*b-s)@A.T@H(s)@A)/Z(u)
    total = (P*np.exp(-s*D)).sum()
    assert abs(ordinary-total)<1e-13
    up = (P*np.exp(-s*D)*(D>=0)).sum()
    rev = np.exp(-(u-2*b-s)*D)*(D>0)
    assert abs(up+(law(u,B.T)*rev).sum()-total)<1e-13
    assert abs(up+(P*rev).sum()-total)>1e-9
    mu = (P*(D>0.1)).sum(axis=1)
    K = G(u-l)+G(u+l)-2*G(u)
    c = (G(u-l)-G(u+l))/(2*l)
    for sign in (-1,1):
        assert mu@np.exp(sign*l*(E-c)) <= np.exp(K/2)+1e-13
    for width in (0.02,0.2,0.8):
        bins = np.floor(E/width).astype(int)
        C = np.sum(np.bincount(bins,weights=mu)**2)
        avg = mu @ np.sinc(D/(2*math.pi*width))**2 @ mu
        assert np.sinc(0.5/math.pi)**2*C-1e-15 <= avg <= (3+4*math.pi**2/3)*C+1e-15
        for r in (.01,.1,1,4):
            assert mu.sum() <= 2*np.exp(K/2-l*r)+np.sqrt((2+2*r/width)*C)
    for N in [8,32,128]:
        e = np.linspace(0,1e-6,N)
        q = np.exp(-u*e)
        q /= q.sum()
        assert 1-1e-12 <= N*(q@q) < 1.001
        assert np.sum(q)**2 > .999
    ratios = [gapcheck(p) for p in (.01,.001,.0001,.00001)]
    assert all(y>x+.9 for x,y in zip(ratios,ratios[1:]))
    print("BC201 checks passed. Conditional information / second heat difference",ratios)


if __name__ == "__main__":
    test()
