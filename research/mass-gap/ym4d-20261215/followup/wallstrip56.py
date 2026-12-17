"""Finite tests for WS56. The subgroup chain is an algebra check, not a Wilson sample."""
from collections import defaultdict
from fractions import Fraction
from itertools import product
from math import exp, log, fsum, isclose

# Q8 as signed indices for 1,i,j,k.
table = ((1,2,3,4),(2,-1,4,-3),(3,-4,-1,2),(4,3,-2,-1))
group = tuple(range(1,5))+tuple(range(-4,0))
def mul(x,y):
    return (1 if x*y>0 else -1)*table[abs(x)-1][abs(y)-1]
def inv(x):
    return x if abs(x)==1 else -x
def dot(x,y):
    return int(x==y)-int(x==-y)
def gauge(t,u):
    return 3 if 2<=t<=4 and u==3 else 1
def rot(t,u,v,x):
    return mul(mul(gauge(t,u),v),inv(gauge(t+1,x)))

# Two spatial links (u,1) transformed on the left. The right vertices stay fixed.
def score(t,u,v,x,rotate):
    a,b = (gauge(t,u),gauge(t+1,x)) if rotate else (1,1)
    return sum(dot(mul(inv(v),mul(a,i)),mul(b,j)) for i,j in ((u,x),(1,1)))
beta = 1.35
states = list(product((2,3),group))
for t,(u,v),x in product(range(5),states,(2,3)):
    assert score(t,u,v,x,False)==score(t,u,rot(t,u,v,x),x,True)
def kl(pair):
    a,b = map(fsum,zip(*pair.values()))
    return fsum(x/a*log((x/a)/(y/b)) for x,y in pair.values())
def add(tab,key,x,y):
    p,q=tab[key]
    tab[key]=p+x,q+y

raw,changed,out_raw,out_changed,tilt = [defaultdict(lambda:(0.,0.)) for _ in range(5)]
crosses = {t:defaultdict(lambda:(0.,0.)) for t in (1,3)}
for z in product(states,repeat=4):
    u,v = zip(*z)
    inside = sum(score(t,u[t-1],v[t-1],u[t],False) for t in (1,2,3))
    def wt(pin):
        return exp(beta*(inside+score(0,pin,1,u[0],False)+score(4,u[3],v[3],pin,False)))
    q,p = wt(2),wt(3)
    mu = p*(2.7 if u[1]==u[2] else 1)
    add(tilt,u[1]==u[2],mu,p)
    w = tuple(rot(t,u[t-1],v[t-1],u[t]) for t in (1,2,3))
    a,c = (u[1],u[2],v[1]),(u[1],u[2],w[1])
    add(raw,a,mu,q)
    add(changed,c,mu,q)
    add(out_raw,a+(v[2],),mu,q)
    add(out_changed,c+(w[2],),mu,q)
    for t in (1,3):
        add(crosses[t],(u[t-1],w[t-1],u[t]),mu,q)
assert isclose(kl(raw),kl(changed),abs_tol=1e-11)
assert abs(kl(out_raw)-kl(out_changed))>1e-5

# Integrate the swap log ratio over the two paths using just the crossing marginals.
def cost(t):
    tab=crosses[t]
    a,b=map(fsum,zip(*tab.values()))
    def rectangle(i,j):
        u,v,x=i
        y,w,z=j
        return score(t,u,v,x,True)+score(t,y,w,z,True)-score(t,u,v,z,True)-score(t,y,w,x,True)
    return beta*fsum(m*q*rectangle(i,j) for i,(m,_) in tab.items()
                      for j,(_,q) in tab.items())/(a*b)
assert kl(raw)<=kl(tilt)+cost(1)+cost(3)
print(f"Core entropy {kl(raw):.8f} before and after frame change. Swap upper {kl(tilt)+cost(1)+cost(3):.8f}.")
print(f"Including the outgoing link changes entropy from {kl(out_raw):.8f} to {kl(out_changed):.8f}.")

for b,beta in [(2,10**9),(7,10**12),(1000,10**50)]:
    E=3*b*(b-1)**2
    ell=(8*beta*E).bit_length()
    q=200000*b*b
    A=Fraction(4*(1+ell*q),b)
    h=A+8*beta*E
    coeff=Fraction(4000*b*b*24,q)
    assert coeff<=Fraction(1,2)<2*coeff
    for _ in range(ell):
        h=A+coeff*(h+1000*b**3*q+A)
    assert h<=3*A+1000*b**3*q+1
print("Exact recursion at three scales. Halving the strip width breaks the half-factor bound.")

for b in (2,3,4,9,20):
    faces=[]
    for x,y,z in product(range(0,b,2),range(0,b,2),range(b+1)):
        faces.append({(x,y,z,0),(x,y,z,1),(x+1,y,z,1),(x,y+1,z,0)})
    assert 4*len(faces)>=b**3 and len(set.union(*faces))==4*len(faces)
    assert faces[0]&{(1,0,0,1),(1,0,0,0),(2,0,0,1),(1,1,0,0)}
for delta,rho in product((1/4,1/10,1/1000),(1.,.3,.05,.0001)):
    k=rho**-2-1
    assert 3*delta+rho/2<2
    assert (3*delta+rho/2)-(2*delta+rho/4)-rho/8>delta
    assert k*(3*delta+5*rho/8)**2/2<=9*k*delta**2+1
print("Disjoint faces on odd and even boxes. Adjacent faces share an edge. Cap bounds hold.")
