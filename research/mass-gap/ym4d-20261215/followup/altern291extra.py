"""AV291 §5 finite identities only. No Wilson sampling."""
from fractions import Fraction as F
from itertools import product


def mul(a,b):
    w,x,y,z = a
    i,j,k,l = b
    return (w*i-x*j-y*k-z*l,w*j+x*i+y*l-z*k,
            w*k-x*l+y*i+z*j,w*l+x*k-y*j+z*i)


def inv(a):
    return (a[0],-a[1],-a[2],-a[3])


def geometry(d):
    c = set(product(range(1,d+1), repeat=3))
    cut = set()
    for p in product(range(d+2), repeat=3):
        for j in range(3):
            q = tuple(x+int(i==j) for i,x in enumerate(p))
            if (p in c) != (q in c):
                cut.add((p,q))
    assert len(cut) == 6*d*d
    face = [(p,q) for p,q in cut if p[0]==d and q[0]==d+1]
    assert len(face)==d*d
    units = [tuple(int(i==j) for i in range(4)) for j in range(4)]
    def gauge(p):
        i,j,k = p
        return units[(i*j+k*k+2*i+3*k)%4]
    def link(p,q):
        return mul(gauge(p),inv(gauge(q)))
    count = wrong = 0
    for p,q in face:
        for u,v in face:
            if sum(abs(x-y) for x,y in zip(p,u)) != 1:
                continue
            assert (p,u) not in cut and (u,p) not in cut
            assert (q,v) not in cut and (v,q) not in cut
            x,y,a,b = link(p,q),link(u,v),link(p,u),link(q,v)
            assert x == mul(mul(a,y),inv(b))
            wrong += x != mul(mul(a,y),b)
            count += 1
    assert count == 4*d*(d-1) and wrong
    # h sufficiently small: 2h sqrt(n)<=1/20, exp(1/20)<=20/19.
    # For general d choose 2h sqrt(n)<=1/(5d).
    assert F(d,2)*F(1,5*d-1) < F(1,4)
    lower = (F(d*d-1,2)*F(99,100)-F(1,16))/4-F(2,3)
    assert lower>1
    print('cut, face, orientation and spectral margin',d,lower)


def erased():
    laws = [[F(t,10) for t in p] for p in [(4,1,3,2),(1,3,2,4)]]
    weights = [F(1,3),F(2,3)]
    Q = {(i,j):sum(p*law[i]*law[j] for p,law in zip(weights,laws))
         for i in range(4) for j in range(4)}
    for r in [F(1,1000), F(1,3), F(4,5)]:
        W = {(i,j):r**abs(i-j) for i,j in Q}
        denom = sum(Q[k]*W[k] for k in Q)
        assert denom>=F(1,4)
        for m in range(1,16):
            B = [(i,j) for i,j in Q if m & (1<<i)]
            q = sum(Q[k] for k in B)
            joint = sum(Q[k]*W[k] for k in B)
            assert joint>=q*q/4
            assert (q/denom)**2<=16*joint/denom
        if r==F(1,1000):
            B = [k for k in Q if k[0]!=k[1]]
            assert sum(Q[k]*W[k] for k in B)<sum(Q[k] for k in B)**2/4
    print('iid insertion, erased posterior comparison, two-row failure')


def doubling():
    for sides in [(4,4,4,8),(8,8,8,4),(16,8,4,4)]:
        doubles = 1
        for j,n in enumerate(sides):
            occupied = [int(j>=2)]
            width = 1 if j<2 else 2
            while width<n:
                images = [2*width-q-int(j<2) for q in occupied]
                occupied += images
                width *= 2
                doubles *= 2
            assert len(occupied)==len(set(occupied))==(n if j<2 else n//2)
        assert doubles==sides[0]*sides[1]*sides[2]*sides[3]//4
    print('vertex-plane dyadic replication')


if __name__=='__main__':
    for d in [4,5,8]:
        geometry(d)
    erased()
    doubling()
