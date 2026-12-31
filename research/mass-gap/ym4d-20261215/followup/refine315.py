"""RT315. Exact comparisons on the same complete row pairs as TT315."""
from fractions import Fraction as F
from itertools import product


def run(matrix):
    rows = range(len(matrix))
    labels = list(product(rows, repeat=2))
    ids = range(len(labels))
    norm = sum(matrix[i][j]**2 for i, j in labels)
    d = [F(matrix[i][j]**2, norm) for i, j in labels]
    w = [[F(matrix[i][l]*matrix[k][j], matrix[i][j]*matrix[k][l])
          for k, l in labels] for i, j in labels]

    def multiply(a, b):
        return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)] for row in a]

    q = [[F(x, norm) for x in row] for row in multiply(matrix, matrix)]
    powers = [q]
    while len(powers) < 5:
        powers.append(multiply(powers[-1], q))
    one, p, g, h, j10 = (sum(a[i][i] for i in rows) for a in powers)
    assert one == 1
    assert sum(d[i]*d[j]*w[i][j] for i,j in product(ids, repeat=2)) == p

    pairs = [[F(0)]*len(ids) for _ in ids]
    old = 0
    for i,j,k in product(ids, repeat=3):
        x,y,z = w[i][j], w[j][k], w[k][i]
        t = min(1,x)*min(1,y)*min(1,z)
        b = min(1,x*y,y*z,z*x)
        s = min(3*b,(x*y+y*z+z*x)/3)
        assert t <= b <= s <= 3
        old += d[i]*d[j]*d[k]*t
        pairs[i][j] += d[k]*s
    roots = [sum(d[j]*pairs[i][j] for j in ids) for i in ids]
    u = sum(d[i]*roots[i] for i in ids)
    assert old <= u <= g and g*g <= p*h
    assert sum(d[i]*roots[i]**2 for i in ids) <= 9*j10
    assert sum(d[i]*d[j]*pairs[i][j]**2 for i,j in product(ids, repeat=2)) <= 9*p*p
    # Direct cancellation check without expanding five row-pair indices.
    path = [sum(d[j]*w[i][j] for j in ids) for i in ids]
    path2 = [sum(d[j]*w[i][j]*path[j] for j in ids) for i in ids]
    assert sum(d[i]*path2[i]**2 for i in ids) == j10
    cycle = sum(d[i]*d[j]*sum(d[k]*w[i][k]*w[j][k] for k in ids)**2
                for i,j in product(ids, repeat=2))
    assert cycle == p*p
    return old*old/p**3, u*u/p**3, g*g/p**3


assert F(121,81)**2 < 3
old, new, moment = run([[11,9],[9,11]])
assert old < F(3,4) and new == moment > F(999,1000)
assert run([[1,1],[1,1]]) == (1,1,1)
assert run([[999,1],[1,999]])[1] < F(51,100)
assert run([[5,1,2],[1,4,1],[2,1,3]])[1] < 1

# Four-vertex path rule and a separation from all sixth-moment lower tests.
from itertools import permutations
from math import prod


def four(a,b):
    t=F(a-b,a+b)
    p=(1+t**4)/(1+t**2)**2
    sixth=(1+t**6)**2/(1+t**4)**3
    exact=(1+t**8)/(1+t**4)**2
    k=[[a,b],[b,a]]
    labels=list(product(range(2),repeat=2))
    w=[[F(k[i][l]*k[h][j],k[i][j]*k[h][l]) for h,l in labels] for i,j in labels]
    d=[F(k[i][j]**2,2*(a*a+b*b)) for i,j in labels]
    paths=list(permutations(range(4)))
    total=F(0)
    caps=(3,6,12,24,48,96,192,384,768,1536,3072)
    score={c:F(0) for c in caps}
    for pins in product(range(4),repeat=4):
        prob=prod(d[i] for i in pins)
        minimum=1
        avg=F(0)
        for perm in paths:
            z=F(1)
            for i,j in zip(perm,perm[1:]):
                z*=w[pins[i]][pins[j]]
                minimum=min(minimum,z)
            avg+=z
        avg/=len(paths)
        total+=prob*avg
        for c in caps:
            score[c]+=prob*min(avg,c*minimum)
    assert total==exact*p*p
    return sixth,exact,{c:q/(p*p) for c,q in score.items()}


g,h,scores=four(15,4)
assert g < F(79,100) < F(793,1000) < scores[48] <= h
assert scores[24] < F(79,100)
assert scores[1536] == h

for r in (3, 4):
    theta = F(3,4)
    loss = -4*(r-1)*theta+(3*r-4)*theta**2
    assert loss == {3:F(-51,16), 4:F(-9,2)}[r] and loss < -r

print("RT315 exact checks passed")
