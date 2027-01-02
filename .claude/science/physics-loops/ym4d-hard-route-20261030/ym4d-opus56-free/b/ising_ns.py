# 2D Ising on periodic L1 x L2 tori, exact twisted partition functions by dense transfer matrix.
# Sector traces Z_{chi,m}(t;b): m = antiperiodic seam in space, chi = parity under global flip.
# Test (NS): N_j(R+e_i) <= N_i(R) N_j(R), N_j = trace over (chi=0,m=0) with time axis j.
import numpy as np, itertools, sys
def spectra(b,K):
    n=1<<b
    s=1-2*((np.arange(n)[:,None]>>np.arange(b))&1)   # n x b
    res={}
    # temporal kernel per bond e^{K(s s'-1)}
    ov=(s@s.T)                                        # sum_x s_x s'_x
    kin=np.exp(K*(ov-b))
    for m in (0,1):
        nb=np.roll(s,-1,axis=1).copy()
        if m: nb[:,-1]*=-1
        e=(s*nb).sum(1)-b
        w=np.exp(0.5*K*e)
        T=w[:,None]*kin*w[None,:]
        # parity projector: basis (|s>+-|-s>)/sqrt2, representative s with top bit 0
        half=n//2; idx=np.arange(half); fl=(n-1)-idx
        A=T[np.ix_(idx,idx)]; B=T[np.ix_(idx,fl)]
        for chi,sg in ((0,1),(1,-1)):
            ev=np.linalg.eigvalsh(A+sg*B)
            res[(chi,m)]=np.clip(ev,0,None)
    return res
def main(Ks,bmax):
    out=[]
    for K in Ks:
        sp={b:spectra(b,K) for b in range(3,bmax+1)}
        def Z(t,b,x): return float((sp[b][x]**t).sum())
        def N(t,b): return Z(t,b,(0,0))
        worst=0; worstS=0; dom=0; cross=0
        for a in range(3,bmax+1):
            for b in range(3,bmax+1):
                # crossing: N(a;b) = 1/2 sum_x Z_x(b;a)
                c=0.5*sum(Z(b,a,x) for x in sp[a]); cross=max(cross,abs(c/N(a,b)-1))
                dom=max(dom,max(Z(b,a,x) for x in sp[a])/N(b,a))
                # N_j(R+e_i): time a on space 2b  <= N(b;a) N(a;b)
                if 2*b<=bmax:
                    worst=max(worst,N(a,2*b)/(N(b,a)*N(a,b)))
                # via crossing for any b: N(a;2b)=1/2 sum Z_x(2b;a)
                v=0.5*sum(Z(2*b,a,x) for x in sp[a])
                worstS=max(worstS,v/(N(b,a)*N(a,b)))
        print(f"K={K:.4f} crossing err {cross:.1e}  max Z_x/Z_00 {dom:.12f}  max ratio NS (direct) {worst:.6f}  (crossed) {worstS:.6f}")
if __name__=="__main__":
    Kc=0.5*np.log(1+np.sqrt(2))
    main([0.1,0.3,0.40,Kc,0.46,0.6,1.0],10)
