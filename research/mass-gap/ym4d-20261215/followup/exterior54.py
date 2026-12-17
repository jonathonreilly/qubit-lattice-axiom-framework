"""QR54. Finite algebra tests, not continuum evidence."""
from fractions import Fraction as Q
from itertools import product
from math import prod

# Four binary edges and one full face. V is constant plus first degree.
points = list(product((-1, 1), repeat=4))
face = {x: Q(2)**prod(x) for x in points}
haar = dict.fromkeys(points, Q(1))
cross = {(x,y): Q(2)**sum(a*b for a,b in zip(x,y))
         for x in points for y in points}
def f(x):
    return prod(x[1:])

def kernel(weight):
    # In each weight, 1 and the four signs are mutually orthogonal.
    norm = sum(weight.values())
    def rows(x):
        return (1,)+x
    for i in range(5):
        for j in range(5):
            assert sum(rows(x)[i]*rows(x)[j]*weight[x]
                       for x in points) == norm*(i == j)
    return {(x,y): sum(weight[z]*cross[z,y]*f(z)*
                       (1+sum(a*b for a,b in zip(x,z))) for z in points)/norm
            for x in points for y in points}

def integrate(k=None, skew=True, extra=False):
    s = 0
    for x,y in cross:
        mark = (f(x)-f(y))*cross[x,y] if k is None else (
            k[x,y] - (k[y,x] if skew else 0))
        w = Q(2)**(x[0]+y[1]+(x[1]+x[2] if extra else 0))
        s += w*face[x]*face[y]*mark
    return s / len(points)**2

a, b = kernel(face), kernel(haar)
true = integrate()
wrong = integrate(b)
one = integrate(a, False)
assert true != 0 and true == integrate(a)
assert true != wrong and one != true
delta = integrate(extra=True) - integrate(a, extra=True)
assert delta != 0
print("true and corrected", true, "wrong weight", wrong, "one end", one)
print("higher modes left over", delta)

# Two-state stationary Markov bridge. All assertions use rationals.
count = 0
for R in [1, 2, 5, 40, 100]:
    for r in [Q(1, 10), Q(2, 3), Q(99, 100), 1-Q(1, 10**10)]:
        d = 1-r**(4*R)
        alpha = r**R/(1+r**(2*R))
        l = (r**(R+1)-r**(3*R-1))/d
        h = (r**(R-1)-r**(3*R+1))/d
        bound = 2*(1-r)*r**(R-1)/d
        assert max(abs(alpha-l), abs(alpha-h)) <= bound <= Q(2,R)
        for x,y in product([-1,1], repeat=2):
            bridge = (r**(R+1)*x+r**(R-1)*y)/(1+r**(2*R)*x*y)
            assert bridge == l*x+h*y
            count += 1
print("exact bridge checks", count)
