import numpy as np
def ricm(M):
    P=np.linalg.pinv(M,rcond=1e-10)
    n=len(M); I=np.eye(n)
    R=4*I-4*(M*P)+2*M@(P*P)@M
    J=np.eye(n)-np.ones((n,n))/n
    return J@R@J
def lap(edges,n):
    K=np.zeros((n,n))
    for a,b in edges: K[a,a]+=1;K[b,b]+=1;K[a,b]-=1;K[b,a]-=1
    return K
# trees: every link variable is independent, so Ric must equal 2*K for any positive link stiffness
K=lap([(0,1),(1,2),(2,3)],4); print('chain  max|Ric-2K|',np.abs(ricm(K)-2*K).max())
K=lap([(0,1),(0,2),(0,3),(3,4)],5); print('tree   max|Ric-2K|',np.abs(ricm(K)-2*K).max())
W=0.3*lap([(0,1)],4)+1.7*lap([(1,2)],4)+0.9*lap([(2,3)],4); print('weighted chain max|Ric-2K1|',np.abs(ricm(W)-2*lap([(0,1),(1,2),(2,3)],4)).max())
# numerical curvature check on a loop graph by direct structure constants (Besse 7.38) for the triangle
def ric_direct(M):
    n=len(M); w,v=np.linalg.eigh(M); idx=[i for i in range(n) if w[i]>1e-9]
    eps=np.zeros((3,3,3))
    for a,b,c in [(0,1,2),(1,2,0),(2,0,1)]: eps[a,b,c]=1; eps[a,c,b]=-1
    E=[(v[:,i]/np.sqrt(w[i]),a) for i in idx for a in range(3)]
    # vector = n x 3 array
    vec=[np.outer(f,np.eye(3)[a]) for f,a in E]
    br=lambda X,Y: 2*np.einsum('abc,na,nb->nc',eps,X,Y)
    Q=lambda X,Y: np.einsum('nm,na,ma->',M,X,Y)
    def Ric(X):
        s=0
        for e in vec: Z=br(X,e); s-=0.5*Q(Z,Z)
        # Killing form of su(2)^n: B(X,X)=-8|X|^2 for the bracket 2 eps
        s+=0.5*8*np.sum(X*X)
        for e in vec:
            for f in vec: s+=0.25*Q(br(e,f),X)**2
        return s
    return Ric
for name,edges,n in [('triangle',[(0,1),(1,2),(2,0)],3),('square',[(0,1),(1,2),(2,3),(3,0)],4),('2x2 open plaquette plus diagonal',[(0,1),(1,2),(2,3),(3,0),(0,2)],4)]:
    M=lap(edges,n); R=ricm(M); f=ric_direct(M); rng=np.random.default_rng(1)
    x=rng.normal(size=n); x-=x.mean(); X=np.outer(x,np.array([1.,0,0]))
    print(name,'formula',x@R@x,'direct',f(X))
