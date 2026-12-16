"""Exact finite check of compressed projection words, not a physics proof."""
from fractions import Fraction as F
from itertools import product


def mv(a, v):
    return [sum(x*y for x,y in zip(row,v)) for row in a]


states=list(product(range(2), repeat=2))
rho=F(31,32)
P=[[ (1+rho)/2,(1-rho)/2],[(1-rho)/2,(1+rho)/2]]
J=[P[x][y]/2 for x,y in states]
A=[[P[x][w] if x==z else F(0) for z,w in states] for x,y in states]
B=[[P[y][z] if y==w else F(0) for z,w in states] for x,y in states]
f=[F((-1)**x) for x,y in states]
for j in range(1,5):
    weighted=F(0)
    for chosen in product([0,1],repeat=2*j):
        word=[i%2 for i,use in enumerate(chosen) if use]
        # Count distinct B groups after deleting identities.
        ell=sum(u==1 and (i==0 or word[i-1]!=1) for i,u in enumerate(word))
        assert ell<=j
        v=f
        for u in reversed(word):
            v=mv([A,B][u],v)
        val=sum(x*y*z for x,y,z in zip(J,f,v))
        assert val==rho**(2*ell)
        assert val>=rho**(2*j)
        weighted+=2**sum(chosen)*val
    assert weighted>=9**j*rho**(2*j)
    assert weighted>=9**j*(1-j*(1-rho*rho))
print("AS23 compressed resample/retain words and slow-vector weighted history lower bound passed.")
