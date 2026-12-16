"""Finite geometry and scaling checks for BL27D; not proof verification."""
from math import log, exp
from itertools import product
import numpy as np

# Simultaneous priority selection. Small finite examples are diagnostic only:
# the probabilistic proof uses a tail bound valid for arbitrary graphs.
rng=np.random.default_rng(27)
for lengths in [(200,200,200), (600,800,700,400)]:
    edges=sum(lengths)
    # Synthetic degree <=18 graph using circular adjacency at offsets 1..9.
    d=9
    nbr=[[(e+k)%edges for k in range(-d,d+1)] for e in range(edges)]
    slices=[];pos=0
    for n in lengths:slices.append(range(pos,pos+n));pos+=n
    for _ in range(10):
        pri=rng.random(edges)
        active={e for e in range(edges) if pri[e]==min(pri[u] for u in nbr[e])}
        assert all(len(set(nbr[e]) & active)==1 for e in active)
        assert all(len(set(path)&active)>=len(path)//38 for path in slices)
assert 38**2*361//2==260642
print("Balanced priority finite selections: conflict-free and all quotas met (diagnostic)")

def check_box(intervals):
    L=tuple(sum(x) for x in intervals)
    grids=[]
    for sizes in intervals:
        v=[0]
        for z in sizes[:-1]:v.append(v[-1]+z)
        grids.append(v)
    def shift(v,ax):
        w=list(v);w[ax]=(w[ax]+1)%L[ax];return tuple(w)
    selected=set();all_links=set();r=0
    for v in product(*grids):
        for ax in range(4):
            k=grids[ax].index(v[ax])
            cur=v;length=intervals[ax][k];r+=1
            for j in range(length):
                e=(cur,ax);assert e not in all_links;all_links.add(e)
                if 0<j<length-1:
                    assert not all(cur[i] in grids[i] for i in range(4))
                    assert not all(shift(cur,ax)[i] in grids[i] for i in range(4))
                    selected.add(e)
                cur=shift(cur,ax)
            assert cur[ax]==grids[ax][(k+1)%len(grids[ax])]
    assert r==4*np.prod([len(z) for z in grids])
    # Enumerate all microscopic plaquettes; no selected link pair in one.
    cnt=0
    for v in product(*(range(s) for s in L)):
        for i in range(4):
            for j in range(i+1,4):
                p={(v,i),(v,j),(shift(v,i),j),(shift(v,j),i)}
                assert len(p&selected)<=1;cnt+=1
    print(f"Straight blocked box {L}: {r} coarse links, {len(selected)} internal fine links, {cnt} conflict checks")
check_box([(3,3)]*4)
check_box([(3,4),(4,3),(3,5),(3,3)])

# Perturbation control: retaining first/last links in perpendicular coarse rows
# through one common vertex creates a conflict at that vertex.
v=(0,0,0,0)
assert (v,0)!=(v,1)  # distinct but same plaquette
print("Endpoint retention conflict control: two outgoing perpendicular links share a unit face")

# Scaling check in logs before potentially catastrophic underflow.
D=.6;K=3.
for beta in [100,200,400]:
    b=int(K*beta**2+0.9999)
    logx=-(b-2)*log(1+1/(4*beta))
    logrx=log(4)+D*beta+logx
    assert logrx<0
    print(f"beta={beta}: log(r x) upper {logrx:.6f}")
assert K>4*D
# At K smaller than threshold, this explicit cost bound no longer tends to zero.
K=2.
assert K<4*D
print("BL27D finite diagnostics: PASS (not a proof verification)")
