# Continuum limit of K for cubes L^4, distance L/2 (GUIDE; the rigorous bound is in cube_iv.cpp).
# Ewald sums at the self-dual point tau0 = 1/(4 pi); all integrals over the heat time are elementary in four dimensions.
#   |A|^4 rho(A) = exp(-2 D(A)),  Y = 2 sum h_j^2 - 4 q^2,
#   2 pi^2 K = pi^2/8 + int_{S^3} da { int_0^pi (drho/rho) [e^{-2D} Y - Y0] + (1/2) log(1+|v|^2) Y0 },  A = rho (1,v) on a face of the cube.
import numpy as np, itertools, sys
from scipy.special import exp1
from numpy.polynomial.legendre import leggauss
t0=1/(4*np.pi); lam=np.pi
P=2*np.pi*np.array([n for n in itertools.product(range(-3,4),repeat=4) if sum(x*x for x in n)<=14],float); sg=np.where(np.round(P[:,0]/(2*np.pi)).astype(int)%2==0,1.,-1.)
nz=(P**2).sum(1)>0; P1=P[nz]
M=np.array([m for m in itertools.product(range(-3,4),repeat=4) if 0<sum(x*x for x in m)<=10],float)
Mh=np.array([(m[0]+.5,)+m[1:] for m in itertools.product(range(-4,4),range(-3,4),range(-3,4),range(-3,4)) if (m[0]+.5)**2+sum(x*x for x in m[1:])<=10.5],float)
def gs(s): e=np.exp(-lam*s)/(4*np.pi**2); return -e*(lam/s+1/s**2), e*(lam**2/s+2*lam/s**2+2/s**3)
sM=(M**2).sum(1); g1,g2=gs(sM); cq=-(2*g1+4*M[:,0]**2*g2); u=np.exp(-lam*sM)/np.pi**2*(1/sM**2+1/(4*t0*sM))
sH=(Mh**2).sum(1); _,g2h=gs(sH); ch=-4*Mh[:,:1]*Mh[:,1:]*g2h[:,None]
c0=.25*np.exp(-t0*(P1**2).sum(1)).sum()+.25; E0=exp1(t0*(P1**2).sum(1)).sum()
def Ein(z):  # int_0^z (1-e^-s)/s ds
    z=np.asarray(z,float); small=z<1e-3; r=np.where(small,z-z*z/4+z**3/18,0.); zz=np.where(small,1.,z); return np.where(small,r,np.euler_gamma+np.log(zz)+exp1(zz))
def fields(A):   # A: (n,4)
    k=A[:,None,:]+P[None]; k2=(k**2).sum(2); e=np.exp(-t0*k2)/k2; q=(k[:,:,0]**2*e).sum(1)-c0+(np.cos(A@M.T)-1)@cq
    h=np.stack([(sg*k[:,:,0]*k[:,:,j]*e).sum(1) for j in (1,2,3)],1)+np.cos(A@Mh.T)@ch
    D=E0-exp1(t0*k2[:,nz]).sum(1)+(1-np.cos(A@M.T))@u-Ein(t0*(A**2).sum(1))
    return D,q,h
def Y0(a0): return 2*a0*(1-a0)-4*(a0-.25)**2     # a0 = square of the time component of the unit vector
def K(n,nr):
    x,wx=leggauss(n); v=(x+1)/2; wv=wx/2; y,wy=leggauss(nr); r=np.pi*(y+1)/2; wr=np.pi*wy/2; tot=0.; parts=[]
    V=np.array(list(itertools.product(v,repeat=3))); W=np.array([a*b*c for a,b,c in itertools.product(wv,repeat=3)]); n2=1+(V**2).sum(1)
    for face,mult in ((0,16),(3,48)):
        xi=np.ones((len(V),4)); xi[:,[i for i in range(4) if i!=face]]=V; y0=Y0(xi[:,0]**2/n2); s=(W/n2**2*.5*np.log(n2)*y0).sum()
        for ri,wi in zip(r,wr):
            D,q,h=fields(ri*xi); s+=wi/ri*(W/n2**2*(np.exp(-2*D)*(2*(h**2).sum(1)-4*q*q)-y0)).sum()
        parts.append(mult*s); tot+=mult*s
    return 1/16+tot/(2*np.pi**2),parts
if __name__=="__main__":
    A=np.array([[.3,.7,1.1,2.],[1e-3,2e-3,0,1e-3]]); D,q,h=fields(A); print("fields",D,q,h)
    # sum rule: q for the four directions adds to zero
    print("sum rule",sum(fields(A[:, [m]+[i for i in range(4) if i!=m]])[1] for m in range(4)))
    for n,nr in ((4,6),(6,8),(8,10),(10,12)): print(n,nr,K(n,nr),flush=True)
