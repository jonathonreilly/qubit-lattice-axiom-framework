"""Finite geometry and normalization diagnostics for SR22, no analytic proof certification."""
import itertools
import math
from collections import Counter
import numpy as np

# All dual coordinate squares on a 6^4 torus correspond to 4 incident primal cubes.
n=6
origin=(0,0,0,0)
def move(x,a,d=1):
    y=list(x); y[a]=(y[a]+d)%n; return tuple(y)
def cube_faces(x,a):
    axes=tuple(j for j in range(4) if j!=a)
    return [(move(x,j,d),tuple(k for k in axes if k!=j)) for j in axes for d in (0,1)]
for a,b in itertools.combinations(range(4),2):
    for x in (origin,(5,5,5,5)):
        edges=[(x,a),(move(x,b),a),(x,b),(move(x,a),b)]
        counts=Counter(f for y,j in edges for f in cube_faces(move(y,j),j))
        assert len(counts)==21 and sorted(counts.values())==[1]*20+[4]
        assert counts[(move(move(x,a),b),tuple(k for k in range(4) if k not in (a,b)))]==4
# Exhaust short edge-simple closed trails based at one root. Mixed trails must be squares.
def visit(pos,edges,nv,nh,k):
    if k and pos==origin:
        if nv and nh:
            assert k==4 and nv==nh==2
    if k==5:
        return
    for a in range(4):
        for d in (-1,1):
            nxt=move(pos,a,d); edge=tuple(sorted((pos,nxt)))
            if edge not in edges:
                visit(nxt,edges|{edge},nv+(a==0),nh+(a!=0),k+1)
visit(origin,set(),0,0,0)
alpha=6-3*math.sqrt(3)
assert min(320/225,1/2+4/5,1+80/225,3/2)==1.3>1.5*alpha
for q in range(10001):
    theta=math.pi*q/10000
    h=lambda x: 1-math.cos(x)
    assert h(theta)+20*h((math.pi-theta)/5)>=1.3
for L in range(6,51):
    assert 63/4+225/(2*L)<6*(9/2+63/(2*L))
print('SR22 elementary dual-square incidence, short Eulerian geometry, union energy and polynomial charge: pass')

# Reduced positive transfer: persistent syndrome at eta=0, real mixing at eta>0.
# Test exact finite trace polynomial in a cyclic syndrome word and respective tops.
Cint=np.array([[1.0,.2],[.2,.6]])
v=.05
internal=np.array([1.,.7])
G=np.diag([1.,0.,1.,0.])
def transfer(z,eta):
    c=np.kron(np.array([[1.,eta],[eta,1.]]),Cint)
    m=np.sqrt(np.concatenate([internal,z*v*internal]))
    return m[:,None]*c*m[None,:]
def top(t): return np.linalg.eigvalsh(t)[-1]
def trace(t,p): return np.trace(np.linalg.matrix_power(t,p))
for eta in (0.,.3,1.):
    for z in (0.,.4,1.):
        T=transfer(z,eta); B=G@T@G
        T0=transfer(0,eta); B0=G@T0@G
        for p in (6,7,8):
            words=0.
            for s in itertools.product((0,1),repeat=p):
                d=sum(s[j]!=s[(j+1)%p] for j in range(p))
                assert d%2==0
                if 0<sum(s)<p: assert d>=2
                words+=(z*v)**sum(s)*eta**d
            assert math.isclose(trace(T,p)/trace(T0,p),words,rel_tol=1e-12)
            assert -1e-12<=trace(B,p)-trace(B0,p)<=trace(T,p)-trace(T0,p)+1e-12
            assert top(B0)<=top(B)+1e-12
            M=trace(B,p)/top(B)**p
            M0=trace(B0,p)/top(B0)**p
            pct=trace(B0,p)/trace(T0,p)
            assert (top(B0)/top(T))**p-1e-12<=M/M0<=1+(words-1)/pct+1e-12
            if eta==0:
                assert math.isclose(words,1+(z*v)**p,rel_tol=1e-12)
                assert math.isclose(top(T),top(T0),rel_tol=1e-12)
                assert math.isclose(top(B),top(B0),rel_tol=1e-12)
                assert math.isclose(top(T[2:,2:]),z*v*top(T0),rel_tol=1e-12)
assert top(transfer(1,.3))>top(transfer(0,.3))
print('SR22 hard-temporal syndrome conservation, own-sector top equality, finite trace arithmetic, interior mixing control: pass')
# Nontrivial massless tensor control: a single oscillator, n→∞, u=n.
for n in (10,100,1000,10000):
    omega=2*math.asinh(1/(2*n))
    mh=1/(1-math.exp(-n*omega))
    assert mh>=1/(1-math.exp(-1))
print('SR22 massless tensor control: pass')
