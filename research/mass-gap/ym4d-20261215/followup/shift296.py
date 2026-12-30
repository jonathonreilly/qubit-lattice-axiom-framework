"""SG296 finite diagnostics. Python 3 standard library. No sampled Wilson law."""
from itertools import product
from math import sqrt, ceil, exp
from fractions import Fraction as Q
from collections import Counter


def ancestor(x, shift, j):
    m = 1 << j
    return tuple(a + m*((b-a)//m) for a,b in zip(shift,x))


def word(root,x,shift,J):
    a = root
    w = []
    for j in range(J,-1,-1):
        b = ancestor(x, shift, j)
        w.extend((i,t-u) for i,(u,t) in enumerate(zip(a,b)) if t!=u)
        a = b
    return w


def check_grid(J):
    L = 1 << J
    root = (-L, 0, -2*L)
    for axis in range(3):
        x = (-L//2-1, 2*L-1, -1)
        y = tuple(t+(i==axis) for i,t in enumerate(x))
        freq = Counter()
        for shift in product(range(L),repeat=3):
            tests = [ancestor(x,shift,j)==ancestor(y,shift,j)
                     for j in range(J+1)]
            assert tests == sorted(tests)
            k = next((k for k,t in enumerate(tests) if t), J+1)
            freq[k] += 1
            px,py = word(root,x,shift,J), word(root,y,shift,J)
            start = 0
            while start < min(len(px),len(py)) and px[start] == py[start]:
                start += 1
            loop = px[start:]+[(axis,1)]+[(i,-t) for i,t in py[start:][::-1]]
            assert len(loop)<=6*min(k,J+1)+1
            assert max(abs(t) for i,t in loop) <= (1<<k if k<=J else 5*L)
            assert all(sum(t for i,t in loop if i==j)==0 for j in range(3))
        assert freq[J+1] == L**2
        for k in range(1,J+1):
            assert freq[k] == L**3//(1<<k)
        # With independent shifts even equal vertices fail to meet at the top
        # with probability 1-L^-3, since all ancestors below are distinct.
        assert len({ancestor(x,q,J) for q in product(range(L),repeat=3)}) == L**3


def mul(x,y):
    a,b,c,d=x
    e,f,g,h=y
    return a*e-b*f-c*g-d*h,a*f+b*e+c*h-d*g,a*g-b*h+c*e+d*f,a*h+b*g-c*f+d*e


def norm(x):
    return sqrt(sum(a*a for a in x))


def direction(x):
    return tuple(a/norm(x) for a in x)


def dist(x,y):
    return norm([a-b for a,b in zip(x,y)])


def check_swaps():
    def link(v,i):
        a,b,c=v
        return direction((2.,a-2*b+i,b+c-3*i,2*c-a+i*i))
    def transport(w):
        v = [1,2,-1]
        z = (1,0,0,0)
        for i,t in w:
            for _ in range(abs(t)):
                v[i] -= t<0
                e = link(v,i)
                z = mul(z,e if t>0 else (e[0],-e[1],-e[2],-e[3]))
                v[i] += t>0
        return z
    w = [(2,-2),(1,3),(0,-3),(1,-3),(2,2),(0,3)]
    one = (1,0,0,0)
    price = 0
    first = dist(transport(w),one)
    assert first > .01
    while True:
        j = next((j for j in range(len(w)-1) if w[j][0]>w[j+1][0]),None)
        if j is None:
            break
        old = transport(w)
        prefix = w[:j]
        a,b = w[j:j+2]
        w[j:j+2] = [b,a]
        cost = dist(transport(prefix+[a,b]),transport(prefix+[b,a]))
        assert abs(cost-dist(old,transport(w)))<1e-12
        price += cost
    assert dist(transport(w),one)<1e-12 and first<=price+1e-12


def check_scales():
    for J in range(1,20):
        L=1<<J
        h=ceil(sqrt(16*L))
        assert h>=1 << (((16*L).bit_length()-1) >> 1)
        assert abs((exp(-1/h)**(-h/2))-sqrt(exp(1))) < 1e-12
        assert Q(1,2)**(-h) >= 2**J
        V=(128*L)**3
        N=3*V
        den = -Q(3,2)*(V-1)-Q(3,2)*N+Q(3,2)*N
        assert -Q(3,2)*V-den == -Q(3,2)
    assert Q(99,100)**2-Q(1,100)**2 == Q(98,100)
    # A sign with an exponentially small loss meets the finite-size scale.
    for s in (8,16,32):
        assert -s**3 < -s**2
        assert s*exp(-s**2) < .01


if __name__ == '__main__':
    for j in (1,2,3,4):
        check_grid(j)
    check_swaps()
    check_scales()
    print('SG296: nested shifts, noncommuting swaps, inverse band, Haar powers, slow sign')
