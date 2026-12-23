# Referee 2: exact test of the Laplace constants (vol SU(2)=16 pi^2, stabiliser factor 1/2, (8 pi/beta)^{dim/2}) on the solvable 2D twisted torus:
# Z_tw(A) = sum_{m>=1} (-1)^{m-1} (2 I_m(beta) e^{-beta}/beta)^A ;  Laplace: (1/2) [v^{-1}(8 pi/beta)^{3/2}]^A (one orbit, det cancels in 2D).
import math
from mpmath import mp, besseli, exp, mpf, pi, nsum, inf
mp.dps=60
def Z(A,b):
    t=mpf(0); m=1
    while True:
        c=(2*besseli(m,b)*exp(-b)/b)**A
        t+=(-1)**(m-1)*c
        if c<mpf(10)**(-50)*abs(t) and m>5: break
        m+=1
        if m>4000: break
    return t
for A in (4,6,9):
    print("A=%d"%A,["beta=%d ratio %.6f"%(b,float(Z(A,mpf(b))/((1/(16*pi**2)*(8*pi/b)**mpf(1.5))**A/2))) for b in (20,100,400)],"(-> 1, corrections O(A/beta))")
# target numbers for the Monte Carlo test: a_oo = 2 g_oo(x;y) - g_oo(2x;y)
import numpy as np
def goo(n,x,y):
    k=np.arange(n); ky=np.arange(y); g=0.
    for a1,a2 in ((0,1),(1,0),(1,1)):
        P=np.sin(np.pi*(2*k+a1)/(2*n))**2; Q=np.sin(np.pi*(2*k+a2)/(2*n))**2; R=np.sin(np.pi*ky/y)**2
        w=2*np.arcsinh(np.sqrt(P[:,None,None]+Q[None,:,None]+R[None,None,:])); g+=-2*np.log1p(-np.exp(-x*w)).sum()
    return g
for n,x,y in ((2,2,2),(2,3,3),(2,2,3),(2,3,2)):
    a=2*goo(n,x,y)-goo(n,2*x,y); print("n=%d x=%d y=%d: g_oo=%.5f  a_oo=%.5f  log2+a_oo=%.5f"%(n,x,y,goo(n,x,y),a,a+math.log(2)))
