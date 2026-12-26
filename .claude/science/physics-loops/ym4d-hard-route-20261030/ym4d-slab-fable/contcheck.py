"""Row 2064 (net determinant) on its own continuum geometry, and against the lattice.
g1slab(x) = c_H int dk/2pi [4 Ispin - k^2 (ID2 + IN2)](K), K = sqrt(k^2+x^2), unit height, d=4.
Closed forms of the (t,v) integrals from contsym.py (sympy)."""
import numpy as np
from scipy import integrate
import slabk
cH=8.0
g1=11*cH/(24*np.pi**2)
def Ispin(K): return (K/np.tanh(K)-1)/(4*K**4)
def ID2(K):
    e=np.exp(-2*K)   # multiply num and den by e^{-4K}
    num=4*K**4*e+24*K**2*e+3*K-3*K*e*e-9+18*e-9*e*e
    return num/(24*K**6*(1-e)**2)
def IN2(K):
    e=np.exp(-2*K)
    num=K**4*e/6-K**2*e+K/8-K*e*e/8+1/8-e/4+e*e/8
    return num/(K**6*(1-e)**2)
def g1slab(x):
    f=lambda k: (4*Ispin(np.hypot(k,x))-k*k*(ID2(np.hypot(k,x))+IN2(np.hypot(k,x))))
    v,_=integrate.quad(f,0,np.inf,limit=400,epsabs=1e-13,epsrel=1e-12)
    return cH*2*v/(2*np.pi)
def f(x): return x*x*g1slab(x)/(2*np.pi)
print("g1 = 11/(3 pi^2) = %.10f"%g1)
print("continuum f(x) = x^2 g1slab(x)/(2 pi):  [f(inf) should be g1; (7a): 0 < g1-f <= 9 pi g1/(22 x) for x>=4]")
for x in (0.05,0.1,0.25,0.5,1,2,4,8,16,32,64,128):
    fx=f(x)
    print("  x=%7.2f f=%.8f  f/g1=%.6f  (g1-f)*x/g1=%.5f  bound 9pi/22=%.5f   f/x=%.6f"%(x,fx,fx/g1,(g1-fx)*x/g1,9*np.pi/22,fx/x))
# Frullani with a common sharp cutoff X=h*Lambda: D = int_X^{LX} f dx/x
for X in (4,2*np.pi,8,16):
    for L in (2,3,4):
        v,_=integrate.quad(lambda x:f(x)/x,X,L*X,limit=200)
        print("  X=%.3f L=%d: D/(g1 log L)=%.6f  (row 2082 lower bound %.6f)"%(X,L,v/(g1*np.log(L)),1-9*np.pi/(22*X)*(L-1)/L/np.log(L)))
# lattice per-transverse-momentum density: g_lat(p) = -D (1/n) sum_{k_s} F2(k_s,p)
print("lattice: D^-2 g_D^lat(p) against g1slab(D|p|)   (p along a transverse axis and along the diagonal)")
for (D,n) in ((4,64),(8,64),(8,128),(16,128)):
    for jp in ((1,0),(2,0),(4,0),(1,1),(2,2)):
        J=np.array([[a,jp[0],jp[1]] for a in range(n)])
        F2=slabk.F2_per_k(D,n,J)
        glat=-D*F2.sum()/n
        p=2*np.pi*np.hypot(*jp)/n
        x=D*p
        print("  D=%2d n=%3d p=(%d,%d)2pi/n x=%.4f : lattice %.6f  continuum %.6f  ratio %.4f"%(D,n,jp[0],jp[1],x,glat/D**2,g1slab(x),glat/D**2/g1slab(x)))
