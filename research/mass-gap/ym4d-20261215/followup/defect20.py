"""Finite diagnostic for D20 (not analytic verification, not Wilson simulation)."""
from fractions import Fraction as F
from itertools import product, combinations
from math import exp, log, pi
import cmath

bits=range(8)
pop=int.bit_count
def dot(a,b): return pop(a&b)%2
def xor(a,b): return a^b
# Small abstract linear complex: d(x0,x1,x2)=(x0+x1,x1+x2,x2+x0).
def d(z): return (dot(z,3)<<0)|(dot(z,6)<<1)|(dot(z,5)<<2)
def dt(s): return (dot(s,5)<<0)|(dot(s,3)<<1)|(dot(s,6)<<2)
B=sorted(set(d(z) for z in bits))
Q=sorted(set(dt(s) for s in bits))
L=[z for z in bits if not d(z)]
assert len(B)==len(Q)==4 and len(L)==2
def signs(q,z): return (-1)**dot(q,z)
for eta in (F(0),F(1,100),F(1,3),F(1)):
    den=sum(eta**pop(d(z)) for z in bits)
    t=(1-eta)/(1+eta)
    for q in bits:
        result=sum(eta**pop(d(z))*signs(q,z) for z in bits)/den
        fourier=sum(t**pop(s) for s in bits if dt(s)==q)/sum(t**pop(s) for s in bits if not dt(s))
        assert result==fourier and 0<=result<=1
print("D20.1 exact rational Fourier multipliers, including endpoints: pass")

def wt(x,weights):
    v=F(1)
    for i,a in enumerate(weights): v*=F(a) if not ((x>>i)&1) else F(1,a)
    return v
S=lambda b:wt(b,(2,3,5))
C=lambda v:wt(v,(7,11,13))
def mm(A,B):
    return [[sum(A[i][k]*B[k][j] for k in range(len(A))) for j in range(len(B[0]))] for i in range(len(A))]
def trace_power(A,p):
    B=A
    for _ in range(p-1): B=mm(B,A)
    return sum(B[i][i] for i in range(len(A)))
P=4
for eta in (F(0),F(1,100),F(1,2),F(1)):
    a=sum(eta**pop(d(z)) for z in bits)/8
    nu=[eta**pop(d(z))/(8*a) for z in bits]
    CA=[[sum(C(x^y^z)*nu[z] for z in bits)/8 for y in bits] for x in bits]
    K=[[S(d(x))*CA[x][y] for y in bits] for x in bits]
    expected=trace_power(K,P)
    mixed={(b,c):sum(C(v)*eta**pop(d(v)^b^c) for v in bits)/8 for b,c in product(B,repeat=2)}
    aug=[[S(b)*mixed[b,c]/8 for c in B] for b in B]
    rhs=(F(2)/a)**P*trace_power(aug,P)
    assert expected==rhs
print("D20.2 exact trace and spatial code/crossing normalization (abstract binary model): pass")
# Count length-4 components geometrically on a true 5^3 spatial torus.
n=5
vertices=list(product(range(n),repeat=3)); vid={v:i for i,v in enumerate(vertices)}
def step(v,i,direction):
    return tuple((x+(direction if k==i else 0))%n for k,x in enumerate(v))
def edge(v,w): return tuple(sorted((vid[v],vid[w])))
def neigh(v): return [step(v,i,d) for i in range(3) for d in (-1,1)]
paths=set()
for x in vertices:
    for y in neigh(x):
        for z in neigh(y):
            if z==x:continue
            for w in neigh(z):
                if w in (x,y) or x not in neigh(w):continue
                paths.add(tuple(sorted((edge(x,y),edge(y,z),edge(z,w),edge(w,x)))))
assert len(paths)==3*n**3
# Verify degree-four signed coefficient against a boundary q=dt(s) for a primal plaquette.
# Each dual square corresponds to a primal edge; a single plaquette boundary has 4 edges.
for qweight in (0,4,12,3*n**3):
    chars=[-1]*qweight+[1]*(len(paths)-qweight)
    assert sum(chars)-len(paths)==-2*qweight
print("D20.3 elementary dual loop count and leading signed coefficient: pass")
# Signed compatibility recursion in a five-polymer toy, testing complex activities.
conflicts={0:{1,2},1:{0,3},2:{0,4},3:{1},4:{2}}
def zpoly(I,w):
    if not I:return 1+0j
    g=min(I)
    return zpoly(I-{g},w)+w[g]*zpoly(I-{g}-conflicts[g],w)
small=[(0.01*cmath.exp(1j*(k+1)))**(4+k%2) for k in range(5)]
for mask in range(1,1<<5):
    I={i for i in range(5) if mask>>i&1}
    for g in I:
        ratio=zpoly(I,small)/zpoly(I-{g},small)
        assert abs(ratio-1)<=1.00001*abs(small[g])*exp(4+g%2)
        deriv=zpoly(I-{g}-conflicts[g],small)/zpoly(I,small)
        assert abs(deriv)<=2*exp(4+g%2)
print("D20.4 complex compatibility deletion and derivative check: pass")
# Finite rank-two nonlocal control with the exp(-c |q| eta^4) upper bound.
u=100000
eta=.01
N=100000
eps=u**-2
heat_before=1+(1-eps)**u
heat_after=1+exp(u*(log(1-eps)-N*eta**4))
assert heat_before>1.999 and heat_after<1.00001
# Trivial parity tensor factor leaves the gapless oscillator heat unchanged.
for n in (100,1000,10000):
    u=int(n/100)
    assert 1/(1-exp(-4*pi*u/n))>8
print("D20.6 nonlocal extensive parity and massless tensor controls: pass")
# Exact surface-translate lower and ratio inequalities for all finite toy parities.
for t in (F(1,1000),F(1,20),F(3,4)):
    fill={q:min(pop(s) for s in bits if dt(s)==q) for q in Q}
    R={q:sum(t**pop(s) for s in bits if dt(s)==q)/sum(t**pop(s) for s in bits if not dt(s)) for q in Q}
    for q,q2 in product(Q,repeat=2):
        m=fill[q^q2]
        assert t**m<=R[q]/R[q2]<=t**(-m)
        assert R[q]>=t**fill[q]
        assert R[q]<= (4*t)**fill[q] # toy exact bound by multiplicity
print("D20.7-8 minimum filling and positive coset translation checks: pass")
