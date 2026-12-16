"""Finite diagnostics for L30. No Wilson Monte Carlo or continuum inference."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import log, sqrt, tanh, pi
import numpy as np


def collisions():
    # A is the half-circle kernel. Unequal diagonals make overlapping covariance nonzero.
    A = np.array([[Q(4), Q(1)], [Q(1), Q(2)]], dtype=object)
    M = np.trace(A @ A)
    C = A @ A / M
    p = np.trace(C @ C)
    q = np.trace(C @ C @ C)
    k = 4
    edges = list(combinations(range(k), 2))
    m = len(edges)
    sums = [Q(0) for _ in range(9)]
    for flat in product(range(2), repeat=2*k):
        x, y = flat[:k], flat[k:]
        P = Q(1)
        for a, b in zip(x, y):
            P *= A[a,b]**2 / M
        W = [A[x[i],y[j]] * A[x[j],y[i]] / (A[x[i],y[i]] * A[x[j],y[j]])
             for i,j in edges]
        F = [2*w/(1+w*w) for w in W]
        D = sum(F)
        vals = [F[0], F[0]**2, W[0]*W[1], F[0]*F[1], F[0]*F[-1],
                D, D**2, min(1,D), W[0]*W[-1]*W[1]*W[-2]]
        for i, v in enumerate(vals):
            sums[i] += P*v
    f, f2, w12, f12, f14, d, d2, B, two = sums
    assert f == p and w12 == q and f14 == p*p and d == m*p
    assert two == p*p  # (01)(23) vs (02)(13), two relative 2-cycles
    assert q*q <= p**3 and f12 <= 4*q
    assert d2 - d*d == m*(f2-p*p) + k*(k-1)*(k-2)*(f12-p*p)
    assert f12 != p*p  # replacing all pairs by iid measurements would fail
    assert (d2-d*d)/(d*d) <= 1/(m*p)+16/(k*sqrt(p))
    assert d >= 1 and Q(1,144) <= B <= min(1,d)
    print("exact swaps",p,"shared raw",q,"shared bounded covariance positive",f12>p*p)


def geometry():
    # Enumerate plaquette supports of lower vertices and verify the separator.
    b = 3
    def loc(x):
        return max(
            max(max(-5-j,j-(b+4)) for j in x[:3]), abs(x[3])-b)
    unit = np.eye(4, dtype=int).tolist()
    def shift(x,d):
        return tuple(a+c for a,c in zip(x,d))
    hits = 0
    for x in product(range(-7,b+7),range(-7,b+7),range(-7,b+7),range(-b-2,b+3)):
        s = [loc(x)] + [loc(shift(x,d)) for d in unit]
        for i,j in combinations(range(4),2):
            u = [s[0], s[i+1], s[j+1]]
            if min(u) <= 0:
                assert max(u) <= 1
                hits += int(1 in u)
    assert hits > 0  # dropping the layer exposes actual plaquette crossings
    print("plaquettes touching both region and separator",hits)


def gaussian():
    # Massive periodic finite analogue. Compare Fourier inversion and killed precision.
    L = 7
    mass_sq = 0.1
    axes = np.ogrid[tuple(slice(0,L) for _ in range(4))]
    G = np.fft.ifftn(1/(mass_sq+sum(4*np.sin(pi*j/L)**2 for j in axes))).real
    D = np.array(list(product(range(-1,2), repeat=4)))
    S = np.array([x for x in product(range(-2,3), repeat=4) if max(map(abs,x))==2])
    X = D[D[:,3]==0]
    ids = np.flatnonzero(D[:,3]==0)
    def cov(A,B):
        return G[tuple((A[:,None,:]-B[None,:,:]).transpose(2,0,1))]
    def nn(A,B):
        return (np.abs(A[:,None,:]-B[None,:,:]).sum(axis=2)==1).astype(float)
    P = (8+mass_sq)*np.eye(len(D))-nn(D,D)
    K = np.linalg.inv(P)
    H = (K @ nn(D,S))[ids]
    Sg = cov(S,S)
    assert np.max(np.abs(H @ Sg - cov(X,S))) < 2e-14
    C = cov(X,X)
    C1 = C - H @ cov(S,X)
    assert np.max(np.abs(C1-K[np.ix_(ids,ids)])) < 2e-14
    assert np.linalg.eigvalsh(C1).min() >= 1/(16+mass_sq)
    I = (np.linalg.slogdet(C)[1]-np.linalg.slogdet(C1)[1])/2
    cap = (16+mass_sq)/2*np.trace(C-C1)
    assert 0 < I <= cap
    # Destroy one harmonic weight. The residual must cease to be orthogonal.
    H[:,np.argmax(np.abs(H).sum(axis=0))] = 0
    assert np.max(np.abs(H @ Sg - cov(X,S))) > 1e-5
    print("Gaussian shell information %.7f trace bound %.7f" % (I,cap))


def powers():
    for alpha in [Q(1,18), Q(1,16), Q(1,15), Q(1,14)]:
        # With b=lambda^alpha, powers of lambda after multiplying variation errors by b.
        terms = [6*alpha-2, 0, Q(15,2)*alpha-Q(1,2), 14*alpha-1, Q(19,2)*alpha-1,
                 7*alpha-1]
        if alpha < Q(1,15):
            assert max(terms[:1]+terms[2:]) < 0
        elif alpha > Q(1,15):
            assert max(terms)>0
        else:
            assert terms[2]==0  # the logarithmic loss needs slack
    for L in [2**10, 2**14, 2**18]:
        t = log(L)
        q = int(L/(12*t))
        count = (2*q+1)**3-1
        # A cube lower bound on -log p, so an upper bound on log E min(1,D).
        log_bound = 3*log(L)+count*log(tanh(pi*sqrt(3)*q*t/L))
        assert log_bound < -3*log(L)
        print("massless cube",L,"log clipped upper %.5g" % log_bound)


def stronger():
    for rho in (0.02, 0.5, 0.97, 0.99999):
        C = np.array([[1.,rho],[rho,1.]])
        for t in (0.2, 0.5, 0.91):
            B = (1+t)*np.linalg.inv(C)-t*np.eye(2)
            z = -(1+t)*np.linalg.slogdet(C)[1]/2-np.linalg.slogdet(B)[1]/2
            I = -log(1-rho*rho)/2
            assert abs(z-(t*I-log(1-t*t*rho*rho)/2)) < 1e-9
            assert z <= (t+t*t)*I + 1e-11
    # Finite private output channels with hidden uniform branches.
    def kl(A,B):
        return (A*np.log(A/B)).sum()
    def prod(A):
        return np.outer(A.sum(axis=1), A.sum(axis=0))
    J = np.array([[0.65,0.01],[0.02,0.32]])
    G = np.array([[0.37,0.13],[0.13,0.37]])
    K = np.array([[0.75,0.25],[0.25,0.75]])
    P, R = K.T @ J @ K, K.T @ G @ K
    log_moment = log((R*np.sqrt(R/prod(R))).sum())
    assert kl(P,prod(P)) <= 3*kl(P,R) + 2*log_moment
    assert log_moment <= log((G*np.sqrt(G/prod(G))).sum())
    assert kl(P,prod(P)) < kl(J,prod(J))/4  # ignoring flag loss would fail
    for a in [Q(1,8), Q(1,7), Q(1,6)]:
        worst = max(Q(7,2)*a-Q(1,2), 7*a-1, Q(11,2)*a-1, Q(13,2)*a-1)
        assert (worst<0)==(a<Q(1,7)) and (worst==0)==(a==Q(1,7))
    print("Gaussian moment and hidden flags, exponent threshold 1/7 in lambda")


if __name__ == "__main__":
    collisions()
    geometry()
    gaussian()
    powers()
    stronger()
