# One-loop matching of the 2+2 anisotropic SU(2) Wilson lattice (background field, constant abelian field strength).
# beta_mu_nu = beta*w_mu*w_nu, w=(xi,xi,1/xi,1/xi).  K = sum w_mu khat_mu^2.
# beta_ren[mu,nu] = beta + 8 int [ (1/3) c_mu c_nu - (1+c_mu)(1+c_nu) ]/K^2 - 2(1/w_mu+1/w_nu) int 1/K
#                   - 1/(2 w_mu w_nu) int (w_mu khat_mu^2 + w_nu khat_nu^2)/K
#                 = beta + C[mu,nu] - 11/(3 pi^2) log(1/m)      (m = isotropic infrared mass in scaled units)
import numpy as np
from scipy.special import ive
from scipy.integrate import quad
pi=np.pi
def _big(nu,z):
    m=4*nu*nu; r=1/(8*z)
    return (1-(m-1)*r+(m-1)*(m-9)*r**2/2-(m-1)*(m-9)*(m-25)*r**3/6)/np.sqrt(2*pi*z)
def _g(nu,s):
    z=2*np.asarray(s,float); big=z>1e4
    out=np.empty_like(z); out[~big]=ive(nu,z[~big]); out[big]=_big(nu,z[big]); return out
def g0(s): return _g(0,s)
def g1(s): return _g(1,s)
def integ(f,lo=-30.,hi=30.,n=6001):
    # integral over t in (0,inf) with t=e^y, trapezoid
    y=np.linspace(lo,hi,n); t=np.exp(y); h=y[1]-y[0]
    v=f(t)*t
    return h*(v.sum()-0.5*(v[0]+v[-1]))
def C(xi,mu,nu):
    w=np.array([xi,xi,1/xi,1/xi])
    oth=[s for s in range(4) if s not in (mu,nu)]
    t0=1.0
    def rest(t): return g0(w[oth[0]]*t)*g0(w[oth[1]]*t)
    def A(t):
        a0,a1=g0(w[mu]*t),g1(w[mu]*t); b0,b1=g0(w[nu]*t),g1(w[nu]*t)
        return t*rest(t)*((1/3.)*a1*b1-(a0+a1)*(b0+b1))
    y=np.linspace(-30,40,14001); t=np.exp(y); h=y[1]-y[0]
    v=A(t)*t
    # subtract the log tail smoothly: -(11/3)/(16 pi^2) * t/(t+t0) ... integral of [1/(t+t0) - theta(t>t0)/t] over t = 0
    tail=-(11/3.)/(16*pi**2)*t/(t+t0)
    s=h*(v-tail).sum()
    I2=8*s+(11/(6*pi**2))*(np.euler_gamma+np.log(t0))
    f=lambda t: g0(w[0]*t)*g0(w[1]*t)*g0(w[2]*t)*g0(w[3]*t)
    I1=h*(f(t)*t).sum()
    # int w_mu khat_mu^2/K : khat^2 = 2-2cos
    def D(m):
        o=[s for s in range(4) if s!=m]
        p=g0(w[o[0]]*t)*g0(w[o[1]]*t)*g0(w[o[2]]*t)*2*w[m]*(g0(w[m]*t)-g1(w[m]*t))
        return h*(p*t).sum()
    return I2-2*(1/w[mu]+1/w[nu])*I1-(D(mu)+D(nu))/(2*w[mu]*w[nu])
def Cs(xi):
    c01=C(xi,0,1); c23=C(xi,2,3); cm=C(xi,0,2)
    return c01,c23,cm
if __name__=="__main__":
    c=Cs(1.0)
    print("iso C:",c," expected",-np.log(38.852704*np.exp(-3*pi**2/44))*11/(3*pi**2)-1/(6*pi**2))
    K=3*pi**2/11
    s1=(c[0]+c[1]+4*c[2])/6
    print("  xi     u      C01      C23      Cm      Cs     W=C01+C23-2Cm  lambda=log(m_par/m0)  log(m_perp/m0)")
    prev=None
    for xi in [1,1.05,1.1,1.2,1.3,1.4,1.5,1.6,1.7,1.8,1.9,2,2.2,2.4,2.6,2.8,3,3.5,4,5,6,8,10,15,20,30,50,100,300,1000]:
        a,b,m=Cs(xi)
        s=(a+b+4*m)/6
        lam=-0.5*np.log(xi)-K*(s-s1)
        lamp=0.5*np.log(xi)-K*(s-s1)
        print(f"{xi:7.2f} {2*np.log(xi):7.3f} {a:9.5f} {b:9.5f} {m:9.5f} {s:9.5f} {a+b-2*m:9.5f}  {lam:10.6f} {lamp:10.6f}")
