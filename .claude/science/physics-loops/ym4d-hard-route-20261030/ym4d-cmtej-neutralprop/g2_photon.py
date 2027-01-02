# G2: free lattice photon neutral thermal sums (guide only)
import numpy as np, math
def logZ(L, t, cap=None):
    # log(1+theta) = -2 sum_{k != 0} log(1 - exp(-t*omega_k)) on spatial box L=(L1,L2,L3)
    s2=[np.sin(np.pi*np.arange(Li)/Li)**2 for Li in L]  # sin^2(k/2), k=2 pi j/L
    idx=[np.arange(Li) for Li in L]
    if cap is not None:  # partial sum over |j|_inf <= cap (all terms positive: lower bound)
        sel=[np.r_[0:cap+1, Li-cap:Li] if 2*cap+1<Li else np.arange(Li) for Li in L]
        s2=[s2[i][sel[i]] for i in range(3)]
    a=s2[0][:,None]+s2[1][None,:]
    tot=0.0
    for c in s2[2]:
        x=a+c
        om=np.arccosh(1+2*x)
        with np.errstate(divide='ignore'):
            v=np.log1p(-np.exp(-t*om))
        v[x==0]=0.0
        tot+=v.sum()
    return -2*tot
print("(a) aspect-two neutral photon form W0 = 8 th0 + 4 th1 + 2 th2 + th3 at period D")
for D in [8,12,16,24,32,48,64]:
    th=[math.expm1(logZ(((2*D,)*j)+((D,)*(3-j)),D)) for j in range(4)]
    W=8*th[0]+4*th[1]+2*th[2]+th[3]
    print(f"D={D:3d} th=({th[0]:.5f},{th[1]:.5f},{th[2]:.5f},{th[3]:.5f}) W0={W:.4f}  W0>1/200: {W>1/200}")
print("(b) one-cube form log(1+s(n/512; n^3))")
for n,cap in [(512,None),(1024,None),(2048,160)]:
    v=logZ((n,n,n),n//512,cap)
    print(f"n={n} u={n//512} log(1+s) {'>=' if cap else '='} {v:.4e}  (log 1.5 = {math.log(1.5):.3f})")
