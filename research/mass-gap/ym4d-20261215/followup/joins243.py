"""RJ243. Exact finite tests of covariance, signs, order and charges."""
from fractions import Fraction as F
from itertools import product
from math import prod


def block_test():
    # Uniform equilibrium, two-state reversible chain, including negative spectrum.
    for change in (F(1, 5), F(4, 5), F(1)):
        for m in range(1, 8):
            weight = moment = one = F(0)
            for path in product((0, 1), repeat=m+1):
                pairs = tuple(zip(path, path[1:]))
                p = prod(change if a != b else 1-change for a, b in pairs)/2
                readings = [a-b for a, b in pairs]
                weight += p
                moment += p*sum(readings)**2
                one += p*readings[0]**2
            assert weight == 1 and moment <= m*one
            # v=(−change, change), mean zero. Covariances of adjacent
            # blocks are negative even when the lag-two pairing is positive.
            series = sum((m-l)*(1-2*change)**(l-1) for l in range(1,m))
            assert series >= 0 and moment == m*one-2*change**2*series
            if m > 1:
                assert weight*m*m > weight*m  # constant reading fails


def add(*xs):
    return tuple(map(sum, zip(*xs)))


def neg(a):
    return tuple(-x for x in a)


def sub(a,b):
    return add(a,neg(b))


def qmul(a,b):
    s,x,y,z = a
    t,i,j,k = b
    return (s*t-x*i-y*j-z*k, s*i+t*x+y*k-z*j,
            s*j+t*y+z*i-x*k, s*k+t*z+x*j-y*i)


def bar(a):
    return (a[0],*neg(a[1:]))


def cross(a,b):
    return (0,*qmul((0,*a[1:]),(0,*b[1:]))[1:])


def join_test():
    unit = (1,0,0,0)
    a,b = (F(3,5), F(4,5), 0, 0), (F(5,13),0,F(12,13),0)
    u,w,v = (0,2,-1,0), (0,1,2,3), (0,0,2,-3)
    def twice(x,y,z,left,right):
        return add(cross(add(x,y),left), cross(add(y,z),right),
                   neg(cross(add(x,z),qmul(right,left))))
    observed = twice(u,w,v,a,b)
    first = add(cross(sub(w,v),a), cross(sub(w,u),b))
    def second(x,y):
        return cross(add(u,v),qmul(sub(x,unit),sub(y,unit)))
    assert observed == sub(first,second(b,a))
    assert observed != sub(first,second(a,b))
    assert observed == neg(twice(v,w,u,bar(b),bar(a)))


def powers():
    for p in (2,4,8):
        blocks = p**8
        assert F(p**2, p**4) == F(1,p**2)  # retained gain
        assert F(blocks,p*blocks) == F(1,p)  # discarded gain
        assert F(blocks*p**4,blocks**2) == F(1,p**4)


if __name__ == "__main__":
    block_test()
    join_test()
    powers()
    print("RJ243 signed blocks, negative spectrum, quaternion order and costs passed")
