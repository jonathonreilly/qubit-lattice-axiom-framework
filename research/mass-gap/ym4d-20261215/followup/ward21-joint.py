"""Joint Gaussian cross contraction and exponent diagnostics; not a Wilson proof."""
import math
import numpy as np
L=8
rng=np.random.default_rng(2104)
x=rng.normal(size=(L,L,L))
for _ in range(3):
    x=np.roll(x,-1,axis=2)-x
f=np.fft.fftn(x)
p=2*np.pi*np.arange(L)/L
a=4*np.sin(p/2)**2
A0=a[:,None,None,None];A1=a[None,:,None,None];A2=a[None,None,:,None];A3=a[None,None,None,:]
den=A0+A1+A2+A3
P=np.divide(A1+A2,den,out=np.zeros_like(den),where=den>0)
w=P*abs(f)[None,:,:,:]**2/L**4
v=w.sum()
for tau in (1,2,3):
    c=(w*np.cos(p[:,None,None,None]*tau)).sum()
    assert abs(c)<=v+1e-12
    q1,q2=.6,-.8
    z1=np.array([q1,0.,.3]);z2=np.array([q2,.4,.1])
    vv=sum((w*abs(a0+a1*np.exp(1j*p[:,None,None,None]*tau))**2).sum() for a0,a1 in zip(z1,z2))
    assert abs(vv-((z1@z1+z2@z2)*v+2*(z1@z2)*c))<1e-10*(1+v)
    geom=sum(np.exp(1j*p*j) for j in range(tau))
    lhs=(w*abs(np.exp(1j*p[:,None,None,None]*tau)-1)**2).sum()
    rhs=(w*A0*abs(geom)[:,None,None,None]**2).sum()
    assert abs(lhs-rhs)<1e-10*(1+v)
for alpha in (.05,.17,.3,.333):
    b=1;J=3;d=.1;r=.2
    rho=min((1/alpha-3)/2,b*J-2,d*(J+4))
    assert rho>0
    for logm in (1000,10000,100000):
        h=math.floor(rho*logm/(2*math.log(3/r)))
        assert -rho*logm+h*math.log(3/r)<=-rho*logm/2+1e-10
print("IJ21 common-projection mixed-color cross contraction, exact lag identity and growing-product exponents: pass.")
