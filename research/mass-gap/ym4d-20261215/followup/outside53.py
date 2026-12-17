"""Finite diagnostics for OS53. Analytic controls, no Wilson samples."""
from fractions import Fraction as F
from math import fsum, log1p, sqrt


def weights():
    # Independent antiderivative of (1 + s M)^-2 is s/(1 + s M).
    for S in (F(3), F(9, 2), F(16)):
        for M in (F(0), F(2, 5), F(7)):
            def primitive(s):
                return s / (1 + s*M)

            K = primitive(2) / (primitive(S) - primitive(2))
            assert 1 + K == S*(1 + 2*M)/(S-2)
            for i in range(17):
                s = i*S/16
                measured = primitive(min(s, 2)) - K*(primitive(max(s, 2)) - primitive(2))
                w = (1 + s*M)*min(s, 2*(S-s)/(S-2))
                assert measured == w/(1+s*M)**2
    # Endpoint allowance for the quadratic form, before dividing by eta.
    for eta in (F(1), F(1, 3), F(1, 1000)):
        upper = 24*eta/32 + 576*eta**2/1024
        assert upper < 3*eta/2
    print("rational primitive and allowance verified on finite grid")


def simpson(g, left, right, panels=2048):
    h = (right-left)/panels
    terms = ((2 if i % 2 == 0 else 4)*g(left+i*h) for i in range(1, panels))
    return h*(g(left)+g(right)+fsum(terms))/3


def gaussian():
    v, S, M = 3.0, 5.0, 2/3

    def information(s):
        return 0.5*(log1p(s*v)-log1p(s*v/2))

    def integral(hessian):
        def term(s):
            C, Cy = v/(1+s*v), v/(2+s*v)
            kappa = M/(1+s*M)
            w = (1+s*M)*min(s, 2*(S-s)/(S-2))
            return w*((C-kappa)*(C-Cy)-hessian*(C-Cy)**2/2)
        return simpson(term, 0, 2) + simpson(term, 2, S)

    K = 2*(1+S*M)/(S-2)
    target = information(2) - K*(information(S)-information(2))
    assert abs(integral(1)-target) < 2e-9
    assert abs(integral(0)-target) > 0.01
    print("Gaussian signed identity %.8f, omit Hessian %.8f" % (target, integral(0)))


def phase(n):
    # Each link in the active phase has normalizer
    # Z_1(2x) = sum_k x^(2k)/(k!(k+1)!). Use its radial derivatives.
    N, links = n**3//2, 3*n**3
    r = N**(-1/6)
    x = r/sqrt(6)
    series = [1.]
    for k in range(1, 18):
        series.append(series[-1]*x*x/(k*(k+1)))
    normal = fsum(series)
    mu = fsum(2*k*a/x for k, a in enumerate(series))/normal
    parallel = fsum(2*k*(2*k-1)*a/x**2 for k, a in enumerate(series))/normal - mu**2
    tangent = mu/x
    assert abs(parallel + 3*tangent + mu**2 - 4) < 1e-12
    d2 = links*mu**2
    # Decompose the posterior into the common direction, orthogonal
    # radial directions, and tangents. No dense arrays are needed.
    Ccommon = parallel/2+d2/4
    h2 = []
    for active in (0, 1):
        h2.append((active*parallel-Ccommon)**2
                  + (links-1)*(active*parallel-parallel/2)**2
                  + 3*links*(active*tangent-tangent/2)**2)
    assert min(h2) >= 3*d2/(4*r*r)
    direct = Ccommon*d2/4 - fsum(h2)/4
    formula = parallel*d2/8 + d2**2/32 - links*(parallel**2 + 3*tangent**2)/8
    assert abs(direct-formula) < 1e-10*N
    s = 0.5*log1p(fsum(series[1:]))
    M = N**(1/3)
    margin = (direct - M*d2/(4*(1+s*M)))/N
    print("phase n=%d sum_r4=%.6g excess/star=%.6g" % (n, N*r**4, margin))
    return margin


if __name__ == "__main__":
    weights()
    gaussian()
    assert phase(4) < 0 < phase(4096)
