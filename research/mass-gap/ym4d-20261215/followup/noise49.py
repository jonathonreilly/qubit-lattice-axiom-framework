"""NE49. Rational terminal normalization, determinant and deletion checks."""
from fractions import Fraction as F
from itertools import product
from math import prod


def terminal(t, s):
    # w is a fair terminal bit, X,X' conditionally iid with mean t*w.
    # Then the normalized two-point transition has eigenvalue t^2.
    signs = (-1, 1)
    r = t*t
    H = 1 + r**(2*s+1)
    d = (1+r**(2*s))/H
    vals = [F(0) for _ in range(5)]
    mid = {}
    for w,x,y,z in product(signs, repeat=4):
        q = (1+t*w*x)*(1+t*w*y)/8
        a,b,g = 1+r**s*x*z, 1+r**s*y*z, 1+t*w*r**s*z
        L,D = 1+r**(2*s)*x*y, 1+r**(2*s+1)
        wt = q*a*b/(2*H)
        vals = [v+wt*u for v,u in zip(vals,(1,a/g,b/g,D/L,g*g/a/b))]
        mid[x,y,w,z] = wt
        assert (a/g)*(b/g)*(D/L) == (a*b/L)/(g*g/D)
    assert vals == [1,d,d,1,1]
    for x,y,w in product(signs,repeat=3):
        total = sum(mid[x,y,w,z] for z in signs)
        for z in signs:
            assert mid[x,y,w,z]/total == (1+r**s*x*z)*(1+r**s*y*z)/(2*(1+r**(2*s)*x*y))
    print('terminal', t, s, 'normalizers', *vals)


def det(a):
    return a[0][0]*a[1][1] - a[0][1]*a[1][0]


def matrix(x,y):
    # Eigenvectors (1,±1) with eigenvalues x and y.
    return [[(x+y)/2, (x-y)/2],[(x-y)/2,(x+y)/2]]


def checkdet(p):
    x, y = F(1,3*p), F(1,7*p)
    # Integrate the squared moment formula in ambient coordinates,
    # det(I+D)^(-p) / det(p(I+D)^(-1) - (p-1)I).
    a = matrix(1+x,1+y)
    inv = [[a[1-i][1-j]*(-1)**(i+j)/det(a) for j in range(2)] for i in range(2)]
    stiffness = [[p*inv[i][j]-(p-1)*(i==j) for j in range(2)] for i in range(2)]
    v = det(a)**(-p)/det(stiffness)
    exact = prod((1+z)**(1-p)/(1-(p-1)*z) for z in (x,y))
    assert v == exact > 1
    assert det(matrix(1-F(p-1,p-1),F(1))) == 0
    print('determinant', p, 'moment squared between', int(1000*v), 'and', int(1000*v)+1, 'per mille')


def mask(n):
    selected = set()
    for i,j,k in product(range(0,n,2), range(0,n,2), range(n)):
        links = {(i,j,k,0),(i,j,k,1),(i,j+1,k,0),(i+1,j,k,1)}
        assert selected.isdisjoint(links)
        selected.update(links)
    assert len(selected) == n**3
    print('side',n,'disjoint plaquettes',len(selected)//4)


if __name__ == '__main__':
    for t,s in [(F(1,2),1),(F(2,3),2),(F(99,100),5)]:
        terminal(t,s)
    for p in (2,7,32):
        checkdet(p)
    for n in (4,6,8,32):
        mask(n)
    # Lone sign. Choose exp(2 beta) to be integral.
    for b in (10**2,10**5,10**9):
        r = F(b-1,b+1)
        assert (1+r)/(1-r)==b
        print('one missing sign, variance inflation', b)
