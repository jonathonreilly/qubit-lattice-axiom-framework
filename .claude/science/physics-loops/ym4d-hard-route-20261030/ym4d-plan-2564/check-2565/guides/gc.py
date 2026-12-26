# G-C: suspension of the z-circle with a neck. Guide only (see CRITERIA.txt).
import numpy as np
from scipy.linalg import eigh
def build(T,R,eps,W):
    x=np.abs(2*np.arange(R)/(R-1)-1); D=eps**(1-x)
    V=lambda j,k:(j%T)*R+k; S=T*R; N=T*R+1; nv=T*R+2
    w0=np.concatenate([np.tile(D,T),[W*T,W*T]])
    # block row j: R+1 radial edges, then R z-edges
    b=2*R+1; ne=T*b; w1=np.zeros(ne); d0=np.zeros((ne,nv))
    rad=lambda j,k:(j%T)*b+k            # k=0: S-(j,0); k=1..R-1: (j,k-1)-(j,k); k=R: (j,R-1)-N
    ze=lambda j,k:(j%T)*b+R+1+k
    Dr=np.concatenate([[1.0],np.sqrt(D[:-1]*D[1:]),[1.0]])
    for j in range(T):
        for k in range(R+1):
            a=S if k==0 else V(j,k-1); c=N if k==R else V(j,k)
            d0[rad(j,k),a]-=1; d0[rad(j,k),c]+=1; w1[rad(j,k)]=Dr[k]
        for k in range(R):
            d0[ze(j,k),V(j,k)]-=1; d0[ze(j,k),V(j+1,k)]+=1; w1[ze(j,k)]=D[k]
    faces=[]; w2=[]
    for j in range(T):
        for k in range(R+1):   # face between radial edges k at j and j+1
            f=np.zeros(ne); f[rad(j,k)]+=1; f[rad(j+1,k)]-=1
            if k<R: f[ze(j,k)]+=1
            if k>0: f[ze(j,k-1)]-=1
            faces.append(f); w2.append(Dr[k])
    d1=np.array(faces); w2=np.array(w2)
    assert np.abs(d1@d0).max()<1e-12
    # work with orthonormalized one-forms y = sqrt(w1) u
    s1=np.sqrt(w1)
    dn=(np.sqrt(w2)[:,None]*d1)/s1[None,:]
    de=(d0.T*s1[None,:])/np.sqrt(w0)[:,None]
    Q=dn.T@dn+de.T@de
    return Q,de,d0,w0,w1,b
def windows(n,d):
    T=n*d; return [[(i*d+o)%T for o in range(-d+1,d)] for i in range(n)]
def idx(rows,b): return np.array([r*b+a for r in rows for a in range(b)])
def ptop(Q,ws,J,b,inv):
    rows=[];seen=set()
    for i in J:
        for r in ws[i]:
            if r not in seen: seen.add(r);rows.append(r)
    I=idx(rows,b); pos={v:k for k,v in enumerate(I)}; QJ=Q[np.ix_(I,I)]
    S=np.zeros_like(QJ)
    for off,i in enumerate(J):
        K=np.array([pos[v] for v in idx(ws[i],b)]); S[np.ix_(K,K)]+=np.linalg.inv(QJ[np.ix_(K,K)])
    C=np.linalg.cholesky(QJ); M=C.T@S@C
    return np.linalg.eigvalsh((M+M.T)/2)
R=9;W=1.0;d=4
print('columns: eps | one-form gap | circle bottom of A | patch g_m, m=3,4,5 | g_m/(1-cos) | sum R_window(dv)/Var(v) | R_circle(dv)/Var(v)')
for eps in (1.0,1e-1,1e-2,1e-3,1e-4,1e-5):
    out=[];bott=None
    for m in (3,4,5):
        n=2*m+5;T=n*d
        Q,de,d0,w0,w1,b=build(T,R,eps,W); ws=windows(n,d)
        g=ptop(Q,ws,list(range(m)),b,None)[0]; out.append(g/(1-np.cos(np.pi/(m+1)))); 
        if m==3:
            gap=np.linalg.eigvalsh(Q)[0]; bott=ptop(Q,ws,list(range(n)),b,None)[0]
            # v: harmonic potential between the poles
            L=d0.T@(w1[:,None]*d0); nv=L.shape[0]; inn=np.arange(nv-2)
            v=np.zeros(nv); v[-1]=1; v[inn]=np.linalg.solve(L[np.ix_(inn,inn)],-L[inn,-1])
            mean=(w0@v)/w0.sum(); var=(w0@(v-mean)**2)
            y=np.sqrt(w1)*(d0@v)
            Rc=y@np.linalg.solve(Q,y); Rw=0
            for i in range(n):
                K=idx(ws[i],b); Rw+=y[K]@np.linalg.solve(Q[np.ix_(K,K)],y[K])
            res=y@y
    print('%.0e | %.3e | %.3e | %s | %.3e | %.10f | |dv|^2/Var %.3e'%(eps,gap,bott,' '.join('%.5f'%z for z in out),Rw/var,Rc/var,res/var))
