#!/usr/bin/env python3
"""Exact finite geometry and exponent diagnostics for slab18 (not Wilson sampling)."""
import itertools
from collections import Counter
from fractions import Fraction as Q
from math import isqrt


def path(displacements, side):
    out=[]
    length=side//2
    while length:
        for axis,d in enumerate(displacements):
            if d&length: out.append((axis,length))
        length//=2
    return out


def sort_time(seq):
    # Stable sort by time-before-space, using adjacent swaps and counting crossings.
    items=list(seq); seen=set(); pos=0
    for _ in range(sum(ax==0 for ax,_ in seq)):
        i=next(i for i in range(pos,len(items)) if items[i][0]==0)
        while i>pos:
            s,t=items[i-1],items[i]
            assert s[0]!=0 and t[0]==0
            assert (s,t) not in seen
            seen.add((s,t))
            items[i-1],items[i]=items[i],items[i-1]
            i-=1
        pos+=1
    assert items == [x for x in seq if x[0]==0] + [x for x in seq if x[0]!=0]
    return items,seen


def geometry(m):
    side=4*m
    pairs=0
    for tau in range(1,m+1):
        counts=Counter(2*((t+1)&(-(t+1))) for t in range(tau))
        assert sum(counts.values())==tau
        assert all(a<=2*tau and a*n<=2*tau for a,n in counts.items())
        for x in itertools.product(range(side),repeat=3):
            seq=path((tau,)+x,side)
            sortedseq,swaps=sort_time(seq)
            pairs+=len(swaps)
            assert sum(v for ax,v in sortedseq if ax==0)==tau
            assert [(ax-1,v) for ax,v in sortedseq if ax!=0]==path(x,side)
            # Integer ceiling roots yield a rational bound on rectangle sorting charge.
            roots=lambda lengths:sum(isqrt(v-1)+1 for v in lengths)
            st=roots([v for ax,v in seq if ax==0]); sp=roots([v for ax,v in seq if ax!=0])
            assert st*st<=16*tau and sp*sp<=576*m
            assert sum(isqrt(s[1]*t[1]-1)+1 for s,t in swaps)<=st*sp
    print(f"m={m}: all time offsets and spatial endpoints checked; {pairs} segment crossings")


def gaussian_and_exponents():
    # Product |sum_{j=0}^{tau-1} exp(ijp0)|^2 has constant Fourier coefficient tau.
    for tau in range(1,33):
        counts=Counter(j-k for j in range(tau) for k in range(tau))
        assert counts[0]==tau and sum(counts.values())==tau*tau
    for alpha,gamma in ((Q(1,4),Q(3,4)),(Q(3,10),Q(3,10)),(Q(8,25),Q(1,10))):
        # Divide all errors by tau/m, let m=lambda^alpha, tau=m^gamma.
        exps=(alpha*(gamma+3)-1,alpha*(gamma+5)-2,6*alpha-2)
        assert all(e<0 for e in exps)
        print("alpha,gamma",alpha,gamma,"relative error exponents",exps)

if __name__=='__main__':
    geometry(4)
    geometry(8)
    gaussian_and_exponents()
