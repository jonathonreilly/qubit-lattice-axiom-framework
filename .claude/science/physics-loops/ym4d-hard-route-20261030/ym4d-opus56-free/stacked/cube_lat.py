# K_{L,L} of (6.2) for cubes L^4 at the distance L/2, deterministic: Gauss rule in the coordinates A = rho(1,v), sums over p_0 in closed form (6.11). GUIDE.
import numpy as np, itertools, sys, time
from numpy.polynomial.legendre import leggauss
pi=np.pi
def Y0(a0): return 2*a0*(1-a0)-4*(a0-.25)**2
def K(L,n):
    p=2*pi*np.arange(L)/L; p=np.where(p>pi,p-2*pi,p); G=np.array(np.meshgrid(p,p,p,indexing='ij')).reshape(3,-1); o=np.argsort((G**2).sum(0),kind='stable'); G=G[:,o]   # first entry p = 0
    om0=2*np.arcsinh(np.sqrt((4*np.sin(G/2)**2).sum(0))/2); X0=L*om0; l0=X0[1:]+2*np.log1p(-np.exp(-X0[1:]))         # log(2cosh X-2)
    x,wx=leggauss(n); v=(x+1)/2; wv=wx/2; r=pi*v; wr=pi*wv; tot=0.
    for face,mult in ((0,16),(3,48)):
        if face==0: idx=[(i,j,k) for i in range(n) for j in range(i,n) for k in range(j,n)]; sym=[{3:6,2:3,1:1}[len({*t})] for t in idx]
        else: idx=[(i,j,k) for i in range(n) for j in range(n) for k in range(j,n)]; sym=[2 if t[1]!=t[2] else 1 for t in idx]
        I=np.array(idx); w=wv[I].prod(1)*np.array(sym,float); V=v[I]; n2=1+(V**2).sum(1); xi=np.ones((len(V),4)); xi[:,[i for i in range(4) if i!=face]]=V
        y0=Y0(xi[:,0]**2/n2); s=(w/n2**2*.5*np.log(n2)*y0).sum(); ch=max(1,int(1.2e6/L**3))
        for b0 in range(0,len(V),ch):
            z=xi[b0:b0+ch]; yy=y0[b0:b0+ch]; ww=w[b0:b0+ch]/n2[b0:b0+ch]**2
            for ri,wi in zip(r,wr):
                A=ri*z; phi=A[:,:1]; k2=0; d=[]
                for j in range(3): kj=G[j][None]+A[:,j+1:j+2]/L; k2=k2+4*np.sin(kj/2)**2; d.append(np.exp(-1j*kj)-1)
                om=2*np.arcsinh(np.sqrt(k2)/2); X=L*om; c=np.cos(phi); den=np.cosh(X)-c
                q=(L*(1-np.tanh(om/2)*np.sinh(X)/den)).sum(1)-L**4/4
                f=L*np.cosh(X/2)/(2*np.cosh(om/2)*den); h2=sum(abs((dj*f).sum(1))**2 for dj in d)*4*np.sin(phi[:,0]/2)**2
                ld=X+np.log1p(np.exp(-2*X)-2*c*np.exp(-X)); D=ld[:,0]+(ld[:,1:]-l0[None]).sum(1)-2*np.log(L)      # -(1/2) log(w/w_0)
                nn=(A**2).sum(1); rho4=nn**2/L**4*np.exp(-2*D)
                s+=wi/ri*(ww*(rho4*(2*h2-4*q*q)-yy)).sum()
        tot+=mult*s
    return 1/16+tot/(2*pi**2)
for a in sys.argv[1:]:
    L,n=[int(t) for t in a.split(',')]; t=time.time(); k=K(L,n); print("L = %3d  n = %2d  K = %.6f   (K+0.632860)*L^2 = %.2f   (%.0f s)"%(L,n,k,(k+.632860116897)*L*L,time.time()-t),flush=True)
