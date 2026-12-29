"""SJ262 finite identities. No Wilson partition estimate."""
from itertools import product
from fractions import Fraction
import math
import numpy as np

def close(x,y):
    np.testing.assert_allclose(x,y,atol=2e-10,rtol=2e-10)

def flux(rng):
    # Quaternion test in the fundamental representation, axes numbered 0,1,2.
    s,r,z=9,3,(4,3,4)
    def su2(dims):
        x=rng.normal(size=(*dims,4))
        x/=np.linalg.norm(x,axis=-1,keepdims=True)
        a,b,c,d=np.moveaxis(x,-1,0)
        return np.stack((a+1j*b,c+1j*d,-c+1j*d,a-1j*b),-1).reshape(*dims,2,2)
    links=su2((s,s,s,3))
    gauge=su2((s,s,s))
    def step(p,j,sign=1):
        return tuple(t+sign*(i==j) for i,t in enumerate(p))
    def reading(u):
        Y=np.zeros((2,2),dtype=complex)
        for off in product(range(1-r,r),repeat=3):
            a=math.prod(1-abs(t)/r for t in off)/r
            p,H=z,np.eye(2)
            for j,t in enumerate(off):
                for _ in range(abs(t)):
                    assert j or (p[1]+p[2])%2
                    q=step(p,j,1 if t>0 else -1)
                    H=H@(u[p][j] if t>0 else u[q][j].conj().T)
                    p=q
            U=(u[p][1]@u[step(p,1)][2]
               @u[step(p,2)][1].conj().T@u[p][2].conj().T)
            Y+=a*H@(U-U.conj().T)@H.conj().T/2
        return Y
    Y=reading(links)
    other=links.copy()
    for j in range(3):
        other[...,j,:,:]=(gauge@links[...,j,:,:]
                          @np.roll(gauge,-1,axis=j).conj().swapaxes(-1,-2))
    mask=np.indices((s,)*3)[1:].sum(axis=0)%2==0
    other[mask,0]=su2((int(mask.sum()),))
    close(reading(other),gauge[z]@Y@gauge[z].conj().T)
    assert np.linalg.norm(Y)>1e-6

def curl(rng,r):
    n,s=17,13
    U=rng.normal(size=(4,n,s,s,s))
    def diff(x,j):
        return np.roll(x,-1,axis=j)-x
    def F(j,k):
        return diff(U[k],j)-diff(U[j],k)
    a=np.prod(np.maximum(0,1-abs(np.indices((s,)*3)-s//2)/r),axis=0)/r
    close(a.sum(),r*r)
    read=np.sum(F(2,3)*a,axis=(1,2,3))
    inc=np.sum(F(0,3)*(np.roll(a,1,1)-a)
               -F(0,2)*(np.roll(a,1,2)-a),axis=(1,2,3))
    close(np.roll(read,-1)-read,inc)
    close(read[0],read[:r].mean()-sum((r-j-1)*inc[j]/r for j in range(r)))
    t,u=[4*np.sin(math.pi*np.arange(k)/k)**2 for k in (n,s)]
    A=u[:,None,None]+u[None,:,None]+u[None,None,:]
    A[0,0,0]=1  # zero numerator at spatial frequency zero
    W=abs(np.fft.fftn(a))**2*(u[None,:,None]+u[None,None,:])
    direct=np.fft.ifft((W/(A+t[:,None,None,None])).mean(axis=(1,2,3)))
    rho=2/(2+A+np.sqrt(A*(A+4)))
    for j in (0,r):
        wrap=(rho**j+rho**(n-j))/(1-rho**n)
        close(direct[j],(W*wrap/np.sqrt(A*(A+4))).mean())
    v,c=direct[0].real,direct[r].real
    assert 0<c<v
    det=np.linalg.det(np.eye(6)+np.kron([[v,c],[c,v]],np.eye(3)))
    close(1/math.sqrt(det),((1+v)**2-c*c)**(-1.5))
    assert 1/math.sqrt(det)>(1+v)**(-3)

def sign_path():
    # Exhaustive four-run signs, with independent transfer traces.
    h,b,w=3,.87,.26
    X=np.array(list(product((-1,1),repeat=4*h))).reshape(-1,4,h)
    interior=(X[:,:,1:]*X[:,:,:-1]).sum(axis=(1,2))
    P,Q=(0,2,3,1),(1,0,3,2)
    shared=X[:,2,-1]*X[:,3,0]
    changed=[(X[:,:,-1]*X[:,list(p),0]).sum(axis=1)-shared for p in (P,Q)]
    def weight(j,t):
        return np.exp(b*(interior+shared+changed[j])+t*changed[1-j])
    T=np.exp(b*np.array([[1,-1],[-1,1]]))
    Z=lambda n: np.trace(np.linalg.matrix_power(T,n))
    close(weight(0,0).sum(),Z(h)*Z(3*h))
    close(weight(1,0).sum(),Z(2*h)**2)
    close(weight(0,b),weight(1,b))
    ix=(X[:,1,-1]+1)+(X[:,2,0]+1)//2
    reduce4=lambda a: np.bincount(ix,weights=a,minlength=4)
    xi=reduce4(weight(0,b))/weight(0,b).sum()
    laws,logs,kl,G=[],[],[],[]
    for j in (0,1):
        nu=weight(j,w)
        J=reduce4(nu)/nu.sum()
        y=reduce4(nu*np.exp((b-w)*changed[1-j]))/reduce4(nu)
        close(J*y/np.dot(J,y),xi)
        laws.append(J)
        logs.append(np.dot(xi,np.log(y)))
        kl.append(np.dot(xi,np.log(xi/J)))
        G.append(math.log(nu.sum()/weight(j,0).sum()))
    lhs=math.log(Z(2*h)**2/(Z(h)*Z(3*h)))-G[0]+G[1]
    close(lhs,logs[0]-logs[1]-kl[0]+kl[1])
    assert abs(lhs-logs[0]+logs[1])>1e-6
    geom=np.sqrt(laws[0]*laws[1])
    close(sum(kl)+2*math.log(geom.sum()),2*np.dot(xi,np.log(xi/(geom/geom.sum()))))

def swap(rng):
    J=rng.uniform(size=(4,5))
    J/=J.sum()
    twin=np.einsum('ab,cd->abcd',J,J)
    affinity=np.sqrt(twin*twin.swapaxes(1,3)).sum()
    C=np.sqrt(J)
    close(affinity,np.trace((C@C.T)@(C@C.T)))
    assert np.linalg.norm(C,2)**4<affinity<1
    x=2-math.sqrt(3)
    close((1+x*x)**2/((1+x)*(1+x**3)),8/9)
    assert 21*math.exp(-2*math.pi)>1/31
    assert 4*Fraction(1,170)<Fraction(1,40)

if __name__=="__main__":
    rng=np.random.default_rng(262)
    flux(rng)
    for r in (1,2,3,4):
        curl(rng,r)
    sign_path()
    swap(rng)
    print("SJ262 finite controls passed (gauge, curl, time coefficient, signed logs, swap)")
