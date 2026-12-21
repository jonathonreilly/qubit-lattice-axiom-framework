"""Exact finite diagnostics for TC145. No Monte Carlo or continuum estimate."""
from fractions import Fraction as F
from itertools import product
from math import comb


def mul(a, b):
    return tuple(tuple(sum(x*y for x,y in zip(row,col)) for col in zip(*b)) for row in a)


def transpose(a):
    return tuple(zip(*a))


def power(a, n):
    out = ((1,0),(0,1))
    for _ in range(n):
        out = mul(out,a)
    return out


def trace(a):
    return a[0][0]+a[1][1]


def moments():
    # A non-symmetric deleted piece. Rank-one successful letters can
    # be the four individual entries. X has eigenvalues 1 and 1/2.
    X=((F(3,4),F(1,4)),(F(1,4),F(3,4)))
    eps=F(1,128)
    Y=((X[0][0], X[0][1]*(1-eps)), X[1])
    G=mul(Y,transpose(Y))
    Z=lambda j:trace(power(X,4*j))
    M=lambda j:trace(power(G,2*j))/Z(1)**j
    assert M(2) != trace(power(Y,8))/Z(1)**2
    for j in range(1,16):
        assert (1-4*j*eps)*Z(j)/Z(1)**j<=M(j)<=Z(j)/Z(1)**j
        for l in range(1,min(4*j,4)+1):
            assert comb(4*j,l)*eps**l<=comb(4*j,l)*eps
    # A shared Bernoulli failure beats the invalid iid factorial bound.
    assert comb(8,2)*eps > comb(8,2)*eps**2
    for r in range(3,9):
        A=Z(1)*Z(2*r-1)/Z(r)**2
        ratio=M(2*r-1)/M(r)**2
        assert (1-4*r*eps)**2*ratio<=A<=ratio/(1-4*(2*r-1)*eps)


def tents_and_rounding():
    for r in range(3,70):
        v=2*r-1
        for x in range(1,v+1):
            total=sum(max(0,min(x-b,3*b-x)) for b in
                      (1<<j for j in range(v.bit_length())))
            assert min(x-1,v-x)<=3*total
    # Every breakpoint is integral, hence these cover the linear pieces.
    for B,s in product((4,8,12), range(40,70)):
        r=s//B
        v=(2*r-1)*B
        Z=lambda t:1+3*F(7,8)**t+29*F(9,10)**t
        A=Z(B)*Z(v)/Z(r*B)**2
        # Raise (2) to v-s to avoid fractional powers.
        shifted=(Z(B)/Z(s))**(v-s)*(Z(v)/Z(s))**(s-B)
        assert 1<=shifted<=A**(s-B)
        if s!=r*B:
            assert A<Z(B)*Z(2*s-B)/Z(s)**2
    # An expanding low state defeats a bare ratio bounded by one.
    T=(F(3),F(1))
    B,q=8,2
    assert (T[0]/T[1])**q>1
    for J in ((F(1,9),F(4,9)), (F(1,3),F(0))):
        assert sum(x**q*y for x,y in zip(T,J))**2 <= sum(
            x**B for x in T)*sum(y*y for y in J)


def score():
    R=((F(3,4),F(1,4)),(F(1,4),F(3,4)))
    for a,c in ((2,6),(4,12),(4,16),(8,24)):
        x,y=power(R,a//2),power(R,c//2)
        pairs=list(product(range(2), repeat=2))
        z=trace(power(R,a))*trace(power(R,c))
        expected=F(0)
        biased=F(0)
        for (i,j),(k,l) in product(pairs,repeat=2):
            U=x[i][j]*y[k][l]
            V=x[k][l]*y[i][j]
            expected+=U*U/z*2*U*V/(U*U+V*V)
            biased+=U*U/z*2*V*V/(U*U+V*V)
        assert expected==trace(power(R,(a+c)//2))**2/z
        assert expected!=biased


def controls():
    # A common static factor cancels. A common bit gives a full
    # rectangle despite zero off-diagonal cross traces.
    signs=list(product((-1,1),repeat=4))
    for x,y in product(range(4),repeat=2):
        assert sum(u[x]*u[y] for u in signs)==len(signs)*(x==y)
        assert sum((u[x]*u[y])**2 for u in signs)==len(signs)
    for g in (1,7,10**18):
        Z=lambda t:g*(1+F(1,2)**t)
        assert Z(1)*Z(7)/Z(4)**2==F(1+F(1,2))*(1+F(1,128))/(1+F(1,16))**2
    # Physical lattice L=2^n, period n. Energy log(2) and 4 log(2).
    for n in (3,5,8):
        L=2**n
        for rate in (1,4):
            Z=lambda t:1+F(1,2)**(rate*t)
            A=Z(n)*Z(2*L-n)/Z(L)**2
            if rate==1:
                assert (A-1)*L**3>F(L**2,2)
            else:
                assert (A-1)*L**3<F(1,L)
        Z=lambda t:1+2**(L*L-t)
        assert F(Z(n),Z(L))>2**(L-n-1)
        assert 1 < F(Z(n)*Z(2*L-n),Z(L)**2) < F(101,100)


if __name__=="__main__":
    moments()
    tents_and_rounding()
    score()
    controls()
    print("TC145 exact checks passed: cyclic powers, secant, tents, score, controls")
