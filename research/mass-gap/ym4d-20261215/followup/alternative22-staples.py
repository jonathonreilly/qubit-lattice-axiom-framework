"""Finite diagnostics for VS22 staple-dependent Wilson slice comparison."""
import math
import numpy as np
def d(a):
    return 4-2*a if a<=1 else 2/a
for a in [0.,.001,.4,1.,1.5,2.,3.,4.]:
    t = np.linspace(-2,2,2001)
    objective=np.sqrt(np.maximum(0,a*a+2*a*t+4))-a-t
    assert objective.max()<=d(a)+1e-12
    opt=-2 if a<=1 else -2/a
    assert abs(math.sqrt(max(0,a*a+2*a*opt+4))-a-opt-d(a))<1e-12
    for beta in [.25,2.,100.]:
        R=beta*(np.array([a,0.,0.,0.])+np.array([opt,math.sqrt(max(0,4-opt**2)),0.,0.]))
        angle=1/(1+beta)
        cap_opposite=np.array([math.cos(angle),-math.sin(angle),0.,0.])
        assert np.dot(R,cap_opposite)-np.linalg.norm(R)>=-beta*d(a)-6
# A large-staple component can genuinely oppose the common direction.
assert abs(d(4)-.5)<1e-14 and d(.25) >3
print("VS22 exact staple maximization and common-cap lower bound, including low-staple cases: pass")

# Discrete probability mixture normalization with component partition weights
# tested against expansion of the squared integral. These finite sampled
# points are a quadrature illustration, not replacement for S^3 Haar.
U=np.array([[1.,0.,0.,0.],[-1.,0.,0.,0.],[0.,1.,0.,0.],[0.,-1.,0.,0.]])
v=np.array([[0.,1.,0.,0.],[0.,0.,1.,0.],[-1.,0.,0.,0.]])
w=np.array([1.,3.,2.]); w/=w.sum()
a=np.array([3.4,.1,0.,0.]); beta=2.
p=np.exp(beta*U@a)*(np.exp(beta*(U@v.T))@w)**2
p/=p.sum()
mix=np.zeros(len(U)); norm=0.
for i in range(len(v)):
    for j in range(len(v)):
        t=np.exp(beta*U@(a+v[i]+v[j]))
        Z=t.sum()
        norm+=w[i]*w[j]*Z
        mix+=w[i]*w[j]*Z*t/Z
assert np.max(np.abs(mix/norm-p))<1e-14
wrong=np.zeros(len(U))
for i in range(len(v)):
    for j in range(len(v)):
        t=np.exp(beta*U@(a+v[i]+v[j]))
        wrong+=w[i]*w[j]*t/t.sum()
assert np.max(np.abs(wrong-p))>1e-4
# Finite common-reference variance inequality no need for independent mixture
# labels after normalizing. Allow a biased shared cap.
C=np.array([[.7,.2,.1],[.12,.55,.33],[.2,.35,.45]])
z=np.array([.3,.2,.5])
cap=np.array([.5,.5,0.])
eps=min(C[i,j]/cap[j] for i in range(3) for j in range(2))
f=np.array([-2.,.3,3.])
m=C@f
component_var=C@(f**2)-m*m
pmix=z@C
mstar=cap@f
assert all((m-mstar)**2<=component_var/eps+1e-14)
assert pmix@(f*f)-(pmix@f)**2 <= (1+1/eps)*(z@component_var)
print("VS22 true Z-weighted mixture, independent-copy error control and common cap variance comparison: pass")

# Directional gradient bound on log q as a sum of a, one tilted neighbor
# mean, and actual neighbor, each of norm bounded. Finite deterministic
# check of the derivative identity against a difference quotient.
for theta in [.1,.8,2.]:
    u=np.array([math.cos(theta), math.sin(theta),0.,0.])
    du=np.array([-math.sin(theta), math.cos(theta),0.,0.])
    weights=w*np.exp(beta*v@u)
    m=weights@v/weights.sum()
    expected=beta*du@(a+m+v[0])
    def logq(t):
        ut=np.array([math.cos(t),math.sin(t),0.,0.])
        return beta*(a+v[0])@ut+math.log(np.sum(w*np.exp(beta*v@ut)))
    numerical=(logq(theta+1e-5)-logq(theta-1e-5))/2e-5
    assert abs(numerical-expected)<1e-7 and abs(expected)<=6*beta
    assert logq(theta+1/(1+beta))-logq(theta)>=-6
# Regulated Gaussian precision control: conditional variance remains bounded
# as global soft linear mode energy tends to zero.
for n in [16,64,512,2048]:
    kappa=1/n**4
    # periodic 1D discrete Laplacian; positive small regulator.
    eigen=4*math.sin(math.pi/n)**2+kappa
    var_site_given_rest=1/(2+kappa)
    assert .49<var_site_given_rest<.51
    # normalized real cosine Fourier mode f, coefficient at site 0.
    coeff_sq=2/n
    conditional_variance=coeff_sq*eigen*var_site_given_rest
    assert conditional_variance<=100/n**3
    assert 1/eigen >= n*n/41
print("VS22 actual-row log derivative and regulated Gaussian conditional-versus-global Poincare control: pass")
