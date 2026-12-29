"""Check the projection test on a finite two-state chain by exact arithmetic.

Open boundary, unit wall spacing and transition (1 + t*x*y)/2.
No gauge theory, continuum limit or numerical fit is used here.
"""
from fractions import Fraction as F
from itertools import product


def add(x, y):
    return [a + b for a, b in zip(x, y, strict=True)]


def scale(c, x):
    return [c * a for a in x]


def sub(x, y):
    return add(x, scale(-1, y))


def power(step, n, x):
    for _ in range(n):
        x = step(x)
    return x


def series(step, n, x):
    out = [F()] * len(x)
    for _ in range(n):
        out = add(out, x)
        x = step(x)
    return out


def check(t, size=15, m=2):
    # Every intermediate observable is a linear combination of site signs.
    # Recover the conditional coefficients from the transition probabilities.
    r = t / (1 + t**2)
    for a, b in product([-1, 1], repeat=2):
        weights = [(1 + t*a*x)*(1 + t*x*b) for x in [-1, 1]]
        assert (weights[1] - weights[0])/sum(weights) == r*(a+b)

    def project(parity, x):
        out = [F()] * size
        for i, c in enumerate(x):
            if i % 2 == parity:
                out[i] += c
            elif i == 0:
                out[1] += t*c
            elif i == size-1:
                out[-2] += t*c
            else:
                out[i-1] += r*c
                out[i+1] += r*c
        return out

    def reflection(parity, x):
        return sub(scale(2, project(parity, x)), x)

    def forward(x):
        return reflection(0, reflection(1, x))

    def backward(x):
        return reflection(1, reflection(0, x))

    def sweep(x):
        return project(0, project(1, x))

    def half(x):
        return scale(F(1, 2), add(x, forward(x)))

    def difference(x):
        return sub(x, forward(x))

    def inner(x, y):
        # Two-site marginals by multiplication of the transitions.
        return sum(a*b*t**abs(i-j) for i, a in enumerate(x) if a
                   for j, b in enumerate(y) if b)

    def sq(x):
        return inner(x, x)

    def predict(i):
        x = [F()] * size
        x[i] = t**i
        return x

    f = predict(4)
    v = f
    for j in range(6):
        assert sq(v) == sq(f) and backward(forward(v)) == v
        for i in range(4 + 2*j, size):
            assert inner(v, predict(i)) == sq(predict(i))
        if j:
            # The range matters even on a free chain.
            i = 4 + 2*j - 1
            assert inner(v, predict(i)) != sq(predict(i))
        v = forward(v)

    n = 4**m
    moments = [inner(f, power(sweep, j, f)) for j in range(n+1)]
    assert all(moments[j] >= moments[j+1] >= 0 for j in range(n))
    assert all(moments[j] == sq(power(half, j, f)) for j in range(n+1))
    total = sum(((j+1)**4 - j**4)*moments[j] for j in range(n))
    x = series(sweep, n, series(sweep, n, f))
    v = scale(F(1, 16), power(backward, 2, x))
    residual = sub(f, power(difference, 4, v))
    assert residual == sub(scale(2, power(sweep, n, f)), power(sweep, 2*n, f))
    cost = sq(v) + n**4*sq(residual)
    assert cost <= 11*total

    def smooth(k, x):
        return scale(F(1, 2**k), series(forward, 2**k, x))

    energy = F()
    for k in range(m):
        z = power(lambda y: smooth(k, y), 5, f)
        energy += 2**(8*k)*sq(z)
        y = power(lambda w: smooth(k, w), 5, power(difference, 4, v))
        assert 2**(8*k)*sq(y) <= 256*(sq(smooth(k, v))-sq(smooth(k+1, v)))
    assert energy <= 512*cost
    print(f"t={t}, size={size}, m={m}, checked {len(moments)} moments and the trial")


if __name__ == "__main__":
    for parameter in (F(1, 3), F(-3, 4), F(31, 32)):
        check(parameter)
