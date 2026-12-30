"""FD288. Exact checks of the minor, its constants and the controls."""
from fractions import Fraction as Q
from itertools import combinations, permutations
from math import comb, factorial, prod

r = 5
perms = list(permutations(range(r)))
sgn = [(-1)**sum(p[i] > p[j] for i,j in combinations(range(r),2)) for p in perms]


def weights(A):
    v = [prod(A[i][p[i]] for i in range(r)) for p in perms]
    return sum(a*b for a,b in zip(v,sgn)), sum(a*a for a in v), sum(v)


def moment(Y):
    return factorial(r)*sum(prod(y) for y in combinations(Y,r))/sum(Y)**r


def direct():
    # Four blocks of ranks 2, 2, 1 and 1. Repeated rows or columns have zero score.
    K = [[0]*6 for _ in range(6)]
    for i,j in [(0,1),(2,3)]:
        K[i][i] = K[j][j] = 3
        K[i][j] = K[j][i] = 1
    K[4][4],K[5][5] = 4,2
    F = sum(x*x for row in K for x in row)
    total = damaged = Q(0)
    for rows in combinations(range(6),5):
        for cols in combinations(range(6),5):
            det, per2, per = weights([[K[i][j] for j in cols] for i in rows])
            if not per2:
                assert det == 0
                continue
            # Sum the direct law over terminal orderings and restore source orderings.
            mass = Q(factorial(r)*per2,F**5)
            total += mass*Q(det**2,per2)
            damaged += mass*Q(det**2,per**2)
    assert total == moment([Q(16),4,16,4,16,4])
    assert damaged < total
    A = [[int(i==j or (i<3 and j==(i+1)%3)) for j in range(5)] for i in range(5)]
    det,per2,_ = weights(A)
    assert Q(det**2,per2) == 2


def constants():
    z = Q(16,25)
    cap = Q(5,4)
    target = 120*z*(1+z)/(4+z)**5
    assert moment([1]*4 + [z]) == target/(1+z)
    assert moment([1]*5 + [Q(1,4)]) == 270/(4+cap)**5 > target
    assert 1/(1+cap) > Q(3,4)**3
    assert (4+cap)/6 == Q(7,8)
    a = Q(7,8)**3
    assert cap*a/(sum(Q(3,4)**j for j in range(4))-a) < Q(1,2)
    assert z+z*z < z*z/2+z+Q(1,4)
    assert min(4+4*v-3*v*v for v in [z,cap]) > 0
    assert Q(11,4)-3*cap**2/2 > 0
    assert moment([1]*4+[Q(1,16)]*4) < target < Q(120*comb(8,5),8**5)
    h = Q(1,10**6)
    assert abs(moment([1]*4+[h]*4)/h-Q(15,32)) < 10*h
    # Per conditional product, normalized probability, and final squared score.
    assert sum(Q(comb(5,i),1000**i) for i in range(1,6)) < Q(6,1000)
    ratio = Q(1006,994)
    assert ratio - 1 < Q(2,100)
    assert ratio**2 - 1 < Q(4,100)
    assert (1+Q(2,49))**2 * Q(104,100) - 1 < Q(1,4)
    assert 120*Q(51,100)**2/1000 + Q(120,2000) < Q(1,10)
    assert 120*Q(111,100)**2 < 200
    assert Q(8*200,10**5) < Q(1,10)
    print("Wilson sufficient threshold",target)


if __name__ == "__main__":
    direct()
    constants()
    print("FD288 determinant, four blocks, tail, sampling constants and controls passed")
