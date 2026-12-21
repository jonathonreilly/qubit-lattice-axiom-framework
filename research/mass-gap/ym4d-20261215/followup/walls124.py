"""WS124 finite diagnostics. Python standard library, no simulation."""
from fractions import Fraction as F
from itertools import product
from math import exp, prod, log


def exchange():
    # Four window edges, two on each side. Exterior endpoint weight is coupled.
    full = ((8, 3), (4, 7))
    clean = ((6, 1), (2, 4))
    outside = ((7, 2), (3, 5))
    paths = list(product(range(2), repeat=5))

    def weight(x):
        return outside[x[0]][x[-1]] * prod(full[i][j] for i, j in zip(x, x[1:]))

    def factors(x, y, thin):
        out = []
        for i in range(4):
            a, b = x[i:i+2]
            c, d = y[i:i+2]
            mass = clean[a][b] * clean[c][d]
            if thin:
                mass = min(mass, clean[a][d] * clean[c][b])
            out.append((full[a][b] * full[c][d] - mass, mass))
        return out

    def marked(x, y, flags, thin):
        return (outside[x[0]][x[-1]] * outside[y[0]][y[-1]] *
                prod(m[f] for m, f in zip(factors(x, y, thin), flags)))

    mismatch = False
    joint, exterior, center = {}, {}, {}
    total = sum(map(weight, paths))
    for x in paths:
        e, h = (x[0], x[-1]), x[2]
        joint[e, h] = joint.get((e, h), 0) + weight(x)
        exterior[e] = exterior.get(e, 0) + weight(x)
        center[h] = center.get(h, 0) + weight(x)
    tv_num = sum(abs(m * total - exterior[e] * center[h])
                 for (e, h), m in joint.items()) // 2
    failure = 0
    for x, y in product(paths, repeat=2):
        summed = 0
        for marks in product(range(2), repeat=4):
            mass = marked(x, y, marks, True)
            summed += mass
            if not (any(marks[:2]) and any(marks[2:])):
                failure += mass
                continue
            i, j = marks.index(1) + 1, marks.index(1, 2) + 1
            u, v = x[:i]+y[i:j]+x[j:], y[:i]+x[i:j]+y[j:]
            assert marked(u, v, marks, True) == mass
            mismatch |= marked(u, v, marks, False) != marked(x, y, marks, False)
        assert summed == weight(x)*weight(y)
    assert mismatch and 0 < tv_num <= failure < total**2
    print("TV and failure upper", F(tv_num, total**2), F(failure, total**2))
    print("Detected missing thinning")


def derivatives():
    # F = Re(x0 x1) Re(x2) on three unit quaternions.
    x = ((1, 0, 0, 0), (0, 1, 0, 0), (1, 0, 0, 0))
    y = ((F(3, 5), F(4, 5), 0, 0), (0, 1, 0, 0),
         (F(12, 13), 0, F(5, 13), 0))
    beta = F(7)
    basis = tuple(tuple(int(i == j) for j in range(4)) for i in range(4))
    empty = (-1,) * 3

    def derivative(row, index):
        u, v, w = (p if i < 0 else basis[i] for p, i in zip(row, index))
        return (2*u[0]*v[0] - sum(a*b for a, b in zip(u, v))) * w[0]

    indices = set(product(range(-1, 4), repeat=3)) - {empty}
    dx = {i: derivative(x, i) for i in indices}
    dy = {j: derivative(y, j) for j in indices}

    def direct(contract):
        # Evaluate D_x D_y K/K by independent linkwise differentiation.
        def term(k, i, j):
            d = tuple(a-b for a, b in zip(x[k], y[k]))
            if i < 0:
                return 1 if j < 0 else d[j]
            if j < 0:
                return -d[i]
            return int(contract and i == j)/beta - d[i]*d[j]
        return sum(dx[i]*dy[j]*prod(term(k, u, v) for k, (u, v)
                                     in enumerate(zip(i, j)))
                   for i in indices if dx[i] for j in indices if dy[j])

    expected = -(derivative(x, empty)-derivative(y, empty))**2
    expected += sum(dx[i]*dy[i]/beta**(3-i.count(-1)) for i in indices)
    assert direct(True) == expected != direct(False)
    print("Gaussian derivative ratio", expected, "detected lost contractions")


def controls():
    for m in (8, 128):
        side = m**11
        length = 2 * round(m*log(side)/2)
        for rate in (1, 1/side**2):
            # Direct two by two matrix powers, including a tiny stationary mass.
            p = F(1, m**6)
            lam = exp(-rate/m)
            matrix = ((1-p*(1-lam), p*(1-lam)),
                      ((1-p)*(1-lam), p+(1-p)*lam))
            power = ((1, 0), (0, 1))
            for _ in range(length):
                power = tuple(tuple(sum(power[i][k]*matrix[k][j] for k in range(2))
                                    for j in range(2)) for i in range(2))
            measured = power[0][0]+power[1][1]
            assert abs(measured-(1+exp(-rate*length/m))) < 1e-10
            print("Reset heat", m, rate, measured)


if __name__ == "__main__":
    exchange()
    derivatives()
    controls()
