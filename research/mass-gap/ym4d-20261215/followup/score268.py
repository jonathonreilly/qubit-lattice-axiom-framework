"""LS268. Finite algebraic controls only."""
from math import exp, sqrt, log, cosh, ceil, e
from itertools import product, combinations
import numpy as np

# Conditional mixtures of six staples along one quaternion direction.
# Integrate using finite link measures to test the change of pin.
link = [-1., -.3, .2, 1.]
beta, s = 1.7, 32
tables = [([4,1,5],[-6,1,3]), ([1,7,3],[-5,-1,6])]
def fixed(H,x):
    a,v = tables[H]
    return [u*exp(beta*x*z) for u,z in zip(a,v)]
def law(H):
    w = np.array([sum(fixed(H,x)) for x in link])
    return w/w.sum()
def pin(H,x,d):
    w, v = fixed(H,1.), tables[H][1]
    def poly(t):
        a = u = 1.
        for j in range(1,d+1):
            u *= (12*beta+t)/j
            a += u
        return exp(-12*beta)*a
    return sum(u*poly(beta*(x-1)*z) for u,z in zip(w,v))/sum(w)
d = ceil(24*beta*(e-1)+12*log(s))
p,q = law(0), law(1)
for j,r in enumerate([p,q]):
    for x,w in zip(link,r):
        assert abs(pin(j,x,d)*r[-1]/w - 1) < 1e-12
def score(power):
    v = 0
    for i,j in product(range(4),repeat=2):
        delta = log(pin(0,link[j],d)*pin(1,link[i],d)/(pin(0,link[i],d)*pin(1,link[j],d)))
        v += p[i]*q[j]*(1-1/cosh(power*delta))
    return v
target = 1-sum(np.sqrt(p*q))**2
assert abs(score(.5)-target) < 1e-12 and abs(score(1)-target) > 1e-5

# All principal subsets, including nonsymmetric choices of the sites.
A=np.array([[5.,-1.,0.,0.],[-1.,4.,-1.,0.],[0.,-1.,4.,-1.],[0.,0.,-1.,5.]])
D=np.eye(4)+.05
C=A-D@np.linalg.solve(A,D)
assert min(np.linalg.eigvalsh(C))>0
def inv(P):
    return np.linalg.inv(P)
for n in range(1,5):
    for I in combinations(range(4),n):
        ix=np.ix_(I,I)
        gap=inv(C[ix])-inv(A[ix])
        assert gap.min()>-1e-14
        assert (gap-(inv(C)-inv(A))[ix]).max()<1e-14

for n in [64,256,1024]:
    b=1-1/sqrt(1+1/n)
    assert n*b>.49 and sqrt(n)*b < .07 and (1+1/n)**n>2
print("LS268 pinned score, negative control, principal inequalities and thermal tail passed")
