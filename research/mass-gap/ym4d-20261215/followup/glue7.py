"""Deterministic diagnostics for the shared slice normalization bound."""
from itertools import product, combinations
from fractions import Fraction as Q
import numpy as np


def independent(n):
    # Greedy packing of spatial links, no common spatial face.
    sites=list(product(range(n),repeat=3))
    links=[(s,i) for s in sites for i in range(3)]
    adj={k:set() for k in links}
    def step(s,i):
        return tuple((b+(i==j))%n for j,b in enumerate(s))
    for s in sites:
        for i,j in combinations(range(3),2):
            face={(s,i),(s,j),(step(s,i),j),(step(s,j),i)}
            for e in face:
                adj[e]|=face-{e}
    assert max(map(len,adj.values()))<=12
    keep=set()
    for e in links:
        if not (adj[e]&keep): keep.add(e)
    assert 13*len(keep)>=3*n**3
    assert all(not(adj[e]&keep) for e in keep)
    return len(keep)


print('Independent links on sides 4,5,6:', [independent(n) for n in (4,5,6)])

# Exact normalization check on a toy joint law.
P=[[Q(1,2),Q(1,6)],[Q(1,6),Q(1,6)]]
mu=list(map(sum,P))
for h in (2,3,7):
    raw=[sum(np.prod([row[j] for j in indices])
             for indices in product(range(2),repeat=h)) for row in P]
    assert raw==[x**h for x in mu]
    assert [v/x**(h-1) for v,x in zip(raw,mu)]==mu

# Smooth radial mixture representing aligned spatial and two possible
# temporal fields. The radial density is with respect to Haar on S^3.
def logmean(logf,weight):
    top=logf.max()
    return top+np.log(weight@np.exp(logf-top))


def check(beta,a):
    theta=np.pi*(np.arange(4096)+.5)/4096
    s=np.sin(theta)
    g=np.cos(theta)
    haar=2*s*s/len(theta)
    fields=np.array([2.,6.])*beta
    norm=np.array([logmean(b*g,haar) for b in fields])
    def components(x):
        return fields[:,None]*x-norm[:,None]+np.log([[.3],[.7]])
    def lf(x):
        return np.logaddexp(*components(x))
    f=lf(g)
    t=(1+a)/2
    R=lambda p:logmean(p*f,haar)
    wt=haar*np.exp(t*f-R(t))
    post=np.exp(components(g)-f)
    mean=fields@post
    # Delta g=-3g and semiconvexity of log density.
    assert abs(wt@(t*mean*s*s-3*g))<1e-10
    second=-g*mean+s*s*((fields**2)@post-mean**2)
    assert second.min()>=-6*beta-1e-10
    d=.002*(a-1)
    moved=theta-d*s
    jac=np.log(1-d*g)+2*np.log(np.sin(moved)/s)
    assert np.min(jac+3*d*g+6*d*d)>-1e-10
    assert abs(logmean(a*lf(np.cos(moved))+jac,haar)-R(a))<1e-10
    residue=R(a)-R(t)-(a-t)*(wt@f)
    jensen=wt@(a*(lf(np.cos(moved))-f)+jac)
    lower=3*d*(a/t-1)*(wt@g)-3*a*beta*d*d*(wt@(s*s))-6*d*d
    assert residue+1e-10>=jensen>=lower-1e-10 and lower>0.
    return (.5*R(a)-R(t))/(a-1)**2


ratios=[check(b,a) for b in (16,64,256,1024) for a in (1.05,1.25,1.5,2.)]
assert min(ratios)>0
print('Conditional transport and integrated Jensen controls passed on 16 radial mixtures.')
# Independent Gaussian coordinates, including a massless mode with
# its zero Fourier coordinate removed. Variance cancels identically.
for a in (1.1,2.,8.):
    for var in (.001,1.,1e6):
        affinity=(var*(var/a))**(-.25)/np.sqrt(.5/var+.5*a/var)
        assert np.isclose(affinity,np.sqrt(2*np.sqrt(a)/(1+a)))
print('Raw, corrected and Gaussian normalization controls passed.')
