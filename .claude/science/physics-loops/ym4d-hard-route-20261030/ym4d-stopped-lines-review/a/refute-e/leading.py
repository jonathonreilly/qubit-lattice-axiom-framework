"""Plausibility: leading TRUE activities through one link of Z^4 at beta=0.8245 against the bound P+tau (fundamental labels only, sphere integral 2^(2-F))."""
from itertools import combinations,product
import math
def I(n,x): return sum((x/2)**(2*k+n)/(math.factorial(k)*math.factorial(k+n)) for k in range(40))
b=.8245; r=I(2,b)/I(1,b)
def add(x,i): y=list(x); y[i]+=1; return tuple(y)
def cube(x,ax):
    F=set()
    for i,j in combinations(ax,2):
        k=[a for a in ax if a not in (i,j)][0]
        F|={(x,i,j),(add(x,k),i,j)}
    return frozenset(F)
def links(F):
    L={}
    for (x,i,j) in F:
        for l in ((x,i),(x,j),(add(x,i),j),(add(x,j),i)): L[l]=L.get(l,0)+1
    return L
R=range(-3,4)
cubes=[cube(x,ax) for x in product(R,repeat=4) for ax in combinations(range(4),3)]
e=((0,0,0,0),0)
by={}
for c in cubes:
    for f in c: by.setdefault(f,[]).append(c)
one={c for c in cubes if e in links(c)}
two=set()
for f,cs in by.items():
    for a,c in combinations(cs,2):
        S=a^c
        if len(S)==10 and e in links(S): two.add(frozenset(S))
assert all(min(links(S).values())>=2 for S in two|one)
A1=len(one)*4*r**6; A2=len(two)*4*r**10
c0=.00564
print('r=%.7f  cubes through a link %d  two-cube surfaces %d'%(r,len(one),len(two)))
print('true sums: cubes %.6f, two-cube surfaces %.6f; with weight e^{c|E|} (all links counted) %.6f; bound P+tau 0.005606875'%(A1,A2,A1*math.exp(12*c0)+A2*math.exp(20*c0)))
