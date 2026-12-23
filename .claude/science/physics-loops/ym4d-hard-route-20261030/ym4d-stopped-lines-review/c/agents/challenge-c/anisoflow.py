# One-loop running of SU(2) Yang-Mills with L = sum_{mu<nu} beta_mu_nu |F_mu_nu|^2/8 for general plaquette couplings
# (planes 01: A1, 23: A2, mixed: B).  Constant abelian background F in plane (a,b); matrix-valued Moyal expansion to order F^2.
# d beta_ab/d log L = - rate_ab.   Isotropic: 11/(3 pi^2).
import numpy as np, sys
pi=np.pi
def sphere(n1=24,nf=24):
    x,w=np.polynomial.legendre.leggauss(n1); c=(x+1)/2; w=w/2     # c = k0^2+k1^2 on S^3, uniform
    f=(np.arange(nf)+0.5)*2*pi/nf
    C,P,Q=np.meshgrid(c,f,f,indexing='ij'); W=np.einsum('i,j,k->ijk',w,np.full(nf,1/nf),np.full(nf,1/nf))
    r=np.sqrt(C); s=np.sqrt(1-C)
    k=np.stack([r*np.cos(P),r*np.sin(P),s*np.cos(Q),s*np.sin(Q)],-1).reshape(-1,4)
    return k,W.reshape(-1)
KS,WS=sphere()
def rate(beta,plane,kappa=None,wg=None,ns=40):
    a,b=plane
    # gauge fixing kappa |sum w_mu D_mu phi_mu|^2
    if wg is None: wg=np.ones(4)
    if kappa is None: kappa=1.0
    k=KS; n=len(k)
    def Msym(k):
        M=np.zeros((len(k),4,4))
        for m in range(4):
            for v in range(4):
                if m!=v:
                    M[:,v,v]+=beta[m,v]*k[:,m]**2
                    M[:,v,m]-=beta[m,v]*k[:,m]*k[:,v]
        g=wg*k
        M+=kappa*np.einsum('ni,nj->nij',g,g)
        return M
    def dM(k,q):   # derivative w.r.t. k_q (linear in k)
        D=np.zeros((len(k),4,4))
        for m in range(4):
            for v in range(4):
                if m!=v:
                    if q==m: D[:,v,v]+=2*beta[m,v]*k[:,m]
                    if q==m: D[:,v,m]-=beta[m,v]*k[:,v]
                    if q==v: D[:,v,m]-=beta[m,v]*k[:,m]
        g=wg*k; e=np.zeros(4); e[q]=wg[q]
        D+=kappa*(np.einsum('i,nj->nij',e,g)+np.einsum('ni,j->nij',g,e))
        return D
    def ddM(q,r):  # constant second derivative
        D=np.zeros((4,4))
        for m in range(4):
            for v in range(4):
                if m!=v:
                    if q==m and r==m: D[v,v]+=2*beta[m,v]
                    if (q==m and r==v) or (q==v and r==m): D[v,m]-=beta[m,v]
        eq=np.zeros(4); eq[q]=wg[q]; er=np.zeros(4); er[r]=wg[r]
        D+=kappa*(np.outer(eq,er)+np.outer(er,eq))
        return D
    # F_ab = 1.  Theta_ab = -F_ab
    Th=np.zeros((4,4)); Th[a,b]=-1.; Th[b,a]=1.
    N=np.zeros((4,4),complex)
    # entry (nu,mu): i F_mu_nu (3/2 beta + 1/2 kappa w w)
    N[b,a]=1j*(1.5*beta[a,b]+0.5*kappa*wg[a]*wg[b]); N[a,b]=-N[b,a]
    M=Msym(k); d={q:dM(k,q) for q in (a,b)}; dd={(q,r):ddM(q,r) for q in (a,b) for r in (a,b)}
    # terms without lambda
    G=np.linalg.inv(M)
    t2=-0.5*np.einsum('nij,jk,nkl,li->n',G,N,G,N)
    G1=np.zeros_like(G,complex)
    for (p,q) in ((a,b),(b,a)):
        G1+=0.5j*Th[p,q]*(G@d[p]@G@d[q]@G)
    t1=np.einsum('nij,ji->n',G1,N)
    # Tr log* M at second order: -int dlam tr G2(lam)
    x,w=np.polynomial.legendre.leggauss(ns); s=(1+x)/(1-x); ws=w*2/(1-x)**2
    def trlog2(M,d,dd,dim):
        I=np.eye(dim); tot=np.zeros(len(M),complex)
        for lam,wl in zip(s,ws):
            G=np.linalg.inv(M+lam*I)
            dG={q:-G@d[q]@G for q in d}
            g1=lambda G_:sum(0.5j*Th[p,q]*(G@d[p]@G@d[q]@G) for (p,q) in ((a,b),(b,a)))
            def dG1(r):
                out=0
                for (p,q) in ((a,b),(b,a)):
                    f=0.5j*Th[p,q]
                    out=out+f*(dG[r]@d[p]@G@d[q]@G+G@dd[(p,r)]@G@d[q]@G+G@d[p]@dG[r]@d[q]@G+G@d[p]@G@dd[(q,r)]@G+G@d[p]@G@d[q]@dG[r])
                return out
            def ddG(r,t):
                return G@d[t]@G@d[r]@G-G@dd[(r,t)]@G+G@d[r]@G@d[t]@G
            S=0
            for (p,q) in ((a,b),(b,a)):
                S=S+0.5j*Th[p,q]*(d[p]@dG1(q))
            for (p,q) in ((a,b),(b,a)):
                for (r,t) in ((a,b),(b,a)):
                    S=S-(1/8.)*Th[p,q]*Th[r,t]*(dd[(p,r)]@ddG(q,t))
            G2=-G@S
            tot-=wl*np.einsum('nii->n',G2)
        return tot
    t3=trlog2(M,d,dd,4)
    # ghost: sum w_mu k_mu^2
    Mg=np.einsum('i,ni->n',wg,k**2)[:,None,None]
    dg={q:(2*wg[q]*k[:,q])[:,None,None] for q in (a,b)}
    ddg={(q,r):np.array([[2*wg[q]*(q==r)]]) for q in (a,b) for r in (a,b)}
    tg=trlog2(Mg,dg,ddg,1)
    tot=(t1+t2+t3-2*tg)
    val=(WS*tot).sum()
    # Gamma1/F^2 = val * (2 pi^2)/(2 pi)^4 * log(Lam/m); beta_eff = beta + 8 Gamma1/F^2
    return (8*val*(2*pi**2)/(2*pi)**4)
def bmat(A1,A2,B):
    M=np.full((4,4),float(B)); M[0,1]=M[1,0]=A1; M[2,3]=M[3,2]=A2; np.fill_diagonal(M,0); return M
if __name__=="__main__":
    b1=11/(3*pi**2)
    print("iso ",rate(bmat(1,1,1),(0,1)),rate(bmat(1,1,1),(0,2)),"expect",-b1)
    print("iso other gauge",rate(bmat(1,1,1),(0,1),kappa=1.7,wg=np.array([1,1.3,.8,1.1])))
    for z in (1.02,0.98,0.8):
        A=np.sqrt(z); 
        a=rate(bmat(A,A,1),(0,1)); a2=rate(bmat(A,A,1),(0,1),kappa=1.3,wg=np.array([1,1.2,.9,1.1])); b=rate(bmat(A,A,1),(0,2)); b2=rate(bmat(A,A,1),(0,2),kappa=0.8)
        print("z",z,"a",a,a2,"b",b,b2)
