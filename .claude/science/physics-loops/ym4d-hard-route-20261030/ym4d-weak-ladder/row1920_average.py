"""Affine jets in the block-average site gauge. All path arithmetic is exact."""
from collections import defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import permutations
from math import factorial

from row1906_charged_rows import (CELL, DEN, ZERO, add_to, angle, composite_row,
                                 gauge_columns, limits, multiply, origin_row, phase, shift)


def sparse():
    return defaultdict(lambda:[0,0,0])


@lru_cache(maxsize=4)
def legs(mesh):
    """Terminal adjoint phases and tangent sums for all internal paths."""
    end, row = {}, {}
    for offset in CELL:
        dirs=tuple((j+1)*s for j,s in enumerate(offset) if s)
        fixed=tuple(mesh*t for t in offset)
        weight=factorial(4)//factorial(len(dirs))
        tr,links=sparse(),sparse()
        for perm in permutations(dirs):
            pos,acc=ZERO,0
            for ds in perm:
                axis,sgn=abs(ds)-1,1 if ds>0 else -1
                for _ in range(mesh):
                    base=pos if sgn==1 else shift(pos,axis,-1)
                    a=angle(base,axis,1)
                    add_to(links,(base,axis),phase(2*acc+sgn*a),sgn*weight)
                    acc+=sgn*a
                    pos=shift(pos,axis,sgn)
            if pos!=fixed: raise ArithmeticError('internal path endpoint')
            add_to(tr,fixed,phase(2*acc),weight)
        end[fixed]=tuple(tr[fixed])
        row[fixed]=dict(links)
    return end,row


@lru_cache(maxsize=2)
def gauge(n):
    limits()
    e1,l1=legs(1)
    u,site=sparse(),sparse()
    if n==3:
        for pos in CELL:
            add_to(site,pos,e1[pos])
            for link,jet in l1[pos].items():
                add_to(u,link,jet,-1)
        return DEN,dict(u),dict(site)
    if n!=9: raise ValueError('use N=3 or N=9')
    e3,l3=legs(3)
    outer=sparse()
    for links in l3.values():
        for key,jet in links.items(): add_to(outer,key,jet)
    for pos in CELL:
        limits()
        for link,jet in l1[pos].items(): add_to(u,link,jet,-DEN)
        for end,v in e3.items():
            final=tuple(a+b for a,b in zip(pos,end))
            add_to(site,final,multiply(e1[pos],multiply(v,phase(2*pos[0]*end[1]))))
        for (z,i),v in outer.items():
            final=tuple(a+b for a,b in zip(pos,z))
            back=phase(pos[0]*(2*z[1]+int(i==1)))
            add_to(u,(final,i),multiply(e1[pos],multiply(v,back)),-1)
    return DEN**2,dict(u),dict(site)


@lru_cache(maxsize=2)
def rows(n):
    den,u,site=gauge(n)
    size=n**4
    u={k:tuple(v) for k,v in u.items() if any(v)}
    # In a symmetric link frame the tangent gradient has entries exp(-ia),
    # -exp(ia). Telescope U D on the complete fine cover.
    telescoped=gauge_columns(u)
    telescoped[ZERO]=tuple(a+b for a,b in zip(telescoped.get(ZERO,(0,0,0)),(den,0,0)))
    if {k:tuple(v) for k,v in telescoped.items() if any(v)}!={k:tuple(v) for k,v in site.items()}:
        raise ArithmeticError('averaged site row does not equal R+UD')
    if any(v[0]*size!=den for v in site.values()):
        raise ArithmeticError('terminal sites have unequal flat weights')
    log_second=Fraction(sum(b*b+a*c for a,b,c in site.values()),
                        sum(a*a for a,_,_ in site.values()))
    # P* = R'/w, with w(0)=N^-2 and w'(0)=0.
    ps={z:(a*n*n*log_second.denominator,b*n*n*log_second.denominator,
           n*n*(c*log_second.denominator-a*log_second.numerator))
        for z,(a,b,c) in site.items()}
    pden=den*log_second.denominator
    # P*D* at root, before the constant -i rotation on this row.
    grad=sparse()
    for z,jet in ps.items():
        for i in range(4):
            mid=shift(z,i,-1)
            add_to(grad,(z,i),multiply(jet,phase(angle(z,i,1))))
            add_to(grad,(mid,i),multiply(jet,phase(-angle(mid,i,1))),-1)
    qr=[]
    for mu in range(4):
        basic=origin_row(mu,1) if n==3 else composite_row(mu)
        raw=sparse()
        for key,jet in basic.items(): add_to(raw,key,jet)
        for (z,i),jet in u.items():
            add_to(raw,(z,i),jet)
            y=shift(z,mu,n)
            change=phase(n*int(mu==0)*(2*z[1]+int(i==1)))
            add_to(raw,(y,i),multiply(jet,change),-1)
        qr.append({p:tuple(v) for p,v in raw.items() if any(v)})
        # The flat straight row has no transverse entries. This sensitive
        # identity checks the sign and the composition of the two path laws.
        if any(i!=mu and b[0] for (_,i),b in qr[-1].items()):
            raise ArithmeticError('flat coarse row failed to reduce to the straight row')
        target=sparse()
        for z,jet in site.items():
            add_to(target,z,jet)
            add_to(target,shift(z,mu,n),multiply(jet,phase(2*n*int(mu==0)*z[1])),-1)
        actual=gauge_columns(qr[-1])
        if {k:tuple(v) for k,v in actual.items() if any(v)}!={k:tuple(v) for k,v in target.items() if any(v)}:
            raise ArithmeticError('changed coarse Ward identity failed')
    return qr,den,dict(grad),ps,pden,log_second
