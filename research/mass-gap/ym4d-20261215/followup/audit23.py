"""Same-lineage finite diagnostics for AT23; not proof or Wilson data."""
import itertools
from collections import deque
import math
import numpy as np

def grid(n,d):
    X=list(itertools.product(range(n),repeat=d))
    I={x:i for i,x in enumerate(X)}
    N=len(X)
    E=N*d
    def shift(x,i):
        y=list(x);y[i]=(y[i]+1)%n
        return tuple(y)
    D0=np.zeros((E,N),dtype=int)
    H=np.zeros((E,d),dtype=int)
    pairs=list(itertools.combinations(range(d),2))
    D1=np.zeros((N*len(pairs),E),dtype=int)
    def edge(x,i): return I[x]*d+i
    for x in X:
        for i in range(d):
            D0[edge(x,i),I[x]]-=1;D0[edge(x,i),I[shift(x,i)]]+=1
            H[edge(x,i),i]=1
        for p,(i,j) in enumerate(pairs):
            row=I[x]*len(pairs)+p
            D1[row,edge(x,i)]+=1
            D1[row,edge(shift(x,i),j)]+=1
            D1[row,edge(shift(x,j),i)]-=1
            D1[row,edge(x,j)]-=1
    return X,I,D0,H,D1

def projection_control():
    rng=np.random.default_rng(2301)
    for n in (3,4):
        X,I,D0,H,D1=grid(n,3)
        N=len(X)
        assert np.all(D1@D0==0) and np.all(D1@H==0)
        assert np.linalg.matrix_rank(D1)==2*N-2
        assert np.linalg.norm(D1,2)**2<=12+1e-10
        K=np.concatenate([D0,H],axis=1)
        P=np.eye(3*N)-K@np.linalg.pinv(K)
        assert np.linalg.norm(P@P-P)<1e-10
        assert np.linalg.norm(D1@P-D1)<1e-10
        k=rng.integers(-3,4,size=3*N)
        xi=P@k
        assert np.linalg.norm(D1@xi)**2<=12*np.linalg.norm(xi)**2+1e-8
        # Check weighted minimizer using an orthonormal basis for V.
        U,s,_=np.linalg.svd(P)
        V=U[:,s>0.5]
        assert V.shape[1]==2*N-2
        beta=7.0
        for _ in range(5):
            mark=rng.random(3*N)<0.4
            b=beta*(1+mark)
            A=1/b
            m=rng.integers(-2,3,size=3)
            uniform=(H@m)/n**2
            y=np.linalg.solve(V.T@(A[:,None]*V), -V.T@(A*uniform))
            minim=uniform+V@y
            E=0.5*np.sum(A*minim**2)
            assert np.linalg.norm(D0.T@minim)<1e-10
            assert np.linalg.norm(H.T@minim-n*m)<1e-10
            x_i=m*m/(2*beta*n)
            s_i=np.mean(mark.reshape(N,3),axis=0)
            assert E+1e-12>=np.sum(x_i/(1+s_i))
            assert E<=np.sum(x_i)+1e-12

def poisson_control():
    # Gaussian sum on a small primitive cycle lattice sum(j)=0 in Z³.
    # L basis columns (1,-1,0),(1,0,-1); nonconstant b tests projection metric.
    B=np.array([[1,1],[-1,0],[0,-1]],dtype=float)
    A=np.diag([1/3,1/6,1/3])
    Q=B.T@A@B
    invQ=np.linalg.inv(Q)
    v=np.array([.37,-.22])
    z=np.array(list(itertools.product(range(-16,17),repeat=2)))
    def direct(v):
        w=z+v
        return np.sum(np.exp(-.5*np.einsum("ni,ij,nj->n",w,Q,w)))
    wd=np.exp(-2*math.pi**2*np.einsum("ni,ij,nj->n",z,invQ,z))
    def dual(v):
        return 2*math.pi/math.sqrt(np.linalg.det(Q))*np.dot(wd,np.cos(2*math.pi*z@v))
    assert abs(direct(v)-dual(v))<1e-10
    assert abs(direct(np.zeros(2))-dual(np.zeros(2)))<1e-10
    eps=np.sum(wd[np.any(z!=0,axis=1)])
    rat=direct(v)/direct(np.zeros(2))
    assert (1-eps)/(1+eps)-1e-13<=rat<=1+1e-13

