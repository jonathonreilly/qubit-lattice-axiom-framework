"""LE44 finite analytic controls. No Wilson sampling."""
from fractions import Fraction as Q
from math import factorial, exp, prod


def reflected_current(p, j):
    square = sum(v*v for v in p)
    along = sum(v*w for v,w in zip(p,j))
    # j_0 = -i p.j/|p| by current conservation
    time = Q(along**2, square)
    spatial = sum(v*v for v in j)
    transverse = [Q(w)-Q(along*v,square) for v,w in zip(p,j)]
    assert spatial-time == sum(v*v for v in transverse)
    assert spatial+time != sum(v*v for v in transverse)
    return spatial-time


assert reflected_current([1,2,2],[2,4,4]) == 0
assert reflected_current([1,2,2],[2,3,5]) > 0
print("reflected current projection and opposite sign checked")


def simplex(d):
    # Radial measure u du and a monomial wave prod u_i**d_i.
    exponent = sum(2*v+2 for v in d)
    coefficient = Q(prod(factorial(2*v+1) for v in d),factorial(exponent))
    assert coefficient*factorial(exponent) == prod(factorial(2*v+1) for v in d)
    return exponent, coefficient


for ds, expected in [((1,1),8), ((1,1,1),12), ((4,4),20), ((4,11),34)]:
    a, c = simplex(ds)
    assert a == expected and a >= 4*len(ds)
    print("degrees", *ds, "power", a, "simplex coefficient", c)

# A tiny degree-two contribution dominates a higher order tail.
def return_value(T):
    return 1.e-24*(1+T)**(-8)+(1+T)**(-20)


assert return_value(1) < 1.01/2**20
assert return_value(10000) > 1.e20*10001**(-20)
assert return_value(10001)/return_value(10000) > .999
assert exp(-1) < .4
assert 1-2**8*exp(-10) > .98
print("late ratio %.8f and spectral isolation cost" % (return_value(10001)/return_value(10000)))
