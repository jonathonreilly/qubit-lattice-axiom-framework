"""FC43 finite algebra checks. Linear feature, discrete gauge orbits, no Wilson sampling."""
import itertools
import numpy as np

beta = 2.25
lam = 1.4
n = 6
points = np.array([(a * sx, b * sy) for a, b in [(0.2, 0.9), (0.8, 0.3)]
                   for sx, sy in itertools.product([-1, 1], repeat=2)])
f = points[:, 0]
d = f[None, :] - f[:, None]
k = np.exp(beta * (points @ points.T - 1))
m = np.exp(-points[:, 0] ** 2)
T = m[:, None] * k * m[None, :]

def projector(fix_x):
    g = np.zeros_like(T)
    for i, (x, y) in enumerate(points):
        for j, (u, v) in enumerate(points):
            if abs(x) == abs(u) and abs(y) == abs(v) and (not fix_x or x == u):
                g[i, j] = 0.5 if fix_x else 0.25
    return g

H, P = projector(True), projector(False)
TH, T0 = T @ H, T @ P
assert np.allclose(H @ P, P) and np.allclose(H @ T, TH)
assert np.allclose(P @ T, T0) and np.allclose(f[:, None] * H, f * H)
assert not np.allclose(f[:, None] * P, f * P)
# Direct evaluation of inner products after shifting Gaussian feature labels.
def pairing(a, b):
    left = points + [a / (2 * beta), 0]
    right = points + [b / (2 * beta), 0]
    e = beta * (left @ right.T - 1) - (a * f[:, None] + b * f) / 2
    return H @ (m[:, None] * np.exp(e) * m) @ H

q = lam ** 2 / (4 * beta)
for a in (-lam, lam):
    assert np.allclose(pairing(a, a), TH * np.exp(q))
    assert np.allclose(pairing(a, -a), TH * np.exp(a * d - q))

def product(matrix, word):
    acc = np.eye(len(f))
    for s in word:
        acc = acc @ (matrix * np.exp(lam * s * d))
    return acc

def W(word):
    return np.trace(product(TH, word))

def rev(word):
    return tuple(-s for s in reversed(word))

def mirrored(interior):
    return (0,) + interior + (0,) + rev(interior)

z = W((0,) * n)
maxratio = 0
maxcut = 0
for w in itertools.product((-1, 0, 1), repeat=n):
    if w[0] == 0:
        continue
    # By cyclic invariance it suffices to test words cut at marked edge zero.
    p, t = w[1:n // 2], w[n // 2 + 1:]
    cost = q * (w[0] ** 2 + w[n // 2] ** 2)
    cut_upper = np.exp(2 * cost) * np.sqrt(W(mirrored(p)) * W(mirrored(t)))
    maxcut = max(maxcut, W(w) / cut_upper)
    maxratio = max(maxratio, W(w) / (z * np.exp(3 * q * np.dot(w, w))))
assert maxcut <= 1 + 1e-12 and maxratio < 1
print("marked cuts", 2 * 3 ** (n - 1), "maximum cut and penalized ratios",
      f"{maxcut:.10f} {maxratio:.10f}")

B = np.linalg.matrix_power(T0, n // 2)
zp = np.trace(B @ B)
# Uniform discrete gauge measure for the restored two-element orbit.
assert zp <= z <= 2 * zp
for h in range(1, n // 2 + 1):
    word = (1,) * h + (0,) * (n // 2 - h)
    A = product(TH, word)
    raw = np.trace(product(T, word) @ B)
    assert np.isclose(raw, np.trace(A @ B))
    aa = np.trace(A @ A.T)
    assert np.isclose(aa, W(word + rev(word)))
    wrong = W(word + tuple(reversed(word)))
    assert not np.isclose(aa, wrong)
    assert raw ** 2 <= aa * zp * (1 + 1e-12)
    assert raw / zp <= (z / zp) ** 0.5 * np.exp(3 * q * h)
    print("arc", h, "physical MGF, HS upper, wrong-sign squared norm / correct",
          f"{raw/zp:.9f} {(aa/zp)**.5:.9f} {wrong/aa:.9f}")
