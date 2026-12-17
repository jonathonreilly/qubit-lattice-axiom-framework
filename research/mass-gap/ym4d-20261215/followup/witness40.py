"""Finite WT40 checks. Pure Python, integer geometry and rational controls."""
from fractions import Fraction as F
from itertools import combinations, product
from math import exp, log, log1p
from collections import Counter

V = [(1,0,0),(0,1,0),(0,0,1),(1,1,0),(1,-1,0),
     (1,0,1),(1,0,-1),(0,1,1),(0,1,-1)]

def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

def det(a,b,c):
    return sum(a[i]*(b[(i+1)%3]*c[(i+2)%3]-b[(i+2)%3]*c[(i+1)%3])
               for i in range(3))

def rank(mask):
    rows = [v for i,v in enumerate(V) if (mask >> i)&1]
    if len(rows)==1:
        return 1
    # Every pair here is linearly independent.
    return 3 if any(det(*triple) for triple in combinations(rows,3)) else 2

def partitions(n):
    if n==0:
        yield ()
        return
    bit = 1 << (n-1)
    for partition in partitions(n-1):
        yield partition+(bit,)
        for i,mask in enumerate(partition):
            yield partition[:i]+(mask|bit,)+partition[i+1:]

ranks = {m:rank(m) for m in range(1,512)}
assert max(m.bit_count() for m,x in ranks.items() if x==2)==4
assert max(abs(det(*rows)) for rows in combinations(V,3))==2
hist = Counter((len(P),sum(ranks[m] for m in P)) for P in partitions(9))
minimum = [min(s for i,s in hist if i==m) for m in range(1,10)]
assert sum(hist.values())==21147 and all(4*s>=3*m+9 for m,s in hist)
print("partitions",sum(hist.values()),"minimum ranks",minimum)
# A nonzero integer minor can be singular after reduction.
rows = [V[3],V[4],V[2]]
def project(x,rows=V):
    return tuple(dot(v,x) for v in rows)
points = list(product(range(4),repeat=3))
assert len({project(x,rows) for x in points})==64
residues = {tuple(t%4 for t in project(x,rows)) for x in points}
assert len(residues)==32
print("determinant",det(*rows),"images over integers / modulo 4",64,len(residues))

# All ordered lists of length two. Count (ordered) y,z in two ways.
def masks(M,D):
    pts = list(product(range(M),repeat=3))
    Q = len(pts)
    projections = list(map(project,pts))
    matches = [[sum(1<<i for i,q in enumerate(projections) if abs(p[v]-q[v])<=D)
                for v in range(9)] for p in projections]
    def intersect(masks):
        bits = (1<<Q)-1
        for x in masks:
            bits &= x
        return bits
    both = disjoint = one = 0
    for a,b in product(matches,repeat=2):
        all_y = intersect(x|y for x,y in zip(a,b))
        u,v = intersect(a),intersect(b)
        one += all_y.bit_count()
        both += all_y.bit_count()**2
        # Disjoint use of two nonempty witness sets forces singletons.
        disjoint += 2*u.bit_count()*v.bit_count() - (u&v).bit_count()**2
    if D==0:
        # Two groups of rank at most two cannot cover nine directions.
        assert one==2*Q**2-Q and disjoint==one
    assert both > disjoint and F(both,Q**4)>F(one,Q**3)**2
    print("M,D",M,D,"E N1, E N2, shared witnesses",F(one,Q**3),
          F(disjoint,Q**4),F(both,Q**4))
masks(3,0)
masks(4,1)

# A switching component: every chosen projection forgets one bit.
even,odd = [[x for x in product(range(2),repeat=3) if sum(x)%2==p]
            for p in (0,1)]
assert set(even).isdisjoint(odd)
assert all(Counter(dot(x,v) for x in even)==Counter(dot(x,v) for x in odd) for v in V)
assert Counter(sum(x) for x in even)!=Counter(sum(x) for x in odd)
print("nine equal histograms on disjoint supports, tenth direction separates")

# Spectral Jensen, the retained statistic and the two endpoint laws.
# These are abstract positive finite controls, without spatial assumptions.
I = range(3)
R = [[F(x,100) for x in row] for row in [[95,3,2],[3,96,1],[2,1,97]]]
assert all(sum(row)==1 for row in R)
assert min(2*R[i][i]-1 for i in I)>exp(-1/8)
def mv(A,v):
    return [dot(row,v) for row in A]
