"""PS237. Finite checks with Python 3 and NumPy. No physical gap inference."""
from itertools import product
from collections import Counter
from math import pi, exp, log, ceil, lgamma
import numpy as np


def geometry(r):
    def step(x, i, sign=1):
        return x[:i] + (x[i] + sign,) + x[i+1:]

    def radius(x):
        return max(map(abs, x))

    # Tangential links of a closed 4-cube. Generate every incident square.
    surface = [(x, i) for x in product(range(-r, r+1), repeat=4)
               for i in range(4) if x[i] < r
               and max(abs(x[j]) for j in range(4) if j != i) == r]
    assert len(surface) == 8*r*((2*r+1)**3-(2*r-1)**3)
    count = Counter()
    for x, i in surface:
        incident = set()
        for j in range(4):
            if j == i:
                continue
            for y in (x, step(x, j, -1)):
                square = {(y,i), (step(y,j),i), (y,j), (step(y,i),j)}
                assert len(square) == 4 and (x, i) in square
                square.remove((x, i))
                incident.update(square)
        assert len(incident) == 18
        count.update(incident)
    assert max(count.values()) <= 18
    for x, i in count:
        for y in (x, step(x, i)):
            assert r-1 <= radius(y) <= r+1
    return len(surface), len(count), max(count.values())


def haar(n):
    angles = pi*np.arange(1, n+1)/(n+1)
    return np.cos(angles), 2*np.sin(angles)**2/(n+1)


def normal(z):
    # Direct SU(2) scalar Haar integral, also at z=0.
    x, w = haar(48)
    return (np.exp(np.asarray(z)[..., None]*x)*w).sum(axis=-1)


def coefficients(a, D, n=512):
    # Discrete cosine extraction. Degree is per normalized staple length.
    c = np.fft.rfft(1/normal(a*np.cos(2*pi*np.arange(n)/n))).real[:D+1]/n
    c[1:] *= 2
    assert abs(c[1::2]).max() < 1e-13
    c[1::2] = 0
    return c


def taylor(z, D):
    value = 1.
    for d in reversed(range(1, D+1)):
        value = 1. + z*value/d
    return value


def orders(a, delta):
    n = 1
    while 2*a+n*log(a)-lgamma(n+1) > log(delta):
        n += 1
    rho = 1 + .5/(1+a)
    k = ceil((log(4/(rho-1))+a-log(delta))/log(rho))
    return n-1, k


def two_links(n):
    # Opposite links u,v in a square. Set the two cross links to identity.
    # For u use 5 other positive staples, for v use 1 positive, 4 negative.
    # The signs are realized on the parallel opposite links in those faces.
    # The action's log density, up to constants, is beta*(5u0-3v0+u.v).
    beta = .7
    a = 6*beta
    c = coefficients(a, 22)
    xx = np.linspace(-1., 1., 5001)
    err = np.max(abs(normal(a*xx)*np.polynomial.chebyshev.chebval(xx, c)-1))
    bad = np.max(abs(normal(a*xx)*np.polynomial.chebyshev.chebval(xx,c[:5])-1))
    assert err < 2e-7 and bad > .01
    x, w = haar(n)
    r = np.sqrt(1-x*x)
    p = beta*r[:,None]*r
    # Independent integration of cosine between imaginary parts, uniform [-1,1].
    joint = np.exp(beta*(5*x[:,None]-3*x+np.outer(x,x)))*np.sinh(p)/p
    joint *= np.outer(w,w)
    joint /= joint.sum()
    assert np.min(joint) > 0
    true1 = joint/joint.sum(axis=0)
    true2 = joint/joint.sum(axis=1,keepdims=True)
    # Polynomial kernel integrated over the angle by Legendre quadrature.
    angle, wt = np.polynomial.legendre.leggauss(20)
    def update(b):
        z = (beta*x[:,None]*(b+x))[:,:,None] + p[:,:,None]*angle
        numerator = (taylor(z, 28)*wt).sum(axis=2)/2
        t = np.sqrt(b*b+1+2*b*x)/6
        inv = np.polynomial.chebyshev.chebval(t, c)
        return w[:,None]*numerator*inv, w[:,None]*numerator
    p1, raw1 = update(5)
    p2, raw2 = update(-3)
    assert abs(p1/true1-1).max() < 2e-7
    assert abs(p2.T/true2-1).max() < 2e-7
    mark = np.exp(18*(x[:,None]+x-2))
    mark /= np.sqrt((joint*mark**2).sum())
    def sweep(first, second):
        return ((mark*second).sum(axis=1) @ first)
    sw = sweep(true1,true2)
    approx = sweep(p1,p2.T)
    marginal = joint.sum(axis=0)
    mean = (joint*mark).sum()
    assert abs(sw@marginal - mean) < 2e-13
    assert abs(approx/sw - 1).max() < 4.1e-7
    assert approx**2 @ marginal < (1+4.1e-7)**2
    # Wrong replacement of conditional normalization by a single joint divisor.
    wrong = sweep(raw1, raw2.T)
    wrong /= (raw2.T.sum(axis=1) @ raw1) @ marginal
    assert abs(wrong@marginal/mean - 1) > .01
    # Raw closeness of the swept mark to the original is false.
    assert (joint*(sw-mark)**2).sum() > .5
    return mean, wrong@marginal, err


