"""Finite combinatorial cost checks for Y18.3--7; no physical certificate."""
from itertools import product, combinations
from math import exp, log, log1p
from fractions import Fraction as F

def partition(weights, forbidden, classes, selected, allowed_classes):
    """Finite abstract nonnegative polymer gas with hard-core compatibility."""
    z=F(0)
    select=sorted(selected)
    for mask in product((0,1),repeat=len(select)):
        family={i for i,x in zip(select,mask) if x}
        if any({i,j}<=family for i,j in forbidden):
            continue
        cls=0
        value=F(1)
        for i in family:
            cls ^= classes[i]; value*=weights[i]
        if cls in allowed_classes:
            z+=value
    return z

def cost_checks():
    # Two small exact polymers with enormous activities, two nonexact
    # large ones (lone deletion not admissible) and one large exact.
    w=[F(10**8),F(10**5),F(1,1000),F(1,2000),F(1,3000)]
    cls=[0,0,1,1,0]
    forbidden={(0,1),(1,2),(0,4)}
    zsmall=partition(w,forbidden,cls,{0,1},{0})
    for allowed in ({0},{0,1}):
        zfull=partition(w,forbidden,cls,set(range(5)),allowed)
        bound=F(1)
        for wx in w[2:]: bound*=1+wx
        assert 1<=zfull/zsmall<=bound
        print("allowed classes",allowed,"full/small",float(zfull/zsmall),"relaxed product",float(bound))
    # Remove a boundary polymer regardless of activity; block-local
    # partition then factors because there is no overlap across blocks.
    zblock=partition(w,forbidden,cls,{0},{0})
    assert 1<=zsmall/zblock<=1+w[1]
    print("small/block",float(zsmall/zblock),"relaxed product",float(1+w[1]))

def rate_checks():
    # Unknown Wilson absolute C is illustrative only. K fixes an
    # exponential volume sequence. k>48K is the asymptotic requirement.
    C=2.0; K=0.5; k=25; D0=24
    assert k>48*K
    for beta in (1000,4000,8000,16000):
        log_zeta=2*log(D0)+C-beta/24
        log_xi=2*log(D0)-beta
        assert log_zeta<0 and log_xi<0
        # Work in log coordinates to avoid underflow.
        a=log(6)+K*beta+k*log_xi-log1p(-exp(log_xi))
        b=log(6)+K*beta+log(log(2)+2*beta)+log(48)+K*beta+k*log_zeta-log1p(-exp(log_zeta))
        print("beta",beta,"log good cost",a,"log bad cost",b)
    assert a<0 and b<0

if __name__=="__main__":
    cost_checks()
    rate_checks()
