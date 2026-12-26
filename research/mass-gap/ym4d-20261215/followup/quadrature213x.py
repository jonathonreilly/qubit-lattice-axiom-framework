"""Finite diagnostics only for PQ213x. Python 3 with NumPy."""
import numpy as np

def grid(D,d):
    r=d//2
    t=np.pi*np.arange(d-1,2*D-d+2,2)/D
    a=np.pi*(2*np.arange(1,r+1)+(d%2)-1)/D
    z=np.exp(1j*t)
    w=abs(1-z)**(-2*r)*np.prod(np.cos(a[:-1,None])-z.real,axis=0)
    assert min(w)>0 and len(w)==D-d+2
    w/=sum(w)
    M=z[None,:]**np.arange(D-d+1)[:,None]
    assert np.max(abs(M@(w*((1-z)/2)**d))) < 1e-11
    assert np.linalg.matrix_rank(M)==len(w)-1
    v=np.exp(1j*np.linspace(a[-1]+1e-3,np.pi,301))
    G=(1-(-1)**(d+1)*v**D)/((1-v)**(d%2)*np.prod(
        v*v-2*v*np.cos(a[:,None])+1,axis=0))
    assert min((((1-v)/2)**d*G).real)>-1e-10

def fejer(D,r):
    z=np.exp(1j*np.pi*np.arange(1,2*D,2)/D)
    y=abs(1-z)**-2
    l=r//2
    n=r-l+1
    u=np.minimum(y/y[l],1)
    t=np.arcsin(np.sqrt(u))
    w=1-np.prod(1-y/y[:l,None],axis=0)*(np.sin(n*t)/(n*np.sin(t)))**2
    w[:l]=1
    if l:
        w[-l:]=1
    w/=w.mean()
    assert min(min(w),1/max(w))>.01*min(1,r*r/D)
    assert max(abs(np.fft.ifft(w*((1-z)/2)**(2*r))[:D-2*r+1]))<1e-10

def psd(A):
    assert np.linalg.eigvalsh(A).min()>-2e-12

def matrices(h):
    X=np.diag([.1,.6,.99])
    I=np.eye(3)
    E=np.random.default_rng(h).normal(size=(3,3))*.004/2**h
    c=np.cos(np.pi/(2*h))**h
    V=X+1j*c*E
    alpha=np.pi/(2*h)
    for sign in (-1,1):
        z=1-np.cos(alpha)*np.exp(1j*alpha*sign)
        assert abs((1-z)**h-sign*1j*c)<1e-12
        assert abs(abs(z)-np.sin(alpha))<1e-12
        assert abs(abs(2*z-1)-1)<1e-12
    T=lambda C:X@C@X+c**2*E.T@C@E
    psd(I-X@X-4**h*c*c*E.T@E)
    psd(I-T(I)-(1-4**(-h))*(I-X@X))
    A=I
    for p in range(1,9):
        A=T(A)
        B=np.linalg.matrix_power(X,2*p)
        psd(A-B)
        psd(I-A)
        s=sum(np.linalg.svd(V,compute_uv=False)**(2*p))
        assert A.trace()<=s+1e-12
        assert B.trace()+sum(np.linalg.svd(c*E,compute_uv=False)**(2*p))<=s+1e-12

for D in range(2,19):
    for d in range(2,D+1):
        grid(D,d)
for D in (6,19,127,512):
    for r in range(1,min(15,D//2)):
        fejer(D,r)
for h in (2,3,7,11):
    matrices(h)
assert np.linalg.svd(.25*np.array([[1,1j],[-1j,1]]),compute_uv=False)[1]<1e-10
print("PQ213x finite diagnostics passed")