def period_controls():
    # Finite kernel image domination, charged local mark likelihood, normalized
    # spectrum comparison bracket with actual thermal Riemann-sum target.
    s=np.linspace(-math.pi,math.pi,81)
    beta=4
    images=s[:,None]+2*math.pi*np.arange(-2,3)[None,:]
    K=np.sqrt(2*math.pi*beta)*np.exp(-beta*images**2/2).sum(axis=1)
    L=np.sqrt(2*math.pi*beta)*np.exp(-beta*images**2).sum(axis=1)
    assert np.all(L<=K+1e-14)
    h=1/19
    prob=h*L/(K+h*L)
    assert np.all(prob<=h)
    # Check exact product cost on a finite normalized independent experiment,
    # distinguish replicated density from reuse of same observation.
    q=np.array([1/3,2/3])
    D=np.array([1.0,1.0+h])
    den=np.dot(q,D)
    ell=D/den
    first=np.dot(q,ell**2)
    assert first<=(1+h)/den+1e-14
    assert abs(np.sum(np.outer(q,q)*np.outer(ell,ell)**2)-first**2)<1e-14
    assert np.dot(q,ell**4)>first**2
    # Exponential boxes within allowed exponent support n eps beta -> 0.
    for beta in (20,40,80):
        n=math.ceil(math.exp(.2*beta))
        eps=math.expm1(12*n**3*math.exp(-math.pi**2*beta/6))
        assert n*eps*beta<.02 if beta>=40 else n*eps*beta<.1
        t=math.exp(-.07*beta)
        x=1/(2*beta*n)
        # On a unit flux, finite bracket in stable log form.
        log_hi=np.logaddexp(-x,math.log(t**4*x))
        log_hi=min(-x/2,log_hi)
        log_lo=-x+math.log1p(-eps)-math.log1p(eps)
        assert log_lo<=log_hi<=0
        assert -n*log_hi>=1/(4*beta)-1e-12
        assert -n*log_lo<=1/(2*beta)+4*n*eps
    # Direct Gaussian model Riemann sum (not any finite discretization proof).
    beta=40
    tau=1.2
    m=np.arange(-100,101)
    G=np.sum(np.exp(-tau*m*m/(2*beta)))**3 / beta**1.5
    assert abs(G-(2*math.pi/tau)**1.5)<1e-10

def parity_controls():
    rng=np.random.default_rng(2319)
    n=6
    X,I,D0,H,D1=grid(n,3)
    black=np.array([sum(x)%2==0 for x in X])
    for _ in range(10):
        w=rng.integers(0,2,size=len(D0))
        s=rng.integers(0,2,size=len(X))
        sp=(s+D0.T@w)%2
        assert (sum(w)-sum(s[black])-sum(sp[black]))%2==0
    # Shortest closed odd walk in parity double cover, any root by translation.
    for n in (6,7,9):
        root=(0,0,0)
        queue=deque([(root,0,0)])
        seen={(root,0)}
        answer=None
        while queue:
            x,p,d=queue.popleft()
            if x==root and p==1:
                answer=d;break
            for i in range(3):
                for k in (-1,1):
                    y=list(x);y[i]=(y[i]+k)%n;y=tuple(y)
                    state=(y,1-p)
                    if state not in seen:
                        seen.add(state);queue.append((y,1-p,d+1))
        assert answer==(n if n%2 else None)

if __name__=="__main__":
    projection_control()
    print("AT23 curl projection, integer-curl embedding controls and weighted flux bounds: pass")
    poisson_control()
    print("AT23 finite shifted lattice Poisson ratio control: pass")
    period_controls()
    print("AT23 Villain mark/replication normalization and physical Gaussian scaling controls: pass")
    parity_controls()
    print("AT23 even-lattice syndrome conjugation and odd-walk minimum: pass")
