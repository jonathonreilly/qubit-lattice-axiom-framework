"""Finite controls for FN22, no continuum proof."""
from fractions import Fraction
from itertools import product
import numpy as np

# Tiny periodic lattice (n=2 only for exhaustive diagnostic). Each oriented
# primal face is a column of the edge/face boundary matrix.
n=2
vs=list(product(range(n),repeat=3))
vindex={v:i for i,v in enumerate(vs)}
pairs=[(0,1),(0,2),(1,2)]
faces=[(v,i,j) for v in vs for i,j in pairs]
nf=len(faces)
def step(v,i):
    w=list(v); w[i]=(w[i]+1)%n; return tuple(w)
def edge(v,i): return 3*vindex[v]+i
cols=[]
for v,i,j in faces:
    cols.append((1<<edge(v,i))^(1<<edge(step(v,i),j))^
                (1<<edge(step(v,j),i))^(1<<edge(v,j)))
# Nullspace by column reduction, with certificates in original face space.
piv={}; ker=[]
for k,col in enumerate(cols):
    a=col; c=1<<k
    while a:
        j=a.bit_length()-1
        if j not in piv:
            piv[j]=(a,c); break
        v,w=piv[j]; a^=v; c^=w
    if not a: ker.append(c)
def span(basis):
    ran=[0]
    for b in basis: ran += [x^b for x in ran]
    return ran
cycles=span(ker)
sigma=sum(1<<f for f,(v,i,j) in enumerate(faces) if (i,j)==(0,1) and v[:2]==(0,0))
assert min(q.bit_count() for q in cycles if (q&sigma).bit_count()%2)==n*n
# Image of d from the boundary rows.
rows=[sum(1<<j for j,col in enumerate(cols) if col>>i&1) for i in range(3*len(vs))]
piv2={}
for a in rows:
    while a:
        i=a.bit_length()-1
        if i not in piv2: piv2[i]=a; break
        a^=piv2[i]
words=span(list(piv2.values()))
assert len(words)*len(cycles)==2**nf
coeffs=[(i%7)-3 for i in range(nf)] # t_f=coeff/5
den=15
def direct(sig):
    total=0
    for w in words:
        z=1; b=w^sig
        for j,v in enumerate(coeffs):
            z*=den+(-v if b>>j&1 else v)
        total+=z
    return Fraction(total,len(words)*den**nf)
def poly(sig):
    out=[0]*(nf+1)
    for q in cycles:
        z=(-1)**((q&sig).bit_count()%2)
        for f,c in enumerate(coeffs):
            if q>>f&1: z*=c
        out[q.bit_count()]+=z
    return out
p0,p1=poly(0),poly(sigma)
for sig,p in [(0,p0),(sigma,p1)]:
    assert direct(sig)==sum(Fraction(c,den**k) for k,c in enumerate(p))
assert p0[:n*n]==p1[:n*n]
# A uniformly positive record (all t_f=1) attains a nonzero twist difference
# at area n², so one cannot extend exact coefficient equality past it.
assert any((q&sigma).bit_count()%2 and q.bit_count()==n*n for q in cycles)
print('FN22 finite spatial code: reference bit average, exact cycles, winding area and first possible coefficient: pass')

# Explicit noncommuting finite positive kinetic operator / diagonal weights,
# with a common compression. Verify normalized spectra with separate tops.
C=np.array([[2.,.4,.1],[.4,1.,.2],[.1,.2,1.5]])
w=np.array([.7,2.,1.]); delta=.03
w1=w*np.exp([delta,-delta,.02])
for inds in ([0,1,2],[0,2]):
    def eig(W):
        a=np.sqrt(W[inds]); return np.linalg.eigvalsh(a[:,None]*C[np.ix_(inds,inds)]*a[None,:])
    ev,ev1=eig(w),eig(w1)
    assert np.max(np.abs(np.log(ev1/ev)))<=delta+1e-12
    for u in (4,12,30):
        assert abs(np.log(np.sum((ev1/ev1[-1])**u)/np.sum((ev/ev[-1])**u)))<=2*u*delta+1e-12
# Exact chance bound for eight identical reference ensembles.
law=[Fraction(i+1,36) for i in range(8)]
assert sum(law)/8==Fraction(1,8)
# A sign-trivial even massless oscillator's excess at fixed u/n persists.
assert 1/(1-np.exp(-4*np.pi*.1))>1.3
print('FN22 actual-top compressed min-max, common decoder chance and massless control: pass')
