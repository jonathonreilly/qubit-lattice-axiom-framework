"""SE97a. Exact finite algebra. Standard library, ANSI text output."""
from fractions import Fraction as Q
from itertools import product
from math import factorial as fac, comb, prod

assert __debug__


def multiply(u, v):
    a, b, c, d = u
    w, x, y, z = v
    return (a*w-b*x-c*y-d*z, a*x+b*w+c*z-d*y,
            a*y+c*w+d*x-b*z, a*z+d*w+b*y-c*x)


def conj(u):
    return (u[0], -u[1], -u[2], -u[3])


def mark(x):
    return multiply(multiply(x[0], x[1]),
                    multiply(conj(x[2]), conj(x[3])))[0]


basis = [tuple(int(i == j) for i in range(4)) for j in range(4)]
p = {idx: mark([basis[i] for i in idx]) for idx in product(range(4), repeat=4)}
norm2 = sum(a*a for a in p.values())


def evaluate(x):
    return sum(c * prod(u[i] for u, i in zip(x, idx)) for idx, c in p.items())


def dot(x, y):
    return sum(sum(a*b for a, b in zip(u, v)) for u, v in zip(x, y))


a = (Q(1, 2),) * 4
tests = [[basis[0]]*4, [basis[1]]+[basis[0]]*3,
         [a, basis[1], basis[3], a], [a, basis[2], a, basis[3]]]
assert all(evaluate(x) == mark(x) for x in tests)
assert any(mark(x) != multiply(multiply(x[0], x[1]),
                               multiply(x[2], conj(x[3])))[0] for x in tests)
# Direct creation-vector levels and the exponential times a degree-four
# polynomial are compared coefficient by coefficient, with no tail fit.
j = 4
poly = [fac(j)*Q(comb(j, r), fac(r)) for r in range(j+1)]
for m in range(28):
    lhs = norm2 * Q(fac(m+j), fac(m)**2)
    rhs = norm2 * sum(poly[r] / fac(m-r) for r in range(min(j, m)+1))
    assert lhs == rhs
assert poly[2] != comb(4, 2)
x, y = tests[:2]
z = dot(x, y)
fx, fy = evaluate(x), evaluate(y)
psi2 = norm2*sum(c*z**r for r, c in enumerate(poly))
vxy = fx*fy-fx*fx-fy*fy+psi2
t = Q(1, 11)
# Gram divided by exp(z), via all four inner products.
def gram(left, right):
    return ((1+left*fx)*(1+right*fy) - right*(1+left*fx)*fx
            - left*(1+right*fy)*fy + left*right*psi2)


mixed = (gram(t, 0)-gram(-t, 0))/(2*t)
linear = (gram(t, t)-gram(-t, -t))/(2*t)
quadratic = (gram(t, t)+gram(-t, -t)-2*gram(0, 0))/(2*t*t)
assert mixed == fx-fy and gram(t, 0) != gram(0, t)
assert linear == 0 and quadratic == vxy
assert (1+t*fx)*(1+t*fy) != gram(t, t)
print("plaquette tensor squared norm", norm2, "mixed slope", mixed,
      "paired linear term", linear, "paired quadratic term", quadratic)

# Exact probabilities on two squares sharing the target e. Witnesses
# are the two length-three paths. The isolated case has one path
# and no incident extra edge of the other path.
def probabilities(q):
    isolated = exceptional = total = 0
    for bits in product((0, 1), repeat=6):
        w = q**sum(bits) * (1-q)**(6-sum(bits))
        total += w
        for path, other in [(bits[:3], bits[3:]), (bits[3:], bits[:3])]:
            if all(path):
                if other[0] or other[2]:
                    exceptional += w
                else:
                    isolated += w
                break
    assert total == 1
    assert isolated == 2*q**3*(1-q)**2
    assert isolated + exceptional == 1-(1-q**3)**2
    assert exceptional <= 4*q**4
    assert isolated + exceptional != 2*q**3
    return isolated, exceptional


for q in [Q(1, 64), Q(1, 12), Q(1, 2)]:
    print("two squares reveal", q, "isolated, exceptional",
          *(str(v) for v in probabilities(q)))

# T and the remote label R are independent bits, but including
# E=T xor R makes T determined by R,E and unbiased given E.
records = [(u, v, u ^ v) for u, v in product(range(2), repeat=2)]
assert len({(u, v) for u, v, w in records}) == 4
assert len({(u, w) for u, v, w in records}) == 4
assert len({(v, w) for u, v, w in records}) == len(records)
print("hidden parity: local gain 0 bits, full gain 1 bit")

