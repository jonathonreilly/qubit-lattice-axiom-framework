# Checks for Theorem W (SU(2) Wilson action, fibre (Z/n)^2 with a 't Hooft twist, base (Z/x) x (Z/y)).
# 1. S=0 at the twist eater; the numerical Hessian of the real Wilson action there has exactly 3|Lambda| zero modes (gauge),
#    and its other eigenvalues are (1/4)*|d(p)|^2, each with multiplicity 3 in 1-cochains (minus gauge) as claimed.
# 2. The action with twists (12)+(34) has a strictly positive minimum (numerical minimisation).
import numpy as np, itertools, math, sys
rng=np.random.default_rng(1)
# quaternions: q=(a,b,c,d) <-> a + i(b s1 + c s2 + d s3)
def mul(p,q):
    a1,b1,c1,d1=np.moveaxis(p,-1,0); a2,b2,c2,d2=np.moveaxis(q,-1,0)
    # (i s1)(i s2) = - s1 s2 = - i s3  -> product rule with sign: (i s_j)(i s_k) = -delta_jk - i eps_jkl s_l
    return np.stack([a1*a2-b1*b2-c1*c2-d1*d2,
                     a1*b2+b1*a2-(c1*d2-d1*c2),
                     a1*c2+c1*a2-(d1*b2-b1*d2),
                     a1*d2+d1*a2-(b1*c2-c1*b2)],axis=-1)
def inv(q): return q*np.array([1,-1,-1,-1.])
class Lat:
    def __init__(s,dims,twists):
        s.dims=dims; s.sites=list(itertools.product(*[range(d) for d in dims])); s.ix={v:i for i,v in enumerate(s.sites)}
        s.V=len(s.sites); s.E=4*s.V
        def sh(v,m): w=list(v); w[m]=(w[m]+1)%dims[m]; return tuple(w)
        L=lambda v,m:4*s.ix[v]+m
        P=[];sg=[]
        for v in s.sites:
            for m in range(4):
                for r in range(m+1,4):
                    P.append((L(v,m),L(sh(v,m),r),L(sh(v,r),m),L(v,r)))
                    sg.append(-1. if ((m,r) in twists and v[m]==0 and v[r]==0) else 1.)
        s.P=np.array(P); s.sg=np.array(sg)
    def plaq(s,U):
        p=s.P; return mul(mul(U[p[:,0]],U[p[:,1]]),mul(inv(U[p[:,2]]),inv(U[p[:,3]])))
    def S(s,U): return np.sum(1-s.sg*s.plaq(U)[:,0])
def expX(X):  # X in R^3 with norm |X|: element exp(i X.sigma/2) => 1/2 tr = cos(|X|/2)
    r=np.linalg.norm(X,axis=-1,keepdims=True); f=np.where(r>1e-12,np.sin(r/2)/np.where(r>1e-12,r,1),0.5)
    return np.concatenate([np.cos(r/2),f*X],axis=-1)
def twist_eater(lat):
    U=np.zeros((lat.E,4)); U[:,0]=1
    n1,n2=lat.dims[0],lat.dims[1]
    for v in lat.sites:
        i=lat.ix[v]
        # seam position chosen so that the -1 sits on the (0,0) stack
        if v[0]==0: U[4*i+0]=[0,1,0,0]
        if v[1]==0: U[4*i+1]=[0,0,1,0]
    return U
