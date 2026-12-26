"""Discovery search for positive tensor crossing. Full angular derivative of conservation.
Guide only."""
from cthigher import *
from scipy.linalg import expm
Ls=[total(reps(rot(3,j))) for j in [1,2]]
def wick(r,phi):
    x=r*np.exp(1j*phi)
    Y=M[0].copy()
    for s in (-1,1):
        z=1+s*x
        Y+=(4*r)**8/abs(z)**16*expm(D[2]*(phi-2*np.angle(z)))@(np.eye(81) if s<0 else swap)
    return Y
def testg():
    r=3-2*np.sqrt(2)
    for phi in [.3,1.28,-.75,2.54]:
        f=lambda h:wick(r,phi+h)
        z=lambda h:wick(r*np.exp(h),phi)
        g=lambda a:(-a(.0002)+8*a(.0001)-8*a(-.0001)+a(-.0002))/.0012
        B=f(0);R=expm(-phi*rot(0,3)*1.)
        H=np.linalg.inv(np.eye(4)-r*r*R@R)@R
        U=-r*H[:,1:]
        V=-r*r*(H@R)[:,1:]
        X=np.einsum('uv,vij->uij',U,S@B)+np.einsum('uv,vij->uij',V,B@S)
        T=[(L@B-np.cos(phi)*B@L)/np.sin(phi) for L in Ls]+[g(f)]
        a=(g(z)-8*B+X[0])@comp[0]
        for k in range(3):a+=(X[k+1]+T[k]-B@D[k])@comp[k+1]
        print('divergence',phi,np.max(abs(a)),np.max(abs(B)))
def contab(n):
    # coefficients of X_mu = A S_nu M + B M S_nu.
    C=np.zeros((n+1,n+1,2,4,3))
    r=3-2*np.sqrt(2)
    for m in range(1,64):
        for i in range(n+1):
            for j in range(n+1):
                b=-r**m*m**(i+j)/math.factorial(i)/math.factorial(j)
                C[i,j,(m-1)%2]+=b*np.linalg.matrix_power(-rot(0,3),j)[:,1:]
    return C
def coth(n):
    def sinp(i):return (-1)**(i//2)/math.factorial(i+1) if i%2==0 else 0
    b=[1.]
    for i in range(1,n+1):
        b.append(-sum(b[k]*sinp(i-k) for k in range(i)))
    return b,[sum(b[k]*(i-k+1)*sinp(i-k) for k in range(i+1)) for i in range(n+1)]
def extra(o,deg,acap,show=False):
    # choose x=log(r/r*) for the derivatives.
    n=o.n;C=contab(n)
    f,g=coth(n)
    F=o.F.reshape((o.n+1)*o.H,-1)
    pieces=[]
    now=time.monotonic()
    for j in range(min(deg,acap-1)+1):
        # RMS preserving random projection, only identifies spanning data.
        rng=np.random.default_rng(230)
        keep=rng.standard_normal((81*36,245))/17
        terms=defaultdict(list)
        def add(a,k,p,arr):
            terms[(a,k,p)].append(arr.reshape(len(arr),-1)@keep)
        for k in range(j+2):
            B=angbase(k)[1]
            if k==0:B=np.concatenate([M[:1],B])
            assert len(B)==np.sum(o.levels==k)
            B=B/math.factorial(k)
            if k==j:
                add(0,k,1,B@comp[0])
                add(0,k,0,-8*B@comp[0]-sum(B@(D[v]@comp[v+1]) for v in range(3)))
            if k<=j:
                for u,v in set(zip(*np.where(np.max(abs(C[:,j-k]),axis=(0,1))>1.e-17))):
                    L=S[v]@(B@comp[u])
                    R=B@(S[v]@comp[u])
                    quad=np.array([a.reshape(len(a),-1)@keep for a in [L,R]])
                    for t in range(deg-j+1):terms[(t,k,0)].append(np.einsum('i,ijk->jk',C[t,j-k,:,u,v],quad))
            a=j-k+1
            if a%2==0:
                X=sum((f[a]*L@(B@comp[u+1])-g[a]*B@(L@comp[u+1])) for u,L in enumerate(Ls))
                if k==j+1:X+=(j+1)*B@comp[3]
                add(0,k,0,X)
        blocks={key:sum(vals) for key,vals in terms.items()}
        for i in range(deg-j+1):
            Z=np.zeros(((n+1)*o.H,keep.shape[1]))
            for (t,k,p),a in blocks.items():
                if t>i:continue
                ix=np.flatnonzero(o.levels==k)
                Z[(i-t+p)*o.H+ix]+=a/math.factorial(i-t)
            B=projection(Z)
            pieces.append(B)
            if show:print('conA',i,j,B.shape[1],round(time.monotonic()-now,2),flush=True)
    # Reorthogonalize new columns. Clip ranks only in whitened final grid.
    x=np.hstack(pieces)
    x-=F@(F.T@x)
    a=np.flatnonzero(np.max(abs(x),axis=1)>1.e-9)
    Q,d,_=np.linalg.svd(x[a],full_matrices=False)
    H=np.zeros((len(F),(d>1.e-7).sum()))
    H[a]=Q[:,:H.shape[1]]
    o.F=np.hstack([F,H]).reshape(o.n+1,o.H,-1)
    if show:print('added',H.shape,round(time.monotonic()-now,2),flush=True)
if __name__=='__main__':
    import sys
    if len(sys.argv)<2:testg()
    else:
        from ctmin import Tiny
        n,c,a,lim,it=map(int,sys.argv[1:6])
        o=Higher(n,-1,a)
        extra(o,c,a,True)
        t=Tiny(o,lim,sys.argv[6])
        z=t.test(it)
        np.save(str(__file__)[:-3]+''.join(sys.argv[1:])+'.npy',o.F@(t.x@z))
