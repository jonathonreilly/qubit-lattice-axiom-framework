# Guide only. Two-replica two-state chain per transverse site (row 2272 gapless control).
# Kernel 1+rho*a*b = exp(alpha + kappa*a*b), tanh(kappa)=rho, uniform reference 1/2 per state.
# Seam at fractional s: exp(kappa[(1-s)(a0 b0 + a1 b1) + s(a0 b1 + a1 b0)]) * exp(2 alpha) /4.
import itertools, math
import numpy as np
st = list(itertools.product([1,-1],[1,-1]))
def seam(s, rho):
    k = math.atanh(rho); al = math.log(1+rho) - k  # 1+rho*ab = exp(al + k ab)
    S = np.zeros((4,4))
    for i,(a0,a1) in enumerate(st):
        for j,(b0,b1) in enumerate(st):
            S[i,j] = math.exp(2*al + k*((1-s)*(a0*b0+a1*b1) + s*(a0*b1+a1*b0)))/4
    return S
def logZ(s,t,D,rho):
    h = D//2
    T = seam(0,rho)
    M = seam(s,rho) @ np.linalg.matrix_power(T,h-1) @ seam(t,rho) @ np.linalg.matrix_power(T,D-h-1)
    return math.log(np.trace(M))
def mixed(a0,a1,b0,b1,D,rho):
    return logZ(a1,b1,D,rho)-logZ(a1,b0,D,rho)-logZ(a0,b1,D,rho)+logZ(a0,b0,D,rho)
def cov(s,t,D,rho,e=1e-4):
    return mixed(s-e,s+e,t-e,t+e,D,rho)/(4*e*e)
print("check psd seam s=1/8,1/4,1/2 min eig:",[round(min(np.linalg.eigvalsh(seam(s,0.9))),6) for s in (0.125,0.25,0.5)])
print("seam s=0.75 min eig (expected negative):",round(min(np.linalg.eigvalsh(seam(0.75,0.9))),6))
print("D  rho  whole(2A per chain)  Q=2*Delta(1/8)  Q/whole  Cov00*|Q|  Delta(1/2)corner")
for D in [4,8,16,32,64,128,256,1024,4096]:
    rho = 2**(-1.0/D)
    whole = mixed(0,1,0,1,D,rho)
    Q = 2*mixed(0,0.125,0,0.125,D,rho)
    c00 = cov(1e-4+1e-4,1e-4+1e-4,D,rho)
    half = mixed(0,0.5,0,0.5,D,rho)
    print(D, round(rho,6), round(whole,6), round(Q,6), round(Q/whole,4), "%.3e"%(c00/32), round(half,6))
print("exact whole 2 log(9/5) =", 2*math.log(9/5))
# sign of the integrand on a grid (diagonal and off-diagonal), D=64
D=64; rho=2**(-1/D)
g=[0.02,0.06,0.1,0.25,0.45,0.55,0.75,0.9,0.98]
neg=[(s,t) for s in g for t in g if cov(s,t,D,rho)<0]
print("grid points with negative Cov at D=64:",neg)
print("diag Cov at s=t:",[ "%.3e"%cov(s,s,D,rho) for s in g])
