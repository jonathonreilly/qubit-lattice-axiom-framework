"""Finite algebra and controls for the nine-direction moment bound."""
from itertools import combinations, product
from math import comb
from fractions import Fraction as F

v = [(1,0,0),(0,1,0),(0,0,1),(1,1,0),(1,-1,0),
     (1,0,1),(1,0,-1),(0,1,1),(0,1,-1)]

def determinant(x,y,z):
    a,b,c = x
    d,e,f = y
    g,h,i = z
    return a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)

ranks = []
for mask in range(1 << len(v)):
    vs = [x for i,x in enumerate(v) if mask>>i&1]
    ranks.append(3 if any(determinant(*b) for b in combinations(vs,3))
                 else min(2,len(vs)))  # vectors pairwise nonparallel

def partitions(i=0,groups=()):
    if i == len(v):
        yield groups
        return
    yield from partitions(i+1,groups+(1<<i,))
    for j in range(len(groups)):
        yield from partitions(i+1,groups[:j]+(groups[j]+(1<<i),)+groups[j+1:])

def score(gs):
    m = len(gs)
    A = [0]*(m+1)
    B = A.copy()
    for k in range(1,m+1):
        for hs in combinations(gs,k):
            A[k] += ranks[sum(hs)]
            B[k] += max(ranks[i] for i in hs)-1
    return tuple(sum(F(t,(m+1)*comb(m,k)) for k,t in enumerate(row))
                 for row in (A,B))

base, peak = F(3,2), F(333,140)
count = 0
for blocks in partitions():
    a,b = score(blocks)
    assert a >= base and a + (peak-base)*b >= peak
    count += 1
assert count == 21147
assert score((511,)) == (base,1)
assert score(tuple(1<<i for i in range(9))) == (peak,0)
assert score((1,2,4)) == (base,0)  # axial observations alone fail
print("partitions",count,"common",base,1,"distinct",peak,0)

# 2D Ising test of the diagonal identification, with integer edge weights.
# Spin i on z=x+y couples to i and i+1 in the next layer (index x).
# The partition with tangential shift must equal the ordinary trace.
import numpy as np
n = 4
rows = list(product((0,1),repeat=n))
K = lambda a,b: 2**sum((a[j]==b[j])+(a[j]==b[(j+1)%n]) for j in range(n))
T = lambda a,b: 2**sum((a[j]==b[j])+(a[j]==a[(j+1)%n]) for j in range(n))
matrix = lambda f: np.array([[f(a,b) for b in rows] for a in rows],dtype=object)
transfer = matrix(K)
D = transfer @ transfer.T
S = matrix(lambda a,b:int(a==b[2:]+b[:2]))
ordinary = np.trace(np.linalg.matrix_power(matrix(T),4))
twisted, unshifted = np.trace(D@D@S), np.trace(D@D)
assert ordinary == twisted < unshifted <= np.trace(matrix(T)@matrix(T))**2
print("ordinary, twisted, unshifted",ordinary,twisted,unshifted)

# A physical energy 1 versus 1/L, with tiny slow squared overlap.
# Compare the one-unit relative loss at the beginning and after 20 log L.
from math import exp, log
L = 1e4
def ratio(E,t):
    q = L**(-7)*exp(-E*t)
    return (exp(-t-1)+q*exp(-E))/(exp(-t)+q)
assert ratio(1/L,0)<.37 and ratio(1/L,20*log(L))>.999
assert ratio(.8,20*log(L))<.46
print("slow ratio %.6f %.6f"%(ratio(1/L,0),ratio(1/L,20*log(L))))
for delta in (F(1,5),F(123,263),F(4,5)):
    edge = min(3-delta,2*peak*(1-delta))
    assert edge > 3*(1-delta)
    assert (edge == 3-delta) == (delta <= F(123,263))
    print("delta, edge times C",delta,edge)

# Reweighting the occupied energy measure before the Jensen step in (2a).
# The depressed norm is essential when the wait has selected a tiny mode.
def c(t):
    return (exp(-t) + L**(-7)*exp(-t/L))/(1+L**(-7))
for j in (0, 2, 200):
    for u in (1, 4, 20, 300):
        t = 2
        q = c(j+t)/c(j)
        z = c(j)*q**max(1,(u-j)/t)
        assert z <= c(u)*(1+1e-12)
assert c(200+2)/c(200) > c(20)*10**6

# Two independent position lists in a single pairwise Gram entry.
# Sharing the list or giving each list its own field changes the answer.
fields = list(product((-1,1), repeat=2))
lists = list(product((0,1), repeat=2))
def marked(f,x):
    return f[x[0]]*f[x[1]]
def gram(x,y):
    return F(sum(marked(f,x)*marked(f,y) for f in fields),len(fields))
def factored(x,y):
    return F(sum(marked(f,x)*marked(g,y) for f in fields for g in fields),
             len(fields)**2)
def list_average(kernel):
    return sum(kernel(x,y)**2 for x in lists for y in lists)/len(lists)**2
assert list_average(gram) == F(1,2)
assert list_average(lambda x,y:gram(x,x)) == 1
assert list_average(factored) == F(1,4)
print("late Jensen, dropped normalization and shared-field controls passed")
