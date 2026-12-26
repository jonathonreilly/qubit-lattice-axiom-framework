"""Check OE (5) across two adjacent eighth-degree cuts by raw state sums."""
import numpy as np


def convolve(a, b):
    return [sum(a[j]*b[i-j] for j in range(i+1)) for i in range(3)]


def divide(a, b):
    out = []
    for i in range(3):
        out.append((a[i]-sum(b[j]*out[i-j] for j in range(1, i+1)))/b[0])
    return out


def square_table_ratio(num, den):
    out = np.zeros((3, 3))
    for i in range(3):
        for j in range(3):
            rest = sum(den[k, l]*out[i-k, j-l]
                       for k in range(i+1) for l in range(j+1) if k+l > 0)
            out[i, j] = (num[i, j]-rest)/den[0, 0]
    return out


def conditional_mean(law, x):
    return (law*x).sum()


def observed(u, v, variance, rule):
    x = np.array([-0.8, 0.1, 1.2])[:, None, None]
    y = np.array([-1.1, 0.5, 1.])[None, :, None]
    z = np.array([-0.7, 0.3, 0.9])[None, None, :]
    a = np.array([0.4, -1.1, 0.2])[:, None, None]
    b = np.array([-0.1, 1.1, -0.4])[None, None, :]
    law = (np.exp(u*x+v*y)*np.array([1., 2., 1.])[:, None, None]
           * np.array([1., 3., 2.])[None, :, None]*np.array([2., 1., 1.])[None, None, :])
    law /= law.sum()
    ex, ey, ez = (conditional_mean(law, f) for f in (x, y, z))

    # Variables here are the fourth powers of the two marks. The log
    # interactions have quadratic coefficients x^2 y^2 and y^2 z^2.
    shift = ez*y + (ey+v/(2*variance))*z
    first = y*z-shift
    suffix = [1., first, 0.5*first**2 + y**2*z**2 + shift]
    mean = divide([(law*y*f).sum() for f in suffix], [(law*f).sum() for f in suffix])
    if rule == 'frozen':
        mean[1:] = [0., 0.]
    elif rule == 'omitted':
        mean = [0., 0., 0.]
    tilt = [x*f for f in mean]
    tilt[0] = tilt[0] + (ex+u/(2*variance))*y
    lin = [-f for f in tilt]
    lin[0] = lin[0] + x*y
    quad = [0.5*f+t for f, t in zip(convolve(lin, lin), tilt)]
    quad[0] = quad[0] + x**2*y**2
    weights = [suffix, convolve(suffix, lin), convolve(suffix, quad)]

    def moment(f):
        return np.array([[(law*f*w).sum() for w in row] for row in weights])

    denominator = moment(1.)
    ab, av, bv = [square_table_ratio(moment(f), denominator) for f in (a*b, a, b)]
    actual = ab[2, 2] - (av*bv[::-1, ::-1]).sum()

    def cov(f, g):
        return (law*f*g).sum() - (law*f).sum()*(law*g).sum()

    prediction = cov(a, x**2)*cov(y**2, y**2)*cov(z**2, b)
    return np.array([actual, prediction])


def check_chain():
    nodes, weights = np.polynomial.hermite.hermgauss(24)
    sigma = 0.25
    nodes *= np.sqrt(2)*sigma
    weights /= np.sqrt(np.pi)
    for rule in ('ordered', 'frozen', 'omitted'):
        raw, target = sum(w*t*observed(u, v, sigma**2, rule)
                          for u, w in zip(nodes, weights) for v, t in zip(nodes, weights))
        print(rule, "absolute residual", f"{abs(raw-target):.5g}")
        if rule == 'omitted':
            assert abs(raw-target) > 1e-6
        else:
            assert abs(raw-target) < 1e-9


def cyclic():
    # Two independent one-row pieces, each with a single varying end.
    # Differentiate the raw partition traces on one, two and three copies.
    a = np.array([-0.8, 0.3, 1.])
    b = np.array([1.2, -0.4, 0.8])
    sigma = 0.22
    nodes, weights = np.polynomial.hermite.hermgauss(20)
    nodes *= np.sqrt(2)*sigma
    weights /= np.sqrt(np.pi)

    def step(x, y, p, q, score):
        shift = x[:, None]*(q @ y) + (p @ x + score/2)*y[None, :]
        lin = np.outer(x, y) - shift
        quad = 0.5*lin**2 + np.outer(x**2, y**2) + shift
        return [p[:, None]*f for f in (np.ones_like(lin), lin, quad)]

    def log22(coeff):
        # d_x log(trace) = d_x trace / trace.
        table = np.trace(coeff, axis1=-2, axis2=-1)
        grad = table * np.arange(3)[:, None]
        return square_table_ratio(grad, table)[2, 2]/2

    def times(t, s):
        out = np.zeros_like(t)
        for i in range(3):
            for j in range(3):
                out[i, j] = sum(t[k, l] @ s[i-k, j-l]
                                for k in range(i+1) for l in range(j+1))
        return out

    err = np.zeros(3)
    for u, w in zip(nodes, weights):
        for v, t in zip(nodes, weights):
            p = np.exp(u*a)*[1., 2., 1.]
            q = np.exp(v*b)*[2., 1., 1.]
            p /= p.sum()
            q /= q.sum()
            ab = step(a, b, p, q, u/sigma**2)
            ba = step(b, a, q, p, v/sigma**2)
            single = np.array([[x @ y for y in ba] for x in ab])
            double = times(single, single)
            triple = times(double, single)
            d1, d2, d3 = map(log22, [single, double, triple])
            local = (p @ a**4-(p @ a**2)**2)*(q @ b**4-(q @ b**2)**2)
            two = ((p @ a**2-(p @ a)**2)*(q @ b**2-(q @ b)**2))**2
            err += w*t*np.array([d1-d2/2-local, d1+d3-2*d2-local+1.5*two, two])
    print("cyclic, doubled and three-period residuals", err[:2])
    assert np.max(np.abs(err[:2])) < 1e-9 and err[2] > 1e-4


if __name__ == "__main__":
    check_chain()
    cyclic()
