"""Exact two-site test of projecting the perturbation in invisible308.md.

Each raw site has two signs. No Wilson data or fit is used.
"""
from fractions import Fraction as F
from itertools import product

states = list(product((-1, 1), repeat=4))
n = len(states)
a, eps, rho = F(1, 5), F(1, 97), F(9, 10)


def source(x, y):
    return 1 + a*(x[0]*y[0]+x[2]*y[2])+eps*(x[1]*y[1]+x[3]*y[3])


def hidden(x):
    return x[1]*x[3]


def apply_q(matrix, site):
    return [[entry - sum(matrix[k][j] for k, z in enumerate(states)
                         if z[2*site:2*site+2] == x[2*site:2*site+2])/4
             for j, entry in enumerate(row)] for x, row in zip(states, matrix)]


def transpose(mat):
    return list(zip(*mat))


def multiply(left, right):
    return [[sum(a*b for a,b in zip(row,col)) for col in transpose(right)]
            for row in left]


def perturb(which):
    mat = [[rho*hidden(x)*source(x,y)*hidden(y)/n for y in states]
           for x in states]
    for site in which:
        mat = apply_q(mat, site)
        mat = transpose(apply_q(transpose(mat), site))
    return [list(row) for row in mat]


def invisible(mat):
    return all(apply_q(mat, site) == mat for site in (0, 1))


def trace(mat):
    return sum(mat[i][i] for i in range(n))


base = [[source(x,y)/n for y in states] for x in states]
diff = perturb([0,1])
new = [[x+y for x,y in zip(s,t)] for s,t in zip(base,diff)]
assert invisible(diff)
assert not invisible(perturb([0]))
assert not invisible(perturb([1]))
assert all(sum(row)==1 and min(row)>0 for row in new)
assert new == [list(row) for row in transpose(new)]
assert all(not any(row) for row in multiply(diff,base))

# Check the whole spectrum in the Walsh basis independently of projection.
for mask in range(n):
    v = [(-1)**sum(bit == -1 and bool(mask & (1 << i))
                   for i,bit in enumerate(x)) for x in states]
    for mat, planted in ((base,False),(new,True)):
        eig = {0:1, 1:a, 4:a, 2:eps, 8:eps}
        if planted:
            eig.update({10:rho, 11:rho*a, 14:rho*a})
        assert [sum(x*y for x,y in zip(row,v)) for row in mat] == [
            eig.get(mask,0)*z for z in v]

p, q = base, new
for t in range(2,6):
    p, q = multiply(p,base), multiply(q,new)
    error = trace(q)-(1+rho**t)*trace(p)
    assert error == -2*(rho*eps)**t
    print("period",t,"trace correction",error)
print("minimum transition",min(map(min,new)), "hidden eigenvalue",rho)
print("both omitted-site projection defects detected")
