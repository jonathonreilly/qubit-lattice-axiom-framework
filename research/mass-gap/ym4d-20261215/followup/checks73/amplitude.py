"""EA73 finite operator controls, on counting measure with two states."""
from itertools import product
from math import cosh, exp, fsum, isclose, log, sinh, sqrt
import sys

from faces import budget


def nuclear(pair):
    (a, b), (c, d) = pair
    return sqrt(a*a+b*b+c*c+d*d+2*abs(a*d-b*c))


def entropy(probs):
    return -fsum(p*log(p) for p in probs if p)


def compare(r, j, k, h, g, prob):
    signs = (-1, 1)

    def p(n, x, z):
        return (1+x*z*r**n)/2

    def terminal(z, b):
        return 1+0.8*z*b

    # Sum all paths, inserting one coupling across the cut and one to b.
    raw = {(x, b): 0.0 for x, b in product(signs, repeat=2)}
    for a in product(signs, repeat=k+1):
        w = 1
        for x, z in zip(a, a[1:]):
            w *= p(1, x, z)
        for b in signs:
            seam = h*a[0]*b + g*a[1]*a[-1]
            raw[a[0], b] += w*exp(seam)*terminal(a[-1], b)
    norm = {b: sqrt(fsum(raw[x, b]**2 for x in signs)) for b in signs}
    mu = {-1: prob, 1: 1-prob}
    joint = {(x, b): mu[b]*(raw[x, b]/norm[b])**2
             for x, b in product(signs, repeat=2)}
    assert isclose(fsum(joint.values()), 1, abs_tol=1e-13)
    # Reconstruct by transfer multiplication, using four separated terms.
    reconstructed = []
    for x in signs:
        row = []
        for b in signs:
            value = 0
            for m, n in product((0, 1), repeat=2):
                coefficient = (cosh(h), sinh(h))[m]*(cosh(g), sinh(g))[n]
                for y in signs:
                    left = fsum(p(1, x, u)*p(j-1, u, y)*x**m*u**n for u in signs)
                    right = fsum(p(k-j, y, z)*terminal(z, b)*b**m*z**n
                                 for z in signs)
                    value += coefficient*left*right
            assert isclose(value, raw[x, b], rel_tol=1e-12)
            row.append(value*sqrt(mu[b])/norm[b])
        reconstructed.append(row)
    # Use the actual largest terminal column norm to check the seam factor.
    def col(b, d):
        return sqrt(fsum(fsum(p(d, y, z)*terminal(z, b) for z in signs)**2
                         for y in signs))/norm[b]

    for b in signs:
        weight = j/(k-1)
        assert col(b, k-j) <= col(b, 1)**weight * col(b, k)**(1-weight)+1e-12
    const = exp(abs(h)+abs(g))*max(col(b, k-j) for b in signs)
    trace = 1+r**(2*j)
    marginal = [fsum(joint[x, b] for b in signs) for x in signs]
    mi = entropy(marginal)+entropy(mu.values())-entropy(joint.values())
    cap = [max(joint[x, b]/mu[b] for b in signs) for x in signs]
    assert max(cap) <= const**2 * trace/2 + 1e-12
    assert mi <= log(fsum(cap)) + 1e-12
    matrix_norm = nuclear(reconstructed)
    # Eigenvalues from the partial trace, separately using the joint law.
    off = fsum(sqrt(joint[-1, b]*joint[1, b]) for b in signs)
    gap = sqrt((marginal[0]-marginal[1])**2+4*off*off)
    spectrum = [(1+gap)/2, max(0, (1-gap)/2)]
    assert isclose(matrix_norm, fsum(map(sqrt, spectrum)), abs_tol=1e-10)
    assert mi <= entropy(spectrum) + 1e-12
    assert entropy(spectrum) <= 2*log(matrix_norm)+1e-12
    assert matrix_norm <= sqrt(trace)*const + 1e-12
    return matrix_norm > sqrt(trace)*max(col(b, k-j) for b in signs) + 1e-10


if __name__ == "__main__":
    budget()
    assert nuclear(((1, 1), (1, 0))) == sqrt(5) > nuclear(((1, 1), (1, 1)))
    n = failures = 0
    for radius, cut, dh, dg, weight in product(
            (0.08, 0.45, 0.97), (1, 2, 4), (-0.7, 0.2, 0.9),
            (-0.4, 0.1, 0.6), (0.01, 0.5, 0.92)):
        failures += compare(radius, cut, cut+3, dh, dg, weight)
        n += 1
    assert failures > 0
    print("binary strips", n, "path sums, factorizations and spectral inequalities")
    print("seam coefficient needed in", failures, "norm tests")
    print("pointwise order fails for trace norm on two-by-two matrices")
    print("peak resident bytes", budget(), file=sys.stderr)
