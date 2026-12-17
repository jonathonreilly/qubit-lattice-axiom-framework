"""OF58. Deterministic finite counterchecks, no Wilson limiting numerics."""
from itertools import product
from math import cosh, log, sqrt, tanh
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import block_diag
from scipy.special import softmax

# A ring with two row choices (unit coordinate vectors) and two signs on
# each crossing. Enumerate every latent state and use the exact density.
m = 4
X = np.array(list(product(range(2), repeat=m)))
F = np.array(list(product([-1,1], repeat=2*m))).reshape(-1,m,2)
P = np.eye(2)[X][:,None]*F[None,:,:,0,None]
Q = np.eye(2)[np.roll(X,-1,axis=1)][:,None]*F[None,:,:,1,None]
S = (P+Q).reshape(-1,2*m)
beta = 1.7
b = sqrt(beta)
log_prior = (beta*(P*Q).sum(axis=(2,3))+.31*X[:,0,None]).ravel()
def law(r,z,correct=True):
    return softmax(log_prior+r*S@z-correct*(r*r/2)*(S*S).sum(axis=1))

def rhs(r,w):
    z,j = w[:2*m], w[2*m:].reshape(2*m,2*m)
    p = law(r,z)
    s = p@S
    c = (S.T*p)@S-np.outer(s,s)
    return np.r_[s,(r*c@j).ravel()]

def flow(g):
    initial = np.r_[g, np.eye(2*m).ravel()]
    w = solve_ivp(rhs,(0,b),initial,rtol=2.e-11,atol=1.e-12,method="DOP853").y[:,-1]
    return w[:2*m],w[2*m:].reshape(2*m,2*m)

g = np.array([.24,-.42,.55,1.05,-.22,.19,.6,-.78])
z,j = flow(g)
p = law(b,z)
def split_error(prob):
    rows = prob.reshape(len(X),-1).sum(axis=1)
    marginal = rows@X
    return np.max(np.abs(rows-np.where(X,marginal,1-marginal).prod(axis=1)))

assert split_error(p)<1e-12
assert split_error(law(b,z,False))>1e-7 and split_error(law(b,g,False))>.01
v = np.linspace(-.7,1,2*m)
dz = (flow(g+1e-5*v)[0]-flow(g-1e-5*v)[0])/2e-5
assert np.linalg.norm(dz-j@v)<2e-8 and np.linalg.norm(dz-v)>.1
assert np.linalg.svd(j,compute_uv=False).min()>1-1e-11
row_p = p.reshape(len(X),-1).sum(axis=1)
cond_s = ((p[:,None]*S).reshape(len(X),-1,2*m).sum(axis=1)/row_p[:,None])-p@S
K = (cond_s.T*row_p)@cond_s
Gamma = beta*j.T@K@j
# An additive term plus interaction between two rows tests regression slack.
u = X[:,0]-.4*X[:,2]+2*X[:,1]*X[:,3]
u -= row_p@u
B = b*(u*row_p)@cond_s@j
recovered = B@np.linalg.pinv(Gamma,hermitian=True)@B
var = row_p@(u*u)
assert 1e-5<recovered<var-1e-5
assert np.linalg.norm(B-B@np.linalg.pinv(Gamma)@Gamma)<1e-9
print("finite sign ring, split defect without quadratic =", round(split_error(law(b,z,False)),6))
print("regression and terminal variance", round(recovered,6),round(var,6))

# Quaternionic rooted gauge frame on a square and nonuniform expanding
# equivariant radial map F(x)_e=(1+|x_e|^2)x_e. Compare distinct determinants.
def mul(a,b):
    return np.r_[a[0]*b[0]-a[1:]@b[1:],a[0]*b[1:]+b[0]*a[1:]+np.cross(a[1:],b[1:])]

def tangent(x):
    columns=[]
    for basis in np.eye(9):
        xi = np.vstack((np.zeros(4),np.c_[np.zeros(3),basis.reshape(3,3)]))
        columns.append(np.concatenate([mul(xi[e],x[e])-mul(x[e],xi[(e+1)%4]) for e in range(4)]))
    return np.column_stack(columns)

x = np.sin(np.arange(16).reshape(4,4)*.7+.3)
z = x*(1+(x*x).sum(axis=1,keepdims=True))
j = block_diag(*[(1+a@a)*np.eye(4)+2*np.outer(a,a) for a in x])
a0,a1 = tangent(x),tangent(z)
assert np.linalg.norm(j@a0-a1)<1e-12
ld = lambda a: np.linalg.slogdet(a)[1]
assert ld(a1.T@a1) >= 6*np.log(np.linalg.norm(z[:3],axis=1)).sum()
h0,h1 = (np.linalg.qr(a,mode='complete')[0][:,9:] for a in (a0,a1))
jh = h1.T@j@h0
vertical = .5*(ld(a1.T@a1)-ld(a0.T@a0))
assert abs(ld(j)-ld(jh)-vertical)<1e-11 and abs(ld(j)-ld(jh)-2*vertical)>1.
assert np.linalg.svd(jh,compute_uv=False).min()>1
print("quaternion log volumes, full and horizontal",round(ld(j),6), round(ld(jh),6))

# One Gaussian oscillator. R here uses the general (degree one) version.
for jscale in (20,60,180):
    N=10*jscale
    k=2*cosh(1/jscale)*(cosh(1/jscale)-1)
    cap=1/k-1
    massive=2/(cosh(4/jscale)-1)
    soft=2/(cosh(1/(4*N))-1)
    assert massive<cap<soft
    # The log determinant per site stays bounded for the soft oscillator.
    angles=np.pi*np.arange(2*N)/N
    vals=(2+2*np.cos(angles))/(2*cosh(1/(4*N))-2*np.cos(angles))
    assert abs(vals.max()/soft-1)<1e-8
    avg_log = np.log1p(vals).mean()
    assert avg_log<2 and -log(tanh(.25))>log(2)
    print("j, cap, soft peak, log volume/site", jscale,round(cap,3),round(soft),round(avg_log,6))
