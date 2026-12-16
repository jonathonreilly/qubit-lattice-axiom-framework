"""Finite diagnostics for TE27, not analytic proof or Wilson gap verification."""
import numpy as np
from scipy.integrate import cumulative_simpson, quad
from scipy.stats import chi
from scipy.special import roots_legendre

# Direct polar density quadratures (independent of the log-Hessian argument).
x = np.linspace(0, np.pi, 480001)
s = np.linspace(.08, 5.2, 600)
p = chi.cdf(s, 3)
ws = []
for r in (0., .1, 1., 2., 6., 30., 100., 1000.):
    dens = np.exp(r*(np.cos(x)-1))*np.sin(x)**2
    cum = cumulative_simpson(dens, x=x, initial=0)
    Z = cum[-1]
    cdf = np.clip(cum/Z, 0, 1)
    cdf = np.maximum.accumulate(cdf)
    t = np.interp(p, cdf, x)
    # Numerical quantile derivatives; avoid differential roundoff at ends.
    d = np.sqrt(2/np.pi)*s*s*np.exp(-s*s/2)*Z / (np.exp(r*(np.cos(t)-1))*np.sin(t)**2)
    assert np.max(d)<1000 and np.max(np.sin(t)/s)<1000
    if r:
        w = 2*np.sqrt(r)*np.sin(t/2)
        dw = np.sqrt(r)*np.cos(t/2)*d
        print("  contraction numeric errors %.3g %.3g"%(np.max(w-s),np.max(dw)-1)); assert np.max(w-s)<2e-5 and np.max(dw)<1.0002
        ws.append(w)
        if r>=1:
            north = (t<=np.pi/2)
            assert np.max(d[north])<np.sqrt(2/r)+1e-5
            assert np.max((np.sin(t)/s)[north])<1/np.sqrt(r)+1e-5
    # Direct quadrature of common-radius squared cost.
    if r>=2:
        nodes,weights=roots_legendre(1200)
        probs=(1+nodes)/2
        S=chi.ppf(probs,3)
        W=2*np.sqrt(r)*np.sin(np.interp(probs,cdf,x)/2)
        cost=np.dot(weights,(S-W)**2)/2
        assert cost<=5/r**2
        print("r=%5g radial squared Gaussian cost %.9g < %.9g"%(r,cost,5/r**2))
    print("r=%5g quantile derivative max %.8f"%(r,np.max(d)))
for i in range(len(ws)-1):
    assert np.min(ws[i+1]-ws[i])>-3e-6
assert np.max(abs(ws[1]-ws[3]))>.1 # omitting outer cost at equal KL 0 fails
# Extreme rare southern-hazard test, no CDF subtraction from 1.
r=100.
u=r**(-.5)
t=np.pi-u
norm=quad(lambda y: np.exp(r*(np.cos(y)-1))*np.sin(y)**2,0,np.pi,epsabs=1e-14)[0]
tail_rel=quad(lambda y: np.exp(r*(np.cos(y)-np.cos(t)))*(np.sin(y)/np.sin(t))**2,t,np.pi,epsabs=1e-12)[0]
tail=tail_rel*np.exp(r*(np.cos(t)-1))*np.sin(t)**2/norm
S=chi.isf(tail,3)
der=np.exp(chi.logpdf(S,3)-chi.logsf(S,3))*tail_rel
assert der>np.sqrt(2/r) and der<1000
print("rare south derivative %.9g: uniform 1/sqrt(r) hemisphere bound fails globally"%der)

# Correlated Gaussian triangular common reference: exact map V=L Z+m.
L=np.array([[1.4,0,0],[.45,.7,0],[-.8,.3,1.1]])
m=np.array([.8,-.4,1.2])
cov=L@L.T
D=(np.trace(cov)+np.dot(m,m)-3-np.linalg.slogdet(cov)[1])/2
cost=np.sum((L-np.eye(3))**2)+np.dot(m,m)
assert cost<=2*D
print("correlated Gaussian shared triangular cost %.9f <= %.9f"%(cost,2*D))

# True stationary killed block on three-state PSD transfer. R=lambda I+(1-lambda)Pi.
# Include rare stationary A, and A with internal transitions. Test E[-log p_bridge] and exit.
for mass in (.1,1e-8):
    pi=np.array([mass*.6,mass*.4,1-mass])
    lam=.92
    R=lam*np.eye(3)+(1-lam)*np.broadcast_to(pi,(3,3))
    K=R[:2,:2]
    H=np.sqrt(pi[:2,None]/pi[None,:2])*K
    eig,vec=np.linalg.eigh(H)
    theta=eig[-1]
    f=abs(vec[:,-1])/np.sqrt(pi[:2])
    assert np.max(abs(K@f-theta*f))<1e-12
    for b in (1,2,3,6):
        m=b+1
        Kh=np.linalg.matrix_power(K,m)
        Rh=np.linalg.matrix_power(R,m)[:2,:2]
        survive=Kh/Rh
        endpoints=pi[:2,None]*f[:,None]*Kh*f[None,:]/theta**m
        assert abs(np.sum(endpoints)-1)<1e-12
        kl=-np.sum(endpoints*np.log(survive))
        exitp=np.sum(endpoints*(1-survive))
        bound=-m*np.log(theta)
        assert -1e-12<=exitp<=kl+1e-12<=bound+1e-12
        print("phase mass %.2g block %d exit %.9g KL %.9g bound %.9g"%(mass,b,exitp,kl,bound))
# One scalar massless local Gaussian mode: entropy comparison and gap closure.
a=.0001
omega=2*np.arcsinh(a*a/2)
lam=np.exp(-omega)
C=2/np.pi*(np.sqrt(1-lam**2)+lam*np.arcsin(lam))
assert C>=lam-1e-14 and omega/a<.001
print("massless physical edge %.8g, entropy rate bound %.8g"%(omega/a,-np.log(C)))
print("TE27 diagnostics PASS (finite controls, not a proof of physical gap)")
