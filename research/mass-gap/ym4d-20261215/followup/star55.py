"""SC55 diagnostics. The uniform radial comparison itself is analytical."""
from itertools import product
from fractions import Fraction as F
from math import log, exp, pi, sin, cos
import numpy as np
from scipy.special import ive, logsumexp

def constants(beta):
    l=F(9,10)-F(3,8*beta)
    p=l/48-F(3,250)
    assert p>0 and l/8-6*p==F(18,250)
    return float(l), float(p), float(l-p)
assert F(9,10)*F(47,48)+F(3,250)==F(3573,4000)
for beta in (2,4,10,100,10000):
    ell,p,d=constants(beta)
    assert ell>p and .7<d<.89325
print("radial threshold limit",3573/4000)

# Fix collinear exterior fields. Integrate over the central spin by
# Gauss-Chebyshev quadrature for Haar on S^3, including a cancelling choice.
def radial(beta,b,r,n=512):
    t=pi*np.arange(1,n+1)/(n+1)
    u=np.cos(t)[:,None]
    b=np.asarray(b)[None,:]
    y=np.sqrt(b*b+2*r*b*u+r*r)
    h=beta*y
    logZ=h+np.log(2*ive(1,h)/h)
    w=np.log(2/(n+1))+2*np.log(np.sin(t))+logZ.sum(axis=1)
    a=logsumexp(w)
    m=ive(2,h)/ive(1,h)
    slope=np.exp(w-a)@((r+b*u)*m/y).sum(axis=1)
    return a,slope
for beta in (2,8,50,200):
    ell,p,d=constants(beta)
    min_margin=1e9
    for b in ([5]*6,[5,-5]*3,[1,-1]*3,[5,-5,3,-3,.01,-.01],[0]*6):
        end=radial(beta,b,1)[0]
        for r in (.05,.25,.5,.75,.9,1):
            a,slope=radial(beta,b,r)
            min_margin=min(min_margin,slope/r-ell+p*r*r)
            assert end-a>=beta*d*(1-r*r)/2-1e-10
            assert abs(radial(beta,b,r,768)[0]-a)<2e-10
    assert min_margin>0
    print("beta",beta,"minimum tested derivative margin %.8g" % min_margin)
# Transparent all-neighbor pinning counterexample.
assert np.linalg.norm(np.array([[1,0,0,0],[-1,0,0,0]]*3).sum(0))==0

def check(n,j):
    def shift(v,i,step=1):
        y=list(v)
        y[i]+=step
        if i: y[i]%=n
        return tuple(y)
    graph={}
    for v in product(range(4*j+1),range(n),range(n),range(n)):
        for i in range(4):
            if i==0 and v[0]==4*j: continue
            for t in range(i+1,4):
                face={(v,i),(v,t),(shift(v,i),t),(shift(v,t),i)}
                for e in face:
                    graph.setdefault(e,set()).update(face-{e})
    def is_free(e,fixed):
        return e[1]==0 or e[0][0] not in fixed
    def color(e):
        v,mu=e
        weights=[1,2,3]
        weights.insert(mu,4)
        return mu,sum(a*b for a,b in zip(v,weights))%8
    colors={e:color(e) for e in graph}
    def use(e):
        return n%8==0 or min(e[0][1:])>=2
    for e,adj in graph.items():
        if not use(e): continue
        for f in adj:
            assert not use(f) or colors[e]!=colors[f]
            assert all(e==g or not use(g) or colors[e]!=colors[g] for g in graph[f])
    worst=0
    for more in (set(),{2*j},{j,3*j}):
        fixed=more|{0,4*j}
        free={e for e in graph if is_free(e,fixed)}
        assert len(free)==(16*j-3-3*len(more))*n**3
        for e in free:
            v,mu=e
            leaves={(shift(v,t,s),mu) for t in (1,2,3) if t!=mu for s in (1,-1)}
            if mu: leaves|={(v,0),(shift(v,0,-1),0)}
            assert len(graph[e])==18 and len(leaves)==6 and leaves<=free & graph[e]
            assert all(not (graph[f] & leaves) for f in leaves)
            killed={e}|graph[e]
            for f in leaves: killed=killed|graph[f]
            worst=max(worst,len(killed))
            assert len(killed)<=109
    print("geometry n,j",n,j,"max discarded",worst)
check(4,1)
check(5,2)
check(8,1)

# Ordinary marginal rarity cannot replace the two conditional costs.
eps=1e-8
B=np.diag([1-eps,eps])
def corr(J):
    J=J/J.sum()
    return abs(np.linalg.det(J))/np.sqrt(J.sum(0).prod()*J.sum(1).prod())
assert abs(corr(B)-1)<1e-12
# Attainable linear correction. The retained law is a noisy fair pair.
r=.65
base=np.array([[1+r,1-r],[1-r,1+r]])/4
for delta in (.1,.01,.001,.00001):
    # Mark a perfectly agreeing extra atom within the two-point alphabets.
    atom=delta/(2-delta)
    J=(1-atom)*base
    J[0,0]+=atom
    assert abs(atom/J.sum(1)[0]-delta)<1e-14
    a=(r-2*delta)/(1-2*delta)
    assert r < corr(J) <=r+(1/a-a)*delta
# In contrast a rare diagonal cell giving almost perfect prediction.
eps=1e-7
rank=np.outer([1-eps**2,eps**2],[1-eps**2,eps**2])
J=(1-eps)*rank
J[1,1]+=eps
assert corr(rank)<1e-14 and corr(J)>.999 and eps/J[1,1]>.999
print("planted false pass, mass %.9g correlation %.9f"%(eps,corr(J)))
# A benign unconditioned product can become perfectly reconstructible.
R=np.outer([1-eps,eps],[1-eps,eps])
assert abs(corr(np.diag(np.diag(R)))-1)<1e-12 and corr(R)<1e-12
assert abs(R[0,1]/R[0,:].sum()-eps)<1e-18
assert abs(R[1,0]/R[:,0].sum()-eps)<1e-18
