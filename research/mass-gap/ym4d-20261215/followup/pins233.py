"""AP233 finite self-checks. Python 3 and NumPy. No asymptotic Wilson inference."""

from itertools import product
import math
import numpy as np


def close(actual, expected, tol=2e-11):
    assert np.allclose(actual, expected, rtol=tol, atol=tol), (actual, expected)


def graph(rows, weights=None):
    """Posterior step on pin indices, given conditional masses on records."""
    rows = np.asarray(rows, dtype=float)
    n = len(rows)
    prior = np.ones(n) / n if weights is None else np.asarray(weights)
    close(rows.sum(axis=1), 1.0)
    close(prior.sum(), 1.0)
    m = prior @ rows
    assert (m > 0).all()
    g = (rows / m) @ rows.T * prior[None, :]
    flow = g * prior[:, None]
    close(g.sum(axis=1), 1.0)
    close(flow, flow.T)
    s = np.linalg.eigvalsh(flow / np.sqrt(np.outer(prior, prior)))[-2]
    # Independent calculation on the space of records.
    k = (rows.T * prior) @ rows / np.sqrt(np.outer(m, m))
    close(np.linalg.eigvalsh(k)[-2], s)
    return g, s


def cuts(g):
    n = len(g)
    best = 1.0
    # The two sides are interchangeable, so put index 0 on one side.
    for bits in product((False, True), repeat=n - 1):
        a = np.array((True,) + bits)
        j = a.sum()
        if j < n:
            best = min(best, g[a][:, ~a].sum() / (j * (1.0 - j / n)))
    s = np.linalg.eigvalsh(g)[-2]
    assert 1 - s - 1e-12 <= best <= 2 * math.sqrt(2 * max(0.0, 1 - s)) + 1e-12
    return best


def su2_star(order):
    # Probability Haar on SU(2) gives scalar part density 2 sqrt(1-t^2)/pi.
    # Use Gaussian quadrature of the second kind. Exterior assignments
    # 6 positive staples and 2 positive, 4 negative give fields 6,-2.
    angle = np.arange(1, order + 1) * math.pi / (order + 1)
    w = 2 * np.sin(angle)**2 / (order + 1)
    t = np.cos(angle)
    close(w.sum(), 1.0)
    close(w @ t**2, 0.25)
    beta = 0.7
    raw = w * np.exp(beta * (np.array([[6], [-2]]) * t - 6))
    rows = raw / raw.sum(1, keepdims=True)
    prior = np.array([0.3, 0.7])
    _, s = graph(rows, prior)
    # Independent binary Bayes error identity. No eigenvalue computation.
    overlap = (rows[0] * rows[1] / (prior @ rows)).sum()
    close(s, 1 - overlap)
    # Wrong control. Normalizing all joint weights once changes the pin law.
    uncorrected_prior = prior * raw.sum(1)
    uncorrected_prior /= uncorrected_prior.sum()
    assert abs(uncorrected_prior[0] - prior[0]) > 0.1
    _, bad = graph(rows, uncorrected_prior)
    assert abs(s - bad) > 0.005
    return s, bad


def channel(x):
    return np.array([[1+x, 1-x], [1-x, 1+x]]) / 2


def products():
    x = 0.37
    a = channel(x)
    for j in (1, 2, 3):
        g, s = graph(a)
        close(s, x*x)
        close(cuts(g), 1 - x*x)
        close(np.trace(g), (1 + x*x)**j)
        close(np.sqrt(a[0] * a[-1]).sum(), (1 - x*x)**(j/2))
        a = np.kron(a, channel(x))

    p = 1e-6
    eps = p*p
    labels = channel(1 - 2*eps)
    _, s = graph(labels, [1-p, p])
    y = eps + p*(1-2*eps)
    close(s, p*(1-p)*(1-2*eps)**2/(y*(1-y)))
    assert s > .99999 and (1-p)**1000 > .998
    _, missed = graph(labels[[0, 0, 0]])
    close(missed, 0.0)


