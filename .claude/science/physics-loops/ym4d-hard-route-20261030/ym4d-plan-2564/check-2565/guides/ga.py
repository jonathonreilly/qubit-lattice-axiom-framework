# G-A: finite-dimensional test of PLAN (10)-(14). Guide only.
import numpy as np, sys
from scipy.linalg import eigh, null_space
rng=np.random.default_rng(2565)
def windows(n,d):           # rows of window i (open interval between pins i-1 and i+1), T=n*d, pins at i*d
    T=n*d
    return [[(i*d+o)%T for o in range(-d+1,d)] for i in range(n)]
def idx(rows,p): return np.array([r*p+a for r in rows for a in range(p)])
def union(ws,J,T):
    s=[];seen=set()
    for i in J:
        for r in ws[i]:
            if r not in seen: seen.add(r); s.append(r)
    return s
def makeQ(T,p,q,pen,couple,mass):
    # massless-like coupling between rows with random positive blocks, plus penalty on ker B
    Q=np.zeros((T*p,T*p)); Bs=[]; Ns=[]
    for t in range(T):
        B=rng.normal(size=(q,p)); Bs.append(B); N=null_space(B); Ns.append(N)
        u=(t+1)%T
        L=rng.normal(size=(p,p))*couple; S=np.eye(p)+L@L.T
        R=np.linalg.qr(rng.normal(size=(p,p)))[0] if rng.random()<.3 else np.eye(p)
        i=slice(t*p,(t+1)*p); j=slice(u*p,(u+1)*p)
        Q[i,i]+=S; Q[j,j]+=R.T@S@R; Q[i,j]-=S@R; Q[j,i]-=(S@R).T
        Q[i,i]+=mass*np.eye(p)+pen*N@N.T
    return Q,Bs,Ns
def patch(Q,ws,J,p,T):
    rows=union(ws,J,T); I=idx(rows,p); QJ=Q[np.ix_(I,I)]
    pos={v:k for k,v in enumerate(I)}
    S=np.zeros_like(QJ)
    for i in J:
        K=np.array([pos[v] for v in idx(ws[i],p)])
        S[np.ix_(K,K)]+=np.linalg.inv(QJ[np.ix_(K,K)])
    # eigenvalues of S*QJ  = generalized problem S x = lam QJ^{-1} x
    lam=eigh(S,np.linalg.inv(QJ),eigvals_only=True)
    return lam,rows,I,QJ,S
def Kconst(QJ,S,rows,Bs,p,q):
    B=np.zeros((len(rows)*q,len(rows)*p))
    for k,r in enumerate(rows): B[k*q:(k+1)*q,k*p:(k+1)*p]=Bs[r]
    num=B@np.linalg.inv(QJ)@B.T; den=B@S@B.T
    return eigh(num,den,eigvals_only=True)[-1]
def epsN(Q,Ns,rows,groups,p):
    # cost of splitting ker B into the groups (each row assigned once)
    cols=[];g=[]
    for gi,G in enumerate(groups):
        for r in G:
            for a in range(Ns[r].shape[1]):
                v=np.zeros(Q.shape[0]); v[r*p:(r+1)*p]=Ns[r][:,a]; cols.append(v); g.append(gi)
    N=np.array(cols).T; g=np.array(g); F=N.T@Q@N; D=F*(g[:,None]==g[None,:])
    return eigh(D,F,eigvals_only=True)[-1]-1
bad=0;tot=0;worst=0;stat=[]
for trial in range(140):
    p=int(rng.integers(2,4)); q=int(rng.integers(1,p)); d=int(rng.integers(1,4)); m=int(rng.integers(3,6)); n=2*m+5
    T=n*d; mass=10.0**rng.uniform(-4,1); pen=10.0**rng.uniform(1,4); cp=rng.uniform(0,1)
    Q,Bs,Ns=makeQ(T,p,q,pen,cp,mass); ws=windows(n,d)
    gs=[];c=np.cos(np.pi/(m+1))
    for s in range(n):
        J=[(s+i)%n for i in range(m)]
        lam,rows,I,QJ,S=patch(Q,ws,J,p,T); g=lam[0]; gs.append(g)
        if s<3:
            K=Kconst(QJ,S,rows,Bs,p,q)
            groups=[];seen=set()
            for i in J:
                G=[r for r in ws[i] if r not in seen]; seen|=set(G); groups.append(G)
            e=epsN(Q,Ns,rows,groups,p); cost=K+(1+e)*(1+np.sqrt(2*K))**2
            tot+=1; worst=max(worst,(1/g)/cost)
            if 1/g>cost*(1+1e-8): bad+=1
            if K<1-1e-9: bad+=1; print('K<1?',K)
    lam,_,_,_,_=patch(Q,ws,list(range(n)),p,T); g=min(gs)
    if g>1-c:
        low=(g-(1-c))/(c+g*(1-c)/4); tot+=1
        if lam[0]<low*(1-1e-8): bad+=1
        stat.append(lam[0]/low)
    if lam[-1]>3+1e-9: bad+=1
print('instances',tot,'violations',bad,'largest (1/g)/cost',round(worst,4),'smallest circle/lower-bound',round(min(stat),4),'n used',len(stat))
# massless chain
for m in (3,4,5,6):
    for d in (1,2,5):
        n=2*m+5;T=n*d;Q=np.zeros((T,T))
        for t in range(T):
            u=(t+1)%T; Q[t,t]+=1;Q[u,u]+=1;Q[t,u]-=1;Q[u,t]-=1
        lam,rows,I,QJ,S=patch(Q,windows(n,d),list(range(m)),1,T)
        K=eigh(np.linalg.inv(QJ),S,eigvals_only=True)[-1]
        print('chain m',m,'d',d,'g-(1-cos)=%.2e'%(lam[0]-(1-np.cos(np.pi/(m+1)))),'K*(1-cos)=%.12f'%(K*(1-np.cos(np.pi/(m+1)))))
