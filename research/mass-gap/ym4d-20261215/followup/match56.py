"""MA56 deterministic falsification probes. CPU only. No Wilson sampling."""
from fractions import Fraction as Q
from itertools import product
from math import exp
import numpy as np
import sympy as sy

# Direct asymmetric one-step tilt, tested on two links in a discrete subset.
# For φ(x)·φ(y)=exp(β x·y), shifts x ± t/(2β) with factors
# exp(∓t·x/2) have equal-sign factor exp(d) and crossed exp(ΔF-d).
nodes = np.array(list(product([-1., 1.], repeat=2)))
beta = .35
a = np.array([.21, -.06])
c = a/(2*beta)
d = a@a/(4*beta)
D = np.exp(nodes[:, 0]*nodes[:, 1]*.18+.09*nodes[:, 1])
F = nodes@a
T = np.outer(D, D)*np.exp(beta*nodes@nodes.T)
Z = T*np.exp(F[None, :]-F[:, None])
def pairing(i, j):
    return (np.outer(D*np.exp(-i*F/2), D*np.exp(-j*F/2))*
            np.exp(beta*((nodes+i*c)@(nodes+j*c).T)))
for i in [1,-1]:
    np.testing.assert_allclose(pairing(i,i),T*exp(d))
np.testing.assert_allclose(pairing(1,-1), Z*exp(-d))
ratio = np.linalg.norm(Z,2)/np.linalg.norm(T,2)
assert ratio <= exp(2*d) and ratio > exp(d)
print('two tilts, singular norm ratio, one charge, two charges',
      *(f'{x:.7f}' for x in (ratio, exp(d), exp(2*d))))

# Gauge computation through genuine unit quaternion multiplication.
def cross(x,y):
    return np.array([x[i-2]*y[i-1]-x[i-1]*y[i-2] for i in range(3)],dtype=object)
def quat(x,y):
    return np.r_[x[0]*y[0]-x[1:]@y[1:],
                 x[0]*y[1:]+y[0]*x[1:]+cross(x[1:],y[1:])]
units = np.array([[1,2,2,4],[2,1,-4,2],[4,2,-1,-2],[2,4,2,-1]],dtype=object)*Q(1,5)
assert all(u@u==1 for u in units)
phi = np.array([[0,0,0],[1,-1,2],[-2,0,1],[0,2,-2],[0,0,0]],dtype=object)
inc = np.diff(np.eye(5,dtype=int),axis=0)
lam = 7
A = lam*units[:,1:]
G = inc@phi
eta = inc.T@A
vel = np.array([(quat(np.r_[0,-phi[i]],u)+quat(u,np.r_[0,phi[i+1]]))[1:]
                for i,u in enumerate(units)])
skew = np.array([-2*cross(x,y)/Q(lam) for x,y in zip(phi,eta)])
assert (skew*eta).sum()==0
r = inc.T@((units[:,:1]-1)*G)+abs(inc.T)@np.array([cross(g,a)/Q(lam) for g,a in zip(G,A)])
assert (inc.T@vel==inc.T@G+skew+r).all()
wrong = ((inc.T@vel-inc.T@G+skew-r)**2).sum()
assert wrong>0
print('gauge velocity exact, wrong sign squared residual',wrong)

# Second-order Stein identity tested by symbolic standard Gaussian moments.
x,y=sy.symbols('x y')
z=sy.Matrix([x,y])
def moment(g):
    return sum(c*sy.factorial2(i-1)*sy.factorial2(j-1)
               for (i,j),c in sy.Poly(g,x,y).terms() if i%2==j%2==0)
for h in [sy.Matrix([x*y,x*x+y]),sy.Matrix([-y,x])]:
    J=h.jacobian(z)
    lhs=moment((h.dot(z)-J.trace())**2)
    rhs=moment(h.dot(h)+(J*J).trace())
    upper=moment(h.dot(h)+(J.T*J).trace())
    assert lhs==rhs<upper
    print('Gaussian divergence, trace, Frobenius',lhs,rhs,upper)

# Transfer of first and higher powers through a positive symmetric cut.
X=np.array([[1.,-1.],[-1.,.5],[-1.,1.],[1.,-.5]])
B=np.array([[1.,.2,.4],[.3,.7,.1],[.1,.4,.9],[.2,.8,.4]])
J=B@B.T
J/=J.sum()
for p in [1,2,4,8]:
    magn=np.linalg.norm(X,axis=1)
    phi=X*magn[:,None]**(p/2-1)
    lhs=2*(J.sum(0)@magn**p)
    middle=np.sum(J*np.linalg.norm(phi[:,None,:]+phi[None,:,:],axis=2)**2)
    assert lhs<=middle+1e-12
    if p==1:
        assert middle<=2*np.sum(J*np.linalg.norm(X[:,None,:]+X[None,:,:],axis=2))
    assert np.linalg.norm(X+X[[2,3,0,1]])==0
print('reflection powers 1,2,4,8. Antipodal coupling fails')

# Gaussian controls. Gamma(2) energy spectrum gives a potential covariance
# (1+t)^(-2). A difference at each end and centering the square give t^-8.
def cov(t): return Q(1,(1+t)**2)
def square(t): return 2*cov(t)**2
def gradient(t): return 2*(cov(t)-2*cov(t+1)+cov(t+2))**2
t=10**6
assert abs(t**8*gradient(t)-72)<Q(1,100)
assert t**8*square(t)>10**20
print('scaled derivative-square return, unfiltered control',
      f'{float(t**8*gradient(t)):.5f}',f'{float(t**8*square(t)):.4g}')
t=10**4
static=1e-12
ratios=[exp(-1),float(gradient(t+1)/gradient(t)),
        (static+exp(-51))/(static+exp(-50))]
assert ratios[0]<.4 and .999<ratios[1]<1 and .99999999<ratios[2]<1
print('unit-delay ratios at waits 10000 (gap, massless), 50 (hidden static)',
      *(f'{x:.11f}' for x in ratios))
