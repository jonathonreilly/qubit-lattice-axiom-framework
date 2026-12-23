# Referee 2: own mode sums for s_oo(Kn;2Kn), n up to 40 and the continuum limit; omega_n bounds; constants of Lemma W1/W2 with exact fractions.
import numpy as np, math
from fractions import Fraction as F
def soo(n,x,y):
    k=np.arange(n); ky=np.arange(y); g=0.
    for a1,a2 in ((0,1),(1,0),(1,1)):
        A=np.sin(np.pi*(2*k+a1)/(2*n))**2; Bq=np.sin(np.pi*(2*k+a2)/(2*n))**2; C=np.sin(np.pi*ky/y)**2
        w=2*np.arcsinh(np.sqrt(A[:,None,None]+Bq[None,:,None]+C[None,None,:])); g+=-2*np.log1p(-np.exp(-x*w)).sum()
    return math.expm1(g)
def cont(K):   # continuum: omega = sqrt(p1^2+p2^2+p4^2), p in units 1/s: pi(2k+a), p4=2 pi k/(2K); time K
    g=0.; r=np.arange(-12,13); r4=np.arange(-60*K,60*K+1)
    for a1,a2 in ((0,1),(1,0),(1,1)):
        P=(np.pi*(2*r+a1))**2; Q=(np.pi*(2*r+a2))**2; R=(np.pi*r4/K)**2
        w=np.sqrt(P[:,None,None]+Q[None,:,None]+R[None,None,:]); g+=-2*np.log1p(-np.exp(-K*w)).sum()
    return math.expm1(g)
print("n : s_oo(3n;6n), ratio (1/40)/s, s_oo(2n;4n), n*omega_n")
for n in (2,3,4,6,8,12,16,24,40): 
    v=soo(n,3*n,6*n); print("%3d  %.6f  %.2f  %.5f  %.5f"%(n,v,.025/v,soo(n,2*n,4*n),2*n*math.asinh(math.sin(math.pi/(2*n)))))
print("continuum K=3: %.6f  ratio %.2f ; K=2: %.6f"%(cont(3),.025/cont(3),cont(2)))
s=F(1,40)
# exact upper bound of e^{2 s^2}: e^z <= 1/(1-z) for 0<=z<1
z=2*s*s; print("((1+s)^4 e^{2s^2}-1)/s at 1/40 <= %.6f (<4.21: %s); 4.21^2=%s<18; ((1+s)^4-1)/s=%.6f<4.2"%(float(((1+s)**4/(1-z)-1)/s),((1+s)**4/(1-z)-1)/s<F(421,100),F(421,100)**2,float(((1+s)**4-1)/s)))
# number of small D that qualify, for n=2: smallest D with s_oo(D;2D)<1/40, and D needed for (1-eps)
for n in (2,3,4,8):
    D=3
    while soo(n,D,2*D)>=1/40: D+=1
    print("n=%d: smallest D with s_oo(D;2D)<1/40: D=%d"%(n,D), " rate (n/D)log(1/(18 s_oo)) at D=20n: %.3f"%(n*math.log(1/(18*soo(n,20*n,40*n)))/(20*n)))
