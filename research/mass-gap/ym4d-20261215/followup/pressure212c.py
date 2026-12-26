"""PR212c. Circle chain with an exact closing density. Python 3 + NumPy."""
import numpy as np
from math import sin,cos,pi,log,exp
P=2*pi
r=.08
def cdf(y,a,b,z):
    # transition k_r(a,y) times k_b(y,z), b=r**remaining
    v=y+2*r*(sin(y-a)+sin(a))+2*b*(sin(y-z)+sin(z))
    v+=2*r*b*(y*cos(a-z)+.5*(sin(2*y-a-z)+sin(a+z)))
    return v/(1+2*r*b*cos(a-z))
def row(u,a,b,z):
    assert abs(cdf(P,a,b,z)-P)<1.e-12
    l,h=0.,P
    for i in range(48):
        y=(l+h)/2
        if cdf(y,a,b,z)<u:l=y
        else:h=y
    k=(1+2*r*cos(y-a))*(1+2*b*cos(y-z))/(1+2*r*b*cos(a-z))
    e=1.e-5
    da=-(cdf(y,a+e,b,z)-cdf(y,a-e,b,z))/(2*e*k)
    dz=-(cdf(y,a,b,z+e)-cdf(y,a,b,z-e))/(2*e*k)
    return y,1/k,da,dz
def gen(U,L,closed):
    n=len(U)
    x=np.zeros(n)
    A=np.eye(n)
    for i,u in enumerate(U):
        if i==0 or (not closed and i%L==0):
            x[i]=u
        else:
            x[i],q,a,z=row(u,x[i-1],r**(n-i) if closed else 0.,x[0])
            A[i]=q*A[i]+a*A[i-1]+z*A[0]
    return x,A
for L in [3,6,12,24]:
    M=4
    n=L*M
    U=np.random.default_rng(193+L).uniform(.3,6.,n)
    x,A=gen(U,L,True)
    y,B=gen(U,L,False)
    E=np.linalg.solve(B.T,A.T).T-np.eye(n)
    assert abs(E).sum()<=2*M
    assert abs(E).sum(axis=0).max()<2 and abs(E).sum(axis=1).max()<2
    # Markov / density change on the normalized circle.
    def density(x,closed):
        return ((1+2*r*np.cos(x-np.roll(x,1))).prod()/(1+2*r**len(x))
                if closed else np.prod([1+2*r*cos(x[i]-x[i-1]) for i in range(len(x)) if i%L]))
    assert abs(np.linalg.det(A)*density(x,True)-1)<1.e-10
    assert abs(np.linalg.det(B)*density(y,False)-1)<1.e-10
    assert abs(np.linalg.det(A)*density(x,False)-1)>1.e-5
    print(L, round(abs(E).sum()/M,5))
# One massive chain, raw Gaussian precision and the artificial heat exponent.
for E in (.35,.7):
    gamma=2*(np.cosh(E)-1)
    for n in (8,16,50):
        tr=2*np.cosh(E)*np.eye(n)-np.eye(n,k=1)-np.eye(n,k=-1)
        op=tr.copy()
        op[0,0]=op[-1,-1]=exp(E)
        tr[0,-1]=tr[-1,0]=-1
        assert abs(np.linalg.eigvalsh(tr)[0]-gamma)<1.e-10
        assert gamma<=np.linalg.eigvalsh(op)[0]+1.e-10<=gamma+2/n
    for n in (512,8192):
        ev=gamma+4*np.sin(pi*np.arange(n)/n)**2
        q=-np.log1p(-np.exp(-log(n)*ev)).sum()
        assert q>0 and abs(log(q)/log(n)-(1-gamma))<.5
print("Finite circle transports and Gaussian collars consistent.")
