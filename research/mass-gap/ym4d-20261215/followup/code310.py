"""EC310. Exact finite checks. Run python3 code310.py."""
from fractions import Fraction as F
from itertools import product
from math import prod

def band(lam,b,M):
    P = [[F(1+lam,2),F(1-lam,2)],[F(1-lam,2),F(1+lam,2)]]
    prob = square = cross = motion = 0
    for path in product((0,1),repeat=b+1):
        w = prod(P[x][y] for x,y in zip(path,path[1:]))/2
        if sum(x!=y for x,y in zip(path,path[1:])) < b-1:
            continue
        f = lambda x: (1-2*x)*lam**M
        v,u = f(path[0]),f(path[-1])
        prob += w
        square += w*v*v
        cross += w*u*v
        motion += w*(u-v)**2
    assert square == cross+motion/2
    eta = (1+P[0][1])**b/F(2**(b-1))
    assert prob <= eta and abs(cross) <= eta*lam**(2*M)

for n in (2,5,9):
    for j in (1,9,19):
        band(F(j,20),n,7)
p = F(1,10**8)
a = 10**4
assert p*a*a == 1 > p
for x in range(-16,17):
    for y in range(-4,5):
        assert (x+y)**2 <= 2*x*x+32
for R in ([[8,3,1],[3,9,1],[1,1,1]], [[2,3,11],[2,8,7],[3,2,1]]):
    Z = sum(x*x for row in R for x in row)
    bad = 0
    for i,j,u,v in product(range(3),repeat=4):
        if 2 not in (i,j,u,v):
            continue
        x,y = R[i][u]*R[j][v],R[i][v]*R[j][u]
        assert 2*x*y <= x*x+y*y
        bad += x*y
    masses = [sum(x*x for x in R[2]),sum(row[2]**2 for row in R)]
    assert bad <= 2*sum(masses)*Z
print("EC310: reflection, tilted domination, rare erasure and pairing controls passed")