def grid():
    # Enumerate a small hidden list. Sharing its index instead of the list
    # keeps the whole moving part. A shared static label is unchanged.
    x, j = .8, 5
    lists = np.asarray(list(product((0, 1), repeat=j)))
    a = channel(x)[lists]
    q = a.mean(1)
    _, averaged = graph(q)
    close(averaged, x*x/j)
    _, common_index = graph(a.reshape(-1, 2))
    close(common_index, x*x)
    _, shared = graph(np.kron(channel(1.0), q))
    close(shared, 1.0)
    assert common_index > 4 * averaged
    # Three static classes and one moving coordinate per list.
    records = np.kron(np.eye(3), q)
    index_graph, _ = graph(records)
    vals = np.linalg.eigvalsh(index_graph)
    close(vals[-3:], np.ones(3))
    close(vals[-6:-3], np.full(3, x*x/j))
    # Unselected trace of C-Q against pi. The component law is supported
    # on its label with a fair sign, hence its conditional trace is smaller.
    pi = records.mean(axis=0)
    comp = np.kron(np.eye(3), np.full_like(q, .5))
    trace_error = (((records - comp)**2 / pi).sum(axis=1)).mean()
    close(trace_error, np.trace(index_graph)-3)
    close(trace_error, 3*x*x/j)
    # Complementary actual pin sets, with a deliberately unequal prior.
    part = np.arange(len(records)) % 5 == 1
    t = part.mean()
    left, right = records[part].mean(0), records[~part].mean(0)
    flow = index_graph[part][:,~part].sum() / (part.sum()*(1-t))
    close(flow, np.sum(left*right/pi))
    close(flow, 1-t/(1-t)*np.sum((left-pi)**2/pi))
    # Exact offset multiplicities for covariance (1 + distance^2)^(-1).
    # It is a positive mixture of Gaussian covariance functions.
    scaled = []
    for l in (4, 8, 16, 32):
        z = np.arange(1-l, l)
        w = l - abs(z)
        counts = np.einsum('i,j,k->ijk', w, w, w)
        close(counts.sum(), l**6)
        r2 = z[:, None, None]**2 + z[None, :, None]**2 + z[None, None, :]**2
        avg = np.sum(counts / (1+r2)) / l**6
        scaled.append(l*l*avg)
    assert min(scaled) > 0.25 and max(scaled) < 30
    return scaled


def signed():
    # The same finite lists supply all three blocks in (9).
    a = np.array([[.8,.1,.1],[.1,.5,.4],[.4,.2,.4]])
    b = a[[2,1,0]]
    q = np.array([[.2,.6,.2],[.4,.1,.5],[.6,.2,.2]])
    n = len(q)
    rows = np.vstack((a,b,q))
    p = rows.mean(0)
    v = rows / np.sqrt(n * p)
    direct = (a.T @ b / 2 + b.T @ a / 2 - q.T @ q) / n
    direct = direct / np.sqrt(np.outer(p,p))
    j = np.kron([[0,.5,0],[.5,0,0],[0,0,-1]], np.eye(n))
    vals, vecs = np.linalg.eigh(v @ v.T)
    root = (vecs * np.sqrt(np.maximum(vals, 0))) @ vecs.T
    target = np.linalg.eigvalsh(direct)
    close(np.linalg.eigvalsh(root @ j @ root), np.sort(np.r_[target, np.zeros(2*n)]))
    assert target[0] < -.01 and target[-1] > .01
    # An exact static label plus one reversible moving sign.
    for x in (0.0, 0.03, 0.67, 1.0):
        transfer = np.kron(np.eye(2), channel(x))
        static = np.kron(np.eye(2), channel(0))
        close(np.linalg.eigvalsh(transfer-static), [0,0,x,x])
        close(np.linalg.eigvalsh(transfer)[-2], 1.0)
    for k in (4,8,16):
        y = k*k
        close(-math.log(math.exp(-.3*y))/y, .3)
        close(-math.log((1+y)**-2)/y, 2*math.log1p(y)/y)


if __name__ == '__main__':
    pair = su2_star(64)
    close(pair, su2_star(128))
    products()
    scaled = grid()
    signed()
    print('SU(2) star norms with and without the correct pin weights:', pair)
    print('Scaled dependent-grid variances:', scaled)
    print('Passed finite posterior cuts, rare omission, shared labels and signed blocks.')
