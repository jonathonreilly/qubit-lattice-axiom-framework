"""CP26 finite arithmetic and graph influence control; no proof verification."""
import math
import numpy as np
b=.95;r=1/8
assert 5/(5*(1-r*r))>1
assert 5/(5.5*(1-r*r))<b
assert 6-3*r-r*r>5.55
for beta in (1e4,1e6,1e9):
    m=4;q=2+math.ceil(math.log(256*beta*m)/(-math.log(b)));ell=2*q+1
    M=ell*math.ceil(32768*m/(r*r));tau=r*r/(16384*3000*m*ell)
    assert 4*m+3000*m*tau*M<=r*r*M/(4096*ell)
    assert 3-tau+1-200*m*tau-3*r+2*(1-r*r/2-48*math.sqrt(2*tau))>5.55
    assert 8*beta*m*b**(q-1)<1/16
    # Ratio of cap-log cost per slice to good-window energy scale grows
    # enormous constants at moderate beta; only asymptotic o(1) claimed.
    print(f'beta={beta:g}, ell={ell}, good-run M={M}, tau={tau:.8g}, beta*tau={beta*tau:.6g}')
# Interaction degree five: three within-time neighbors and two time neighbors.
q=12;ell=2*q+1;m=4;c=1/(5.5*(1-r*r))
d=np.ones((ell,m))*2
for step in range(1000):
    e=d.copy()
    for t in range(1,ell-1):
        for i in range(m):e[t,i]=c*(d[t-1,i]+d[t+1,i]+d[t,:].sum()-d[t,i])
    d=e
assert np.all(d[q,:]<=2*b**q)
print('restricted block W1 degree-five and temporal graph-distance bound passes')
# Fourth-power conflict graph coloring: full incidence for n=4, test each
# component bound by checking graph-power separation and local D_e.
import itertools
n=4;xs=list(itertools.product(range(n),repeat=3));edges=[(x,i) for x in xs for i in range(3)]
idx={e:i for i,e in enumerate(edges)}
def plus(x,i):
    y=list(x);y[i]=(y[i]+1)%n;return tuple(y)
adj=[set() for e in edges]
for x in xs:
    for i,j in itertools.combinations(range(3),2):
        v=[idx[(x,i)],idx[(plus(x,i),j)],idx[(plus(x,j),i)],idx[(x,j)]]
        for a,c in itertools.combinations(v,2):adj[a].add(c);adj[c].add(a)
adj4=[]
for i in range(len(edges)):
    visited={i}
    for _ in range(4):visited|=set().union(*(adj[j] for j in visited))
    adj4.append(visited-{i})
colors=[]
for i,a in enumerate(adj4):
    taken={colors[j] for j in a if j<i}
    c=0
    while c in taken:c+=1
    colors.append(c)
assert all(colors[i]!=colors[j] for i,a in enumerate(adj4) for j in a)
rng=np.random.default_rng(260)
for _ in range(200):
    cs=set(rng.choice(max(colors)+1,size=4,replace=False))
    rem={i for i,c in enumerate(colors) if c in cs}
    while rem:
        B={rem.pop()}
        while True:
            add=set().union(*(adj[i] for i in B))&rem
            if not add:break
            B|=add;rem-=add
        assert len(B)<=4
print('sampled four-color unions of fourth-power coloring have components <=4')
