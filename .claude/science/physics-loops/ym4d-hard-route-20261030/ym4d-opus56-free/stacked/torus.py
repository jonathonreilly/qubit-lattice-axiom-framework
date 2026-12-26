# GUIDE: the coefficient K_{N,S} of Theorem E:  V^2 beta^2 Cov(E(x),B(0)) = 4 K_{N,S}/log beta + o(1/log beta), x on the time axis, N odd, separation N/2.
#   K = 1/16 + (1/2pi^2) int_cell d^4th { (w/w0) Y - |th|^-4 Y0 1(|th|<rho1) },  Y = 2 sum_j |h_j|^2 - 4 q^2,  p_0-sums done in closed form.
import numpy as np, sys
from scipy.integrate import quad, dblquad
def Kinf():
    f=lambda w: w**4*(np.sinh(w)/w-1)*(2*np.cosh(w)**2+1)/np.sinh(w)**5
    return -.25*quad(f,1e-6,60)[0]
def Kinf_direct():          # 1/16 + slab integral of the 4D integrand - 1/16, x0 integrated numerically
    def Y(w,x):
        P=1/(np.cosh(w)-np.cos(x)); return .25*P*P*(2*w*w*np.cosh(w/2)**2*np.sin(x/2)**2*P*P-4*(.75-.5*w*np.sinh(w)*P)**2)
    g=lambda w: (2/np.pi)*w*w*quad(lambda x:Y(w,x),-np.pi,np.pi,points=[0],limit=400,epsabs=1e-12)[0]
    return quad(g,1e-3,40,limit=400,points=[.05,.5,3])[0]
def K(N,S,n,seed=1):
    rng=np.random.default_rng(seed); ps=2*np.pi*np.arange(S)/S; P=np.array(np.meshgrid(ps,ps,ps,indexing='ij')).reshape(3,-1)      # p_perp, column 0 is 0
    om=lambda k: 2*np.arcsinh(.5*np.sqrt((4*np.sin(k/2)**2).sum(1)))
    o0=om(P[None])[0]; lw0=-2*np.log(2*np.cosh(N*o0[1:])-2).sum() if N*o0.max()<300 else -2*(N*o0[1:]+2*np.log1p(-np.exp(-N*o0[1:]))).sum()
    # sum_{p0} khat_0^2/khat^2 = N - kperp^2 * N sinh(N om)/(2 sinh om (cosh N om - cos N th0))
    def frac(k,o,x0): X=N*o; e=np.exp(-X); return N*(4*np.sin(k/2)**2).sum(1)/(2*np.sinh(o))*(1-e*e)/(1+e*e-2*e*np.cos(x0)[:,None])
    x00=np.zeros(1); q0=-(frac(P[None][:,:,1:],o0[None][:,1:],x00)).sum() if S>1 else 0.   # value at theta->0 of the p_perp != 0 terms
    box=np.array([np.pi/N]+[np.pi/S]*3); rho1=np.pi/max(N,S); Rm=np.sqrt((box**2).sum()); lo,hi=np.log(1e-3*rho1),np.log(Rm); out=[]
    B=max(1,int(4e5//S**3)); done=0
    while done<n:
        u=rng.normal(size=(B,4)); u/=np.linalg.norm(u,axis=1)[:,None]; r=np.exp(lo+(hi-lo)*rng.random(B)); th=u*r[:,None]; ins=(np.abs(th)<=box).all(1)
        k=P[None]+th[:,1:,None]; o=om(k); x0=N*th[:,0]; X=N*o; e=np.exp(-X); c=np.cos(x0)[:,None]
        lw=-2*(X+np.log(1+e*e-2*e*c)).sum(1)-lw0-4*np.log(N)*0
        lw=lw+4*np.log(N)+4*np.log(r)                                                      # (w/w0)|th|^4 ; w0 contains prod_{p0!=0} p0hat^2 = N^2
        q=.75-(frac(k,o,x0).sum(1)+q0)
        # S1 = sum_{p0} e^{i k0 N/2} 2 sin(k0/2)/khat^2 , |S1| = N cosh(om N/2) 2 sinh(om/2)|1-e^{i x0}|/(2 sinh om (cosh N om - cos x0)) , phase common to all p_perp
        S1=N*(np.exp(-X/2)+np.exp(-1.5*X))*np.sinh(o/2)*2*np.abs(np.sin(x0/2))[:,None]/(np.sinh(o)*(1+e*e-2*e*c))
        h=np.abs(((np.exp(-1j*k)-1)*S1[:,None,:]).sum(2))**2
        Y=2*h.sum(1)-4*q*q; Y0=2*u[:,0]**2*(1-u[:,0]**2)-4*(u[:,0]**2-.25)**2
        out.append((np.where(ins,np.exp(lw)*Y,0)-Y0*(r<rho1))*(hi-lo)); done+=B
    z=np.concatenate(out); return 1/16+z.mean(),z.std()/np.sqrt(len(z))
if __name__=="__main__":
    print("K_infinity closed form %.6f   direct integral %.6f"%(Kinf(),Kinf_direct()),flush=True)
    for N,S,n in ((5,1,2e6),(9,1,2e6),(41,1,2e6),(201,1,2e6),(5,3,2e6),(7,3,2e6),(9,3,2e6),(15,3,2e6),(31,3,1e6),(101,3,1e6),(9,5,1e6),(15,5,1e6)):
        m,e=K(N,S,n); print("N=%d S=%d  K=%+.4f(%.4f)"%(N,S,m,e),flush=True)
