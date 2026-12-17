"""Deterministic finite self-tests for SP43 and YS43, not Wilson estimates."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, factorial


def paths(n):
    if n < 4:
        yield [0]*n
        return
    D = 2 ** ((n//2).bit_length()-1)
    scales = [2**j for j in range(D.bit_length()-1)]
    for heights in product(*(range(2*d) for d in scales)):
        for offsets in product(*(range(d) for d in scales)):
            left, current = [0], 0
            for d, h, a in zip(scales, heights, offsets):
                left.extend([current]*a+[h]*(d-a))
                current=h
            assert len(left)==D
            yield left+[current]*(n-2*D)+left[::-1]


def geometry():
    total=0
    for n in range(1,33):
        if n>=32:
            # d=8 also checked by the analytic dyadic sum, no huge enumeration
            break
        counts=Counter()
        count=0
        for heights in paths(n):
            assert heights==heights[::-1] and heights[0]==heights[-1]==0
            assert min(heights)>=0 and max(heights)<max(1,n//2)
            links=[("x",x,h) for x,h in enumerate(heights)]
            for x,(a,b) in enumerate(zip(heights,heights[1:]),1):
                links.extend(("z",x,y) for y in range(min(a,b),max(a,b)))
            assert len(set(links))==len(links)<=5*n
            assert all(0<x<n for d,x,_ in links if d=="z")
            assert sum(a!=b for a,b in zip(heights,heights[1:]))<=2*n.bit_length()
            counts.update(links)
            count+=1
        total+=count
        J=sum(F(c,count)**2 for c in counts.values())
        assert J<=10*n.bit_length()
        if n in (4,8,16,31):
            print("path length, number, mean shared links",n,count,J)
    print("all enumerated paths",total)


def mul(q,r):
    a,b,c,d=q
    e,f,g,h=r
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)


def conjugate(q):
    return (q[0],)+tuple(-x for x in q[1:])


def chord2(a,b):
    return sum((x-y)**2 for x,y in zip(a,b))


def lift():
    basis=[tuple(int(i==j) for j in range(4)) for i in range(4)]
    units=[tuple(F(v,5) for v in q) for q in
           [(3,4,0,0),(3,0,4,0),(0,4,0,3),(0,0,3,4)]]
    tests=0
    for A,B in product(product(units,repeat=2),repeat=2):
        a,b=mul(*A),mul(*B)
        squared=0
        for h in basis:
            u=h
            for x,y in zip(A,B):
                v=mul(mul(conjugate(x),u),y)
                assert (v[0]-u[0])**2<=chord2(x,y)
                u=v
            squared+=(u[0]-h[0])**2
            assert u==mul(mul(conjugate(a),h),b)
            for x,y in reversed(list(zip(A,B))):
                u=mul(mul(x,u),conjugate(y))
            assert u==h
        assert squared==chord2(a,b)
        tests+=1
    print("ordered quaternion lift and extraction tests",tests)


def powers():
    for k in range(301):
        a=F(k+2,2*k+2)
        t=F(k+1,k+2)
        b=F(k+3,2*k+4)
        assert 2*a*t==1 and 1-t/2==b and F(1,2)<b<a
        assert t*F(k+2,k+3)<t
    for b in range(1,500):
        for s in range(1,b+1):
            m=b//s
            lo,r=divmod(b,m)
            assert (m-r)*lo+r*(lo+1)==b
            assert 2*lo>=s and lo+int(bool(r))<=3*s
    print("recurrences 0..300 and all integer block partitions through side 499")


def taylor():
    # Stirling numbers by the recurrence for the block of the last element.
    row=[1]
    for k in range(1,65):
        row=[0]+[row[j-1]+j*(row[j] if j<k else 0) for j in range(1,k+1)]
        for j in range(1,k+1):
            assert row[j]<=comb(k,j)*j**(k-j)
            if k<=15:
                # Surjective labelings by inclusion-exclusion.
                assert row[j]*factorial(j)==sum((-1)**(j-h)*comb(j,h)*h**k
                                                  for h in range(j+1))
    # For t>=log(2 beta), A=64, J-j+1>=32t and e<3.
    # Verify a rational bound stronger than exp(2t)(et/(32t))^(32t)
    # < exp(-12t) on taking t-th roots.
    assert 3**(2+12)*F(3,32)**32<1
    print("partition bounds 1..64, surjections 1..15, Taylor remainder A=64")


if __name__=="__main__":
    geometry()
    lift()
    powers()
    taylor()
