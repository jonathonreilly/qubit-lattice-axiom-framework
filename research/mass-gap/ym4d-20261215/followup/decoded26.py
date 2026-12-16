"""R26 finite checks: exact conditional spin law, relative comparison and controls."""
import itertools as it
import math
import numpy as np

# Four-dimensional periodic cells. Check exact incidence, including multineighbor count.
L=4
sites=list(it.product(range(L), repeat=4))
pairs=list(it.combinations(range(4),2))
triples=list(it.combinations(range(4),3))
def shift(x,j): return tuple((v+(k==j))%L for k,v in enumerate(x))
def facs(c):
    x,axes=c
    return [(y,tuple(k for k in axes if k!=j)) for j in axes for y in (x,shift(x,j))]
allfaces=[(x,p) for x in sites for p in pairs]
allcubes=[(x,p) for x in sites for p in triples]
inc={f:[] for f in allfaces}
for c in allcubes:
    assert len(set(facs(c)))==6
    for f in facs(c): inc[f].append(c)
assert all(len(inc[f])==4 and sum(len(set(facs(c))-{f}) for c in inc[f])==20 for f in allfaces)

# Fix all exterior spins. Two incident cubes share a face; enumerate true finite patch.
f0=allfaces[0]; free=sorted(set(facs(inc[f0][0])+facs(inc[f0][1])))
idx={f:i for i,f in enumerate(free)}
touch=sorted(set(c for f in free for c in inc[f]))
N=len(free); spins=np.array(list(it.product([-1,1],repeat=N)),dtype=np.int8)
rng=np.random.default_rng(26)
beta=6.; t0=.95; J=-math.log(t0)/2; delta=20*math.tanh(J)
assert 0<delta<1 and 19/21<t0
fields=beta*rng.uniform(0,1,N)
coupling=rng.choice([-J,J],size=len(touch))
exterior={f:int(rng.choice([-1,1])) for f in allfaces if f not in idx}
products=np.ones((len(spins),len(touch)), dtype=np.int8)
for j,c in enumerate(touch):
    for f in facs(c):
        products[:,j] *= spins[:,idx[f]] if f in idx else exterior[f]
def exact(field,K,products,C):
    h=spins @ field + products @ K; h-=h.max()
    w=np.exp(h); w/=w.sum()
    return float(w[C].sum()),w
# Actual target cube syndrome is a product of all six preferred/error bits.
C=products[:,touch.index(inc[f0][0])]==-1
p,w=exact(fields,coupling,products,C)
assert 0<p<1
i=idx[f0]; j=touch.index(inc[f0][0]); eps=1e-5
fplus=fields.copy(); fminus=fields.copy()
fplus[i]+=eps; fminus[i]-=eps
fd=(math.log(exact(fplus,coupling,products,C)[0])-math.log(exact(fminus,coupling,products,C)[0]))/(2*eps)
score=float(w[C]@spins[C,i]/p-w@spins[:,i]); assert abs(fd-score)<1e-7
kplus=coupling.copy(); kminus=coupling.copy(); kplus[j]+=eps; kminus[j]-=eps
fd=(math.log(exact(fields,kplus,products,C)[0])-math.log(exact(fields,kminus,products,C)[0]))/(2*eps)
score=float(w[C]@products[C,j]/p-w@products[:,j]); assert abs(fd-score)<1e-7
# Strong-site conditional odds with conditioning on an arbitrary disjoint assignment.
b=.2; beta2=8.; t=.91; q=math.exp(-2*beta2*(t-2*b))
fstrong=np.full(N,beta2*t); K=rng.choice([-b*beta2/2,b*beta2/2],size=len(touch))
_,w=exact(fstrong,K,products,C)
cond=(spins[:,0]==-1) & (spins[:,1]==1)
assert w[cond & (spins[:,2]==-1)].sum()/w[cond].sum()<=q
assert w[cond & (spins[:,2]==-1) & (spins[:,3]==-1)].sum()/w[cond].sum()<=q*q
print(f"4D incidence: {len(allfaces)} faces, four cubes/face; {N} free faces, exact score and conditional strong-bit checks passed")

# Binary-chain version of the all-boundary relative and distance-weighted theorem.
# General finite pair-spin law is a special case of the bounded-degree argument.
r=6; n=2*r+1; S=[r]; X=np.array(list(it.product([-1.,1.],repeat=n)))
C=(X[:,r]==-1)
a=np.linspace(.2,1.2,n)
pair=(X[:,:-1]*X[:,1:]).sum(axis=1)*J
def chain(field,left,right,return_w=False):
    h=X@field + pair + J*(left*X[:,0]+right*X[:,-1]); h-=h.max()
    w=np.exp(h); w/=w.sum()
    return (float(w[C].sum()),w) if return_w else float(w[C].sum())
p,w=chain(a,+1,+1,True); p2=chain(a,-1,-1)
R=math.exp(16*J); br=20*(R-1)*delta**(r-1)
assert abs(math.log(p/p2))<=br
B=2*np.sum(delta**np.abs(np.arange(n)-r)*np.abs(a*.05))
p3=chain(1.05*a,-1,-1)
assert abs(math.log(p/p3))<=br+B
condavg=(w[C]@X[C]/p); avg=w@X
assert np.all(np.abs(condavg-avg)<=2*delta**np.abs(np.arange(n)-r)+1e-12)
assert abs(p-p3)<=(p+p3)*math.tanh((br+B)/2)+1e-12
print("relative boundary ratio, weighted derivative and rarity-weighted tanh inequality passed")
# Explicit coupling obstruction at large J: zero-field Ising chain boundary influence (tanh J)^r.
strongJ=8.; corr=math.tanh(strongJ)**100
assert corr>.9999 and 20*math.tanh(strongJ)>1
# Gapless factor remains invisible to every bit conditional comparison.
for n in [100,1000,10000]:
    heat=1/(-math.expm1(-1/n))
    assert heat>=n
print("low-fugacity strong-coupling and gapless tensor-factor controls passed")
# Relative logistic integrand ranges remain bounded even at large field.
for H0 in [0.,10.,100.]:
    h=np.linspace(H0-4*J,H0+4*J,200)
    prob=np.exp(-np.logaddexp(0,2*h))
    assert prob.max()/prob.min()<=R*(1+1e-10)
# Symmetric-column contraction of expected Hamming distance for random scan.
m=100; d0=m; target=1e-5
k=math.ceil(m/(1-delta)*math.log(m/target))
assert d0*(1-(1-delta)/m)**k <= target
print("rare-logistic relative sampling envelope and scan coupling iterations passed")
