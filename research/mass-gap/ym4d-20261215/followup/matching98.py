"""Exact diagnostics for MC98. Standard library only. No Wilson simulation."""
from fractions import Fraction as F
from itertools import product


def test_path(p, r, w, b, d, thick):
    pi = (1 - p, p)

    def step(i, j, t):
        return pi[j] + r**t * ((i == j) - pi[j])

    def mark(i, j):
        return F(i == 1 and (not thick or j == 0))

    a = step(1, 0, w) if thick else F(1)
    mass = p * a
    # Four marks in alternating orientations, integrated in path order.
    fourth = F(0)
    for x in product(range(2), repeat=8):
        term = pi[x[0]]
        for i, gap in enumerate((w, b, w, 2*d, w, b, w)):
            term *= step(x[i], x[i+1], gap)
        for i in (0, 2, 4, 6):
            term *= mark(x[i+1], x[i]) if i % 4 == 0 else mark(x[i], x[i+1])
        fourth += term
    fourth /= mass**2
    v = [sum(step(i, j, w) * mark(i, j) for j in range(2)) for i in range(2)]
    q = [sum(step(k, i, w) * mark(i, k) * step(i, h, b) * v[h]
             for i, h in product(range(2), repeat=2)) / mass for k in range(2)]
    Q2 = sum(pi[i] * sum(step(i, k, d)*q[k] for k in range(2))**2 for i in range(2))
    assert Q2 == fourth
    if thick:
        assert Q2 == a**2 * step(1, 1, b)**2 * step(0, 0, 2*d) / (1-p)
    else:
        assert Q2 == step(1, 1, b)**2 * step(1, 1, 2*d) / p
    ret = sum(pi[i]*v[i]*step(i, j, b)*v[j] for i, j in product(range(2), repeat=2))/mass
    assert ret - mass == a*(1-p)*r**b
    return Q2, ret - mass


def check_signed():
    # Signed three-state probe with rare large amplitudes, exact PSD redraw.
    pi = (F(319, 320), F(1, 640), F(1, 640))
    f = (F(1, 3), F(-16), F(12))
    assert sum(p*x*x for p, x in zip(pi, f)) <= 1
    r = F(99, 100)

    def inner(x, y):
        return sum(p*u*v for p, u, v in zip(pi, x, y))

    def power(t, x):
        mean = sum(p*u for p, u in zip(pi, x))
        return tuple(mean+r**t*(u-mean) for u in x)

    b, d = 20, 2
    a = power(b, f)
    q = tuple(u*v for u, v in zip(f, a))
    Q2 = inner(power(d, q), power(d, q))
    assert Q2 == inner(q, power(2*d, q)) and Q2 != inner(q, power(d, q))
    errors = []
    for j in range(1, 10):
        T = 2**j
        H = tuple(min(F(1), abs(x)/T) for x in a)
        assert inner(power(d, q), H)**2 <= Q2/T**2
        assert (inner(q, H)-inner(power(d, q), H))**2 <= F(2*d, 2*b+1)
        D = tuple(x*(abs(x)>T) for x in f)
        errors.append(inner(D, power(b, D)))
        assert errors[-1] <= inner(D, a)+T*sum(p*abs(x) for p, x in zip(pi, D))
    assert errors[0] > 0 == errors[-1]



def check_suffix():
    # Thin factors at two distinct times. Compare the exact signed path
    # to the split into three functions of the intermediate row.
    p, r = F(1, 7), F(4, 5)
    pi = (1-p, p)
    b, d, g = 4, 1, 3
    f, z = (F(1, 3), F(-2)), (F(-2, 3), F(1, 4))

    def step(i, k, t):
        return (1-r**t)*pi[k] + r**t*(i == k)

    def power(t, y):
        return tuple(sum(step(i, k, t)*y[k] for k in range(2)) for i in range(2))

    def multiply(x, y):
        return tuple(a*b for a, b in zip(x, y))

    def integrate(gaps, marks):
        total = F(0)
        for xs in product(range(2), repeat=len(marks)):
            term = pi[xs[0]] * marks[0][xs[0]]
            for i, t in enumerate(gaps):
                term *= step(xs[i], xs[i+1], t) * marks[i+1][xs[i+1]]
            total += term
        return total

    a = power(b, multiply(f, power(g, z)))
    q = power(d, multiply(f, a))
    xi = power(g-d, z)
    H = tuple(min(1, abs(x)/2) for x in a)
    split = sum(pi[i]*q[i]*H[i]*xi[i] for i in range(2))
    assert split == integrate((g, b, d, g-d), (z, f, f, H, z))
    assert split != sum(pi[i]*q[i]*H[i]*power(g, z)[i] for i in range(2))
    norm = integrate((g, b, 2*d, b, g), (z, f, f, f, f, z))
    assert norm == sum(pi[i]*q[i]**2 for i in range(2))
    assert split**2 <= norm * sum(pi[i]*H[i]**2*xi[i]**2 for i in range(2))

def main():
    levels = [F(0)] + [F(k, 4) for k in range(1, 65)]
    for A, C in product(levels, repeat=2):
        cost = F(0)
        for j in range(-3, 6):
            T = F(2)**j
            h = lambda x: min(F(1), x/T)
            assert A * abs(h(A)-h(C)) <= abs(A-C)
            cost += A*C*abs((A > T)-h(C))
        assert cost <= 8*(A*A+C*C)
    print("PASS clipped weight and dyadic comparison on 4225 pairs")
    check_suffix()
    print("PASS signed six-point suffix split; wrong remaining buffer rejected")
    check_signed()
    print("PASS signed path inequality; wrong middle gap rejected")
    for n in (4, 8, 16):
        p = F(1, 2**n)
        qrow, ret = test_path(p, F(3,4), 0, 2, 1, False)
        qwide, wide_ret = test_path(p, F(3,4), 3, 2, 1, True)
        assert qrow >= F(1, 8)/p and ret >= F(1, 2)
        assert qwide <= 1 and wide_ret >= F(1,4)
        _, slow = test_path(p, 1-p, 0, 2, 1, False)
        assert slow >= 1-3*p
    print("PASS normalized rare row diverges in fourth moment")
    print("PASS thick transition keeps positive return at bounded fourth moment")
    print("PASS collapsing rate keeps the centered row return")


if __name__ == "__main__":
    main()
