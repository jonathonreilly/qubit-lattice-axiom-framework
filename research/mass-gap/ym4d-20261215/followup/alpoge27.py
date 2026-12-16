"""AL27 finite controls (integer/rational and floating); no continuum proof."""
from fractions import Fraction as F
from itertools import permutations, product
from math import factorial, comb, exp, log
import random
import numpy as np

def cycles(p):
    unseen=set(range(len(p))); out=[]
    while unseen:
        i=min(unseen); j=i; c=[]
        while j in unseen:
            unseen.remove(j); c.append(j); j=p[j]
        out.append(c)
    return out

def sign(p):
    return (-1)**(len(p)-len(cycles(p)))

def mul(vals):
    r=1
    for a in vals:r*=a
    return r

def detper(K, pp):
    ts=[mul(K[i][p[i]] for i in range(len(K))) for p in pp]
    return sum(sign(p)*t for p,t in zip(pp,ts)),sum(ts)

def eh(xs, m):
    e=[F(1)]+[F(0)]*m; h=e.copy()
    for x in xs:
        for j in range(m,0,-1):e[j]+=x*e[j-1]
        for j in range(1,m+1):h[j]+=x*h[j-1]
    return e[m], h[m]

# Positive PSD finite transfer: A itself can be a half-arc transfer.
# Integer sums over endpoint lists use counting measure; if probability
# uniform reference is used the common factor D^(-2m) cancels.
A=[[5,2,1],[2,4,1],[1,1,3]]
Am=np.array(A,dtype=object)
for m in (2,3,4):
    pp=list(permutations(range(m)))
    Z={l:int(np.trace(np.linalg.matrix_power(Am,2*l))) for l in range(1,m+1)}
    z_b=sum(mul(Z[len(c)] for c in cycles(p)) for p in pp)*factorial(m)
    z_f=sum(sign(p)*mul(Z[len(c)] for c in cycles(p)) for p in pp)*factorial(m)
    b=f=0
    for xy in product(range(3), repeat=2*m):
        K=[[A[xy[i]][xy[m+j]] for j in range(m)] for i in range(m)]
        d,p=detper(K,pp)
        assert p>0 and abs(d)<=p
        b+=p*p; f+=d*d
    assert b==z_b and f==z_f
    print(f"m={m}: exact bosonic/fermionic normalization, read={float(F(f,b)):.12g}, rank cap={m>3}")

# Positive cycle recursion and distribution of cycle containing smallest label.
for m in range(1,8):
    Z=[0]+[2+l*l for l in range(1,m+1)]
    H=[F(1)]
    for j in range(1,m+1):
        H.append(sum(Z[l]*H[j-l] for l in range(1,j+1))/j)
    totals=[0]*(m+1)
    for p in permutations(range(m)):
        cs=cycles(p); totals[len(cs[0])]+=mul(Z[len(c)] for c in cs)
    total=sum(totals)
    assert total==factorial(m)*H[m]
    for l in range(1,m+1):
        assert F(totals[l],total)==Z[l]*H[m-l]/(m*H[m])
print("positive cycle law recursion checked for all permutations through m=7")

# Exact descending-tail monotonicity, and quantitative heat-free lower bound.
rng=random.Random(20261216)
checks=0
for m in range(2,9):
    for _ in range(40):
        xs=sorted([F(rng.randrange(1,101),100) for _ in range(m+5)], reverse=True)
        xs=[x/xs[0] for x in xs]
        q=xs[m-1]
        L=q**(m-1)/comb(2*m-1,m)
        e0,h0=eh(xs[:m],m)
        assert e0/h0>=L
        for j in range(m+1,len(xs)+1):
            e,h=eh(xs[:j],m)
            assert e/h>=e0/h0
            e0,h0=e,h; checks+=1
            assert e/h>=L
before=eh([F(1),F(1)],2); after=eh([F(1),F(1),F(1000)],2)
assert after[0]/after[1]<before[0]/before[1]
print(f"{checks} exact ordered-tail monotonicity checks and unordered counterexample passed")

