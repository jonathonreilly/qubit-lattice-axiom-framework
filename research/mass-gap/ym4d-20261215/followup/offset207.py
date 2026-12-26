"""SC207. One hidden sign with positive Poisson clocks. Python 3, NumPy, SciPy."""
import numpy as np
from scipy.special import ive

# For X fair, rates 2*(5/4 ± X), conditional mean tanh(k log 3)
# for the signed count difference k. Sum over both signs of k.
k = np.arange(30)
a = k*np.log(3.)
sech = 1/np.cosh(a)
m = np.tanh(a)
weight = np.where(k==0,1.,2.)
def expectation(t,test):
    return np.exp(-2*t)*np.sum(ive(k,3*np.asarray(t)[...,None])*weight*test,axis=-1)
def mmse(t):
    return expectation(t,sech)
def variation(t):
    return expectation(t,sech**3*(2/(1.25+m)+2/(1.25-m)))
def covsum(t):
    return expectation(t,4*sech**3)
nodes,weights=np.polynomial.legendre.leggauss(24)
def integral(f,a=0.,b=1.):
    points=(a+b)/2+(b-a)/2*nodes
    return (b-a)/2*np.dot(weights,f(points))
def clip(t):
    return np.clip(t,0,1)
u=.12
w=.37
for w0 in [0.,w,.91,1.]:
    pred=mmse(u+w0)-mmse(u+w0+1)
    assert abs(integral(lambda v: variation(u+w0+v))-pred)<1e-11
    assert integral(lambda v: covsum(u+w0+v)) <= 9/8*pred+1e-12

# Integrating along the simultaneous diagonal is different. Both C records
# move there, whereas (2) holds J fixed and moves the outside alone.
sync=integral(lambda v:variation(u+2*v))
assert abs(sync-(mmse(u)-mmse(u+2))/2)<1e-11
assert abs(sync-(mmse(u+w)-mmse(u+w+1)))>.01

# Inside exposure [v+h]_0^1, outside exposure v, h uniform on [0,L].
# Compare the original integral, its strip coordinates and the rectangle.
L=.31
def inside(h):
    return (integral(lambda v:variation(u+2*v+h),0,1-h)
            +integral(lambda v:variation(u+v+1),1-h,1))
raw=integral(lambda arr:np.array([inside(h) for h in arr]),0,L)/L
def strip(w):
    return mmse(u+clip(w)+max(0.,w-L))-mmse(u+clip(w)+min(1.,w))
changed=sum(integral(lambda arr:np.array([strip(w) for w in arr]),a,b)
            for a,b in [(0,L),(L,1),(1,1+L)])/L
bound=(integral(lambda w:mmse(u+w)-mmse(u+w+1))
       +L*(mmse(u+1)-mmse(u+2)))/L
assert abs(changed-raw)<1e-11 and raw<bound
# Every start belongs to a unique ancestor of each scale.
rng=np.random.default_rng(31)
size=64
shifts=np.zeros(size)
for b in range(7):
    r=2**b
    shifts+=np.repeat(rng.random(size//r)*L/(2*(1+b)**2),r)
assert 0<=shifts.min()<=shifts.max()<=L
print("SC207 shift and projection checks passed", round(raw,8),round(bound,8))