def fundamental():
    # Invariant multiplicity from Haar moments and an independent enumeration.
    from math import comb
    x,w = haar(16)
    for h in range(1,6):
        words = []
        for bits in product((0,1), repeat=2*h):
            if sum(bits) != h:
                continue
            stack, pairs = [], []
            for j,b in enumerate(bits):
                if not b:
                    stack.append(j)
                elif not stack:
                    break
                else:
                    pairs.append((stack.pop(), j))
            else:
                words.append((bits,pairs))
        dim = comb(2*h,h)//(h+1)
        assert len(words)==dim and abs(w @ (2*x)**(2*h)-dim)<1e-10
        J = np.array([[0,1],[-1,0]])
        for i,(_,pairs) in enumerate(words):
            for j,(bits,_) in enumerate(words[:i+1]):
                value = np.prod([J[bits[a],bits[b]] for a,b in pairs])
                assert value == int(i==j)
    # Merge based walks on the tree 0--1--2 with separate loops at each vertex.
    # Each edge used twice, even for the child with two separate local loops.
    z = (3+4j)/5
    A = np.array([[z,0],[0,z.conjugate()]])
    B = np.array([[.6,.8],[-.8,.6]])
    C = np.array([[0,1j],[1j,0]])
    tr = np.trace
    def conj(edge,walk):
        return edge @ walk @ edge.conj().T
    def merge(left,right):
        return (left@right,left@right.conj().T)
    walks = [X for child in merge(A,B)
             for middle in merge(B,conj(C,child))
             for X in merge(A,conj(B@A,middle))]
    assert abs(sum(map(tr,walks))-tr(A)**2*tr(B)**2)<1e-12
    assert abs(tr(A)*tr(B)-tr(A@B)) > .01


def gram():
    # Two signal coordinates, a redundant basis and a badly scaled direction.
    W = np.array([[1,2,0], [0,0,1.e-5], [0,0,0], [0,0,0.]])
    V = W[:,[0,2]] @ np.diag([1,1.e5])
    V[2:,:] += .001*np.eye(2)
    A = np.vstack([np.diag([.8,.3]), np.diag([.6,np.sqrt(.91)])])
    P = A @ A.T
    G = W.T @ W
    q, U = np.linalg.eigh(G)
    J = U[:,q>1e-14]/np.sqrt(q[q>1e-14])
    sigma = np.linalg.svd(J.T @ W.T @ P @ V, compute_uv=False)[-1]
    direct = np.linalg.svd((P @ V)[:2],compute_uv=False)[-1]
    assert abs(sigma-direct) < 1e-12
    assert sigma >= np.linalg.eigvalsh(V.T@P@V)[0]/np.linalg.norm(V,2)-.001
    assert np.linalg.svd(W.T@P@V, compute_uv=False)[-1] < 1e-5


def rates():
    # A tiny fixed static or gapless component controls the limiting slope.
    # A centered rare label of mass p still has exactly unit raw second norm.
    p = 1.e-40
    assert abs((1-p)*(p/(1-p))+p*((1-p)/p)-1) < 1e-14
    def slope(t, slow):
        return -log((1-p)*exp(-t)+p*slow)/t
    t = 10**6
    assert slope(t,1) < .0001
    assert slope(t,(1+t)**-2) < .00013
    assert abs(slope(10, (1+10)**-2)-1) < 1e-12
    # A pure gapped rate is exactly one, evaluated before underflow.
    assert abs(slope(100,exp(-100))-1) < 1e-12


if __name__ == '__main__':
    print('surface, neighboring links, maximum incidences',
          [geometry(r) for r in (2,3,4)])
    print('conservative one-link degrees', orders(4.2, 1.e-10))
    a,b = two_links(32), two_links(64)
    assert max(abs(x-y) for x,y in zip(a,b)) < 2e-11
    print('mean, wrong mean, sampled reciprocal relative error',tuple(map(float,b)))
    fundamental()
    gram()
    rates()
    print('finite diagnostics passed')
