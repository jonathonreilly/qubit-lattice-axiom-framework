"""LS234 finite algebra and quadrature. Python 3 and NumPy."""
import itertools
from math import exp, pi
import numpy as np


def close(a, b, tol=1e-11):
    np.testing.assert_allclose(a, b, atol=tol, rtol=tol)


def expmat(A, s):
    e, Q = np.linalg.eigh(A)
    return (Q * np.exp(s*e)) @ Q.T


def local():
    # Noncommuting rank-one projections on a line. Nonneighbors commute.
    n = 7
    v = np.eye(n)[:-1] - .61*np.eye(n)[1:]
    h = [np.outer(w, w)/(w@w) for w in v]
    H = sum(h)
    d = 3
    C = 2*d*d
    s = 1/(8*C)
    assert np.linalg.norm(h[0]@h[1]-h[1]@h[0]) > .1
    e, Q = np.linalg.eigh(H)
    V = Q[:, (e > 1e-8) & (e <= 1.)]/np.sqrt(e[(e > 1e-8) & (e <= 1.)])
    close(V.T@H@V, np.eye(V.shape[1]))
    total = 0
    for i, hi in enumerate(h):
        A = sum(h[j] for j in range(len(h)) if (i-j) % 3 != 2)
        assert np.linalg.norm(expmat(A,s)@expmat(H,-2*s), 2) <= 1+1e-12
        B = expmat(A,s)@hi@V
        total = total+B.T@B
    assert np.linalg.norm(total,2) <= exp(4*s)/(1-2*C*s)**2
    # Dropping the compensating negative global exponential cannot work.
    assert np.linalg.norm(expmat(H,s),2) > 1.001
    # A polynomial perturbation of the weighted commutator formula.
    M = h[0]+h[2]
    trunc = H.copy()
    term = H.copy()
    for j in range(1, 8):
        term = (s/j)*(M@term-term@M)
        trunc += term
    close(expmat(M,s)@H@expmat(M,-s),trunc)
    assert np.linalg.norm(trunc-H) > .001


def masks():
    # Two independent private factors with different single-site laws.
    # Projectors are in Euclidean coordinates after conjugating by sqrt mass.
    P = [np.outer(np.sqrt(p), np.sqrt(p)) for p in ([.31,.69],[.58,.42])]
    I = np.eye(2)
    p = .47
    L = np.kron((1-p)*I+p*P[0],(1-p)*I+p*P[1])
    M = np.diag([.5,-.6,-.9,.8])
    subsets = list(itertools.product(range(2),repeat=2))
    weight = lambda r: p**sum(r)*(1-p)**(2-sum(r))
    proj = lambda r: np.kron(P[0] if r[0] else I, P[1] if r[1] else I)
    exact = L@M@L
    got = 0
    common = 0
    for r, t in itertools.product(subsets,repeat=2):
        meet = tuple(x*y for x,y in zip(r,t))
        pr = weight(r)*weight(t)
        got += pr*(proj(r)@proj(meet)@M@proj(meet)@proj(t))
        common += pr*sum(meet)
    close(exact,got)
    close(common,2*p*p)
    wrong = sum(weight(r)*(proj(r)@M@proj(r)) for r in subsets)
    assert np.linalg.norm(wrong-exact) > .03


def tilt():
    # Direct angular integration at actual admissible SU(2) staple strengths.
    x, w = np.polynomial.legendre.leggauss(180)
    theta = pi*(x+1)/2
    for beta, length in [(1.,.25),(4.,6.),(30.,5.5)]:
        raw = w*np.exp(-2*beta*length*np.sin(theta/2)**2)*np.sin(theta)**2
        for d in range(2,13):
            a = raw@(np.sin(d*theta)/(d*np.sin(theta)))/raw.sum()
            assert -1e-12 <= a <= (4*beta/(1+4*beta))**(d-1)+1e-12
    rng = np.random.default_rng(234)
    for _ in range(40):
        a,b = rng.normal(size=(2,3))
        q = min(np.linalg.norm(np.cross(a,b))**2/(a@a),
                np.linalg.norm(np.cross(a,b))**2/(b@b))
        B = 4*((a@a+b@b)*np.eye(3)-np.outer(a,a)-np.outer(b,b))
        assert np.linalg.eigvalsh(B)[0] >= 2*q-1e-12
    # Parallel imaginary axes leave an exact color even if long.
    a = np.array([1.,0.,0.])
    close((np.eye(3)-np.outer(a,a))@a, np.zeros(3))


def late():
    # Ordered states = (sign, half-trace sign).
    states = list(itertools.product((-1,1), repeat=2))
    h = np.array([a for _,a in states])
    eps = 1e-4
    m = 100
    for rho in (exp(-4/m),exp(-1/m**2)):
        T = np.array([[(1+rho*s*t)*(1+eps*t*b)/4 for t,b in states]
                      for s,a in states])
        mass = np.array([(1+eps*s*a)/4 for s,a in states])
        close(T*mass[:,None],T.T*mass)
        close(np.max(np.abs(T@h)),eps*rho)
        y = np.linalg.matrix_power(T,37)@h
        z = np.linalg.matrix_power(T,m)@y
        close(np.linalg.norm(z)/np.linalg.norm(y),rho**m,1e-9)


if __name__ == "__main__":
    local()
    masks()
    tilt()
    late()
    print("LS234: projection, paired masks, tilted characters, color and wait controls passed")
