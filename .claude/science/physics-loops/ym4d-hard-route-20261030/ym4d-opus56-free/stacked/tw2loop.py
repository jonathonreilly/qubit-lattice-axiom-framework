# Two-loop expansion of log Z for SU(2) with 't Hooft twist (1,1,1) in the space planes, box N x S^3, plaquette-dependent couplings beta*w_p.
#   log Z = const - (1/2) log det H + (1/beta) F2 + O(1/beta^2);   beta^2 Cov(E,B) = d/dlam d/dmu of log Z for w = 1-lam on the 3 plaquettes of E(x), 1-mu on those of B(0).
# Coordinates U_l = exp(i A_l.sigma) U0_l on the slice D^T A = 0 (D = covariant gradient in the flat background), exact Faddeev-Popov determinant to second order.
import numpy as np, itertools, sys, time
eps=np.zeros((3,3,3))
for a,b,c in ((0,1,2),(1,2,0),(2,0,1)): eps[a,b,c]=1; eps[a,c,b]=-1
R=[np.diag([1. if a==j else -1. for a in range(3)]) for j in range(3)]
d=np.eye(3); T4=np.einsum('ab,cd->abcd',d,d)-np.einsum('ac,bd->abcd',d,d)+np.einsum('ad,bc->abcd',d,d)
from math import factorial
# local tensors of s = 1-(1/2) tr(e^{iY1}e^{iY2}e^{iY3}e^{iY4}) in the 12 variables Y: s = (1/2) h2 YY + (1/6) h3 YYY + (1/24) h4 YYYY
def sym(T):
    n=T.ndim; return sum(np.transpose(T,p) for p in itertools.permutations(range(n)))
h2=np.zeros((12,12)); 
for i in range(4):
    for j in range(4): h2[3*i:3*i+3,3*j:3*j+3]=d
c3=np.zeros((12,)*3); c4=np.zeros((12,)*4)
for i,j,k in itertools.combinations(range(4),3): c3[3*i:3*i+3,3*j:3*j+3,3*k:3*k+3]-=eps
for t in itertools.combinations_with_replacement(range(4),4):
    f=1.
    for i in range(4): f/=factorial(t.count(i))
    i,j,k,l=t; c4[3*i:3*i+3,3*j:3*j+3,3*k:3*k+3,3*l:3*l+3]-=f*T4
h3=sym(c3); h4=sym(c4)
def check_local():
    s=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.array([[1,0],[0,-1]],complex)]
    def e(y): t=np.linalg.norm(y); return np.cos(t)*np.eye(2)+1j*np.sin(t)/t*sum(y[a]*s[a] for a in range(3))
    rng=np.random.default_rng(0); y=rng.normal(size=12); r=[]
    for z in (.02,.01):
        Y=z*y; ex=1-.5*np.trace(e(Y[:3])@e(Y[3:6])@e(Y[6:9])@e(Y[9:])).real
        ap=.5*np.einsum('ab,a,b',h2,Y,Y)+np.einsum('abc,a,b,c',h3,Y,Y,Y)/6+np.einsum('abcd,a,b,c,d',h4,Y,Y,Y,Y)/24; r.append(ex-ap)
    return r
