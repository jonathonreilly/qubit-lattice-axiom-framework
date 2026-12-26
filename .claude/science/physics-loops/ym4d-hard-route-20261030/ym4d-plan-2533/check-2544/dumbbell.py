"""Guide (row 2544). INPUT line 229: do gains vanish at a step that joins two components which already contain loops?
Smallest reflecting gauge model: row 0 has vertices x1,x2, a loop a at x1, a loop b at x2 and one joining link U;
row 1 is a copy (a',b',U'), two time links t1,t2, SU(2) Wilson weight exp(beta*sum Re) on the three prism plaquettes.
Gauge-invariant mark on row 1: F=Re(a' U' b' U'^-1). Exact: E[F|a,b,U]=c1^2[a0 b0 - c2 a.(R_U b)], c1=I2/I1, c2=I3/I1.
The Monte Carlo below keeps t1,t2 and tests that formula without gauge fixing."""
import numpy as np
from math import pi
rng = np.random.default_rng(2544)
def I(n, x):  # my own integral for modified Bessel functions
    th = (np.arange(4000)+.5)*pi/4000; return np.mean(np.exp(x*np.cos(th))*np.cos(n*th))
def mul(p, q):
    a,b,c,d = np.moveaxis(p,-1,0); e,f,g,h = np.moveaxis(q,-1,0)
    return np.stack([a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g, a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e], -1)
conj = lambda q: q*np.array([1,-1,-1,-1.])
def haar(n): v = rng.normal(size=(n,4)); return v/np.linalg.norm(v,axis=1,keepdims=True)
beta = 2.0; c1, c2 = I(2,beta)/I(1,beta), I(3,beta)/I(1,beta)
a = np.array([0.6,0.8,0,0]); b = np.array([0.28,0.96,0,0])   # fixed history: one loop value on each component
N = 2_000_000
def cond(U):
    ap,bp,Up,t1,t2 = (haar(N) for _ in range(5)); A,B,V = (np.broadcast_to(z,(N,4)) for z in (a,b,U))
    w = np.exp(beta*(mul(mul(A,t1),mul(conj(ap),conj(t1)))[:,0]+mul(mul(B,t2),mul(conj(bp),conj(t2)))[:,0]
                     +mul(mul(V,t2),mul(conj(Up),conj(t1)))[:,0]))
    F = mul(mul(ap,Up),mul(bp,conj(Up)))[:,0]; m = np.sum(w*F)/np.sum(w)
    return m, np.sqrt(np.sum((w*(F-m))**2))/np.sum(w), np.mean(w)
def exact(U):
    r = mul(mul(U[None],np.array([[0,*b[1:]]])),conj(U[None]))[0,1:]; return c1**2*(a[0]*b[0]-c2*a[1:]@r)
print("beta",beta,"c1",round(c1,5),"c2",round(c2,5))
for name,U in (("U=1",np.array([1.,0,0,0])),("U=j",np.array([0,0,1.,0])),("U=(1+j)/sqrt2",np.array([.5**.5,0,.5**.5,0]))):
    m,s,z = cond(U); print(f"{name:14s} MC E[F|a,b,U]={m:+.5f} +- {s:.5f}   exact {exact(U):+.5f}   conditional weight {z:.5f}")
print("exact gain at U for this history:", c1**4*c2**2*(a[1:]@a[1:])*(b[1:]@b[1:])/3, "; averaged over Haar a,b:", 3/16*c1**4*c2**2)
print("same step, but component 1 is a tree (no loop a): mark must be invariant at x1' alone, E[F|b,U] cannot see U")
