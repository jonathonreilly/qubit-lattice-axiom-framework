"""LD226 scale checks and exact two-field test. Also tests PW226 (2)
for four slots on translations mod three with inversion, a nonabelian group."""
from fractions import Fraction as F
from itertools import product
for p in [F(0), F(2151298712,10**10), F(2151298713,10**10)]:
    k = (17-p)/(1+p)
    assert k + p*(k+1) == 17
    assert 18+k == 17 + 18/(1+p)
    assert F(15,4)-F(9,2)<0 and 1-18+F(15,4)<0
# A noisy list from a common symmetric hidden sign
states = list(product([-1,1],repeat=3))
a = (F(1,2),F(1,5),F(-2,7))
def weight(t,sign):
    out = F(1)
    for x,y in zip(t,a):
        out *= 1+x*y*sign
    return out
moment = sum(((weight(t,1)+weight(t,-1))/2)**2 for t in states)/8
def replica(x,y):
    out = F(1)
    for c in a: out *= 1+c*c*x*y
    return out
assert moment == sum(replica(x,y) for x,y in product([-1,1],repeat=2))/4
assert moment != replica(1,1)

# Exact complex arithmetic in Q[omega], omega^2+omega+1=0
def mul(x,y):
    a,b=x
    c,d=y
    return (a*c-b*d, a*d+b*c-b*d)
root=[(1,0),(0,1),(-1,-1)]
G=list(product(range(3),[1,-1]))
def compose(a,b):
    return ((a[0]+a[1]*b[0])%3,a[1]*b[1])
L=dict(zip(G,[1,2,4,-2,0,3]))
R=dict(zip(G,[2,-3,3,1,-1,4]))
def calc(a,reverse=False):
    return F(sum(L[b]*R[compose(b,a) if reverse else compose(a,b)] for b in G),6)
rhs=sum(calc(a)**4 for a in G)/2
bad=sum(calc(a,True)**4 for a in G)/2
def entry(p,h):
    re=im=0
    for x,y,s in product(range(3),range(3),[1,-1]):
        u,v=root[p*(y-x)%3]
        w=L[x,s]*R[compose((0,h),(y,s))]
        re+=u*w
        im+=v*w
    return F(re,6),F(im,6)
terms=[]
for p in product(range(3),repeat=3):
    for h in [1,-1]:
        val=(1,0)
        for pi in (*p,(-sum(p))%3): val=mul(val,entry(pi,h))
        terms.append(val)
assert sum(x[1] for x in terms)==0
assert sum(x[0] for x in terms)/len(terms)==rhs
assert rhs!=bad and rhs!=rhs/3
print("LD226 powers, independent field and PW226 noncommuting projection passed")
