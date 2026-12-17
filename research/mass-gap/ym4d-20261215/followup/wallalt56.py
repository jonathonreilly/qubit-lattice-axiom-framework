"""Finite falsification checks for WA56. No Wilson samples or fit."""
from fractions import Fraction as F
from itertools import product, combinations
import math
import numpy as np


def wall_seam():
    """Abelian x-link log z*eps, all other logs zero, embedded in SU(2)."""
    for b in (4, 9, 21):
        eps = F(1, 1000*b*b)
        top = list(product(range(b+1), repeat=2))
        rim = [(x, y) for x, y in top if x in (0, b) or y in (0, b)]
        tentative = {(x, y): x*b*eps for x, y in top}
        mismatch = {v: -tentative[v] for v in rim}
        extension = {v: min(mismatch[w] + b*eps*(abs(v[0]-w[0])+abs(v[1]-w[1]))
                            for w in rim) for v in top}
        repaired = {v: tentative[v]+extension[v] for v in top}
        assert all(g == 0 for g in repaired.values())
        naive = {v: 0 if v in rim else tentative[v] for v in top}
        last = (b-1, 1), (b, 1)
        assert naive[last[0]] + b*eps - naive[last[1]] == b*b*eps
    print("top seam in units of b*delta, b=21: naive 21, extended 1")


def curl(b, r):
    """Assemble oriented linear face sums in 3+1 dimensions directly."""
    dims = b, b, b, r
    variables = {}
    times = []

    def index(v, axis):
        x, y, z, t = v
        if axis != 3 and t in (0, r):
            return None
        if any(v[i] in (0, b) for i in range(3) if i != axis):
            return None
        key = (x, y, -1 if axis == 2 else z, t, axis)
        if key not in variables:
            variables[key] = len(variables)
            times.append(t)
        return variables[key]

    def shift(v, axis):
        return tuple(k+(i == axis) for i, k in enumerate(v))

    def coefficient(axis):
        return 1 / math.sqrt(b) if axis == 2 else 1

    rows = []
    for v in product(*(range(m+1) for m in dims)):
        for a, d in combinations(range(4), 2):
            if v[a] == dims[a] or v[d] == dims[d]:
                continue
            rows.append([(index(v, a), coefficient(a)),
                         (index(shift(v, a), d), coefficient(d)),
                         (index(shift(v, d), a), -coefficient(a)),
                         (index(v, d), -coefficient(d))])
    mat = np.zeros((len(rows), len(variables)))
    for i, row in enumerate(rows):
        for j, value in row:
            if j is not None:
                mat[i, j] += value
    h = mat.T @ mat
    times = np.array(times)
    lower = np.linalg.eigvalsh(h)[0]
    assert lower > b**-2
    assert not np.any(h[np.abs(times[:, None]-times[None, :]) > 1])
    for alpha in (.1, 8):
        weights = np.exp(alpha * times / b)
        h1 = weights[:, None] * h / weights[None, :]
        bound = np.linalg.eigvalsh((h1+h1.T)/2)[0]
        if alpha == .1:
            assert bound > .5*lower
            # The full-space Gaussian covariance is H^{-1}.
            cov = np.linalg.inv(h)
            c = cov * weights[None, :] / weights[:, None]
            assert np.linalg.norm(c, 2) <= (1+1e-12)/bound
            small = bound
        else:
            assert bound < 0
    print("curl b=%d r=%d n=%d: min %.6f, tilted %.6f, excessive tilt %.6f"
          % (b, r, len(variables), lower, small, bound))


def multiply(a, b):
    aw, ax, ay, az = a
    bw, bx, by, bz = b
    return (aw*bw-ax*bx-ay*by-az*bz, aw*bx+ax*bw+ay*bz-az*by,
            aw*by+ay*bw+az*bx-ax*bz, aw*bz+az*bw+ax*by-ay*bx)


