"""SC254. Finite controls only. Run with assertions and one BLAS thread."""
from itertools import combinations, product
from math import cos, exp, log, sin, sqrt
import numpy as np


def axial():
    # Build the free curl directly, including the final edges and a longer time.
    sides = (4, 4, 4, 6)
    sites = list(product(*(range(n+1) for n in sides)))

    def inside(x):
        return all(0 < k < n for k, n in zip(x, sides))

    def step(x, i):
        return tuple(k + (i == j) for j, k in enumerate(x))

    edges = [(x, i) for x in sites for i in range(4) if x[i] < sides[i]
             and (inside(x) or inside(step(x, i)))]
    index = {e: j for j, e in enumerate(edges)}
    faces = [(x, i, j) for x in sites for i, j in combinations(range(4), 2)
             if x[i] < sides[i] and x[j] < sides[j]]
    curl = np.zeros((len(faces), len(edges)))
    for row, (x, i, j) in enumerate(faces):
        for a, b, sign in ((x, i, 1), (step(x, i), j, 1),
                           (step(x, j), i, -1), (x, j, -1)):
            if (a, b) in index:
                curl[row, index[a, b]] = sign

    interior = [x for x in sites if inside(x)]
    grad = np.array([[int(step(x, i) == y) - int(x == y)
                      for y in interior] for x, i in edges], dtype=float)
    assert not (curl @ grad).any()
    lap = curl.T @ curl + grad @ grad.T
    spectrum = []
    for i in range(4):
        for k in product(*(range(int(i != j), n) for j, n in enumerate(sides))):
            spectrum.append(sum(4*sin(np.pi*k[j]/(2*sides[j]))**2
                                for j in range(4)))
    assert np.allclose(sorted(spectrum), np.linalg.eigvalsh(lap), atol=1e-10)

    free = [j for j, (x, i) in enumerate(edges) if i or x[0] == sides[0]-1]
    c = curl[:, free]
    off = [(edges[j][0], edges[j][1]) for j in free]
    k = np.linalg.inv(c.T @ c)
    p = faces.index(((2, 2, 2, 2), 1, 2))
    p0 = np.linalg.solve(lap, curl[p])
    lifted = k @ c[p]
    assert np.allclose(c @ lifted, curl @ p0, atol=1e-11)
    assert 0 < c[p] @ lifted < 0.5
    terminal = [j for j, (_, i) in enumerate(off) if i == 0]
    # A column adjacent to a terminal face detects wrongly pinning the last links.
    h = faces.index(((3, 2, 2, 2), 0, 1))
    wrong = np.delete(c, terminal, axis=1)
    assert c[h] @ k @ c[h] > wrong[h] @ np.linalg.solve(
        wrong.T @ wrong, wrong[h]) + 1e-3

    # Rotate the minimum norm extension and re-minimize. Dropping the extra
    # energy term would predict an isometry even for time-varying rotations.
    obs = [j for j, (x, i) in enumerate(off) if x[0] == 2 and
           x[1] in (1, 2) and x[2] == 2 and i in (1, 3) and 1 <= x[3] <= 4]
    observed = k[np.ix_(obs, obs)]
    metric = np.kron(np.linalg.inv(observed), np.eye(2))
    times = np.array([off[j][0][3] for j in obs])
    def excess(rate):
        a = np.zeros_like(metric)
        for j, t in enumerate(times):
            angle = 2.3 + t*rate
            a[2*j:2*j+2, 2*j:2*j+2] = (
                (cos(angle), -sin(angle)), (sin(angle), cos(angle)))
        # Determinant factors over the 2-by-2 diagonal blocks.
        assert all(abs(a[i,i]*a[i+1,i+1] - a[i+1,i]*a[i,i+1] - 1) < 1e-13
                   for i in range(0, len(a), 2))
        return np.trace(np.linalg.solve(metric, a.T @ metric @ a))-len(a)
    assert abs(excess(0)) < 1e-10
    assert excess(0.1) > 1e-6
    assert 3.9 < excess(0.1)/excess(0.05) < 4.1
    print("axial lift, Dirichlet spectrum, terminal control and changing frame passed")