class Box:
    def __init__(s,N,S,twist=True):
        s.N,s.S=N,S; sites=list(itertools.product(range(N),range(S),range(S),range(S))); ix={x:i for i,x in enumerate(sites)}; s.V=V=len(sites); s.sites=sites; dims=(N,S,S,S)
        def sh(x,m): y=list(x); y[m]=(y[m]+1)%dims[m]; return tuple(y)
        def Rm(x,m): return R[m-1] if (m>0 and twist and x[m]==S-1) else np.eye(3)
        s.nl=nl=12*V; lk=lambda x,m: 3*(4*ix[x]+m)
        D=np.zeros((nl,3*V))                       # (D w)_m(x) = R w(x+m) - w(x)
        for x in sites:
            for m in range(4):
                a=lk(x,m); D[a:a+3,3*ix[sh(x,m)]:3*ix[sh(x,m)]+3]+=Rm(x,m); D[a:a+3,3*ix[x]:3*ix[x]+3]-=np.eye(3)
        s.D=D; u,sv,vt=np.linalg.svd(D); assert sv.min()>1e-9; s.Q=u[:,3*V:]        # orthonormal basis of the slice
        s.pl=[]                                    # (mu,nu,x, link indices (12), 12x12 map Y = W A[idx])
        for x in sites:
            for m,n in itertools.combinations(range(4),2):
                idx=np.concatenate([np.arange(lk(x,m),lk(x,m)+3),np.arange(lk(sh(x,m),n),lk(sh(x,m),n)+3),np.arange(lk(sh(x,n),m),lk(sh(x,n),m)+3),np.arange(lk(x,n),lk(x,n)+3)])
                W=np.zeros((12,12)); W[:3,:3]=np.eye(3); W[3:6,3:6]=Rm(x,m); W[6:9,6:9]=-Rm(x,n); W[9:,9:]=-np.eye(3); s.pl.append((m,n,x,idx,W))
        s.t3=[np.einsum('abc,ai,bj,ck->ijk',h3,p[4],p[4],p[4]) for p in s.pl]; s.t4=[np.einsum('abcd,ai,bj,ck,dl->ijkl',h4,p[4],p[4],p[4],p[4]) for p in s.pl]
        s.t2=[p[4].T@h2@p[4] for p in s.pl]
        # quadratic form of log J (Haar + Faddeev-Popov): log J = (1/2) A^T J2 A
        G=np.linalg.inv(D.T@D); GD=G@D.T; J2=-2/3*np.eye(nl)
        # L1(A) w = -w(x) x A - (R w(x+m)) x A ;  L1[l,w,A] tensor stored per link
        tr2=np.zeros((nl,nl)); K=[]                # K[A-index] = GD L1(A), (3V x 3V)
        for x in sites:
            for m in range(4):
                a=lk(x,m); i0=3*ix[x]; i1=3*ix[sh(x,m)]; r=Rm(x,m)
                # (w x A)_c = eps_{cba'}: (w x A)_c = eps[c,p,q] w_p A_q
                for q in range(3):
                    L=np.zeros((3,3*V)); L[:,i0:i0+3]-=eps[:,:,q]; L[:,i1:i1+3]-=eps[:,:,q]@r; K.append(GD[:,a:a+3]@L)
                # L2(A) w = -(1/3)(|A|^2 w - (w.A)A) + (1/3)(|A|^2 w~ - (w~.A)A), w~ = R w(x+m); term -tr(GD L2)
                g0=GD[i0:i0+3,a:a+3]; g1=GD[i1:i1+3,a:a+3]      # tr(GD L2) = sum_{w,c} GD[w,c] L2[c,w]
                M=-(1/3)*g0.T+(1/3)*(g1.T@r.T)                  # M[c,p]: coefficient so that tr = sum M[c,p] (|A|^2 delta_cp - A_p A_c)
                M=-(1/3)*g0.T+(1/3)*np.einsum('wc,pw->cp',g1,r)
                quad=np.trace(M)*np.eye(3)-(M+M.T)/2; J2[a:a+3,a:a+3]-=2*quad
        K=np.array(K); s.lin=abs(np.einsum('aii->a',K)).max(); KK=K.reshape(nl,-1); J2-=KK@np.transpose(K,(0,2,1)).reshape(nl,-1).T
        s.J2=(J2+J2.T)/2
    def F(s,w):     # returns (-(1/2) log det H, F2) for the plaquette weights w
        H=np.zeros((s.nl,s.nl))
        for wp,p,t in zip(w,s.pl,s.t2): np.add.at(H,np.ix_(p[3],p[3]),wp*t)      # add.at: on S = 1 a link occurs twice in a plaquette
        h=s.Q.T@H@s.Q; P=s.Q@np.linalg.inv(h)@s.Q.T; one=-.5*np.linalg.slogdet(h)[1]
        I=np.array([p[3] for p in s.pl]); T3=np.array(s.t3)*np.array(w)[:,None,None,None]; T4=np.array(s.t4)*np.array(w)[:,None,None,None,None]
        Ploc=np.array([P[np.ix_(i,i)] for i in I]); f4=-np.einsum('pijkl,pij,pkl->',T4,Ploc,Ploc,optimize=True)/8
        tad=np.zeros(s.nl); np.add.at(tad,I,np.einsum('pijk,pjk->pi',T3,Ploc,optimize=True)); f3=tad@P@tad/8
        sun=0.
        for a in range(len(I)):
            Pab=P[I[a]][:,I]                       # (12, npl, 12)
            X=np.einsum('ijk,iqa->jkqa',T3[a],Pab,optimize=True); X=np.einsum('jkqa,jqb->kqab',X,Pab,optimize=True); X=np.einsum('kqab,kqc->qabc',X,Pab,optimize=True); sun+=np.einsum('qabc,qabc->',X,T3,optimize=True)
        return one,f4+f3+sun/12+.5*np.sum(s.J2*P)
    def coef(s,t,h=.02):    # c0(t), c1(t): beta^2 Cov(E(t),B(0)) = c0 + c1/beta, E(t) at the site (t,0,0,0)
        E=[i for i,p in enumerate(s.pl) if p[0]==0 and p[2]==(t,0,0,0)]; B=[i for i,p in enumerate(s.pl) if p[0]>0 and p[2]==(0,0,0,0)]
        def f(l,m): w=np.ones(len(s.pl)); w[E]-=l; w[B]-=m; return np.array(s.F(w))
        def mix(h): return (f(h,h)-f(h,-h)-f(-h,h)+f(-h,-h))/(4*h*h)
        a,b=mix(h),mix(h/2); return (4*b-a)/3
    def means(s,h=1e-3):    # <beta E>, <beta B> per site: a0 + a1/beta
        out=[]
        for sel in (lambda p:p[0]==0,lambda p:p[0]>0):
            I=[i for i,p in enumerate(s.pl) if sel(p)]
            def f(l): w=np.ones(len(s.pl)); w[I]-=l; return np.array(s.F(w))
            out.append((4*(f(h/2)-f(-h/2))/h-(f(h)-f(-h))/(2*h))/3/s.V)
        return out
if __name__=="__main__":
    print("local expansion error at z=.02,.01 (ratio must be 32 or more):",check_local())
    for N,S in ((1,1),(3,1),(5,1),(7,1),(9,1)):
        t=time.time(); b=Box(N,S); mE,mB=b.means(); print("N=%d S=%d  max linear term of log J %.1e  <beta E> = %.6f %+.6f/beta   <beta B> = %.6f %+.6f/beta"%(N,S,b.lin,mE[0],mE[1],mB[0],mB[1]))
        for x in range(N):
            c0,c1=b.coef(x); print("   distance %.1f: V^2 beta^2 Cov = %+.8f  %+.8f / beta"%(x+.5,c0*b.V**2,c1*b.V**2),flush=True)
        print("   (%.0f s)"%(time.time()-t))