def face_curvature(b, scale=.04):
    """Full checkerboard XY contribution via quaternion second derivatives.

    Compute all parity types and weight by actual multiplicity. Also compute
    z,t crossings where both base links agree, except at the fixed ends.
    """
    u = scale / b
    sinc = math.sin(u)/u
    s = np.arange(b+1)
    # Multiplicities over little squares agree for both coordinate axes.
    cells = [(0, 1), (1, b//2-1), (2, b//2-1), (b-1, 1)]
    assert b % 2 == 0
    for x, count in cells:
        matches = [v for v in s[:-1] if (v in (0, b-1), v % 2)
                   == (x in (0, b-1), x % 2)]
        assert count == len(matches)
    def phi(x, y):
        return ((-1)**x, (-1)**y) if 0 < x < b and 0 < y < b else (0, 0)

    def jet(a, dx, dy):
        # exp(a*k + t*(dx*i+dy*j)) at t=0 to second derivative.
        r2 = dx*dx+dy*dy
        factor = math.sin(a)/a if a else 1
        w = math.cos(a)
        z2 = (w-factor)*r2/a if a else 0
        return [(w, 0, 0, math.sin(a)), (0, dx*factor, dy*factor, 0),
                (-factor*r2, 0, 0, z2)]

    def product_jet(j, k):
        return [tuple(sum(math.comb(d, p)*multiply(j[p], k[d-p])[i]
                          for p in range(d+1)) for i in range(4))
                for d in range(3)]

    xy = penalty = link_norm = boundary_norm = 0
    for x, nx in cells:
        for y, ny in cells:
            vertices = [(x, y), (x+1, y), (x+1, y+1), (x, y+1), (x, y)]
            loop = jet(0, 0, 0)
            norm = curl_a = 0.
            for v, w in zip(vertices, vertices[1:]):
                a = -(w[0]-v[0])*u*(-1)**(x+v[1]) if 0 < v[1] < b else 0
                dx, dy = (j-i for i, j in zip(phi(*v), phi(*w)))
                loop = product_jet(loop, jet(a, dx, dy))
                norm += dx*dx+dy*dy
                curl_a += a
                # Each nonzero xy edge appears twice. z,t costs at the
                # first/last layer use a fixed identity link on one side.
                ratio = sinc if a else 1
                link_norm += .5*nx*ny*ratio**2*(dx*dx+dy*dy)
                boundary_norm += .5*nx*ny*ratio*(dx*dx+dy*dy)
            xy -= nx*ny*loop[2][0]
            penalty += nx*ny*2*b*b*max(abs(curl_a)-.01/b**2, 0)**2*norm
    wave = np.sin(math.pi*s/b)
    wave[0] = wave[-1] = 0
    w2 = wave @ wave
    dz = np.diff(wave)
    other = 2*w2*(link_norm*(dz[1:-1]@dz[1:-1])
                  +boundary_norm*(dz[0]**2+dz[-1]**2))
    raw = xy*w2*w2+other
    with_penalty = raw+penalty*w2*w2
    print("b=%d raw action Hessian / b^3 %.8f, with test penalty %.8f"
          % (b, raw/b**3, with_penalty/b**3))
    assert raw < 0 < with_penalty
    return raw/b**3


def pair_orders():
    # Raw products versus independent bond ratios after the two GB orders add.
    g = ((4, 3), (3, 4))
    bad = ((1, 8), (2, 1))
    def joint(i, j):
        return g[i][j]*bad[1-i][1-j] + bad[i][j]*g[1-i][1-j]
    assert joint(0, 0) == joint(1, 1) and joint(0, 1) == joint(1, 0)
    assert g[0][1]*bad[1][0] != g[1][0]*bad[0][1]
    size = 5
    numerator = denominator = 0
    for path in product(range(2), repeat=size):
        a = (0,)+path
        mass = math.prod(joint(i, j) for i, j in zip(a, a[1:]))
        numerator += (-1)**path[-1]*mass
        denominator += mass
    bias = F(joint(0, 0)-joint(0, 1), joint(0, 0)+joint(0, 1))
    assert F(numerator, denominator) == bias**size
    print("mixed labels: exact 5-step bias", bias**size, "single assignment fails")


if __name__ == "__main__":
    wall_seam()
    curl(3, 5)
    pair_orders()
    h1, h2 = [face_curvature(b) for b in (512, 32768)]
    assert abs(h2 + 8*.04) < abs(h1 + 8*.04) < .1
