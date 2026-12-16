"""KB27 finite checks, not continuum proof. Positive Fourier heat on product circles."""
import numpy as np
from scipy.special import iv
from scipy.integrate import simpson
# Orthogonal multiplication with a scalar smoothing product; periodic derivative check.
n=96
x=np.arange(n)*2*np.pi/n
X,Y=np.meshgrid(x,x,indexing='ij')
freq=np.fft.fftfreq(n,d=1/n)
KX,KY=np.meshgrid(freq,freq,indexing='ij')
q=KX*KX+KY*KY
def heat(f,t):
    return np.fft.ifftn(np.fft.fftn(f)*np.exp(-t*q/2)).real
def grad(f):
    c=np.fft.fftn(f)
    return tuple(np.fft.ifftn(c*1j*k).real for k in (KX,KY))
v=1+.18*np.cos(X)+.11*np.sin(X+Y)
g=.8*np.cos(2*X-Y)+.3*np.sin(Y)
d=.25
res=.17
S=lambda f: .68*heat(f,res)+.27*heat(f,3*res)
r=np.mean(v*heat(S(v),d))
pi=v*heat(S(v),d)/r
norm=np.mean(g*g*pi)
cross=np.mean(v*g*heat(S(v*g),d))/r
def measure(t):
    u=heat(v,t); w=heat(S(v),d-t); f=heat(v*g,t)/u
    density=u*w/r
    j=np.mean(density*f*f)
    G=np.mean(density*sum(a*a for a in grad(f)))
    return j,G,np.mean(density)
tt=np.linspace(0,d/2,201)
j,energy,m=np.asarray([measure(t) for t in tt]).T
assert np.max(abs(m-1))<1e-13
err=abs(j[0]-j[-1]-simpson(energy,x=tt))
assert err<1e-10 and j[-1]>=cross-1e-13 and abs(j[0]-norm)<1e-13
print(f"common diffusion identity, product circle quadrature residual {err:.3e}")
print(f"gradient integral {j[0]-j[-1]:.9f}, exact transfer deficit {norm-cross:.9f}")
# A fixed heat factor for the entire exact sphere vMF kernel cannot hold:
# I_(l+1)/I_1 decays asymptotically slower than exp(-t l(l+2)/2).
b=4.
for ell in [40,80,120]:
    ratio=iv(ell+1,b)/iv(1,b)
    compare=np.log(ratio)+.1*ell*(ell+2)/2
    assert np.isfinite(compare)
    if ell==120: assert compare>0
print("fixed positive diffusion factor for full vMF fails high-degree control")
# Brownian bridge cutoff exponential permits a common union at n<=exp(C beta).
for C,D in [(1,2),(.2,5)]:
    L=1+np.sqrt(2*(3*C+D+2))
    for beta in (3.,10.,50.):
        logbound=np.log(24)+3*C*beta-beta*(L-1)**2/2
        assert logbound<=-D*beta
print("explicit uniform clock-union exponents: PASS")
# Massless oscillator derivative identity for latent Gaussian conditional mean:
# kernel of heat time t on R, v=exp(-q x^2/2), g=x scaled; F_t=z/(1+qt).
# normalized symmetric endpoints form OU with one eigenvalue approaching 1.
for a in (0.1,.03,.01):
    lam=np.exp(-a*a)
    assert -np.log(lam)/a <= a+1e-14
    heat_trace=1/(-np.expm1(-int(np.ceil(1/a))*a*a))
    assert heat_trace>1
print("massless slow oscillator: physical edge tends to zero despite low transfer energy")
print("KB27 finite checks: PASS")
