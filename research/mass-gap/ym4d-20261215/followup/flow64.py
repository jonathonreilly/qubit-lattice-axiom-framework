"""FL64 self-checks on two exact finite-dimensional models, standard library."""
from fractions import Fraction as Q
from itertools import product
from math import isclose, log


def close(x, y):
    assert isclose(x, y, abs_tol=1e-12, rel_tol=1e-10), (x, y)


def circle(d, T):
    # Direct enumeration, including the path on the other side of row zero.
    L = 4*d
    counts = {}
    for z in product(range(2), repeat=L):
        weight = 1
        for i in range(L):
            weight *= T[z[i-1]][z[i]]
        counts[z] = weight
    total = sum(counts.values())

    def entropy(*axes):
        marginal = {}
        for z, w in counts.items():
            key = tuple(z[i] for i in axes)
            marginal[key] = marginal.get(key, 0) + w
        return -sum((w/total)*log(w/total) for w in marginal.values())

    mi = [2*entropy(0) - entropy(0, i) for i in range(L)]
    q = [entropy(0, 1)+entropy(0, i)-entropy(0)-entropy(0, 1, i)
         for i in range(L)]
    price = (entropy(0, 1, 2*d)+entropy(0, d, 2*d)
             - entropy(0, 2*d)-entropy(0, 1, d, 2*d))
    close(price, q[d]-q[2*d])
    assert price > 0
    for j in range(2, d+1):
        close(mi[j-1]-mi[j], q[j]-q[L-j+1])
        assert mi[j-1]-mi[j] >= price - 1e-12
    wrong = abs(mi[1]-mi[2]-(q[2]-q[L-2]))
    if T[0][0] == 5:
        assert wrong > 1e-8
    print("Enumerated rows", L, "price and telescoped bound",
          f"{price:.10g}", f"{(mi[1]-mi[d])/(d-1):.10g}", "wrong-index error", f"{wrong:.3g}")


def score():
    # On a single unit sphere let T(x,y)=1+b*x*y in the real coordinates.
    # Integrating polynomials in a Haar real part up to degree 3 is exact
    # on {-1/2,1/2}. Use conditional derivatives with the other pins held
    # fixed. Test E_P H'_0 - E_Q H'_0 pointwise in X,Z.
    b = Q(3, 4)
    points = [-Q(1, 2), Q(1, 2)]

    def K(x, y, k):
        return 1 + b**k*x*y/4**(k-1)

    def grad(x, a):
        return b*a/K(x, a, 1)

    def prime(x, a, c):
        # |grad f_a|^2 + Delta f_a = Delta T(x,a)/T(x,a)
        return -3*x*grad(x, a)+(1-x*x)*grad(x, a)*grad(x, c)

    def average(fun):
        return sum(fun(t) for t in points)/2

    for d in [2, 3, 5]:
        for x, z in product([Q(-3, 5), Q(2, 7)], repeat=2):
            def y_weight(y):
                return K(x, y, d)*K(y, z, d)/K(x, z, 2*d)

            def half(y, a):
                return K(x, a, 1)*K(a, y, d-1)/K(x, y, d)

            def second(c):
                return K(x, c, 1)*K(c, z, 2*d-1)/K(x, z, 2*d)

            def p(y):
                return average(lambda a: average(
                    lambda c: half(y, a)*half(y, c)*prime(x, a, c)))

            def q(y):
                return average(lambda a: average(
                    lambda c: half(y, a)*second(c)*prime(x, a, c)))

            def force(y):
                return b**d*y/4**(d-1)/K(x, y, d)

            # For the y integral use a discrete two-point prior for the
            # whole model. Rational conditional scores remain exact on
            # that model. Only the X derivative uses the sphere geometry.
            mu = average(lambda y: y_weight(y)*force(y))
            var = (1-x*x)*average(lambda y: y_weight(y)*(force(y)-mu)**2)
            delta = average(lambda y: y_weight(y)*(p(y)-q(y)))
            long = average(lambda y: average(lambda w:
                y_weight(y)*y_weight(w)*(1-x*x)*(force(y)-force(w))**2))
            assert var == delta == long/2 and var > 0
        # For E_Q H'_0 at fixed neighbors the denominator cancels.
        for a, c in product(points, repeat=2):
            assert average(lambda x: K(x, a, 1)*K(x, c, 1)*prime(x, a, c)) == 0
        print("Rational directional identities and Haar divergence, d", d)


if __name__ == "__main__":
    for separation in [2, 3]:
        circle(separation, [[4, 1], [1, 2]])
        circle(separation, [[5, 1], [1, 4]])
    score()
