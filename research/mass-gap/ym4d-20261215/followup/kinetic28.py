"""KT28 finite controls. Real stationary normalization, no spectral extrapolation."""
import math
import numpy as np
from scipy.linalg import expm, expm_frechet, eigh

# Exact stationary paths of an interacting two-spin slice. All paths of length 7.
beta, m = 1.25, 3
S = np.array([[-1.,-1.],[-1.,1.],[1.,-1.],[1.,1.]])
M = np.exp(.19*S[:,0]*S[:,1]+.04*S[:,0])
T = M[:,None]*np.exp(beta*S@S.T)*M[None,:]
e, U = eigh(T)
psi = abs(U[:,-1])
P = T*psi[None,:]/(e[-1]*psi[:,None])
assert np.allclose(P.sum(axis=1),1)
r = e[-2]/e[-1]
d = (1-r*r)/(1+r*r)
g = U[:,-2]/psi
length = 2*m+1
ind = np.arange(4**length)
states = (ind[:,None] >> (2*np.arange(length))) & 3
weights = psi[states[:,0]]**2 * P[states[:,:-1],states[:,1:]].prod(axis=1)
assert abs(weights.sum()-1)<1e-13
def inner(f,h):
    return np.sum(weights*f*h)
def sq(f):
    return inner(f,f)
def cond(f,k):
    opposite = ind ^ (1<<k)
    return (weights*f+weights[opposite]*f[opposite])/(weights+weights[opposite])
def block(f,ks):
    for k in ks:
        f=cond(f,k)
    return f
y=g[states]
f=y[:,1:m+1].mean(axis=1)
q=(m+2*sum((m-j)*r**j for j in range(1,m)))/m**2
assert abs(sq(f)-q)<3e-14
assert abs(sq(y[:,2]-r*(y[:,1]+y[:,3])/(1+r*r))-d)<3e-14
odd,even=y[:,1::2].sum(axis=1),y[:,2::2].sum(axis=1)
alt = 2*m*(1-r)/(1+r)+2*r*(1-r**(2*m))/(1+r)**2
assert abs(sq(even-odd)-alt)<1e-12
assert inner(even,odd)/sq(even) >= 1-2*(1-r)/(m*r**(2*m-2))
colors=[[2*j+k for j in range(1,m+1) for k in (0,1) if (j+k)%2==c] for c in (0,1)]
W=sum(sq(f-block(f,ks)) for ks in colors)
assert W<=len(colors)*d/m+1e-13
G=block(block(f,colors[0]),colors[1])
loss=q-sq(G)
individual=np.array([sq(G-cond(G,k)) for k in range(2*length)])
assert loss<=4*W+1e-13 and sq(G-f)<=W+1e-13
assert individual.sum()<=3**2*loss+1e-12  # two temporal neighbors plus partner
assert individual[:2].sum()>1e-8 and individual[2*(m+1):].sum()>1e-8
assert abs(np.dot(G,weights))<1e-13
print("stationary spin sweep, both exterior defects and finite parity identity: PASS")
# A block residual alone cannot be summed as individual defects.
size=8
x=np.arange(2**size)
parity=(-1.)**np.array([int(i).bit_count() for i in x])
cost=sum(np.mean(((parity-parity[x^(1<<i)])/2)**2) for i in range(size))
assert cost==size and np.var(parity)==1
print("unswept parity direct summation fails as required")

# Conditional circle Galerkin analogue of the triple. Weighted divergence form.
# Exact symbols for differentiation, derivative of the normalized generator tested
# by Frechet differentiation versus perturbing the actual conditional laws.
n=41
x=2*np.pi*np.arange(n)/n
freq=np.fft.fftfreq(n,1/n)
D=np.fft.ifft(1j*freq[:,None]*np.fft.fft(np.eye(n),axis=0),axis=0).real
assert np.max(abs(D@np.cos(x)+np.sin(x)))<1e-12
b=1.8
t=1/(b*np.sqrt(26*np.e))
def gen(z):
    w=np.exp(.35*np.cos(2*x)+b*np.cos(x[:,None]-z[None,:]).sum(axis=1))
    w/=w.sum()
    return w,-(D.T@(w[:,None]*D))/w[:,None]
for z in (np.array([.1,.2]),np.array([0.,np.pi]),np.array([2.1,-1.2])):
    w,L=gen(z)
    assert np.max(abs(w@L))<1e-11
    for f in (np.sin(x)+.1*np.sin(3*x),np.cos(13*x),np.cos(19*x)):
        h=expm(t*L)@f
        var=w@((f-w@f)**2)
        assert abs(w@(h-f))<1e-11
        assert w@((h-f)**2)<=var+1e-11
        assert w@((D@h)**2)<=var/(2*np.e*t)+1e-11
        out=0
        for j in (0,1):
            dlog=b*np.sin(x-z[j])
            dL=-dlog[:,None]*L-(D.T@((dlog*w)[:,None]*D))/w[:,None]
            delta=expm_frechet(t*L,t*dL,compute_expm=False)@f
            dz=np.eye(2)[j]*1e-5
            finite=(expm(t*gen(z+dz)[1])@f-expm(t*gen(z-dz)[1])@f)/2e-5
            assert np.max(abs(delta-finite))<1e-7
            out+=w@(delta**2)
        assert out<=b*b*t*var+1e-10
print("conditional derivative control including cancelling endpoints and high modes: PASS")
# A periodic lattice S^3 tangent gauge pullback at the identity. In the even
# checkerboard direction all inequalities in the vertex-speed bound saturate.
a=np.indices((4,4,4)).sum(axis=0)
v=(-1.)**a
price=sum(np.sum((v-np.roll(v,1,axis=i))**2) for i in range(3))
assert price==12*np.sum(v*v)
print("temporal-frame factor 12 attained by checkerboard tangent")
for a in [.1,.03,.01,.003]:
    u=math.exp(-a*a)
    gap=-math.log(u)/a
    s=(1+u)/(1-u)
    d=(1-u*u)/(1+u*u)
    sig=u/(b*(1-u*u))
    assert math.isclose(d/s,(1-u)**2/(1+u*u),rel_tol=1e-10)
    assert math.isclose(1/(sig*s),b*(1-u)**2/u,rel_tol=1e-10)
    assert abs(gap-a)<1e-12
    # For a matched physical window length, q_m >= u^(m-1) and loss is o(a^2).
    m=math.ceil(1/a)
    ratio=(m+2*sum((m-j)*u**j for j in range(1,m)))/m**2
    assert ratio>=u**(m-1) and d/m/ratio<=1.2*a**3
print("Gaussian quadratic sharpness and gapless matched-window control: PASS")
print("KT28 finite diagnostics: PASS")
