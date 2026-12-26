"""Exact finite checks of cyclic coefficient identities, not Wilson evidence."""
from fractions import Fraction as F
from itertools import product
from math import factorial

BITS = (-1, 1)
UNIT = {(0, 0): F(1)}


def rule():
    # Integrate the Lagrange basis against the uniform law, exactly.
    xs = [F(i, 4) for i in range(-4, 5)]
    for x in xs:
        coeffs = [F(1)]
        for y in xs:
            if y == x:
                continue
            coeffs = [(a - y*b)/(x-y) for a, b in
                      zip([0]+coeffs, coeffs+[0])]
        yield x, sum(c/(k+1) for k, c in enumerate(coeffs) if k % 2 == 0)


def add(p, q, scale=1):
    out = p.copy()
    for i, value in q.items():
        out[i] = out.get(i, 0) + scale*value
    return {i: v for i, v in out.items() if v}


def mul(p, q):
    out = {}
    for (i, j), x in p.items():
        for (k, h), y in q.items():
            if i+k <= 2 and j+h <= 2:
                out[i+k, j+h] = out.get((i+k, j+h), 0) + x*y
    return out


def matrix_product(a, b):
    return {(x, y): add(mul(a[x, -1], b[-1, y]), mul(a[x, 1], b[1, y]))
            for x, y in product(BITS, repeat=2)}


def log_trace(a):
    p = add(a[-1, -1], a[1, 1])
    assert p.pop((0, 0)) == 1
    out, power = {}, UNIT
    for k in range(1, 5):
        power = mul(power, p)
        out = add(out, power, F((-1)**(k+1), k))
    return out


def matrix(m, n, j, use_score):
    # Probability of the entering spin is part of the step matrix.
    out = {}
    for x, y in product(BITS, repeat=2):
        h = (x - m - use_score*m)*(y-n)
        out[x, y] = {(i*(1-j), i*j): (1+n*y)/2*h**i/factorial(i)
                     for i in range(3)}
    return out


def two_breaks(use_score, replicate_weight=-2):
    total = {}
    for (m, a), (n, b) in product(rule(), repeat=2):
        w = matrix_product(matrix(m, n, 0, use_score), matrix(n, m, 1, use_score))
        w2 = matrix_product(w, w)
        w3 = matrix_product(w2, w)
        signed = add(add(log_trace(w), log_trace(w3)), log_trace(w2), replicate_weight)
        total = add(total, signed, a*b)
    return total


def normalized_cubic(correct):
    # Two-state normalized row probability. Divide the series directly.
    total = [F(0)]*4
    for m, weight in rule():
        variance = (m*m - F(4, 3)) if correct else F(0)
        for xi, mass in ((-1, variance/2), (0, 1-variance), (1, variance/2)):
            for x in BITS:
                def entry(y, k):
                    return (1+m*y)/2*((x-2*m+xi)*(y-m))**k/factorial(k)
                den = [sum(entry(y, k) for y in BITS) for k in range(4)]
                quotient = []
                for k in range(4):
                    quotient.append(entry(x, k)-sum(
                        den[j]*quotient[k-j] for j in range(1, k+1)))
                    total[k] += weight*mass*quotient[k]
    return total


def projected_two_bits(keep_cross):
    # One piece, two independent outgoing coordinates and nonlinear incoming
    # reading. Test non-coordinate directions of the local tensor identity.
    table = {(r, k): F(0) for k in range(1, 4) for r in range(1, k+1)}
    moment = [F(0)]*4
    for (m, a), (n, b) in product(rule(), repeat=2):
        values = []
        for x, y in product(BITS, repeat=2):
            prob = (1+x*m)*(1+y*n)/4
            incoming = 2*(x+y-m-n) - (x*y-m*n)
            outgoing = x+2*y-m-2*n
            values.append((prob, incoming, outgoing))
        cov = sum(p*i*o for p, i, o in values)
        variance = sum(p*o*o for p, _, o in values)
        central = [sum(p*i**k for p, i, _ in values) for k in range(4)]
        score = 2*m+4*n
        jac = 2*(1-m*m)+8*(1-n*n)
        square = score**2 if keep_cross else 4*m*m+16*n*n
        signed_var = -variance - square/12 - jac/6
        for r in range(1, 4):
            moment[r] += a*b*cov**r
        for p, i, o in values:
            u = o - score/2
            outputs = [1, u, u**2+signed_var, u**3+3*u*signed_var]
            inputs = [1, i, i*i-central[2], i**3-3*i*central[2]-central[3]]
            for r, k in table:
                table[r, k] += a*b*p*inputs[r]*outputs[k]/factorial(k)
    target = {(r, k): moment[r] if r == k else 0 for r, k in table}
    return table, target


def fourth_use():
    # Test the next formal continuation by forcing the third moment of L
    # to vanish. The fourth shift moment drops out of this matrix entry.
    result = F(0)
    for m, weight in rule():
        raw = {x: (1+m*x)/2 for x in BITS}
        d = F(4, 3)-m*m
        third = -sum(prob*((x-2*m)**3-3*d*(x-2*m))
                     for x, prob in raw.items())
        for x, prob in raw.items():
            i2 = (x-m)**2-(1-m*m)
            a = x-2*m
            result += weight*prob*i2*(a**4-6*d*a*a+4*third*a)/24
    return result


if __name__ == "__main__":
    # For h=atanh(m), uniform m induces density sech(h)^2/2 and score 2m.
    for k in range(9):
        assert sum(a*m**k for m, a in rule()) == F(1-k%2, k+1)
    v = [sum(F((-1)**j, 2*j+1)*F(factorial(k), factorial(j)*factorial(k-j))
             for j in range(k+1)) for k in range(4)]
    expected = {(1, 1): v[1]**2, (2, 2): -F(3, 2)*v[2]**2}
    actual = two_breaks(True)
    assert actual == expected, actual
    assert two_breaks(False) != expected
    assert two_breaks(True, -1).get((2, 2)) != expected[2, 2]
    print("Two cuts, shared fields, signed log", actual)
    assert normalized_cubic(True) == v
    assert normalized_cubic(False)[3] != v[3]
    print("Normalized one-cut trace through cubic", v)
    print("Detected missing score, changed replica weight and missing shift variance.")

    table, target = projected_two_bits(True)
    assert table == target, table
    assert projected_two_bits(False)[0] != target
    print("Projected independent bits with nonlinear incoming list", table)
    print("Detected omission of the mixed score product.")

    assert fourth_use() == -F(8, 315)
    print("Fourth-use transition from two to four", fourth_use())
