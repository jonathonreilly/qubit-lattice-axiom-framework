from collections import Counter
from math import *
import itertools
N=3
V=9
edg=[(i*N+j,((i+1-d)%N)*N+((j+d)%N)) for d in range(2) for i in range(N) for j in range(N)]
rows=[[m for m,(i,j) in enumerate(edg) if x in (i,j)] for x in range(V)]
masks=[sum(1<<i for i in v) for v in rows]
def ans(order):
    prev=[sum(1<<i for i in v if order.index(sum(edg[i])-x)<order.index(x)) for x,v in enumerate(rows)]
    counter=Counter()
    for h in range(1,2**(2*V)):
        q=[(m&h).bit_count() for m in masks]
        if 1 in q:continue
        inc=[(m&h).bit_count() for m in prev]
        k=h.bit_count()
        a=sum([{0:0},{},{0:0,1:-1,2:0},{0:0,1:-1,2:-1,3:0},{0:1,1:0,2:0,3:-1,4:0}][x][y] for x,y in zip(q,inc))
        counter[k]+=3**(a-k)
    print(order,'Z',sum(counter.values()),'tail',sum(q for k,q in counter.items() if k>=6))
    for k in sorted(counter):print(k, '->',round(counter[k],6),end=" | ")
    print()
for order in [list(range(V)),[0,1,2,5,4,3,6,7,8],[0,1,4,5,2,8,7,6,3],[0,4,8,1,5,6,3,2,7]]:ans(order)
