"""LP138. Rational proof diagnostics for the adaptive shift and binary expansion."""
from fractions import Fraction as Q
from itertools import product


def determinant(mat):
    # Expansion along the first row, skipping zero cofactors.
    if not mat:
        return 1
    return sum((-1)**j*x*determinant([r[:j]+r[j+1:] for r in mat[1:]])
               for j, x in enumerate(mat[0]) if x)


def jacobian():
    # The real component of the two-factor quaternion product is x^T J y.
    # Evaluate the Hessian by mixed finite differences of that product.
    def b(x):
        return x[0]*x[4] - sum(x[i]*x[i+4] for i in range(1, 4))

    e = [[int(i == j) for i in range(8)] for j in range(8)]
    d = [[b([x+y for x, y in zip(u, v)])-b(u)-b(v) for u in e] for v in e]
    assert sum(d[i][i] for i in range(8)) == 0
    for t in (Q(-1, 8), Q(1, 16), Q(1, 8), Q(1)):
        det = determinant([[x+t*y for x, y in zip(u, v)] for u, v in zip(e, d)])
        assert det == (1-t*t)**4
        if t == 1:
            assert det == 0  # the unrestricted change of variables collapses
        else:
            assert Q(1, 2) < det < 1  # zero trace is not exact volume preservation


def mul(x, y):
    return x[0]*y[0]-x[1]*y[1], x[0]*y[1]+x[1]*y[0]


def tests():
    eta = Q(1, 32)
    assert (1+4*eta)**4 <= 2  # 4 eta / (2^(1/4)-1) <= 1
    nonzero = False
    for signs in product((-1, 1), repeat=4):
        for den in (128, 256):
            n = 8
            c, s = Q(den**2-1, den**2+1), Q(2*den, den**2+1)
            seq = [(c, s*z) for z in signs+signs[:2]] + [(1, 0)]*2
            stats = {}
            for size in (1, 2, 4, 8):
                for lo in range(0, n, size):
                    sub = seq[lo:lo+size]
                    raw, mid = (1, 0), 1
                    lin = Q(0)
                    for x, y in sub:
                        raw = mul(raw, (x, y))
                        mid *= x
                    for i, (_, y) in enumerate(sub):
                        term = y
                        for j, (x, _) in enumerate(sub):
                            if i != j:
                                term *= x
                        lin += term
                    err = (raw[0]-mid)**2 + raw[1]**2
                    residual = (raw[0]-mid)**2 + (raw[1]-lin)**2
                    descendants = [v for (k, j), v in stats.items() if k < size and lo <= j < lo+size]
                    budget = lin**2 + sum(v[0] for v in descendants)
                    assert residual <= (sum(v[1] for v in descendants)/2)**2
                    assert budget**4 <= eta**4*Q(size, n)
                    assert err <= (abs(lin)+2*budget)**2
                    nonzero |= residual > 0
                    stats[size, lo] = (lin**2, err)
    assert nonzero


if __name__ == "__main__":
    jacobian()
    tests()
    print("LP138 finite controls passed")
