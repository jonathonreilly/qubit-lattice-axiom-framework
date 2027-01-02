# Validation of the SU(N) one-loop formula on the usual 3+1 anisotropic lattice (Karsch 1982).
# w_i = xi^(-1/2), w_0 = xi^(3/2).  g_sigma^-2 = g_E^-2 + c_sigma(xi), g_tau^-2 = g_E^-2 + c_tau(xi).
# Known: c_sigma'(1), c_tau'(1) = 0.11403, -0.06759 (SU2);  0.20161, -0.13195 (SU3); sum = b0 = 11N/(48 pi^2).
import numpy as np
from scipy.special import ive
import importlib.util
spec=importlib.util.spec_from_file_location("ol","work/agents/challenge-c/oneloop.py"); ol=importlib.util.module_from_spec(spec); spec.loader.exec_module(ol)
g0,g1=ol.g0,ol.g1; pi=np.pi
y=np.linspace(-34,46,20001); t=np.exp(y); h=y[1]-y[0]
def parts(w,mu,nu):
    G0=[g0(w[s]*t) for s in range(4)]; G1=[g1(w[s]*t) for s in range(4)]
    o=[s for s in range(4) if s not in (mu,nu)]
    A=t*G0[o[0]]*G0[o[1]]*((1/3.)*G1[mu]*G1[nu]-(G0[mu]+G1[mu])*(G0[nu]+G1[nu]))
    tail=-(11/3.)/(16*pi**2)*t/(t+1.0)
    I2=8*h*(A*t-tail).sum()+(11/(6*pi**2))*np.euler_gamma
    f=G0[0]*G0[1]*G0[2]*G0[3]; I1=h*(f*t).sum()
    def D(m):
        q=[s for s in range(4) if s!=m]; return h*(G0[q[0]]*G0[q[1]]*G0[q[2]]*2*w[m]*(G0[m]-G1[m])*t).sum()
    return I2-2*(1/w[mu]+1/w[nu])*I1, (D(mu)+D(nu))/(w[mu]*w[nu])
def C(N,w,mu,nu):
    a,b=parts(w,mu,nu); return N/2*a-0.5*(N-2/N)*b
def W(xi): return np.array([xi**1.5,xi**-.5,xi**-.5,xi**-.5])
# bhat = 4/g^2.  C(xi) is the shift at fixed infrared scale in scaled units (geometric-mean spacing a_geo = a_s xi^(-1/4)).
# renormalised coupling at fixed a_s must agree: bhat_s + C_s(xi) + rate*log(1/m a_geo) = bhat_E + C(1) + rate*log(1/(m a_E)), a_s=a_E.
def csct(N,xi):
    r=11*N/(6*pi**2); c1=C(N,W(1.0),1,2); lg=-0.25*np.log(xi)
    cs=(c1-C(N,W(xi),1,2)-r*(-lg)*(-1)*(-1)) if False else None
    # -rate*log(1/m_scaled), m_scaled = m*a_geo ; log(1/m_scaled)= log(1/(m a_s)) + log(xi)/4
    s=c1-C(N,W(xi),1,2)+r*0.25*np.log(xi); tt=c1-C(N,W(xi),0,1)+r*0.25*np.log(xi)
    return s/4,tt/4
for N,exp in ((2,(0.11403,-0.06759)),(3,(0.20161,-0.13195))):
    e=1e-3; p=csct(N,1+e); m=csct(N,1-e)
    print("SU(%d) c_sigma' = %.5f  c_tau' = %.5f   known"%(N,(p[0]-m[0])/(2*e),(p[1]-m[1])/(2*e)),exp," b0=",round(11*N/(48*pi**2),5))
    for xi in (2,5,20,1000.):
        s,tt=csct(N,xi); b0=11*N/(48*pi**2)
        print("   xi=%7.1f c_sigma=%9.5f c_tau=%9.5f   Lambda(xi)/Lambda_E=%.4f"%(xi,s,tt,np.exp(-(s+tt)/(4*b0))))
