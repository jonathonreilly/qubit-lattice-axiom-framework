"""Finite tests for the harmonic exchange refinement. Python standard library."""
from fractions import Fraction as Q
from math import acosh, ceil, cos, exp, pi, sin, sqrt


def dot(a, b):
    return sum(x*y for x,y in zip(a,b))


def sub(a,b):
    return tuple(x-y for x,y in zip(a,b))


def mul(a,b):
    w,x,y,z = a
    i,j,k,l = b
    return (w*i-x*j-y*k-z*l, w*j+x*i+y*l-z*k,
            w*k-x*l+y*i+z*j, w*l+x*k-y*j+z*i)


def bar(q):
    return (q[0],-q[1],-q[2],-q[3])


def ward():
    # At one vertex, on all six bonds, the exponent is a linear form in q.
    # Pair q with its orthogonal reflection about this form's axis.
    basis = [tuple(Q(i==j) for j in range(4)) for i in range(4)]
    one = basis[0]
    def spin(t,i):
        a = Q(t)
        return ((1-a*a)/(1+a*a),)+tuple(2*a/(1+a*a)*(j==i) for j in range(3))
    x = [spin(Q(j-1,6), (j+1)%3) for j in range(6)]
    y = [spin(Q(2-j,5), j%3) for j in range(6)]
    def move(q):
        return [mul(q,v) if j%2 else mul(v,bar(q)) for j,v in enumerate(y)]
    def score(q):
        return sum(dot(u,v) for u,v in zip(x,move(q)))
    a = tuple(score(e) for e in basis)
    assert dot(a,a)>0
    failed = 0
    for q in basis+[spin(Q(2,5),1)]:
        reflected = tuple(2*dot(a,q)*z/dot(a,a)-v for z,v in zip(a,q))
        assert dot(reflected,reflected)==1 and score(q)==score(reflected)
        for g in basis[1:]:
            exact = surrogate = 0
            for point in (q,reflected):
                for j,(u,v,t) in enumerate(zip(x,move(point),move(mul(g,point)))):
                    lin = g if j%2 else bar(g)
                    assert dot(v,t)==0
                    b = sub(u,v)
                    exact += dot(b,t)
                    surrogate += dot(b,lin)
                    assert dot(b,sub(t,lin))**2 <= dot(b,b)*dot(sub(v,one),sub(v,one))
            assert exact==0
            failed += surrogate!=0
    assert failed


def frequencies():
    # Evaluate the harmonic multiplier by the interior recurrence.
    for k in [4,16,64,256]:
        r=ceil(sqrt(k))
        for s in [7,2*k,20*k,1000*k]:
            for n in [1,2,s//2]:
                p=2*pi*n/s
                z=2*abs(sin(p/2))
                m=sum(complex(cos(j*p),sin(j*p)) for j in range(r))/r
                a=max(0.,1-abs(m)**2)
                assert a<=min(1.,r*r*z*z)+1.e-14
                assert a/z<=r+1.e-9
                if s==1000*k and n==1:
                    assert 1/z>100*r
                u,v = 0.,1.
                for _ in range(k-1):
                    u,v = v,(2+z*z)*v-u
                assert a/v<=16*r*r/k**3
                if s==1000*k and k>=64 and n==1:
                    assert 1/v>16*r*r/k**3


if __name__=="__main__":
    ward()
    frequencies()
    print("Paired star identity and spatial averaging tests passed, including deletions")


def suffix():
    # At all dyadic scales convert the suffix back to a single triple
    # of runs. Delaying the sorting forces unbounded swaps in a scale.
    def canon(u,v):
        return [(i,b-a) for i,(a,b) in enumerate(zip(u,v)) if b!=a]
    def sort(w):
        runs = list(w)
        swaps = []
        for j in range(1,len(runs)):
            while j>0 and runs[j][0]<runs[j-1][0]:
                swaps.append(max(abs(runs[j][1]),abs(runs[j-1][1])))
                runs[j],runs[j-1] = runs[j-1],runs[j]
                j-=1
        return [(i,sum(x for a,x in runs if a==i)) for i in range(3)
                if sum(x for a,x in runs if a==i)],swaps
    worst_delayed = 0
    for depth in range(1,15):
        for x,q in [((2**depth-1,)*3,(0,0,0)),
                    ((-73,91,38),(5,13,14)),((42,310,-719),(0,1,2))]:
            v=x
            runs=[]
            raw=[]
            price=0
            for j in range(depth):
                h=2**(j+1)
                u=tuple(b+h*((a-b)//h) for a,b in zip(x,q))
                new=canon(u,v)
                raw=new+raw
                runs,swaps=sort(new+runs)
                assert runs==canon(u,x)
                assert len(swaps)<=3 and all(0<b<=h for b in swaps)
                price+=sum(sqrt(b) for b in swaps)
                v=u
            assert price<=11*sqrt(2**depth)
            others,swaps=sort(raw)
            assert others==runs
            worst_delayed=max(worst_delayed,len(swaps)/depth)
    assert worst_delayed>10


if __name__=="__main__":
    suffix()
    print("Local suffix sorting passed. Delaying all merges breaks the bounded swap count")


def correction():
    # One-dimensional test along a lattice axis. Evaluate both a
    # longitudinal and a transverse mode. Use the exact interior
    # recurrence to avoid relying on the sinh representation.
    for k in (8,16,32,64,128):
        n=16*k
        stiff=0
        for d in (0,1,2,3,4,8,16,k,2*k,4*k,8*k):
            p=2*pi*d/n
            z=2*sin(p/2)
            avg=abs(sum(complex(cos(i*p),sin(i*p)) for i in range(k))/k)
            multiplier=avg*avg
            if z<=1/k:
                assert avg>.9
            if z:
                assert abs((1-multiplier)/z)<=k
            # At fixed longitudinal frequency and half time,
            # omitting subtraction of the gradient leaves order 1.
            if d==8*k:
                assert multiplier<1.e-24
                stiff=1-(k//2)/k
            u,v=0.,1.
            for _ in range(k-1):
                u,v=v,(2+z*z)*v-u
            if 2*k==d:
                assert 1/v<1/k
        assert stiff==.5


if __name__=="__main__":
    correction()
    print("Frequency tests passed. An uncorrected longitudinal mode survives at half time")
