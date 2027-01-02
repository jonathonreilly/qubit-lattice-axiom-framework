from collections import Counter
from math import *
from itertools import product
N=3
def data():
    V=N*N
    edg=[(i*N+j,((i+1-d)%N)*N+((j+d)%N)) for d in range(2) for i in range(N) for j in range(N)]
    rows=[[m for m,(i,j) in enumerate(edg) if x in (i,j)] for x in range(V)]
    masks=[sum(1<<i for i in v) for v in rows]
    r=Counter()
    for h in range(1,2**(2*V)):
        q=[(m&h).bit_count() for m in masks]
        if 1 in q: continue
        r[h.bit_count(),q.count(3),q.count(4)]+=1
    return r
def out():
    r=data();print('Patterns',len(r),'total',sum(r.values()))
    y=z=0
    for k in range(3,19):
        rows={v:cnt for v,cnt in r.items() if v[0]==k}
        u=sum(n*3**q for (_,_,q),n in rows.items())
        v=sum(n*3**q/3**k for (_,_,q),n in rows.items())
        w=sum(n*3**q/9**k for (_,_,q),n in rows.items())
        y+=v;z+=w
        print(k, sum(rows.values()),u,round(v,7),round(w,7), 'mass',round(y,5),'haar',round(z,5))
    g=2**9*(1+.5**9+(1/10)**9)
    print("crude",g, (1+sqrt(g*y))**3, 'haar independent', (1+sqrt(g*z))**3)
if __name__=='__main__':out()
