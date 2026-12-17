"""Exact checks for NC45. These finite controls do not establish Wilson inputs."""
from fractions import Fraction as Q
from itertools import combinations, product


def shift(x, i, k):
    return x[:i] + (x[i]+k,) + x[i+1:]


def phi(x):
    return (1 + x[0]*x[1] + 3*x[2] - 2*x[3]) if max(map(abs, x)) <= 3 else 0


def grad(i, x):
    return phi(x)-phi(shift(x, i, -1))


def perturb(i, x):
    return int(i == 1 and x == (1, 2, 1, -1))


def field(i, x):
    return 99991 * grad(i, x) + perturb(i, x)


def curl(u, i, j, x):
    return u(j, x)-u(j, shift(x, i, -1))-u(i, x)+u(i, shift(x, j, -1))


def adj(u, a, b, x):
    # Compute the codifferential of the dual 3-form by directed incidences.
    value = 0
    for i in (a, b):
        omitted = a+b-i
        parity = i - int(omitted < i)
        value += (-1)**(omitted+parity) * (
            u(omitted, shift(x, i, -1))-u(omitted, x))
    return value


def ray(u, i, s, x):
    if s == 1:
        return -sum(u(i, shift(x, i, k)) for k in range(1, 12))
    return sum(u(i, shift(x, i, -k)) for k in range(12))


active = 0
for x in product(range(-2, 3), repeat=4):
    for i, j in combinations(range(4), 2):
        value = curl(perturb, i, j, x)
        assert adj(field, i, j, x) == (-1)**(i+j+1) * value
        active += int(value != 0)
    for i, s in product(range(4), (-1, 1)):
        assert ray(grad, i, s, x) == phi(x)
        z = shift(x, i, -1)
        assert ray(field, i, s, x)-ray(field, i, s, z) == field(i, x)
        for j in range(4):
            u = shift(x, j, -1)
            error = ray(field, i, s, x)-ray(field, i, s, u)-field(j, x)
            assert error == ray(perturb, i, s, x)-ray(perturb, i, s, u)-perturb(j, x)
assert active
print("adjoint and both ray signs exact, nonzero curl tests", active)

# A zero curl before cutting need not remain small after cutting.
def cut(i, x):
    return int(x[0] <= 0) * grad(i, x)


assert curl(grad, 0, 2, (1, 0, 0, 0)) == 0
assert curl(cut, 0, 2, (1, 0, 0, 0)) == -3
print("uncorrected cutoff creates curl of size 3 times gradient amplitude")

# All exponents affine. Test the two endpoints before using positive slack.
for d in (Q(0), Q(1, 100)):
    b = Q(5, 6)-d/4
    j = Q(11, 12)-b
    n = Q(13, 12)-d-b
    m = Q(37, 36)-d-b
    exponents = (3*m+b/2-1, 5*m-1, 2*(n-j)+n+b/2-1+d/4,
                 2*n+j+b/2-1+d/4, 4*n-1, 3*n+3*b/2-2,
                 3*n-1, 2*n+b/2-1+d/4)
    assert max(exponents)+d/2 == -5*d/8
    assert 5*n-1 > 0
print("largest restored exponent -5 delta/8, naive prefix sum fails")
