"""TN53. Finite algebra and Gaussian controls. Python 3 standard library."""
from fractions import Fraction as Q
from math import asin, exp, expm1, log, log1p, sin, sqrt


def projection(weights, labels, f):
    numer, denom = {}, {}
    for x, w in weights.items():
        k = labels(x)
        numer[k] = numer.get(k, 0) + w*f[x]
        denom[k] = denom.get(k, 0) + w
    return {x: numer[labels(x)]/denom[labels(x)] for x in f}


def finite():
    # W is a pair of bits. Select which bit to keep in the exterior.
    # Reweight W by a fixed observed, informative binary reading of Y.
    p = [Q(k, 17) for k in (8, 1, 2, 6)]
    y = [Q(k, 13) for k in (1, 10, 4, 12)]  # P(Y=1|W)
    like = [(1+2*q)/4 for q in y]           # P(D=1|W)
    py = [3*q/(4*v) for q, v in zip(y, like)]
    raw = {(w, i): q*r for w, q in enumerate(p)
           for i, r in enumerate((Q(2, 5), Q(3, 5)))}
    mass = sum(p[w]*like[w] for w in range(4))
    mu = {x: q*like[x[0]]/mass for x, q in raw.items()}
    W = lambda x: x[0]
    Z = lambda x: (x[1], (x[0] >> x[1]) & 1)
    A = lambda f: projection(mu, W, f)
    B = lambda f: projection(mu, Z, f)
    lin = lambda a, f, b, g: {x: a*f[x]+b*g[x] for x in mu}
    dot = lambda f, g: sum(mu[x]*f[x]*g[x] for x in mu)
    mean = sum(mu[x]*py[W(x)] for x in mu)
    f = {x: py[W(x)]-mean for x in mu}
    v = dot(f, f)
    loss = v-dot(B(f), B(f))
    assert 0 < loss < v
    # Substituting the untapped posterior destroys the orthogonal decomposition.
    stale = projection(raw, Z, f)
    assert dot(f, stale) != dot(stale, stale)
    rot = lambda f: lin(2, A(f), -1, f)
    V = lambda f: rot(lin(2, B(f), -1, f))
    T = lambda f: lin(2, A(B(f)), -1, f)
    g, c0, c1, total = f, f, T(f), {x: Q(0) for x in mu}
    for m in range(1, 8):
        assert dot(g, g) == v and A(g) == c0
        total = lin(1, total, 1, g)
        common = dot(total, total)/m**2
        assert 0 <= v-common <= (m*m-1)*loss/3
        if m == 2:
            assert common == v-loss
        g = V(g)
        c0, c1 = c1, lin(2, T(c1), -1, c0)
    print("binary conditioning: loss / variance =", loss/v)
    print("reflections m=7: common / variance = %.9f" % (common/v))
    print("stale conditional projection error = %.9g" %
          abs(dot(f, stale)-dot(stale, stale)))


def gaussian(z, m, steps):
    # DS52 finite-mesh even period j=m^2. Integrate uniformly in log variance.
    j = m*m
    x, q = exp(-z/j), exp(-z)
    v = 2*x/(-expm1(-z/j))*(1+q)/(1-q)
    f = sqrt(q)*sqrt(2/(1+x))
    g = q/f
    b = (f+g)/(1+q)
    info = -0.5*log1p(-b*b)
    loss = 0.5*log1p(b*b/((1-b*b)*(1+2*v)))
    avg, charge = 0., 0.
    for k in range(steps):
        u = v*exp(-2*info*(k+0.5)/steps)
        d = 1/(1+2*u)
        theta = asin(sqrt(d))
        avg += (sin(m*theta)/(m*sin(theta)))**2
        charge += d
    avg, charge = avg/steps, charge/steps
    assert abs(charge-loss/info) < 1e-10
    assert 0 <= 1-avg <= (m*m-1)*charge/3+1e-11
    assert avg <= (1+2*v)/(m*m)+1e-11
    return avg, j*loss/info


if __name__ == "__main__":
    finite()
    for z in (0.25, 1., 24.):
        first, _ = gaussian(z, 256, 4096)
        second, loss = gaussian(z, 256, 8192)
        print("Gaussian z=%g: common / I=%.9f  j loss / I=%.9f  mesh change=%.3g"
              % (z, second, loss, abs(second-first)))
