# Explore short homologically trivial Eulerian masks on K3[]K3[]K3.
# Guide only; not used for arithmetic in a proof.
from collections import defaultdict
from math import comb
from itertools import product
from pathlib import Path
import pickle
root=Path(__file__).parent
edges=[]
graph=[[] for _ in range(27)]
touch=[0]*27; vs=[]; nh=[0]*27
for x in range(27):
    for i in range(3):
        y=x+3**i-(3*3**i if x//3**i%3==2 else 0)
        m=1<<len(edges)
        edges.append((x,y,i));vs.append(1<<x|1<<y)
        graph[x].append((y,m,1<<i));graph[y].append((x,m,1<<i))
        touch[x]|=m; touch[y]|=m;nh[x]|=1<<y;nh[y]|=1<<x
def bits(x):
    while x:
        yield (x&-x).bit_length()-1
        x&=x-1
def vert(s):
    a=0
    for i in bits(s):a|=vs[i]
    return a
def layers(R):
    sets=defaultdict(list)
    def grow(x,y,z,v,m,h,k):
        if k==R-1:
            if z<y and nh[x]>>y&1:
                for w,f,t in graph[y]:
                    if w==x and t==h:sets[k+1,0].append(m|f)
            return
        for w,f,t in graph[y]:
            if w==x and z<y:sets[k+1,h^t].append(m|f)
            if w>x and not (v>>w&1): grow(x,w,z,v|(1<<w),m|f,h^t,k+1)
    for x in range(27):
        for y,mm,hh in graph[x]:
            if y>x:grow(x,y,y,1<<x|1<<y,mm,hh,1)
    def combine(k,r=3,h=0,mask=0,last=0):
        if k<r:return
        for q in sets[k,h]:
            if q&mask==0 and (k!=r or q>last):yield mask|q
        for t in range(r,k//2+1):
            for col in range(8):
                if t%2!=col.bit_count()%2:continue
                for q in sets[t,col]:
                    if q&mask==0 and (t!=r or q>last):
                        yield from combine(k-t,t,col^h,mask|q,q)
    for k in range(4,R+1,2):
        c=set(combine(k));print('k',k,len(sets[k,0]),len(c),flush=True)
        with (root/f'guide_c{k}.pkl').open('xb') as f:pickle.dump(sorted(c),f)
if __name__=='__main__':layers(10)
