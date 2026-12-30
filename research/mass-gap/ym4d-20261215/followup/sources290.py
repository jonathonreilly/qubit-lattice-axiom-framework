"""RS290 exact finite conditional laws, telescoping, sweep and replica controls."""
from fractions import Fraction as Q
from itertools import product
from math import comb

n=3
rows=list(product((-1,1),repeat=n))
masks=range(1<<n)
def choose(s,x,y):
    return tuple(y[i] if s & (1<<i) else x[i] for i in range(n))
def endpoint(x):
    return 7+2*x[0]+x[0]*x[1]-2*x[1]*x[2]
def f(x):
    return x[0]+2*x[1]*x[2]-x[2]
def cond(tab,v):
    return {a:sum(w*v[b] for b,w in row.items())/sum(row.values())
            for a,row in tab.items()}
def inner(law,f,g):
    return sum(w*f[z]*g[z] for z,w in law.items())
def loss(law,f,g):
    return inner(law,f,f)-inner(law,f,g)

def check(spoil=False):
    weights={(x,y):endpoint(x)*endpoint(y)*3**sum(a==b for a,b in zip(x,y))
             *(1+int(spoil and x[0]*y[2]+y[0]*x[2]>0))
             for x in rows for y in rows}
    norm=sum(weights.values())
    law,F,H={},{},{}
    for s in masks:
        L,G=dict.fromkeys(rows,0),dict.fromkeys(rows,0)
        for (x,y),w in weights.items():
            z=choose(s,x,y)
            L[z]+=w
            G[z]+=w*f(x)
        law[s]={z:Q(L[z],norm) for z in rows}
        F[s]={z:Q(G[z],L[z]) for z in rows}
        H[s]=inner(law[s],F[s],F[s])
    T,U={},{}
    errors=0
    for s in masks:
        for i in range(n):
            a=s^(1<<i)
            tab={z:{} for z in rows}
            for (x,y),w in weights.items():
                z,r=choose(s,x,y),choose(a,x,y)
                tab[z][r]=tab[z].get(r,0)+w
            T[s,i]=tab
            U[s,i]={z:{r:law[s][r] for r in rows
                         if all(z[j]==r[j] for j in range(n) if j!=i)}
                    for z in rows}
    def act(s,i,v):
        a=s^(1<<i)
        return cond(T[s,i],cond(T[a,i],v))
    for s in masks:
        for i in range(n):
            a=s|(1<<i)
            if s!=a and cond(T[a,i],F[s])!=F[a]:
                errors+=1
    if spoil:
        assert errors>0
        return
    assert not errors
    pr={s:Q(1,(n+1)*comb(n,s.bit_count())) for s in masks}
    ret=full=sweep=tel=Q(0)
    for s in masks:
        v=F[s]
        for i in range(n):
            u=s & ~(1<<i)
            a=u|(1<<i)
            d=H[u]-H[a]
            assert d>=0
            if s==u:
                tel+=d*Q(1,n*comb(n-1,s.bit_count()))
            r=loss(law[s],v,act(s,i,v))
            c=loss(law[s],v,cond(U[s,i],v))
            assert (r==d if s==u else r<=d)
            assert 3*c<=4*r  # weight ratio 3, tanh beta=1/2
            ret+=pr[s]*r
            full+=pr[s]*c
        z=v
        for i in [0,2,1,1,2,0]:
            z=act(s,i,z)
        sweep+=pr[s]*loss(law[s],v,z)
    assert tel==H[0]-H[7] and ret<=tel and full<=4*tel/3
    assert sweep<=4*ret
    shared=sum(pr[s]*H[s]**2 for s in masks)
    independent=sum(pr[s]*H[s] for s in masks)**2
    assert shared>independent
    print("exact identity verified, approximate losses", *map(float,(tel,ret,full,sweep)))

check()
check(True)
for a in (1,5,20):
    r=Q(999999,1000000)
    b=(1-r**(4*a))/2
    assert Q(999,1000)*a*(1-r*r)<b<=a*(1-r*r)
print("crossed interaction and replication controls passed")
