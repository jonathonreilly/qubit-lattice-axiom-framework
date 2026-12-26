"""Guide matrices of trial collinear and one-angular-derivative constraints.
Only for discovery, not for proving positivity."""
from ctangles import *
import math
from numpy.polynomial.polynomial import polymul as pm
_,_,Dz=[reps(rot(0,j)) for j in (1,2,3)]
def conser(A,R):
    out=divmat(A,R)
    x=np.zeros_like(out)
    for k in range(3):
        x[0]+=(-S[k]@A)@comp[k+1]
        x[1]+=(-A@S[k])@comp[k+1]
    return np.concatenate([out,x],axis=0)
def spaceturn(M):
    C=flip(M)
    i,j=np.kron(Dz,I),np.kron(I,Dz)
    return np.array([i@C,C@i,C@j,j@C])

def guide_wick(r):
    off=(4*r)**8/(1+r)**16
    near=(4*r)**8/(1-r)**16
    # G identity contribution and two other products.
    a=np.eye(81)
    G=M[:1]+near*np.eye(81)+off*a@swap
    # For T between points separated at angle phi, the label reflection is R(2phi)*theta. 
    H=-2*M[:1]@np.kron(I,Dz) # inner reflects at angle theta
    # s_a s_d theta(phi_ab)_{ab} theta(phi_dc)_{dc} gives R(-2phi) in each row 
    H+=near*(-2)*(-r/(1-r))*D[2]
    H+=off*(-2)*(r/(1+r))*(D[2]@a@swap)
    N0=H+G@D[2]
    GE=(near*8*(1+r)/(1-r))*np.eye(81)+off*8*(1-r)/(1+r)*a@swap
    a0,a1,a2,a3=conser(G,np.array([Jy@N0-N0@Jy,N0@Jx-Jx@N0,N0]))
    err=a0+GE@comp[0]+(a2*r+a3*r*r)/(1-r*r)
    return G,H,err
def phases(q):
    b=(1-q)/(1+q)
    u=(1-q*q)/(1+q*q)
    v=2*q/(1+q*q)
    return np.array([(u-v)/2+u*q/(1-q),(u-v)/2-u*(1-2*q)/(1-q),
                    (u-v)/2-u*(1+2*q)/(1+q),(u-v)/2-u*q/(1+q)])
def wicktest():
    for r in [.025,3-2*np.sqrt(2),.2]:
        q=np.sqrt(r)
        s=((1-q)/(1+q))**2
        rat=(4*r/(1-r)**2)**8
        a,b,err=guide_wick(r)
        c,d,err2=guide_wick(s)
        rr=np.max(abs(a-rat*flip(c)))
        v=(1-r)/(1+r);u=(1-s)/(1+s)
        ang= v*b-rat*(-u*flip(d)+np.einsum('a,aijk->ijk',phases(q),spaceturn(c)))
        print('Wick residuals r G H div',r,rr,np.max(abs(ang)),np.max(abs(err)))
def series(n):
    one=np.eye(n+1)[0]
    def inv(a):
        b=one.copy()/a[0]
        for i in range(1,n+1):
            b[i]=-a[1:i+1]@b[:i][::-1]/a[0]
        return b
    def root(a):
        b=np.zeros_like(a);b[0]=np.sqrt(a[0])
        for i in range(1,n+1):
            b[i]=(a[i]-b[1:i]@b[1:i][::-1])/(2*b[0])
        return b
    def mult(a,b):return np.convolve(a,b)[:n+1]
    exp=np.array([1./math.factorial(k) for k in range(n+1)])
    p=root(one+exp)
    r=mult(p-one,inv(p+one));q=root(r)
    u=inv(p)
    v=u*(-1)**np.arange(n+1)
    F=np.zeros((n+1,n+1)); F[0,0]=1.
    for i in range(1,n+1):
        c=u[:i]@F[:i][::-1]
        F[i]=(np.roll(c,1)-4*F[i-1])/i
    l=np.array([(u-v)/2+mult(u,mult(q,inv(one-q))),
                (u-v)/2-mult(u,mult(one-2*q,inv(one-q))),
                (u-v)/2-mult(u,mult(one+2*q,inv(one+q))),
                (u-v)/2-mult(u,mult(q,inv(one+q)))])
    return F,u,l,mult(r,inv(one-mult(r,r))),mult(mult(r,r),inv(one-mult(r,r)))
def feature(n=3,nang=2,ncon=2,show=False):
    N=max(n,nang+1,ncon+1)
    F,u,l,rc,rc2=series(N)
    Q=flip(M)
    H=Z-M@D[2]
    Qh=flip(H)
    rot=spaceturn(M)
    A=conser(M,rotmom)
    allf=[]
    def joint(i,coeffs,mats,name):
        # matrices from single raw coefficient row to its component values. 
        U=np.stack([m.reshape(len(M),-1) for m in mats])
        # independent directions retained on basis vanishing cutoff irrelevant
        K=np.einsum('ab,aef->ebf',np.array(coeffs),U,optimize=True)
        # Reduce by thin QR on fewer rows, remove null rows by SVD
        V=np.concatenate([K[:,j,:] for j in range(N+1)],axis=0)
        mask=np.sum(abs(V),axis=0)>1.e-9
        V=V[:,mask]
        U1,d,_=np.linalg.svd(V,full_matrices=False)
        m0=(d>d[0]*1e-9).sum()
        if show:print(name,i,m0)
        allf.append(U1[:,:m0].reshape(N+1,len(M),m0))
    for i in range(n+1):
        joint(i,[F[i]],[M-(-1)**i*Q],'value')
    for i in range(nang+1):
        joint(i,[u[:i+1]@F[:i+1][::-1]]+list(-l[:,:i+1]@(F[:i+1]*((-1.)**np.arange(i+1))[:,None])[::-1]),
              [H+(-1)**i*Qh,*rot],'angle')
    for i in range(ncon+1):
        joint(i,[F[i],np.roll(F[i],1),rc[:i+1]@F[:i+1][::-1],rc2[:i+1]@F[:i+1][::-1]],A,'div')
    combined=np.concatenate(allf,axis=2)
    # orthonormal basis of functional values
    U,d,_=np.linalg.svd(combined.reshape(-1,combined.shape[2]),full_matrices=False)
    m0=(d>1.e-8).sum()
    if show:print('total',m0,'largest and smallest singular',d[0],d[m0-1])
    return U[:,:m0].reshape(N+1,len(M),m0)
if __name__=='__main__':
    wicktest()
    print(feature(show=True).shape)
