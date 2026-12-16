"""Guide only. Angular crossing, with rotating external frames chosen in crossing-plan.md."""
from ctbasis import *
from itertools import combinations_with_replacement
from scipy.linalg import qr
from functools import lru_cache
from collections import defaultdict
import time
def angbase(order):
    p=order%2
    tags=[];rows=[]
    for sign in (1,-1):
        labels=alltags[sign]
        for ia,ib in combinations_with_replacement(range(len(labels)),2):
            a,b=labels[ia],labels[ib]
            _,j,o,_=a;_,k,r,_=b
            if r*o!=(-1)**p or abs(j-k)>order:continue
            va,vb=emb[a],emb[b]
            for m in range(min(j,k)+1):
                if m==0 and (j+k+p)%2:continue
                A=np.outer(va[:,j+m],vb[:,k+m].conj())
                if m:
                    A+=(-1)**(j+k+p)*np.outer(va[:,j-m],vb[:,k-m].conj())
                X=A*(-1j)**order*1j**(k-j)
                assert abs(X.imag).max()<1.e-8
                x=X.real
                tags.append((sign,ia,ib,j,k,m))
                rows.append(x+((-1)**p*x.T if ia!=ib else 0))
    return tags,np.array(rows)
@lru_cache(None)
def powB(t,d,m,level):
    # Only entries through J=4 are needed. 
    top=min(4+level,t)
    J=np.arange(top+1)
    z=d*(1.+t)*m/np.maximum(1,J*(J+1))
    u=J[1:]
    f=(u*u-d*d)*((t+1)**2-u*u)*(u*u-m*m)
    w=np.sqrt(np.where(u>max(d,m),f,0)/(4.*u*u-1))/u
    B=np.diag(z)+np.diag(w,1)+np.diag(w,-1)
    return np.linalg.matrix_power(B,level)
