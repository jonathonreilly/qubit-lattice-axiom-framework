"""Finite diagnostics of TG25, not a Wilson continuum proof."""
import itertools, math
import numpy as np

rng=np.random.default_rng(2511)
# Finite S^3 quadrature points: normalized mixtures of exponential kernels.
W=np.vstack((np.eye(4),-np.eye(4)))
beta=1.1
K=np.exp(beta*W@W.T)
A=np.array([3.8,.2,.1,0])
field=np.exp(beta*W@A)
for _ in range(30):
    nu0=rng.random(8); nu1=rng.random(8)
    m0=K@nu0; m1=K@nu1
    # Ratio derivative extrema fixed in theta; log osc integral exact.
    ratios=m1/m0; l,h=ratios.min(),ratios.max()
    theta=np.linspace(0,1,4001)
    osc=lambda r:(r-1)/(1+theta*(r-1))
    numerical=np.trapezoid(osc(h)-osc(l),theta)
    assert abs(numerical-math.log(h/l))<1e-6
    # Construct probability mixtures by actual component normalizers.
    for v in range(8):
        raw=K[v,:,None]*field[:,None]*K*nu0[None,:]
        mass=raw.sum(axis=0)
        q=(raw/mass[None,:])@(mass/mass.sum())
        direct=K[v,:]*field*m0; direct/=direct.sum()
        assert np.max(abs(q-direct))<1e-14
    # Bound arithmetic interpolation message log oscillation by maximum row TV.
    coef=0
    for a in np.linspace(0,1,41):
        m=(1-a)*m0+a*m1
        q=K*(field*m)[None,:]; q/=q.sum(axis=1,keepdims=True)
        coef=max(coef,np.max(np.sum(abs(q[:,None,:]-q[None,:,:]),axis=-1))/2)
    out=np.log((K@(field*m1))/(K@(field*m0)))
    assert np.ptp(out)<=coef*np.ptp(np.log(ratios))+1e-8
print('actual mixture weights, arithmetic message interpolation, normalized TV contraction pass')

# Exact stationary finite correlated transfer and symmetric repeated path mark.
X=np.array(list(itertools.product((-1.,1.),repeat=2)))
T=np.exp(.8*X@X.T)
p=T.sum(axis=1)[0]; P=T/p; pi=np.ones(4)/4
v,V=np.linalg.eigh(P); half=(V*np.sqrt(np.maximum(v,0)))@V.T
B=np.diag([1.,0.,0.,0.]); pmark=np.linalg.norm(half@B@half,2)
L=3;m=L-1
Wbad=np.zeros_like(P)
f=np.array([-1.,.3,.6,1.1]); f/=math.sqrt(np.dot(pi,f*f))
E1=np.dot(pi*f,f-P@f); weighted0=0.; weightedleft=0.; symmetric=0.
# Fail if >=1 of either 2 strict interior half-window times bad.
for path in itertools.product(range(4),repeat=2*L+1):
    fail=sum(path[i]==0 for i in (1,2))>=1 or sum(path[i]==0 for i in (4,5))>=1
    if not fail: continue
    w=np.prod([P[a,b] for a,b in zip(path,path[1:])])
    Wbad[path[0],path[-1]]+=w
    pw=pi[path[0]]*w
    weighted0+=pw*f[path[L]]**2; weightedleft+=pw*f[path[0]]**2
    symmetric+=pw*(f[path[0]]*f[path[-1]]+.5*(f[path[0]]-f[path[-1]])**2)
assert np.max(abs(Wbad-Wbad.T))<1e-14
assert abs(weightedleft-symmetric)<1e-13
assert np.linalg.norm(P@B@P@P@B@P,2)<=pmark**2+1e-13
bound=min(1.,2*2**m*pmark**(m/2))
assert np.linalg.norm(Wbad,2)<=bound+1e-13
assert weightedleft<=bound+2*L*E1+1e-13
assert weighted0<=2*bound+8*L*E1+1e-13
print('strict timed marks, reversal-symmetric union norm and single endpoint energy price pass')

# Explicit activation selection; pure exponent arithmetic, K and c unspecified absolute inputs.
for d in (.01,.1,.5,1.):
    s=min(.5, 4-2/(.5+d/2))
    Delta=2/(4-s)
    assert 0<s<4-math.sqrt(2) and .5<Delta<.5+d
    print(f'd={d:g}, s={s:.9g}, activation={Delta:.9g}, margin={.5+d-Delta:.9g}')
