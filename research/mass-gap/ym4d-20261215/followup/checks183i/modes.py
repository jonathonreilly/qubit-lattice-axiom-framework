"""RP, SL, TT, MV. Direct precision matrices and an independent change of variables."""
import math
import numpy as np
from scipy.integrate import quad
from scipy.spatial.transform import Rotation

# Double precision. Moderate matrices away from zero frequency.
def logdet(a):
    return 2*np.log(np.diag(np.linalg.cholesky(a))).sum()


def cycle(n, w):
    return 2*np.cosh(w)*np.eye(n) - np.roll(np.eye(n), 1, 0) - np.roll(np.eye(n), -1, 0)


def sub(cov, indices):
    return cov[np.ix_(indices, indices)]


def kl(c, p):
    return (np.trace(np.linalg.solve(p, c))-len(c)-logdet(c)+logdet(p))/2


def pair(n, m, l, w):
    z = np.sinh((m-n)*w/2)/np.sinh(n*w/2)
    r = [z*np.cosh(l*w/2)/np.cosh((m-l)*w/2),
         -z*np.sinh(l*w/2)/np.sinh((m-l)*w/2)]
    return sum(t - np.log1p(t) for t in r)/2


def trial(n, k, sign, h, w):
    i = n//2 + sign*k
    m, l = 2*i, i-h
    q = np.linalg.inv(cycle(n, w))
    p = np.linalg.inv(cycle(m, w))
    pins = [0, i]
    # Splice the true pin law into the two conditionally independent reference arms.
    a = sub(q, pins)
    b = sub(p, pins)
    transfer = p[:, pins] @ np.linalg.inv(b)
    changed = p + transfer @ (a-b) @ transfer.T
    tips = [h, m-h, i]
    cost = kl(changed, p) - kl(sub(changed, tips), sub(p, tips))
    retained = kl(sub(q, [0, l]), sub(p, [0, l]))
    cap = kl(a, b) - retained
    # Compute the two overlapping marginal likelihood tilts by precision insertion.
    ref = sub(p, tips)
    diff = np.linalg.inv(sub(q, [0, l])) - np.linalg.inv(sub(p, [0, l]))
    base = np.linalg.inv(ref)
    single = base.copy()
    single[np.ix_([0, 2], [0, 2])] += diff
    avg = (single + single[[1, 0, 2]][:, [1, 0, 2]])/2
    gain = (logdet(avg)-logdet(single))/2
    av = np.linalg.inv(avg)
    x = np.array([1, -1, 0])/np.sqrt(2)
    y = np.array([1, 1, 0])/np.sqrt(2)
    z = np.array([0, 0, 1])
    v = -diff[0, 0]*y/2 - diff[0, 1]*z/np.sqrt(2)
    predicted_gain = -np.log1p(-(x @ av @ x)*(v @ av @ v))/2

    # Transform the entire path. The time ramp includes both arms and just one start.
    ds = np.linalg.inv(b)-np.linalg.inv(a)
    score = np.zeros(m)
    score[pins] = ds[0]
    taper = np.maximum(1-np.minimum(np.arange(m), m-np.arange(m))/h, 0)
    move = np.eye(m) - h/2*np.outer(taper, score)
    lower = kl(changed, p) - kl(move @ changed @ move.T, p)
    assert lower <= cost+3e-11 and cost <= cap-gain+3e-11
    assert gain > 0 and cap-gain < cap and cost > 0
    # Splitting the two determinants would count the initial Jacobian twice.
    wrong = lower + logdet(move @ move.T)/2
    rho = np.sinh(k*w)/np.sinh(n*w/2)
    xi = rho**2*np.sinh(w)*(1/np.tanh(i*w)+1/np.tanh((n-i)*w))
    error = max(abs(kl(a, b)-pair(n, m, i, w)), abs(retained-pair(n, m, l, w)),
                abs(kl(changed, p)-kl(a, b)), abs(predicted_gain-gain),
                abs(score @ changed @ score-xi))
    return error, wrong-cost, np.array([lower, cost, cap-gain, cap])/(h*xi/4)


rows = [trial(n, k, sign, h, w) for n, k, w in [(14, 1, .12), (24, 4, .08), (36, 2, .24)]
        for sign in (-1, 1) for h in (1, 2, 3)]
error = max(x[0] for x in rows)
overshoot = max(x[1] for x in rows)
assert error < 3e-11 and overshoot > 1e-5
print("cyclic matrices", len(rows), "max error", error, "extra determinant overshoot", overshoot)
for sign in (-1, 1):
    ratios = trial(144, 1, sign, 1, 2/144)[2]
    print("finite ratios to h Xi/4, sign", sign, "shift, exact, two tips, one tip", ratios)
    assert np.max(abs(ratios-[1, 1, 1, 2])) < .09

# Three frames with noncommuting transports and unequal couplings. Keep
# all interior coordinates and insert the marginal tilt in the full precision.
def twisted(n, w, rotations):
    g = np.kron(cycle(n, w), np.eye(3))
    for t, r in rotations.items():
        u = slice(3*t, 3*t+3)
        v = slice(3*((t+1) % n), 3*((t+1) % n)+3)
        g[u, v], g[v, u] = -r, -r.T
    return g


r1, r2, r3 = Rotation.from_rotvec([[.3, -.1, .7], [-.7, .4, 0], [1, .3, .6]]).as_matrix()
assert np.linalg.norm(r1@r2-r2@r1) > .1
w, n, h = .15, 18, 2
for m in (14, 22):
    i = m//2
    l = i-h
    d = (np.linalg.inv(sub(np.linalg.inv(cycle(n, w)), [0, l]))
         - np.linalg.inv(sub(np.linalg.inv(cycle(m, w)), [0, l])))
    mats = [twisted(m, w, {}), twisted(m, w, {0: r1, h: r2, i: r3})]
    for a, rotations in zip(mats, [(np.eye(3), np.eye(3)), (r2, r3.T)]):
        for t, rot in zip((h, m-h), rotations):
            t0 = slice(3*t, 3*t+3)
            t1 = slice(3*i, 3*i+3)
            a[t0, t0] += d[0, 0]*np.eye(3)/2
            a[t1, t1] += d[1, 1]*np.eye(3)/2
            a[t0, t1] += d[0, 1]*rot/2
            a[t1, t0] += d[0, 1]*rot.T/2
    gap = logdet(mats[1])-logdet(mats[0])
    assert gap > 1.e-5
    print("twisted log determinant excess", m, gap)

# Direct quadrature instead of the integration by parts and zeta sum in SL.
def radial(x):
    return 3*x**4/(math.pi**2*math.sinh(x/2)**2)


pin = quad(lambda x: radial(x)/2, 0, 85, epsrel=1.e-12)[0]
strip = quad(lambda x: radial(x)*x/(2*math.tanh(x/2)), 0, 85, epsrel=1.e-12)[0]
assert abs(pin-8*math.pi**2/5) < 1.e-9 and abs(strip-8*math.pi**2) < 1.e-9
print("radial integrals through 85", pin, strip, "ratio", strip/pin)
