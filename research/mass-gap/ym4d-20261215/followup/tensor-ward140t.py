"""RW140. Exact skew color trace and power/cell controls, no Wilson sampling."""
from fractions import Fraction as F
from itertools import product


def dot(v,w):
    return sum(a*b for a,b in zip(v,w))


def cross(v,w):
    return tuple(v[j]*w[k]-v[k]*w[j] for j,k in ((1,2),(2,0),(0,1)))


def mul(p,q):
    a,v = p[0], p[1:]
    b,w = q[0], q[1:]
    return (a*b-dot(v,w),)+(tuple(a*y+b*x+z for x,y,z in zip(v,w,cross(v,w))))


def star(p):
    return (p[0],)+tuple(-a for a in p[1:])


def ad(p,v):
    return mul(mul(p,(0,)+tuple(v)),star(p))[1:]


def add(v,w):
    return tuple(x+y for x,y in zip(v,w))


def axis_trace():
    ix = ((1,0,0),(0,1,0),(0,0,1))
    q = (F(3,5),0,0,F(4,5))
    b = (F(5,13),F(12,13),0,0)
    color = (1,3,-2)
    out = ad(mul(q,b),color)
    # Prefix q, varied second factor in the frame at its tail.
    for aligned in (True,False):
        tr = 0
        for e in ix:
            axis = ad(star(q),e) if aligned else e
            gen = (0,)+axis
            drot = mul(q,mul(gen,b))
            rot = mul(q,b)
            arg = (0,)+color
            d = add(mul(mul(drot,arg),star(rot)),mul(mul(rot,arg),star(drot)))[1:]
            assert d == tuple(2*t for t in cross(ad(q,axis),out))
            tr += dot(e,d)
        if aligned:
            assert tr==0
        else:
            assert tr!=0
    # Inverse occurrence requires the inverse in the prefix.
    for e in ix:
        u = mul(q,star(b))
        k = ad(star(u),e)
        d = mul(u,(0,)+tuple(-x for x in k))
        assert d == mul((0,)+tuple(-x for x in e),u)
        assert dot(e,cross(e,color))==0


def cells():
    def least(a,b):
        return 1 << (a^b).bit_length()
    for h in [4,8,16,32,64,128]:
        for distance in range(1,h+1):
            ms = sum((h if x+distance>=h else least(x,x+distance))**2
                     for x in range(h))
            assert ms <= 4*h*h*distance
        # Replacing an average with a uniform statement is false.
        if h>8:
            assert least(h//2-1,h//2)**2 > 4*h
        scales = [2**k for k in range(h.bit_length())]
        assert sum(F(h*r*r**3,r**6) for r in scales)<=2*h
        # First differences convolved in 4D have a squared logarithmic sum.
        assert sum(F(r**4,r**4) for r in scales)==len(scales)


def orders():
    # Check all powers at the lower endpoint, suppressing logs.
    for h in [4,16,64,256]:
        beta = h**5
        a2 = F(h**3,beta)
        target = F(h,beta)
        assert target==F(1,h**4)
        assert F(h**3,beta)*a2 <= target
        assert a2*a2*beta <= h
        assert F(h**6,beta**2)==target
        assert F(h**2,beta)>target   # failure without skew cancellation
        assert F(h**2,beta)*h**2 > F(1,h**2)
        assert h*target==F(1,h**3)
        # Exterior fourth moment: n / h <= sqrt(n) throughout the patch.
        assert all(F(n*n,h*h)<=n for n in [1,h,h*h])


if __name__=="__main__":
    for test in (axis_trace,cells,orders):
        test()
        print(test.__name__, "ok")
