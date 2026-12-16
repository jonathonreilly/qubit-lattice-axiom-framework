"""Finite coherent-state and spectral tests for FK34. Requires NumPy."""
from math import factorial, prod, sqrt
import numpy as np

# A finite set in R^2 with unequal positive half weights. The same kernel
# and stationary normalization as the polynomial identity, not SU(2) samples.
v = np.array([[-.6,.3],[.1,.7],[.45,-.27],[-.1,-.19],[.3,.35]])
h = np.array([1.,.6,.8,1.1,.7])
K = np.exp(v @ v.T)
h /= sqrt(h @ K @ h)
p = (h[:,None]*K)*h[None,:]
pi = p.sum(axis=1)
P = p / pi[:,None]
R = p / np.sqrt(np.outer(pi,pi))
r,U = np.linalg.eigh(R)
assert min(r)>1e-7 and abs(r[-1]-1)<1e-13

def mon(x,b):
    return prod(x[:,i]**k for i,k in enumerate(b))

def poly(terms,alpha=(0,0)):
    out = np.zeros_like(p)
    for (j,k),a in terms.items():
        if any(i>q for i,q in zip(alpha,j)):
            continue
        b = tuple(q-i for i,q in zip(alpha,j))
        c = prod(factorial(q)/factorial(i) for q,i in zip(j,b))
        out += a*c*np.outer(mon(v,b),mon(v,k))
    return out

def check(terms):
    H = poly(terms)
    assert np.max(abs(H+H.T)) < 3e-15
    z = 23
    D = np.diag(np.sqrt(np.arange(1,z,dtype=float)),1)
    q = np.arange(z)
    A = np.array([np.outer(x**q,y**q) for x,y in v])
    den = np.sqrt(np.array([factorial(int(i)) for i in q],float))
    G = np.einsum('i,ijk->jk',h,A)/np.outer(den,den)
    power = lambda i: np.linalg.matrix_power(D,i)
    Lg = np.zeros_like(G)
    for ((a,b),(c,d)),e in terms.items():
        Lg += e*(power(a).T@power(c))@G@(power(b).T@power(d)).T
    assert abs(np.sum(G**2)-1)<2e-14
    norm2 = np.sum(Lg**2)
    terms_by_degree = np.zeros(10)
    J = 0
    for a in range(5):
        for b in range(5):
            M = poly(terms,(a,b))
            factor = factorial(a)*factorial(b)
            terms_by_degree[a+b] += np.sum(M*M.T*p)/factor
            if a+b:
                J += np.sum(M*M*p)/factor
    assert abs(norm2-terms_by_degree.sum())<2e-13
    assert abs(norm2-terms_by_degree[:2].sum())>1e-5
    assert abs(norm2+terms_by_degree.sum())>1e-5
    cond = np.sum(P*H,axis=1)
    x = U.T@(np.sqrt(pi)*cond)
    assert abs(x[-1])<1e-14
    assert sum(x*x/r) <= norm2+2e-13
    assert sum(x[:-1]**2*(1+r[:-1])/(r[:-1]*(1-r[:-1]))) <= J+2e-13

def skew(terms):
    return terms | {(k,j):-c for (j,k),c in terms.items()}

check(skew({((3,0),(0,1)):1., ((1,1),(1,0)):-2., ((2,1),(0,0)):.6}))
check(skew({((1,1),(0,0)):1., ((3,0),(0,0)):-.8}))
print("normal ordering versus independent Hermite expansion; spectral forms and sign/degree mutations")

f = v[:,0]*v[:,1]-.8*v[:,0]**3
m = pi@(f*f)
u = f@p@f
w = np.sum((U.T@(np.sqrt(pi)*f))**2/r)
z = np.sqrt(np.kron(pi,pi))*np.kron(f,f)
assert abs(z@np.linalg.solve(np.kron(R,R),z)-w*w)<2e-11
assert abs((f*f)@p@(f*f)-u*u)>1e-6
assert abs(pi@f**4-m*m)>1e-6
print("independent tensor square and same-sample square distinguished")
from fractions import Fraction as F
for a in (2,10,1000):
    t = 1-F(1,a*a)
    s = t/(1-t*t)
    assert s*(1/t-t)==1 and s*(1-t)==t/(1+t)
print("gapless Gaussian coordinate saturates (3)")
