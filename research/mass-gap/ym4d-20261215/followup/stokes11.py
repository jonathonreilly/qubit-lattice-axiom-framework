"""Finite diagnostics of the dyadic Stokes argument."""
from fractions import Fraction as Q
from itertools import product
from math import log

def inverse(word):
    return [-x for x in reversed(word)]

def reduce_word(word):
    out=[]
    for x in word:
        if out and out[-1]==-x:
            out.pop()
        else:
            out.append(x)
    return out

# Horizontal edges 1..6, vertical 7..12, row major.
def horizontal(x,y):
    return 1+x+2*y

def vertical(x,y):
    return 7+x+3*y

def child(x,y):
    path=[horizontal(j,0) for j in range(x)]+[vertical(x,j) for j in range(y)]
    face=[horizontal(x,y),vertical(x+1,y),-horizontal(x,y+1),-vertical(x,y)]
    return path+face+inverse(path)

A,B,C,D=[child(i,j) for j in range(2) for i in range(2)]
outer=[1,2,9,12,-6,-5,-10,-7]
assert reduce_word(B+D+A+C)==outer
assert reduce_word(A+B+C+D)!=outer
print("Child loop order and wrong-order control passed")

for j in range(1,50):
    s=2**j
    p=8+4*log(2*s)
    weight=p/(2*(p-2))
    assert abs((1-weight)/2+weight/p-1/4)<1.e-12
    ratio=s**(1+weight)*p**(weight/2)/(s**1.5*log(2*s)**.25)
    assert ratio<8
    assert sum(4**k*(s>>k)**3 for k in range(j))<=2*s**3
print("Interpolation and generation constants passed")

for m in [1,3,4,7,11]:
    for dx,dy in [(0,0),(1,2),(7,3),(8,8)]:
        B=32
        f={(x,y):Q(max(0,m-abs(x-dx-m)-abs(y-dy-m)),m**5)
           for x,y in product(range(B),repeat=2)}
        def means(s):
            return {(i,j):sum(f[x,y] for x in range(i,i+s)
                                          for y in range(j,j+s))/(s*s)
                    for i,j in product(range(0,B,s),repeat=2)}
        g=dict.fromkeys(f,Q(0))
        s=2**(m.bit_length()-1)
        parent={}
        while s:
            current=means(s)
            for (i,j),v in current.items():
                w=v-parent.get((i//(2*s)*(2*s),j//(2*s)*(2*s)),0)
                assert abs(w)<=Q(4*s,m**5)
                for x,y in product(range(i,i+s),range(j,j+s)):
                    g[x,y]+=w
            parent=current
            s//=2
        assert g==f
print("Exact reconstruction on displaced supports passed")
