"""LC253. Small algebra tests, not sampling or a test of the Wilson limit."""
from math import exp, isclose, log, sqrt
from random import Random
from itertools import permutations


def add(u, v):
    return tuple(a+b for a, b in zip(u, v))


def scale(c, v):
    return tuple(c*a for a in v)


def dot(u, v):
    return sum(a*b for a, b in zip(u, v))


def minus(u, v):
    return add(u, scale(-1, v))


def norm(v):
    return sqrt(dot(v, v))


def times(p, q):
    a, b, c, d = p
    x, y, z, w = q
    return (a*x-b*y-c*z-d*w, a*y+b*x+c*w-d*z,
            a*z-b*w+c*x+d*y, a*w+b*z-c*y+d*x)


def inv(p):
    return (p[0], -p[1], -p[2], -p[3])


def chart(u, beta):
    return (sqrt(1-dot(u, u)/beta),) + scale(1/sqrt(beta), u)


def determinant(cols):
    a, b, c = cols
    return sum(a[i]*b[j]*c[k]*(1 if j == (i+1) % 3 else -1)
               for i, j, k in permutations(range(3)))


def rotated_time():
    beta = 625.0
    rng = Random(253)
    draw = lambda: tuple(rng.uniform(-1, 1) for _ in range(3))
    b = (0.4, -0.3, 0.7)
    g = (1., 0., 0., 0.)
    h = g
    observed = g
    original = g
    max_error = 0.
    for t in range(113):
        hnext = times(inv(chart(b, beta)), h)
        w = draw()

        def image(v):
            return times(times(h, chart(v, beta)), inv(hnext))

        def coord(v):
            return scale(sqrt(beta), image(v)[1:])

        # Haar dq is proportional to dz / Re(q).
        step = 2e-5
        cols = []
        for i in range(3):
            e = tuple(step*int(i == j) for j in range(3))
            cols.append(scale(.5/step, minus(coord(add(w, e)),
                                                coord(minus(w, e)))))
        assert isclose(determinant(cols), image(w)[0]/chart(w, beta)[0],
                       rel_tol=1e-7)
        linear = add(b, times(times(h, (0.,)+w), inv(h))[1:])
        max_error = max(max_error, norm(minus(coord(w), linear)))
        observed = times(observed, image(w))
        original = times(original, chart(w, beta))
        h = hnext
    assert norm(minus(times(observed, h), original)) < 1e-11
    assert norm(minus(observed, original)) > 1.0  # omitted final gauge
    assert max_error <= 4 / sqrt(beta)
    print("time column and Haar Jacobian passed", max_error)


def costs():
    # Conditional Gaussian energy with a nonzero exterior and a
    # nonminimizing reference mean u. Check the linear term's sign.
    u = (.25, -.75, .5)
    k = (.1, .2, -.3)
    b = (.6, -.2, .8, -.4)

    def d(x):
        return (x[0], x[1]-x[0], x[2]-x[1], -x[2])

    du = add(d(u), b)
    dk = d(k)
    target = add(d(minus(u, k)), b)
    exact = .5*(dot(target, target)-dot(du, du))
    assert isclose(exact, .5*dot(dk, dk)-dot(du, dk))
    assert abs(exact-.5*dot(dk, dk)) > .1
    for prob in (.1, .57):
        mean = prob
        # Weighted entropy is additive under genuinely independent copies.
        d1 = -.5*log(4*prob*(1-prob))
        d2 = sum(.25*log(.25/(x*y)) for x in (prob, 1-prob)
                 for y in (prob, 1-prob))
        assert isclose(2*d1, d2)
        assert mean**2 < mean  # repeating one hidden Bernoulli differs
    # Simultaneous true/capped conditional comparison, varying exterior.
    comparison = (.15, .25, .6)
    for density in ((.4, .15, .45), (.25, .55, .2)):
        for law in (comparison, density):
            assert all(p <= 4*q for p, q in zip(comparison, law))
        for a in ((1., 1.2, 1.05), (1.2, 1., 1.1)):
            for b0 in ((1.2, 1., 1.), (1., 1.2, 1.2)):
                for p, q, x, y in zip(comparison, density, a, b0):
                    assert p*x/dot(comparison, a) <= 4*1.2**2*q*y/dot(density, b0)
    print("quadratic cost and normalized conditional ratios passed")


def sign_test():
    # Hidden static sign versus a one-physical-unit loss, independent of wait.
    for m in (11, 121, 1331):
        for g in (0, 1/m, 1):
            for wait in (0., 1., 200.):
                observed = exp(-(wait+1)*g)/exp(-wait*g)
                assert isclose(observed, exp(-g))
        assert exp(-1/m) > .9 and exp(-1) < .4
    print("sign retention passed")


if __name__ == "__main__":
    rotated_time()
    costs()
    sign_test()
