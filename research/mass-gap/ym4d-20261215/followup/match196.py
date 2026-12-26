"""Finite controls for MV196. Python 3 and NumPy. No Wilson estimates."""
import math
import numpy as np

def power(a, k):
    return np.linalg.matrix_power(a, k)

def heat(a, k):
    return math.log(np.trace(power(a, k)))

def cylinder(width):
    # Positive 2D Ising site transfer, anisotropic to separate the cuts.
    rows = 2 * ((np.arange(2**width)[:, None] >> np.arange(width)) % 2) - 1
    v = 0.5 * .29 * np.sum(rows * np.roll(rows, 1, axis=1), axis=1)
    t = np.exp(v[:, None] + .41 * (rows @ rows.T) + v[None, :])
    values, vectors = np.linalg.eigh(t)
    return t / values[-1], math.log(values[-1]), rows[:, 1], abs(vectors[:, -1])

def marked(t, spin, h):
    # Ordered (++,+-,-+,--) pair on interior times 1,2 with bad event +-.
    mask = (spin[:, None] == 1) & (spin[None, :] == -1)
    return t @ (t * np.exp(-h * mask)) @ t

def check_slab():
    # One spatial direction, so 8 is replaced by 2 in (2).
    s, d, horizon, hold, w, q, h = 8, 6, 42, 13, 3, 3, 1.16
    u, lu, z, _ = cylinder(s)
    t, lt, y, psi = cylinder(d)
    assert s % d and (horizon - hold) % (2 * q * w)
    def pressure(a, logtop, width):
        return (horizon * logtop + heat(a, horizon)) / (width * horizon)
    pp = pressure(t, lt, d) - pressure(u, lu, s)
    assert pp > 0
    cost = s / (d*(s//d)) * horizon * d * pp + heat(t, hold) - heat(t, horizon)
    a = 2*((horizon-hold)//(2*q*w))
    left = np.trace(power(marked(u,z,h/2),q) @ power(u,horizon-w*q))
    iq = left / np.trace(power(u,horizon))
    k = marked(t,y,h)
    f, sv, gt = np.linalg.svd(k)
    assert np.linalg.norm(k-k.T) > 1e-5
    assert -math.log(sv[0]) <= cost/(a*q) - 2*math.log(iq)/q + 1e-12
    f, g = abs(f[:,0]), abs(gt[0,:])
    loss = 1-sv[0]
    assert abs(f @ k @ g - sv[0]) < 1e-12
    tw = power(t,w)
    v = max((f,g), key=lambda vec: vec @ tw @ vec)
    assert 1 - v @ tw @ v <= loss + 1e-12
    # Evaluate bad probability by separate marginalization over middle links.
    bad_from_start = t @ ((y == 1) * (t @ ((y == -1) * (t @ psi))))
    prob = (v*v) @ (bad_from_start / psi)
    assert math.sqrt(prob) <= math.sqrt(loss/(-math.expm1(-h))+math.sqrt(2*loss))+math.sqrt(2*loss)
    print('two-dimensional slab, spatial and time remainders, singular endpoints')

def check_reserve():
    # Original and comparison space identical. Condition a 2-state loop to close.
    p, horizon, hold, q, w, h = .01, 24, 8, 2, 3, .8
    t = np.array([[1-p,p],[p,1-p]])
    def flip(lam):
        return t @ np.array([[1-p,p*math.exp(-lam)],[p*math.exp(-lam),1-p]]) @ t
    iq = np.trace(power(flip(h/8),q) @ power(t,horizon-q*w)) / np.trace(power(t,horizon))
    lhs = -math.log(np.linalg.norm(flip(h),2))
    skipped = -8*math.log(iq)/q
    a = 2*((horizon-hold)//(2*q*w))
    assert skipped < lhs <= skipped + (heat(t,hold)-heat(t,horizon))/(a*q)
    print('dropping the trace reserve fails on a conditioned loop')

def check_labels():
    # Nondisjoint columns with small overlaps. Compare to a QR compression.
    k = 3
    t = np.array([[.96,.03,.01],[.03,.93,.04],[.01,.04,.95]])
    t = np.kron(t, np.array([[.75,.25],[.25,.75]]))
    c = np.repeat(np.eye(k), 2, axis=0) + np.arange(18).reshape(6,3)/1e3
    c /= np.linalg.norm(c,axis=0)
    gram = c.T @ c
    q, _ = np.linalg.qr(c)
    b = np.eye(len(t)) - t
    budget = np.trace(c.T @ b @ c)
    trace = np.trace(q.T @ b @ q)
    assert sum(np.linalg.eigvalsh(b)[:k]) <= trace + 1e-12
    assert budget < trace <= budget / min(np.linalg.eigvalsh(gram))
    # 17 states at the minimizing period. Count all eigenvalue multiplicities.
    x = math.log(48)
    r = math.exp(-x)
    u = r*np.eye(17)+(1-r)*np.ones((17,17))/17
    assert x/4 + math.log(np.trace(u)) > math.log(2)
    assert x/4 + math.log(1+r) < x/4 + math.log(np.trace(u))
    print('label trace needs the Gram factor, absolute heat counts all 17 states')

if __name__ == '__main__':
    check_slab()
    check_reserve()
    check_labels()