def hess(lat,U0,h=1e-3):
    N=3*lat.E
    # second-order expansion computed analytically by finite differences of the gradient (vectorised over directions)
    def grad(U):
        # dS/dX_l for U_l -> U_l exp(X_l): use numeric differentiation of plaquette traces via staples
        p=lat.P; g=np.zeros((lat.E,3)); A,B,C,D=U[p[:,0]],U[p[:,1]],inv(U[p[:,2]]),inv(U[p[:,3]])
        def tr_im(M):  # derivative of -(sg) * 1/2 tr(M exp(X)) at X=0 : -(sg)* (-1/2) M_vec = sg*M_vec/2  (since 1/2 tr(M i s_j/2)= -M_j/2)
            return 0.5*lat.sg[:,None]*M[:,1:]
        BCD=mul(B,mul(C,D)); np.add.at(g,p[:,0],tr_im(mul(BCD,A)))
        CDA=mul(mul(C,D),A); np.add.at(g,p[:,1],tr_im(mul(CDA,B)))
        # links 2 and 3 enter inverted: (U exp X)^-1 = exp(-X) U^-1 : 1/2 tr(A B exp(-X) U2^-1 D)= 1/2 tr( U2^-1 D A B exp(-X))
        M2=mul(mul(C,D),mul(A,B)); np.add.at(g,p[:,2],-tr_im(M2))
        M3=mul(mul(D,A),mul(B,C)); np.add.at(g,p[:,3],-tr_im(M3))
        return g.ravel()
    H=np.zeros((N,N))
    for k in range(N):
        X=np.zeros(N); X[k]=h
        Up=mul(U0,expX(X.reshape(-1,3))); Um=mul(U0,expX(-X.reshape(-1,3)))
        H[k]=(grad(Up)-grad(Um))/(2*h)
    return (H+H.T)/2, np.abs(grad(U0)).max()
def d2list(n,x,y):
    out=[]
    for c in range(3):
        a1=0 if c==0 else 1   # colour 1 periodic in x1, colours 2,3 antiperiodic
        a2=0 if c==1 else 1   # colour 2 periodic in x2, colours 1,3 antiperiodic
        for k1 in range(n):
            for k2 in range(n):
                for k3 in range(x):
                    for k4 in range(y):
                        p=(math.pi*(2*k1+a1)/n,math.pi*(2*k2+a2)/n,2*math.pi*k3/x,2*math.pi*k4/y)
                        out.append(sum(4*math.sin(q/2)**2 for q in p))
    return np.array(out)
if __name__=="__main__":
    for dims in ((2,2,3,3),(3,3,3,3) if len(sys.argv)>1 else (2,2,3,4)):
        lat=Lat(dims,{(0,1)}); U0=twist_eater(lat)
        print("dims",dims,"S(twist eater)=%.1e"%lat.S(U0))
        H,g0=hess(lat,U0); ev=np.linalg.eigvalsh(H); zero=np.sum(np.abs(ev)<1e-6)
        d2=d2list(dims[0],dims[2],dims[3]); want=np.sort(np.concatenate([np.zeros(3*lat.V),np.repeat(d2/4,3)]))
        print("  grad %.1e, zero modes %d (expected 3|Lambda|=%d), max |eigenvalue - predicted| = %.1e, smallest nonzero %.6f, mu_n/4=%.6f"%(g0,zero,3*lat.V,np.abs(np.sort(ev)-want).max(),ev[ev>1e-6].min(),(2*math.sin(math.pi/(2*dims[0])))**2/4))
    # minimum with both twists
    from scipy.optimize import minimize
    lat=Lat((2,2,3,3),{(0,1),(2,3)}); best=9e9
    for t in range(6):
        U=rng.normal(size=(lat.E,4)); U/=np.linalg.norm(U,axis=1,keepdims=True)
        def f(z):
            q=z.reshape(-1,4); r=np.linalg.norm(q,axis=1,keepdims=True); W=q/r
            p=lat.P; A,B,C,D=W[p[:,0]],W[p[:,1]],inv(W[p[:,2]]),inv(W[p[:,3]])
            val=np.sum(1-lat.sg*mul(mul(A,B),mul(C,D))[:,0])
            G=np.zeros_like(W); s=-lat.sg[:,None]
            # d/dA of scalar part of A*M is conj(M) etc.
            np.add.at(G,p[:,0],s*inv(mul(B,mul(C,D)))); np.add.at(G,p[:,1],s*inv(mul(mul(C,D),A)))
            np.add.at(G,p[:,2],s*mul(mul(D,A),B)); np.add.at(G,p[:,3],s*mul(mul(A,B),C))
            G=(G-np.sum(G*W,1,keepdims=True)*W)/r
            return val,G.ravel()
        r=minimize(f,U.ravel(),jac=True,method="L-BFGS-B",options=dict(maxiter=4000,maxfun=8000)); best=min(best,r.fun)
    print("twists (12)+(34) on (2,2,3,3): smallest action found %.4f (>0 expected; continuum bound 4 pi^2/... for reference not used)"%best)
