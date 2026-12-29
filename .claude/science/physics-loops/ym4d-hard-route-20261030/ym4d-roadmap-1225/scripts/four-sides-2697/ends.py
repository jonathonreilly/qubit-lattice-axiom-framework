# Weak-coupling end of the numbers. GUIDE for sizes; the formulas are Laplace asymptotics at isolated flat fields.
import numpy as np, math
def Lam(M):                       # log det' of the lattice Laplacian on the M^4 torus
    s=4*np.sin(np.pi*np.arange(M)/M)**2
    a=(s[:,None]+s[None,:]).ravel()
    tot=0.0
    for x in a: 
        v=a+x
        v=v[v>1e-14]
        tot+=np.log(v).sum()
    return tot
L={M:Lam(M) for M in (1,2,3,4,6,8,12,16,24,32)}
# D for the nondegenerate twist of SU(K^2) (planes 12 and 34), beta -> infinity:
# 15 log n - [16 Lam(KN)-Lam(2KN)] + [16 Lam(N)-Lam(2N)]
print("D_t(N; beta=inf) for SU(K^2):")
for K in (2,3,4):
    row=[]
    for N in (1,2,3,4,8):
        if all(m in L for m in (N,2*N,K*N,2*K*N)):
            row.append((N,round(15*math.log(K*K)-(16*L[K*N]-L[2*K*N])+(16*L[N]-L[2*N]),3)))
    print(" K=%d n=%d"%(K,K*K),row)
# continuum value of S_tw for SU(n), twist (k,k,k) in the three space planes, neutral states (side = time)
def Stw(n,k,R=14):
    # colours (a,b): phases from Omega_i; use character sum: chi_adj(v)= n^2 [v parallel to (1,1,1) mod n] - 1
    # vacuum energy: -E0 = (1/pi^2) sum' chi_adj(v)/|v|^4
    r=np.arange(-R*2,R*2+1); X,Y,Z=np.meshgrid(r,r,r,indexing='ij'); q=(X*X+Y*Y+Z*Z).astype(float)
    q[q==0]=np.inf
    par=((X-Y)%n==0)&((Y-Z)%n==0)
    chi=n*n*par-1.0
    E=(chi/q**2).sum()/math.pi**2
    # tail of the sum: mean of chi is n^2/n^2-1 = 0, so the tail is small
    # neutral trace: average over electric twists c in Z_n^3 of prod (1-phase e^-w)^-2 over colours and momenta
    cols=[]
    for a in range(n):
        for b in range(n):
            if (a,b)!=(0,0): cols.append((a,b))
    # momenta 2 pi (m + s/n), s=(s1,s2,s3) with s1+s2+s3=0 mod n, s!=0  (k=1 up to relabelling)
    out=0.0; tot=0.0
    ss=[(a,b,(-a-b)%n) for (a,b) in cols]
    m=np.arange(-3,4); MX,MY,MZ=np.meshgrid(m,m,m,indexing='ij')
    occ=[]
    for s in ss:
        w=2*math.pi*np.sqrt((MX+s[0]/n)**2+(MY+s[1]/n)**2+(MZ+s[2]/n)**2).ravel()
        occ.append((s,np.exp(-w)))
    # electric character of colour s: conjugation by the centre flip c acts on Omega; gluon of colour s carries flux label (a,b)
    logs=[]
    for c1 in range(n):
        for c2 in range(n):
            l=0.0
            for (s,x) in occ:
                ph=np.exp(2j*math.pi*(c1*s[0]+c2*s[1])/n)
                l+= -2*np.log(1-ph*x).sum()
            logs.append(l)
    logs=np.array(logs); th=np.log(np.mean(np.exp(logs)).real)
    return E+th,E,th
print("SU(n), space twist (1,1,1), neutral states, N -> infinity:")
for n in range(2,9):
    S,E,th=Stw(n,1); print(" n=%d  S=%.4f (vacuum %.4f, thermal %.4f)   15 S=%.2f"%(n,S,E,th,15*S))
