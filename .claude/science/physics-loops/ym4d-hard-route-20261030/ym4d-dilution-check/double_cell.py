"""Signed Gram bound on two adjacent tesseracts. No configuration samples."""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import permutations
import sys
from math import isqrt
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import arithmetic as q


def sqrtbox(x):
    assert x.hi >= 0
    low = isqrt(max(0,x.lo)*q.S)
    high = isqrt(x.hi*q.S)
    return q.Box(low, high + (high*high < x.hi*q.S))


def absolute(x):
    return q.Box(0,max(abs(x.lo),abs(x.hi)))


def site_mask(sites):
    return sum(1<<v for v in sites)


faces = [site_mask(v for v in range(8) if (v>>i)&1 == j)
         for i in range(3) for j in (0,1)]
masks = range(256)
present = [sum(1<<i for i,p in enumerate(faces) if a&p == p) for a in masks]
signs = [(-1)**a.bit_count() for a in masks]


def face_vertices(s):
    v = 0
    for i,p in enumerate(faces):
        if s&(1<<i):
            v |= p
    return v


def disks():
    data = []
    for s in range(1,63):
        n = s.bit_count()
        if n > 3 or (n==3 and s>63^s):
            continue
        # A two-face disk is adjacent, a three-face triad uses one face per axis.
        if any(s & (3<<i) == (3<<i) for i in (0,2,4)):
            continue
        v,u = face_vertices(s),face_vertices(63^s)
        data.append((n,v&u,v,u))
    assert Counter(a for a,*_ in data)=={1:6,2:12,3:4}
    return data


def orbits():
    maps = [[sum(((v>>p[d])&1)<<d for d in range(3))^shift for v in range(8)]
            for p in permutations(range(3)) for shift in range(8)]
    return Counter(min(site_mask(m[v] for v in range(8) if b&(1<<v)) for m in maps)
                   for b in masks)


def run(beta):
    r,H = q.coeffs(beta,20)
    s,H2 = q.coeffs(2*beta,20)
    h = H2/H**2
    sphere = 1+q.sumdim(r,6)
    @lru_cache(None)
    def entry(f,g):
        doubles = (f&g).bit_count()
        if f|g != 63:
            return h**doubles
        singles = 6-doubles
        # For b<=2, term ratio past 12 is <1/2 for these mixed sixth powers.
        surf = sum((n+1)**2*r[n]**singles*s[n]**doubles for n in range(12))
        surf += q.up(2*13**2*r[12]**singles*s[12]**doubles)
        return h**doubles*surf
    def norm(a):
        return sphere if a==255 else q.box(1)
    ds = disks()
    B = [q.loop_overlap(r,n)/sphere for n in (1,2,3)]
    overlap = []
    tail = []
    for a in masks:
        v = [(B[n-1] if a==255 else
              (2*r[1]**n if a&i==i else 2*r[1]**(6-n) if a&j==j else q.box(0)))
             for n,_,i,j in ds]
        overlap.append(v)
        err = entry(present[a],present[a])/norm(a)**2-1-sum(x**2 for x in v)
        tail.append(sqrtbox(err))
    # Signed sum of endpoint Fourier overlaps and its remaining orthogonal norm.
    star = [sum(signs[a]*overlap[a][j] for a in masks) for j in range(len(ds))]
    counts = Counter()
    for a in masks:
        counts[present[a]] += signs[a]
    normstar = sum(c*d*entry(f,g) /
                   ((sphere if f==63 else q.box(1))*(sphere if g==63 else q.box(1)))
                   for f,c in counts.items() for g,d in counts.items() if c*d)
    errstar = sqrtbox(normstar - sum(x**2 for x in star))
    weighted = [r[1]**(4 if n==1 else 6) for n,*_ in ds]
    total = q.box(0)
    for b,count in orbits().items():
        indices=[j for j,(_,c,_,_) in enumerate(ds) if b&c==c]
        if not indices:
            # An eight-cycle needs all vertices and would have four-cycles too.
            continue
        change = sqrtbox(q.box(Fraction(5,2))**present[b].bit_count()/norm(b))
        err = r[1]**8*change
        loopcost = [q.box(Fraction(11,10))*weighted[j] for j in indices]
        lowstar = sum(t*absolute(star[j]) for t,j in zip(loopcost,indices))
        max_u = q.box(0)
        squares = q.box(0)
        for a in masks:
            if not present[a]:
                continue
            cost=sum(t*overlap[a][j] for t,j in zip(loopcost,indices)) + err*tail[a]
            max_u=q.Box(0,max(max_u.hi,cost.hi))
            squares += cost**2
        first=err*errstar+lowstar+squares/(1-max_u)
        gn=squares/(1-max_u)**2
        gmax=max_u/(1-max_u)
        total+=count*(first**2+gn**2/(2*(1-gmax**2)))
    print('beta',beta,'adjacent 4-cubes |D24| <=',q.Box(0,total.hi).display(8),
          'four embeddings <=',q.Box(0,4*total.hi).display(8))
    assert 4*total.hi*256*5**16 < q.S*4**16


if __name__=='__main__':
    for b in (Fraction(1),Fraction(7,10)):
        run(b)
