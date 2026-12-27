"""LC224. Exact finite checks of the mixed sweep and posterior polynomials."""
from itertools import product
from sympy import Matrix, Rational, expand, simplify, symbols


def check_ladder(q, b):
    # Direct transfer on physical signs, with both spatial half weights.
    rows = list(product((1, -1), repeat=2))
    weight = lambda x: 1 if x[0] == x[1] else b
    kernel = Matrix([[weight(x)*weight(y)*q**sum(i != j for i, j in zip(x, y))
                      for y in rows] for x in rows])
    rho, _, vectors = max(kernel.eigenvects(), key=lambda item: float(item[0]))
    v = vectors[0]
    assert all(i > 0 for i in v)
    joint = {(x, y): simplify(v[i]*kernel[i, j]*v[j]/(rho*v.dot(v)))
             for i, x in enumerate(rows) for j, y in enumerate(rows)}
    assert simplify(sum(joint.values()) - 1) == 0
    f = {(x, y): Rational(sum(x), 2) for x, y in joint}

    def project(values, key):
        num, den = {}, {}
        for pair, w in joint.items():
            k = key(*pair)
            num[k] = num.get(k, 0) + w*values[pair]
            den[k] = den.get(k, 0) + w
        means = {k: simplify(num[k]/den[k]) for k in den}
        return {pair: means[key(*pair)] for pair in joint}

    def error(x, y):
        return simplify(sum(w*(x[pair]-y[pair])**2 for pair, w in joint.items()))

    lam = (1-q**2)/rho
    r = 2*q*b/(rho-(1+q**2)*b**2)
    A = simplify(1/(1+r**2))
    t = simplify(lam*A-lam*b**2*(1-A))
    term = simplify(A**2*(1-lam*t)**2/(1-t**2))
    last = project(f, lambda x, y: y)
    loss = error(f, last)
    assert simplify(loss-(1-lam**2)*A) == 0
    for i in (0, 1):
        j = 1-i
        middle = project(f, lambda x, y: (y[i], x[j]))
        s1 = error(f, project(f, lambda x, y: x[j]))
        s2 = error(middle, project(middle, lambda x, y: y[i]))
        assert simplify(s1+s2-A*(1-A)-term) == 0
        assert simplify(s1+s2-term) != 0  # The first increment matters.
        assert simplify(error(f, middle)+error(middle, last)-loss) == 0
        assert simplify(4*q*(s1+s2)/(1+q)**2-loss) < 0


def check_posteriors():
    p, t = symbols("p t")
    z = 1-p-t
    masses = [(1, p), (-1, t), (0, z)]
    loss = sum(a*b*((p-t) - ((x+y > 0)-(x+y < 0)))**2
               for x, a in masses for y, b in masses)
    assert expand(loss-2*z*z*(1-z)-(2+8*z)*p*t) == 0
    assert expand(loss-2*z*z*(1-z)-2*p*t) != 0  # Missing mixed factor.
    binary = sum(a*b*(p-x*y)**2
                 for x, a in [(1, p), (0, 1-p)] for y, b in [(1, p), (0, 1-p)])
    assert expand(binary-2*p**2*(1-p)) == 0


if __name__ == "__main__":
    check_posteriors()
    check_ladder(Rational(1, 16), Rational(1, 4))
    check_ladder(Rational(1, 16), Rational(7, 8))
    print("LC224 exact finite identities verified")
