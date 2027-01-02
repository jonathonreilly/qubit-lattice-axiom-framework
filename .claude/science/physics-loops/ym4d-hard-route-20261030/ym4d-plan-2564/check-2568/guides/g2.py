# Guide G2 for (7): compact U(1) chains (same structure: H, bounded multiplier N; no first-order term).
# (a) one angle, V=-2 beta cos t, high precision.  (b) two angles, double precision, k<=12.
# Ground-state picture: Ht = -(1/beta) Lap + |V'|^2/(4 beta) - V''/(2 beta),  Lt = Ht + Hess V/beta.
# Quotient reported: ||H^k 1_{L<=1}||^{1/k} / (k + k^2/(beta log^2(2+k/beta))).
import sys, math, numpy as np, mpmath as mp, time
law=lambda k,b: k+k*k/(b*math.log(2+k/b)**2)
t0=time.time()
print('(a) one angle, mpmath')
mp.mp.dps=80
def bandsolve(diag,o1,o2,rhs):
    # symmetric pentadiagonal solve by Gaussian elimination without pivoting on a shifted matrix (generic shift)
    n=len(diag); A=[{} for _ in range(n)]
    for i in range(n):
        A[i][i]=diag[i]
        if i+1<n: A[i][i+1]=o1[i]; A[i+1][i]=o1[i]
        if i+2<n: A[i][i+2]=o2[i]; A[i+2][i]=o2[i]
    b=list(rhs)
    for i in range(n):
        for r in (i+1,i+2):
            if r<n and i in A[r]:
                f=A[r].pop(i)/A[i][i]
                for c in (i+1,i+2):
                    if c in A[i]: A[r][c]=A[r].get(c,mp.mpf(0))-f*A[i][c]
                b[r]-=f*b[i]
    x=[mp.mpf(0)]*n
    for i in range(n-1,-1,-1):
        s=b[i]
        for c in (i+1,i+2):
            if c in A[i] and c<n: s-=A[i][c]*x[c]
        x[i]=s/A[i][i]
    return x
def onea(beta,ks):
    kmax=max(ks); M=int(60+3.0*kmax+6*math.sqrt(beta*kmax)); n=np.arange(-M,M+1); N=len(n)
    # H: n^2/beta + beta/2 ; off2 = -beta/4 ; off1 = -1/2.   L: off1 = +1/2
    d=n.astype(float)**2/beta+beta/2
    Ld=np.diag(d)+np.diag([.5]*(N-1),1)+np.diag([.5]*(N-1),-1)+np.diag([-beta/4]*(N-2),2)+np.diag([-beta/4]*(N-2),-2)
    ev,Vv=np.linalg.eigh(Ld); low=[i for i in range(N) if ev[i]<=1]
    B=mp.mpf(beta); D=[mp.mpf(int(i))**2/B+B/2 for i in n]; vecs=[]
    for i in low:
        v=[mp.mpf(float(t)) for t in Vv[:,i]]; lam=mp.mpf(float(ev[i]))
        for it in range(6):
            w=bandsolve([x-lam-mp.mpf(10)**(-60) for x in D],[mp.mpf(1)/2]*(N-1),[-B/4]*(N-2),v)
            for u in vecs:
                c=mp.fdot(u,w); w=[a-c*b for a,b in zip(w,u)]
            s=mp.sqrt(mp.fdot(w,w)); v=[a/s for a in w]
            Lv=[D[j]*v[j]+(v[j-1]/2 if j else 0)+(v[j+1]/2 if j+1<N else 0)-B/4*((v[j-2] if j>1 else 0)+(v[j+2] if j+2<N else 0)) for j in range(N)]
            lam=mp.fdot(v,Lv); res=mp.sqrt(mp.fsum((a-lam*b)**2 for a,b in zip(Lv,v)))
            if res<mp.mpf(10)**(-55): break
        vecs.append(v)
    cur=[list(v) for v in vecs]; out={}
    for k in range(1,kmax+1):
        for q,v in enumerate(cur):
            cur[q]=[D[j]*v[j]-((v[j-1] if j else 0)+(v[j+1] if j+1<N else 0))/2-B/4*((v[j-2] if j>1 else 0)+(v[j+2] if j+2<N else 0)) for j in range(N)]
        if k in ks:
            G=mp.matrix(len(cur)); 
            for a in range(len(cur)):
                for b in range(len(cur)): G[a,b]=mp.fdot(cur[a],cur[b])
            top=max(mp.eigsy(G,eigvals_only=True)) if len(cur)>1 else G[0,0]
            tail=max(abs(c[e]) for c in cur for e in (0,1,-1,-2))/mp.sqrt(top)
            out[k]=(float(mp.power(top,mp.mpf(1)/(2*k))),float(tail))
    return len(low),float(res),out
for beta in (1,2,4,8,16,32):
    ks=[1,2,4,8,16,32,64,96]
    nl,res,o=onea(beta,ks)
    print('beta %3d  low modes %d  residual %.1e'%(beta,nl,res),' '.join('k=%d:%.3f'%(k,o[k][0]/law(k,beta)) for k in ks),' without log: '+' '.join('%.3f'%(o[k][0]/(k+k*k/beta)) for k in ks[-3:]),' edge %.0e'%max(o[k][1] for k in ks)); sys.stdout.flush()
print('(b) two angles, V=-beta[cos t1+cos(t2-t1)+cos t2], double precision')
import scipy.sparse as sp, scipy.sparse.linalg as sla
def twoa(beta,ks,M):
    n=np.arange(-M,M+1); N=len(n); I=sp.identity(N); S=sp.diags([1.0],[1],shape=(N,N)); 
    c=lambda a,b: (sp.kron(S if a==1 else (S.T if a==-1 else I), S if b==1 else (S.T if b==-1 else I)))
    cos=lambda a,b: .5*(c(a,b)+c(-a,-b)); sin=lambda a,b: (c(a,b)-c(-a,-b))/(2j)
    c1,c2,c12=cos(1,0),cos(0,1),cos(-1,1); s1,s2,s12=sin(1,0),sin(0,1),sin(-1,1)
    g1=beta*(s1-s12); g2=beta*(s2+s12)
    lap=sp.kron(sp.diags(n.astype(float)**2),I)+sp.kron(I,sp.diags(n.astype(float)**2))
    H=(lap+.25*(g1@g1+g2@g2))/beta-.5*(c1+c2+2*c12)
    L=sp.bmat([[H+c1+c12,-c12],[-c12,H+c2+c12]]).tocsc(); HH=sp.block_diag([H,H]).tocsr()
    m=12
    while True:
        ev,Z=sla.eigsh(L,k=m,sigma=-0.05,which='LM')
        if ev.max()>1: break
        m*=2
    Z=Z[:,ev<=1]; out={}; cur=Z.copy()
    for k in range(1,max(ks)+1):
        cur=HH@cur
        if k in ks: out[k]=np.linalg.svd(cur,compute_uv=False)[0]**(1/k)
    return Z.shape[1],out
for beta in (1,2,4,8):
    ks=[1,2,4,8,12]; r=[]
    for M in (int(9+5*math.sqrt(beta)),int(13+6*math.sqrt(beta))):
        nl,o=twoa(beta,ks,M); r.append((M,nl,o))
    print('beta %2d low modes %d '%(beta,r[1][1]),' '.join('k=%d:%.3f/%.3f'%(k,r[0][2][k]/law(k,beta),r[1][2][k]/law(k,beta)) for k in ks),' cutoffs',r[0][0],r[1][0]); sys.stdout.flush()
print('seconds %.0f'%(time.time()-t0))
