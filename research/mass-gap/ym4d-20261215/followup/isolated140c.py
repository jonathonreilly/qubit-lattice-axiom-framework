"""IS140 exact arithmetic and finite controls. Assertions required."""
from fractions import Fraction as F
from math import factorial
from itertools import product

assert __debug__


def c(x,k):
    return sum((-1)**j * x**(2*j)/factorial(2*j) for j in range(k))


def s(x,k):
    return sum((-1)**j * x**(2*j+1)/factorial(2*j+1) for j in range(k))


# The rational bounds on pi lie outside the Machin interval of NG140.
lo, hi = F(333,106), F(355,113)
assert 2+15*(1-c(lo/10,7)) > F('2.73')
assert 1+16*(1-c(lo/8,7)) > F('2.2')
assert F('.38') < s(lo/8,6) < s(hi/8,7) < F('.39')
assert 1-(F('2.3')-1-20*(1-c(lo/10,7)))**2 > F('.89')
lower = F('2.2')+(F('.38')-F('.39')**2/2)*F('.89')-F('.39')*F('.4')
assert lower > F('2.3')
assert lower-4*(1-c(hi/8,6)) < F('2.3')  # omitting one cube loses the test
assert 4*F('2.73')/F('2.226') > F('4.90')
assert F(4)*F('2.3')/F('2.226') > F('4.13')
assert 5*F(4,3) > 4+1  # log(4)>4/3, enough for the coupling union
# The angular comparison has uniformly bounded cost under beta*delta <=1.
for beta in (2,5,17,137):
    for w in (F(1,beta),F(1,2*beta),F(1,101*beta)):
        assert 6*beta*(w+F(1,beta)) <= 12
        assert c(F(1,beta),2)**2 >= F(3,4)
    # A fixed angular window cannot use that same bound as beta grows.
    if beta>10:
        assert 6*beta*(F(1,10)+F(1,beta)) > 12


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def mul(a,b):
    return tuple(tuple(dot(row,col) for col in zip(*b)) for row in a)


def trace(a):
    return a[0][0]+a[1][1]


def power(a,n):
    out = ((1,0),(0,1))
    for _ in range(n):
        out = mul(out,a)
    return out


# Rank-one Wilson-control analogue, with a forbidden rare state.
# Raw error is order sqrt(p) in operator norm, while the high
# eigenvalue and padded form have error of order p.
for t in (F(1,8),F(1,128)):
    u,v = (1-t*t)/(1+t*t), 2*t/(1+t*t)
    p = v*v
    K = ((u*u,u*v),(u*v,v*v))
    H = ((u*u,F(0)),(F(0),F(0)))
    B = ((F(0),u*v),(u*v,p))
    assert mul(K,K) == K
    padded = mul(K,mul(B,K))
    assert trace(padded) == 2*p-p*p
    assert trace(K)-trace(H) == p
    assert trace(mul(B,B)) == 2*p-p*p
    assert trace(mul(B,B)) > (2*p)**2
    for n in (2,3,5,11):
        # Sum the cyclic product over all complete paths.
        def weight(path):
            w = F(1)
            for j in range(n):
                w *= K[path[j-1]][path[j]]
            return w
        mass = sum(weight(x) for x in product((0,1),repeat=n) if not any(x))
        assert trace(power(H,n))/trace(power(K,n)) == mass == (1-p)**n
        assert mass >= 1-n*p

print('IS140: cube derivative, tail powers, angular budget, trace and padding controls passed')
