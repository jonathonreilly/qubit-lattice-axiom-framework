# GUIDE (floating point). Tests of the half-period bound: |d theta/ds| <= D sqrt(C(D/2)), theta = arccos sqrt(Tr K^2)/(Tr K), K = T^D,
# and of D^2 C(D/2) <= Var(A). T is a positive symmetric transfer matrix, T' its slab insertion.
import numpy as np
rng=np.random.default_rng(1)
def quant(T,T1,D,T2=None):
    w,U=np.linalg.eigh(T); s=w.max(); w=np.clip(w/s,1e-300,None); M=U.T@T1@U/s
    Z=(w**D).sum(); p=w**D/Z; q=(p*p).sum(); k=D*np.diag(M)/w
    c=(p*k).sum()/D; Mc=M-c*np.diag(w)
    dd=2*((p*k).sum()-(p*p*k).sum()/q)                      # exact derivative of delta=-log q
    delta=-np.log(q); th=np.arccos(np.sqrt(q)); dth=dd/(2*np.tan(th))
    a=D//2-1; h=w**a; C=(np.outer(h,h)*Mc**2).sum()/Z       # Cov(B_0;B_{D/2})
    Var=None
    if T2 is not None:
        Cs=[(np.outer(w**(t-1),w**(D-t-1))*Mc**2).sum()/Z for t in range(1,D)]
        C0=((w**(D-1))*np.diag(U.T@T2@U)/s).sum()/Z-c*c
        Var=D*(C0+sum(Cs))
    return delta,th,dth,D*np.sqrt(C),Var
def spin(L,s,q=2,s2=None):
    n=q**L; X=np.array([[ (i//q**k)%q for k in range(L)] for i in range(n)])
    e=(X==np.roll(X,1,1)).sum(1).astype(float); B=np.zeros((n,n))
    for k in range(L): B+=(X[:,k][:,None]==X[:,k][None,:])
    B+=(e[:,None]+e[None,:])/2; T=np.exp(s*(B-2*L)); return T,B*T,B*B*T
def fd(L,s,D,q,h=1e-5):
    f=lambda x: (lambda w: np.arccos(np.sqrt(((w/w.max())**(2*D)).sum())/((w/w.max())**D).sum()))(np.linalg.eigvalsh(spin(L,x,q)[0]))
    return (f(s+h)-f(s-h))/(2*h)
bad=0;n=0;best=0
for _ in range(4000):
    m=rng.integers(2,9); G=rng.normal(size=(m,m)); T=G@G.T+1e-3*np.eye(m); H=rng.normal(size=(m,m))*rng.choice([.1,1,10]); H=H+H.T
    D=2*rng.integers(1,8); d,th,dth,b,_v=quant(T,H,D); n+=1; r=abs(dth)/b; best=max(best,r); bad+= r>1+1e-9
print("random families:",n,"violations",bad,"largest ratio |theta'|/bound %.4f"%best)
for q,name,Ls in((2,"Ising 2D",(4,6,8,10)),(5,"Potts q=5",(2,4)),(2,"Ising 2D",())):
    sc=np.log(1+np.sqrt(q))
    for L in Ls:
        for f in (.6,.9,1.0,1.1):
            s=sc*f; T,T1,T2=spin(L,s,q); d,th,dth,b,V=quant(T,T1,L,T2)
            print(f"{name:10s} L=D={L:2d} s/sc={f:.1f} delta={d:.3e} theta'={dth:9.4f} fd={fd(L,s,L,q):9.4f} bound={b:9.4f} sqrtVar={np.sqrt(V):9.4f} ok={abs(dth)<=b*(1+1e-9)<=np.sqrt(V)*(1+1e-6)}")
