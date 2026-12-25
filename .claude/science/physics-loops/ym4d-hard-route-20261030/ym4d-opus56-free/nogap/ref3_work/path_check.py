# "The path is free": (i) sign and factor of dp/dt = 96 r^4 (m_B - m_A), m = mean of dS_t/dt per plaquette;
# (ii) doubling p(2m) <= 42.8 p(m)^2 for EVEN m when the transfer matrix has negative eigenvalues (only even powers used), and its failure mode for odd m.
import numpy as np, random, math
r=3; VA=8*r**4; VB=16*r**4
# d log Z/dt = -6 V m  -> dp/dt = 2(-6 VA mA) - (-6 VB mB)
print('coefficients of mA, mB in units of r^4:', -2*6*VA/r**4, 6*VB/r**4)
# toy with signs: fermion-like/antiperiodic scalar factors give l_j of both signs: Z(n;w)=prod_k (1-s^n e^{-n om})^{-1}, s=-1 in every direction-symmetric way
def g(n,w,M2,sg):
    # symmetric in all four sides only through n1+..+n4 parity; for even sides s^n=1, so evenness makes signs invisible
    ks=[4*np.sin(np.pi*np.arange(L)/L)**2 for L in w]
    k3=ks[0][:,None,None]+ks[1][None,:,None]+ks[2][None,None,:]
    om=np.arccosh(1+(M2+k3)/2)
    return -np.log1p(-(sg**n)*np.exp(-n*om)).sum()
def p(m,M2,sg): w=(2*m,)*3; return 2*g(m,w,M2,sg)-g(2*m,w,M2,sg)
for M2 in (1.0,2.0,4.0):
    print('M2=%.0f  odd m=3: p=%.3e (sign -1) %.3e (sign +1);  even m=4: %.3e %.3e;  p(8)/p(4)^2=%.3f'%(M2,p(3,M2,-1),p(3,M2,1),p(4,M2,-1),p(4,M2,1),p(8,M2,-1)/p(4,M2,-1)**2))
# (iii) near the constant action p ~ c s^k: kappa needed = |p'|/(p log 1/p) ~ 1/(s log 1/s), not integrable at s=0
for s in (1e-1,1e-2,1e-4,1e-8):
    c,k=1.0,8; P=c*s**k; print('s=%.0e kappa needed=%.3e'%(s,(k/s)/math.log(1/P)))
