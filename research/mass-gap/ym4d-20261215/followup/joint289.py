"""JS289. Exact finite assignment, covariance and adverse controls."""
from fractions import Fraction as Q
from itertools import product
from math import factorial


def exercise(m, r):
    # Cyclic translation model, ordinary counting measure.
    def L(x, y):
        return (1-r)/m + r*(x == y)
    rows = list(product(range(m), repeat=2))
    Z = 1+(m-1)*r*r
    mass = {a:L(*a)**2/Z for a in rows}
    assert sum(mass.values()) == 1
    b = (1+(m-1)*r**4)/Z**2
    for kind, target in enumerate((b, 1/Z**2, 1/Z**2)):
        shifts = [(j,j) for j in range(m)] if not kind else rows
        means = {}
        for x,y in rows:
            w = Q(0)
            for z,t in rows:
                a,h = (t,y) if kind == 2 else (y,t)
                direct = L(x,y)*L(z,t)
                for g,k in shifts:
                    alt = L(x,(a+g)%m)*L(z,(h+k)%m)
                    w += mass[z,t]*2*alt/(direct+alt)
            means[x,y] = w/len(shifts)
        assert sum(mass[a]*means[a] for a in rows) == target
        assert sum(mass[a]*means[a]**2 for a in rows)**2 <= 16*b**3
    assert b > 1/Z**2  # fresh independent shifts lose moving labels


for m in (2,3,4):
    for r in (Q(1,5),Q(3,4)):
        exercise(m,r)

def exp_upper(x):
    return (sum(x**j/factorial(j) for j in range(25)) +
            x**25/factorial(25)/(1-x/26))


assert exp_upper(Q(22,7)) < 24
assert Q(99,70)**2 > 2
assert exp_upper(Q(22,7)*Q(99,70)) < 88
a = Q(3,24)+Q(6,88)
assert a == Q(17,88) and 3-10*a+3*a*a < 27*Q(96,24*88)
b = Q(29,100)
assert 10*b+7*b*b/3 > 3 and 101*b/3 < 10
for z in (Q(1,4),Q(1,3),Q(1,2),Q(999,1000),Q(1)):
    assert (8*(1+z*z) >= 5*(1+z)**2) == (27*z*z <= 3)
    assert (27*z*z <= 3) == (z <= Q(1,3))
assert 3*Q(16,256**2)+3*Q(16,256) < Q(1,4)
print("JS289: three assignment laws, conditional moments, thresholds and controls pass")