def coeffdict(n):
    F,u,_,_,_=series(max(n+1,2))
    A=defaultdict(float)
    for i in range(1,n+1):
        for j in range(i+1):
            c=u[i-1]/i*math.comb(i,j)*(-1)**(j//2)
            A[(i-j,j,1-j%2,j%2,0)]+=c
    A[(1,0,0,0,0)]-=4
    A[(0,1,0,0,1)]=1.
    out=defaultdict(float);S={(0,0,0,0,0):1.}
    for h in range(n+1):
        for k,a in S.items():out[k]+=a
        V=defaultdict(float)
        for k,a in A.items():
            for v,b in S.items():
                t=tuple(i+j for i,j in zip(k,v))
                if t[0]+t[1]<=n:V[t]+=a*b/(h+1)
        S=V
    return out
def adj(X):return -.5*(np.kron(I,Dz)@X+X@np.kron(Dz,I))
def projection(A,r=3.e-10):
    mask=np.max(abs(A),axis=0)>1e-10
    Y=A[:,mask]
    w=np.flatnonzero(np.max(abs(Y),axis=1)>1.e-10)
    K=Y[w]
    # compress to the column span 
    if K.shape[1]>min(350,K.shape[0]+70):
        rng=np.random.default_rng(4962)
        K=K@rng.standard_normal((K.shape[1],min(350,K.shape[0]+70)))
    U,d,_=np.linalg.svd(K,full_matrices=False)
    R=np.zeros((A.shape[0],(d>d[0]*r).sum()))
    R[w]=U[:,:R.shape[1]]
    return R
class Higher:
    def __init__(self,n=4,con=2,acap=20,show=False):
        self.n=max(n,con+1)
        now=time.monotonic()
        tags=[];rows={}
        for l in range(min(n,acap)+1):
            ts0,B=angbase(l)
            if l==0:
                ts0.insert(0,(0,0,0,0,0,0));B=np.concatenate([M[:1],B])
            rows[l]=B
            tags.extend((l,*tag) for tag in ts0)
        self.tags=tags
        self.levels=np.array([k[0] for k in tags])
        self.H=len(tags)
        self.E0=np.asarray([i for i,x in enumerate(self.levels) if x==0])
        if show:print('shape angles',self.n,[len(x) for x in rows.values()],flush=True)
        U=coeffdict(n)
        loc=[]
        for i in range(n+1):
            for j in range(min(i,acap)+1):
                terms=[(a,l,k,u) for (s,h,a,l,k),u in U.items() if s==i-j and h==j and abs(u)>1e-12]
                if not terms:continue
                pieces=defaultdict(list)
                for a,l,k,u in terms:
                    ix=np.flatnonzero(self.levels==l)
                    X=rows[l]
                    for _ in range(k):X=adj(X)
                    pieces[(a,l)].append(u*X)
                ind=[];A=[]
                for (a,l),arr in pieces.items():
                    ix=np.flatnonzero(self.levels==l)+a*self.H
                    ind.extend(ix)
                    Z=sum(arr)
                    A.append((Z-(-1)**i*flip(Z)).reshape(len(Z),-1))
                b=projection(np.vstack(A))
                T=np.zeros(((self.n+1)*self.H,b.shape[1]))
                T[ind]=b
                loc.append(T)
                if show:print('cross',i-j,j,b.shape[1],round(time.monotonic()-now,2),flush=True)
        if con>=0:
            F,u,l,rc,rc2=series(self.n)
            ix=np.flatnonzero(self.levels<=1)
            Y=np.zeros((len(ix),81,81))
            Y[self.levels[ix]==0]=rows[0]
            Z=np.zeros_like(Y)
            Z[self.levels[ix]==1]=rows[1]
            rco=np.array([Jy@Z-Z@Jy,Z@Jx-Jx@Z,Z])
            A=conser(Y,rco)
            for h in range(con+1):
                cf=[F[h],np.roll(F[h],1),rc[:h+1]@F[:h+1][::-1],rc2[:h+1]@F[:h+1][::-1]]
                B=np.einsum('hp,hkij->pkij',np.array(cf),A,optimize=True)
                b=projection(B.reshape((self.n+1)*len(ix),-1))
                T=np.zeros(((self.n+1)*self.H,b.shape[1]))
                T[np.concatenate([ix+k*self.H for k in range(self.n+1)])]=b
                loc.append(T)
                if show:print('cons',h,b.shape[1],round(time.monotonic()-now,2),flush=True)
        combined=np.concatenate(loc,axis=1)
        e=np.flatnonzero(np.max(abs(combined),axis=1)>1.e-10)
        v,d,_=np.linalg.svd(combined[e],full_matrices=False)
        K=np.zeros((combined.shape[0],(d>1e-8).sum()))
        K[e]=v[:,:K.shape[1]]
        self.F=K.reshape((self.n+1),self.H,-1)
        if show:print('coef',len(e),self.F.shape,'sv',d[K.shape[1]-1],round(time.monotonic()-now,2),flush=True)
    def reduction(self,t,d):
        p=(-1)**(t-d)
        L=alltags[p]
        keep=[x for x,k in enumerate(L) if d<=k[1]<=t]
        if not keep:return
        keepidx={x:i for i,x in enumerate(keep)}
        a=[];fac=[];ii=[]
        for h,(l,s,ia,ib,j,k,m) in enumerate(self.tags):
            if s!=p or ia not in keepidx or ib not in keepidx:continue
            z=powB(t,d,m,l)[j,k]/np.sqrt((2*j+1)*(2*k+1))
            if abs(z)<1.e-13:continue
            a.append([keepidx[ia],keepidx[ib]])
            fac.append(z*(1 if ia==ib else .5));ii.append(h)
        return len(keep),np.array(a),np.array(fac),np.array(ii)
def chk():
    now=time.monotonic()
    o=Higher(3,2,1,True)
    A=feature(3,1,2)
    print('checking old feature',A.shape)
    ind=0
    ts0,b0=angbase(0);ts1,b1=angbase(1)
    b0=np.concatenate([M[:1],b0])
    for t,d in [(0,0),(2,0),(2,2),(3,1),(5,2),(10,3)]:
        red=reduction(t,d)
        u,p,y,ix=o.reduction(t,d)
        if not u:continue
        print('td',t,d)
        m=red@M.reshape(len(M),-1)
        z=red@Z.reshape(len(M),-1)
        B=np.zeros((u,u,o.H))
        B[p[:,0],p[:,1],ix]=B[p[:,1],p[:,0],ix]=y
        wt=np.einsum('ijk,k->ij',red,np.trace(M,axis1=1,axis2=2))
        scale=np.sqrt(np.diag(wt))
        B=B*scale[:,None,None]*scale[None,:,None]
        print('moment errors',np.max(abs(m-B[:,:,:len(b0)]@b0.reshape(len(b0),-1))),np.max(abs(z-B[:,:,len(b0):]@b1.reshape(len(b1),-1))))
if __name__=='__main__':chk()
