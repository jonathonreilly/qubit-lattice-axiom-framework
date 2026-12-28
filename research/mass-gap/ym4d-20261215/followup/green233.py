"""Finite controls for GF233. Standard Python with NumPy."""
from fractions import Fraction as Q
from math import comb
import numpy as np

def walks(n):
    return sum(comb(2*n, 2*j)*comb(2*j, j)**2*comb(2*n-2*j,n-j)**2
               for j in range(n+1))

I16 = sum(Q(walks(n), 8**(2*n+1)) for n in range(17))
assert I16 > Q(23,150)
assert 12*I16-Q(1,2) > Q(67,50)
assert Q(1,4)+2*I16 > Q(167,300)
print("Exact lower on I:", I16)

def sq(m):
    return np.vdot(m,m).real

def adj(m):
    return m.conj().T

# Test a general collection of colors and a single nonzero orientation.
rng = np.random.default_rng(233)
for single in [False, True]:
    z = rng.normal(size=(4,3))
    if single:
        z[1:] = 0
    Z = np.array([np.cross(np.eye(3), x).T for x in z])
    for _ in range(35):
        k = rng.uniform(-np.pi,np.pi,size=4)
        e = np.exp(1j*k)
        G = np.kron((1-e)[:, None], np.eye(3))
        C = np.concatenate([(1+y)*x for y,x in zip(e,Z)])
        d = 8-2*np.cos(k).sum()
        B = adj(G)@C
        assert np.allclose(B,2j*np.einsum('i,ijk->jk',np.sin(k),Z))
        M = (C@adj(G)+G@adj(C))/d-G@B@adj(G)/d**2
        assert np.allclose(M,adj(M)) and np.allclose(M@G,C)
        P = G@adj(G)/d
        H = np.eye(12)-P
        assert np.allclose(H@M@H,0)
        assert abs(sq(M)-(2*sq(C)/d-sq(B)/d**2)) < 2e-11
        assert 2*sq(C)/d > sq(M)+1e-12  # fake additive bound
        for N in [1,3,11]:
            p = sum((1-d/16)**j for j in range(N))/16
            t = d*p
            F = np.eye(12) - (1-np.sqrt(max(0,1-t)))*P
            out = 2*p*sq(C) - p**2*sq(B)
            assert abs(sq(M)-sq(F@M@F)-out) < 2e-11
            if single:
                val = (4*abs(1+e[0])**2*p-8*np.sin(k[0])**2*p**2)*sq(z)
                assert abs(val-out) < 2e-11
print("Joint compression, common-direction subtraction and flat saturation passed")
