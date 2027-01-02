# Guide: exact finite positive transfers T_b(x,y)=exp(-b(h(x)+h(y))/2-b|p_x-p_y|^2/2).
# Tests the direction and the constants of (D),(N),(P),(U1),(CA),(CB),(CC) of the return. No proof input.
import numpy as np, os
assert os.environ.get("OPENBLAS_NUM_THREADS")=="1"
rng=np.random.default_rng(11)
def fam(n):
    p=rng.standard_normal((n,2))*rng.uniform(.3,2); h=rng.uniform(0,2,n)*rng.uniform(0,1.5)
    c=((p[:,None]-p[None])**2).sum(-1)/2
    return (h[:,None]+h[None])/2+c      # one-step cost
worst={}
def rec(k,v): worst[k]=max(worst.get(k,-9),v)
cnt=0
for trial in range(4000):
    n=int(rng.integers(2,8)); H=fam(n); b=np.exp(rng.uniform(-1.5,3)); D=int(rng.choice([4,8,16]))
    T=np.exp(-b*H); lam,V=np.linalg.eigh(T); o=np.argsort(-lam); lam=lam[o]; V=V[:,o]
    if lam[-1]<1e-13: 
        keep=lam>1e-13
    else: keep=np.ones(n,bool)
    if (np.abs(np.diff(lam[keep]))<1e-9*lam[0]).any(): continue
    T1=-H*T; d=np.einsum('xi,xy,yi->i',V,T1,V)
    r=lam/lam[0]; k=np.where(keep,D*d/np.where(keep,lam,1),0.); 
    s=(np.where(keep,r,0)[1:]**D).sum(); w=(np.where(keep,r,0)**D)
    V2=(w[1:]*(k[1:]-k[0])**2).sum()
    if s<1e-12: continue
    cnt+=1
    # tilted powers: moments of total cost over periodic chain of D steps
    N=lambda M: M/lam[0]
    A=N(T); A1=N(H*T); A2=N(H*H*T)
    def chain(m):   # kernels sum over m steps: Z, first, second moments of H_m
        Z=np.eye(n);F=np.zeros((n,n));S=np.zeros((n,n))
        for _ in range(m):
            Z,F,S=Z@A,F@A+Z@A1,S@A+2*F@A1+Z@A2
        return Z,F,S
    Z,F,S=chain(D); z=np.trace(Z); var=np.trace(S)/z-(np.trace(F)/z)**2
    rec('(P)  V^2/(1+s)^2 / f"',V2/(1+s)**2/var)
    Zh,Fh,Sh=chain(D//2); P=Zh*Zh.T/z                      # joint law of two antipodal slices
    cv=2*(P*(Sh/Zh-(Fh/Zh)**2)).sum()
    rec('(U1) V^2/(1+s)^2 / (f"-E condVar)',V2/(1+s)**2/(var-cv))
    # (D),(N): one-step insertion Y(x,y), l=1
    Y=rng.standard_normal((n,n)); TY=N(Y*T); y=np.where(keep,np.einsum('xi,xy,yi->i',V,TY,V)/np.where(keep,r,1),0)
    for m in (2,4):
        En=(np.abs(Y)**m*A*np.linalg.matrix_power(A,D-1).T).sum()/z
        rec(f'(N) m={m}',(w*np.abs(y)**m).sum()/((1+s)*En))
    Om=V[:,0]*np.sign(V[:,0].sum()); nu=Om**2; Pd=A*Om[None]/Om[:,None]
    lnl=lambda bb: np.log(np.linalg.eigvalsh(np.exp(-bb*H))[-1])
    # phi''=limit variance: use resolvent formula exactly
    dd=V.T@T1@V; phi2=(V[:,0]@(H*H*T)@V[:,0])/lam[0]-(dd[0,0]/lam[0])**2+2*sum(dd[0,j]**2/lam[0]/(lam[0]-lam[j]) for j in range(1,n))
    for i in range(1,n):
        if not keep[i] or r[i]<1e-6: continue
        f=V[:,i]/Om; m4=(nu*f**4).sum(); c=(nu*f**3).sum(); v=m4-1-c*c; de=1-r[i]
        lhs=(nu*f**2*(f**2-Pd@f**2)).sum(); rec('(CA)',lhs/(4/3*de*m4))
        if v>1e-9:
            rs=1-de*(4*m4/3-c*c)/v
            if rs>0: rec('(CB) (e^-x+r*^D)/s',(r[i]**D+rs**D)/s)
        for m in (1,2,3,D):
            Zm,Fm,Sm=chain(m); pj=Om[:,None]*Zm*Om[None]
            Psi=phi2-(pj*(Sm/Zm-(Fm/Zm)**2)).sum()/m
            B=(nu*f**2*(np.linalg.matrix_power(Pd,m)@f**2)).sum()-r[i]**(2*m)*m4
            up=D*D/m*r[i]**(-2*m)*Psi*B
            if up>1e-10*max(1,k.max()**2): rec(f'(CC) m={"D" if m==D else m}',(k[i]-k[0])**2/up)
            rec('(CC) B/((1-r^2m)m4)',B/((1-r[i]**(2*m))*m4))
print("families used",cnt)
for k_ in worst: print(f"{k_:45s} largest ratio lhs/rhs = {worst[k_]:.6f}")
