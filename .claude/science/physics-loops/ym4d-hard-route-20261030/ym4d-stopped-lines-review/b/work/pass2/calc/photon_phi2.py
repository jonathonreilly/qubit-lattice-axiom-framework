# Free compact U(1) (no monopoles) on the periodic D^4 lattice, own derivation:
# log Z(D) = -(3/2)(V-1) log(2 pi b) + 2 log D - S(D) + 6 log theta(b),
# S(D) = sum over p != 0 of log lambda_p, lambda_p = sum_mu 4 sin^2(p_mu/2),
# theta(b) = sum_m exp(-2 pi^2 b m^2).  Phi_2 = 16 log Z(D) - log Z(2D).
import numpy as np, math
def S(D):
    k=np.arange(D//2+1); a=4*np.sin(math.pi*k/D)**2
    w=np.full(k.size,2.0); w[0]=1.0
    if D%2==0: w[-1]=1.0
    A=(a[:,None]+a[None,:]).ravel(); W=(w[:,None]*w[None,:]).ravel()
    tot=0.0
    for x,v in zip(A,W):
        lam=x+A; m=lam>0
        tot+=v*float(np.dot(W[m],np.log(lam[m])))
    return tot
def theta(b): return 1+2*sum(math.exp(-2*math.pi**2*b*m*m) for m in range(1,60))
c0=None; out=[]
for D in (3,4,8,16,32,64):
    r=30*math.log(D)-2*math.log(2)-16*S(D)+S(2*D)
    out.append((D,r)); print(D,"box part",round(r,6),flush=True)
lim=(4*out[-1][1]-out[-2][1])/3
print("limit (one extrapolation step)",round(lim,5))
for D,r in out: print(D,"(box part - limit) D^2 =",round((r-lim)*D*D,2))
for b in (0.5,1.0,10.0):
    print("b =",b,"limit of Phi_2 =",round(15*(1.5*math.log(2*math.pi*b)+6*math.log(theta(b)))+lim,2))