def entropy():
    # Untruncated trial with x replaced and y retained. Direct bivariate
    # Gaussian KL from determinant and trace versus conditional subtraction.
    s, c, t, b = 1.07, 0.14, 0.91, 0.21
    cov = np.array([[s*s+c*c, c], [c, 1.]])
    inv = np.linalg.inv(cov)
    trial = np.diag([t*t, 1.])
    def det2(a):
        return a[0, 0]*a[1, 1]-a[0, 1]*a[1, 0]
    direct = (np.trace(inv @ trial) + b*b*inv[0, 0] - 2
              + log(det2(cov)/det2(trial)))/2
    forward = (s*s+c*c-1-log(s*s))/2
    paid = (t*t+b*b-1-log(t*t))/2
    delta = (np.trace((inv - np.eye(2)) @ (trial-cov))
             + b*b*(inv[0, 0]-1))/2
    assert abs(paid - forward + delta - direct) < 1e-12
    assert abs(paid + delta - direct) > 0.01
    # Replacing the marginal KL for the conditional one misses the correlations.
    marginal = (cov[0, 0]-1-log(cov[0, 0]))/2
    assert abs(paid - marginal + delta - direct) > 0.005
    # A displaced latent layer has large full cost at fixed observed cost.
    assert paid + 100 * 0.5 > 100*paid
    print("conditional subtraction and marginal substitution control passed")


def mul(a, b):
    return np.r_[a[0]*b[0] - a[1:]@b[1:],
                 a[0]*b[1:]+b[0]*a[1:]+np.cross(a[1:], b[1:])]


def inv(a):
    return a * np.array([1, -1, -1, -1])


def frames():
    rng = np.random.default_rng(254)
    def unit():
        x = rng.normal(size=4)
        return x/np.linalg.norm(x)
    phi, diff, b, w = rng.normal(size=(4, 3))
    phi *= 90
    g = unit()
    def err(lam):
        def q(x):
            return np.r_[sqrt(1-x@x/lam**2), x/lam]
        def ex(x):
            u = np.linalg.norm(x)
            return np.r_[cos(u/lam), sin(u/lam)*x/u]
        nxt = mul(inv(q(b)), g)
        v1 = mul(ex(phi + diff), g)
        v2 = mul(ex(phi), nxt)
        word = mul(mul(v1, q(w)), inv(v2))
        rot = mul(mul(g, q(w)), inv(g))
        restored = mul(mul(inv(v1), word), v2)
        assert np.allclose(restored, q(w), atol=1e-12)
        val = lam*(word-rot)[1:]
        assert np.linalg.norm(val - diff + b) > 0.1
        return np.linalg.norm(val - diff - b)
    assert 1.99 < err(2**16)/err(2**17) < 2.01
    print("quaternion increment, inverse order and first variation passed")


def parity():
    bits = list(product((0, 1), repeat=6))
    signs = np.array([(-1)**sum(x) for x in bits])
    m = 41
    r = exp(-1/m**2)
    kernel = (1 + r*np.outer(signs, signs))/len(signs)
    assert np.min(np.linalg.eigvalsh(kernel)) > -1e-12
    assert np.allclose(np.linalg.matrix_power(kernel, m) @ signs,
                       exp(-1/m)*signs)
    for missing in range(6):
        for x in bits:
            same = [i for i, y in enumerate(bits)
                    if all(x[j] == y[j] for j in range(6) if j != missing)]
            assert len(same) == 2 and sum(signs[same]) == 0
            assert np.allclose(kernel[:, same].sum(axis=1), 2/len(bits))
    assert np.allclose(kernel[signs > 0][:, signs > 0].sum(axis=1), (1+r)/2)
    print("parity hides on every proper subset and survives a physical stride")


if __name__ == "__main__":
    axial()
    entropy()
    frames()
    parity()