# Read stability, including rank-one true matrices with nearly zero determinant.
for m in (2,3,4,5):
    pp=list(permutations(range(m)))
    for _ in range(12):
        K=np.exp(np.array([[rng.uniform(-8,8) for j in range(m)] for i in range(m)]))
        for base in (K,np.outer(K[:,0],K[0,:])):
            eta=10**rng.uniform(-5,-1)
            pert=base*np.exp(np.array([[rng.uniform(-eta,eta) for j in range(m)] for i in range(m)]))
            d,p=detper(base,pp); d2,p2=detper(pert,pp)
            f=(d/p)**2; f2=(d2/p2)**2
            assert abs(f-f2)<=2*(exp(2*m*eta)-1)+1e-12
print("bounded determinant/permanent read perturbations passed")

# Scalar oscillator and rare 2-state controls, exact finite geometric approximation.
for r in (F(1,2),F(9,10),F(19,20)):
    for m in (2,3,4):
        e,h=eh([r**i for i in range(500)],m)
        assert abs(float(e/h-r**(m*(m-1)//2)))<1e-9
for a in (.1,.01,.001):
    r=exp(-a)
    g2=r/(1+r+r*r)
    assert g2>.99/3 if a<=.01 else g2>.98/3
print("massless geometric and rare two-phase controls passed")

# Gauge tree coordinate transformation: two spatial rings, four mixed faces.
# Chords/orientations tested algebraically, not the continuum Haar law.
nr=np.random.default_rng(27)
def qmul(a,b):
    return np.r_[a[0]*b[0]-a[1:]@b[1:],a[0]*b[1:]+b[0]*a[1:]+np.cross(a[1:],b[1:])]
def inv(q):return q*np.array([1,-1,-1,-1])
def unit():
    q=nr.normal(size=4);return q/np.linalg.norm(q)
def transform(u,g):
    return [qmul(qmul(g[i],u[i]),inv(g[(i+1)%len(u)])) for i in range(len(u))]
def gauge(u):
    g=[np.array([1.,0.,0.,0.])]
    for i in range(len(u)-1):g.append(qmul(g[-1],u[i]))
    return g
def face(x,y,w,i):
    return qmul(qmul(qmul(x[i],w[(i+1)%len(w)]),inv(y[i])),inv(w[i]))[0]
x=[unit() for _ in range(4)];y=[unit() for _ in range(4)];w=[unit() for _ in range(4)]
gx,gy=gauge(x),gauge(y)
xx,yy=transform(x,gx),transform(y,gy)
ww=[qmul(qmul(gx[i],w[i]),inv(gy[i])) for i in range(4)]
assert np.allclose(xx[:3],np.tile([1,0,0,0],(3,1)))
assert np.allclose(yy[:3],np.tile([1,0,0,0],(3,1)))
assert np.allclose([face(x,y,w,i) for i in range(4)],[face(xx,yy,ww,i) for i in range(4)])
assert np.allclose(x,transform(xx,[inv(g) for g in gx]))
print("spatial tree gauge, mixed face invariance and restoration passed")

# Positive plane transfer separator on a finite pair-factor toy torus.
# Use 4 planes of 2 vertices; fixed arbitrary points represented by singleton lists.
lists=[list(product((0,1),repeat=2)) for _ in range(4)]
lists[1]=[(0,0),(0,1)]
def intra(i,a): return (2+i+a[0]+2*a[1])*(1+a[0]+a[1])
def between(i,a,b): return mul(1+i+2*a[j]+b[j] for j in range(2))
Bs=[np.array([[intra(i,a)*between(i,a,b) for b in lists[(i+1)%4]] for a in lists[i]],dtype=object) for i in range(4)]
M=Bs[0]@Bs[1]@Bs[2]@Bs[3]
z=int(np.trace(M))
z0=sum(mul(intra(i,a[i])*between(i,a[i],a[(i+1)%4]) for i in range(4)) for a in product(*lists))
assert z==z0
print("exact rectangular plane separator and prior fixed-list normalization passed")
print("AL27 diagnostics: PASS; finite controls only")
