"""Finite diagnostics for TC23. Same-lineage, not a general proof."""
from fractions import Fraction as Q
from itertools import combinations, product
import math
import numpy as np
from scipy.integrate import quad
from scipy.special import ive

# Exact incidence/weighted packing on rectangular even and odd periods.
for shape in [(4,4,4,4),(4,5,4,6)]:
    sites = list(product(*map(range, shape)))
    def shift(x,i):
        y=list(x); y[i]=(y[i]+1)%shape[i]; return tuple(y)
    faces=[]
    for x in sites:
        for i,j in combinations(range(4),2):
            faces.append(((x,i),(shift(x,i),j),(shift(x,j),i),(x,j)))
    links=[(x,i) for x in sites for i in range(4)]
    graph={e:set() for e in links}; counts={e:0 for e in links}
    for f in faces:
        assert len(set(f))==4
        for e in f:
            graph[e].update(set(f)-{e}); counts[e]+=1
    assert all(counts[e]==6 and len(graph[e])<=18 for e in links)
    c={}
    for e in links:
        c[e]=min(set(range(19))-{c[e1] for e1 in graph[e] if e1 in c})
    for f in faces:
        assert len(set(c[e] for e in f))==4
    for vals in [[Q(1) for _ in faces],
                 [Q((17*j+3)%13,13) for j in range(len(faces))],
                 [Q(j%11==0) for j in range(len(faces))]]:
        w={e:Q(0) for e in links}
        for f,a in zip(faces,vals):
            for e in f:w[e]+=abs(a)
        wt=[sum(w[e]**2 for e in links if c[e]==i) for i in range(19)]
        assert 19*max(wt)>=sum(wt)>=4*sum(a*a for a in vals)
print("TC23 weighted deterministic packed-link incidence: pass")

# vMF S^3 eigenvalues from radial quadrature with t=max(1,k)x.
def moments(k):
    b=max(1,k); hi=min(2*b,100)
    def measure(t):return math.exp(-k/b*t)*math.sqrt(max(0,t*(2-t/b)))
    mom=[quad(lambda t,j=j:t**j*measure(t),0,hi,epsabs=1e-12)[0] for j in range(3)]
    m,m2=mom[1]/mom[0]/b,mom[2]/mom[0]/b**2
    return m2-m*m, (2*m-m2)/3

for k in [0,.1,1,2,10,100,1000,10000]:
    rad,trans=moments(k)
    assert min(rad,trans)*(1+k)**2>1/20
# Use stable Bessel formula for normalized Haar logZ.
def F(s):
    k=np.linalg.norm(s)
    return 0. if k<1e-12 else float(k+math.log(2*ive(1,k)/k))
for beta in [2,10,100,1000]:
    s0=np.array([6*beta,0.,0.,0.])
    for s1 in [np.zeros(4),s0+np.array([beta,0,0,0]),
               s0+np.array([-beta,beta,0,0]),-s0]:
        r=max(np.linalg.norm(s0),np.linalg.norm(s1))
        lhs=(F(s0)+F(s1))/2-F((s0+s1)/2)
        rhs=np.linalg.norm(s1-s0)**2/(8*20*(1+r)**2)
        assert lhs>=rhs-1e-9
print("TC23 vMF radial/transverse lower Hessian and midpoint cost (finite quadrature): pass")

# A strictly nonindependent exterior model, with different exterior laws.
# Exteriors 0: all good; i+1: only bit i bad. Under P0 each such
# singleton has probability 1/50. No two can be bad simultaneously.
m=5
Pext=[1-Q(m,50)]+[Q(1,50)]*m
Qext=[Q(1,m+1)]*(m+1)
P={}; R={}
affgood=Q(24,25)
for z in range(m+1):
    for u in product([0,1],repeat=m):
        p,q=Pext[z],Qext[z]
        for i,b in enumerate(u):
            p*= [Q(9,25),Q(16,25)][b]
            q*= [Q(9,25),Q(16,25)][b] if z==i+1 else [Q(16,25),Q(9,25)][b]
        P[z,u]=p; R[z,u]=q
assert sum(P.values())==sum(R.values())==1
aff=sum(math.sqrt(float(P[x]*R[x])) for x in P)
# Conditional exact product affinity, then exterior Cauchy-Schwarz.
cs2=sum(Pext[z]*affgood**(2*(m-(z>0))) for z in range(m+1))
indbound=(affgood**2+Q(1,50)*(1-affgood**2))**m
assert aff*aff<=float(cs2)+1e-15 and cs2<=indbound
assert aff<=math.exp(m*math.log(float(affgood))/2)
for p,q in [(P,R),(R,P)]:
    d2=sum(p[x]**2/q[x] for x in P)
    assert float(d2)*aff*aff>=1
# Perturbation: perfectly correlated bad indicators violate the
# p^|J| hypothesis and can defeat the exponentially small bound.
cf=lambda m: .98*float(affgood)**(2*m)+.02
assert cf(100)>math.exp(100*math.log(float(affgood)))
print("TC23 true normalized overlap chain, nonindependent exterior and failure control: pass")

# Gaussian action reweighting: one real mode, homogeneous inverse coupling.
def g_normal(x,b):return math.sqrt(b/(2*math.pi))*math.exp(-b*x*x/2)
for b,bp in [(2,1.1),(1,2),(100,110)]:
    q=2*bp-b
    # Direct integral of p^2/q on a standardized scale (avoid underflow).
    actual=quad(lambda t:(bp/math.sqrt(b*q))*math.exp(-t*t/2)/math.sqrt(2*math.pi),
                -12,12,epsabs=1e-12)[0]
    expected=math.sqrt(bp*bp/(b*q))
    assert abs(actual-expected)<1e-11*expected
    assert math.log(expected)>=0
# Same cost for every positive stiffness, hence no gap diagnostic.
print("TC23 exact Gaussian normalized divergence scale control: pass")