def step(v,p):
    for _ in range(p):
        v=mv(R,v)
    return v
def inverse(v):
    # Orthogonality to the columns of R gives the inverse dual basis.
    def cross(b,c):
        return [b[(i+1)%3]*c[(i+2)%3]-b[(i+2)%3]*c[(i+1)%3] for i in I]
    w = [dot(v,cross(R[(i+1)%3],R[(i+2)%3]))/det(*R) for i in I]
    assert mv(R,w)==v
    return w
def inner(x,y):
    return dot(x,y)/3
def G(k,i,j):
    return -1 if (3*i+2*j+k)%7 in (0,1,2) else 1
def mark(x,v):
    return [sum(R[i][j]*v[j]*(-1)**sum(G(k,i,j)<0 for k in x) for j in I)
            for i in I]
g = [F(1),F(-1),F(1)]
h = [abs(x) for x in inverse(inverse(inverse(g)))]
f = step(h,4)
assert inner(g,g)==1 and inner(h,h)<exp(1)
s,c = inner(f,f),inner(f,step(f,2))
all_lists = list(product(range(5),repeat=2))
kept = [x for x in all_lists if x!=(0,1)]
mass = F(1,len(all_lists))
weight = lambda v,t: inner(v,step(v,t))
c1 = sum(weight(mark([k],g),1) for k in range(5))/5
all_vec = [mark(x,step(h,3)) for x in all_lists]
vec = [mark(x,step(h,3)) for x in kept]
moment = lambda t: mass*sum(weight(v,t) for v in vec)
assert mass*sum(weight(v,1) for v in all_vec) >= c1**2
b = inner(h,h)
assert c1**2-b*mass>0
assert moment(2)*b >= moment(1)**2 >= (c1**2-b*mass)**2
gram2 = mass**2*sum(inner(v,w)**2 for v,w in product(vec,repeat=2))
R2 = [mv(R,row) for row in R]
Z4 = sum(dot(row,row) for row in R2)
assert moment(2)**2<=gram2*Z4
P0,P1,Y = {},{},{}
for i,j in product(I,repeat=2):
    P0[i,j] = f[i]**2*f[j]**2/(9*s*s)
    P1[i,j] = f[i]*R2[i][j]*f[j]/(3*c)
    Y[i,j] = mass*sum(v[i]*v[j] for v in vec)/(f[i]*f[j])
assert sum(P0.values())==sum(P1.values())==1
assert all(abs(x)<=1 for x in Y.values())
assert sum(P1[z]*Y[z] for z in Y)==moment(2)/c
assert sum(P0[z]*Y[z]**2 for z in Y)==gram2/s**2
assert sum(x*x for x in Y.values())/9 != gram2/s**2
wrong = [mass*sum(v[i] for v in vec) for i in I]
assert weight(wrong,2)!=moment(2)
J = F(1)
for i in range(1,13):
    event = [z for z in Y if Y[z]>F(1,2**i)]
    if event:
        J = max(J,sum(P1[z] for z in event)**2/sum(P0[z] for z in event))
assert 1<J<=(s/c)**2*Z4
print("retained Jensen and tilt verified, binary test %.8f, heat %.8f"%(J,Z4))
print("wrong product measure and independent placement lists both rejected")

for delta in [F(1,2),F(3,4),F(9,10),F(99,100)]:
    edge = min(3-delta,9*(1-delta))
    old = min(3-delta,F(333,70)*(1-delta))
    assert edge>old
    print("delta",delta,"C times old and new edge",old,edge)
L=10**6
def ratio(t):
    return (exp(-t-1)+L**-7*exp(-(t+1)/L))/(exp(-t)+L**-7*exp(-t/L))
assert ratio(0)<.37 and ratio(20*log(L))>.999
# C=10. One massive control passes. A small massless cube fails.
tau=10*log(L)
assert exp(-tau/2)*(1+2/(exp(3.14159*tau/L)-1))**3/(1-exp(-tau))<1
assert int(L/(12*tau))**3>L
assert L**2*log1p(1/L)>L/2 and L**2*exp(-L/20)<1/L
print("first and waited ratios %.8f %.8f"%(ratio(0),ratio(20*log(L))))
print("massless cube, massive bound and invisible-factor controls verified")
