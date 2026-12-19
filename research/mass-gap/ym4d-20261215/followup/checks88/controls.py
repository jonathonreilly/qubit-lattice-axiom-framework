"""Finite controls for GP88 and QR88. Run with positive nice and one thread."""

import os
import resource
import sys

if not __debug__ or os.getpriority(os.PRIO_PROCESS, 0) <= 0:
    raise SystemExit("enable assertions and use positive nice")
if any(os.environ.get(k) != "1" for k in
       ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
        "VECLIB_MAXIMUM_THREADS")):
    raise SystemExit("set numerical thread limits to one")

import numpy as np
from numpy.polynomial.hermite_e import hermegauss


def watch():
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    size = peak if sys.platform == "darwin" else peak * 1024
    if size >= 1_500_000_000:
        raise MemoryError("research budget exceeded")
    return size


def integral(x, u, v, order):
    """Three latent angles and an observed binary exterior.

    Integrate expectations over independent Gaussian noise at the true input.
    Use one tangent channel and a second channel on the full transport.
    """
    angles = np.array([0.26, 2.31, -1.38])
    q = np.stack([np.cos(angles), np.sin(angles)], axis=1)
    log_weight = .82 * np.cos(angles - x)
    f = .82 * np.sin(angles - x)
    p = -log_weight
    mu = np.exp(log_weight) * np.array([.35, .26, .39])
    mu /= mu.sum()
    m = mu @ f
    grid, weight = hermegauss(order)
    weight /= np.sqrt(2 * np.pi)
    noise = np.stack(np.meshgrid(grid, grid, grid, indexing="ij"), -1).reshape(-1, 3)
    weights = np.einsum("i,j,k->ijk", weight, weight, weight).ravel()
    generated = np.column_stack([np.sqrt(u) * f, np.sqrt(v) * q])
    exterior = np.array([.16, .83, .47])
    values = np.zeros((2, 3, 7))
    for h, channel in enumerate([exterior, 1 - exterior]):
        prior = mu * channel
        given = prior / prior.sum()
        for i in range(len(f)):
            y = noise + generated[i]
            logit = y @ generated.T - (generated**2).sum(1) / 2
            likelihood = np.exp(logit) * given
            posterior = likelihood / likelihood.sum(1)[:, None]
            mean = posterior @ f
            mean_p = posterior @ p
            var = posterior @ (f*f) - mean**2
            cross = posterior @ (f*p) - mean * mean_p
            arm = posterior @ (f[:, None]*q) - mean[:, None] * (posterior @ q)
            motion = u * (var * (p[i] - mean_p) + cross * (f[i] - mean))
            # KL to the prior-mean drift, conditioning on both extra readings.
            second = np.exp(logit - y[:, :1] * generated[:, 0]
                            + generated[:, 0]**2 / 2) @ given
            log_kl = (np.log(likelihood.sum(1) / second)
                      - np.sqrt(u) * m * y[:, 0] + u * m*m / 2)
            values[h, i] = weights @ np.stack(
                [mean, mean_p + var + motion, mean_p + var, (mean-m)**2,
                 var**2, (arm**2).sum(1), log_kl], axis=1)
            watch()
    joint = np.stack([mu * exterior, mu * (1-exterior)])
    return values[:, :, :3], np.einsum("ij,ijk->k", joint, values), m


def gaussian():
    err = np.zeros(5)
    failures = 0
    step = 2e-5
    for x, u, v in [(.41, .18, .04), (-1.27, .32, .07), (2.18, .12, .03)]:
        g, stats, m = integral(x, u, v, 22)
        errors = []
        for index in range(3):
            plus = [x, u, v]
            minus = plus.copy()
            plus[index] += step
            minus[index] -= step
            a, b, _ = integral(*plus, 22)
            c, d, _ = integral(*minus, 22)
            d_g, d_s = (a-c)/(2*step), (b-d)/(2*step)
            if index == 0:
                errors.append(abs(d_g[:, :, 0]-g[:, :, 1]).max())
                failures += np.count_nonzero(abs(d_g[:, :, 0]-g[:, :, 2]) > 1e-4)
            if index == 1:
                errors.extend([abs(d_s[3]-stats[4]), abs(d_s[6]-stats[3]/2)])
            if index == 2:
                errors.append(abs(d_s[3]-stats[5]))
        errors.append(abs(stats[0]-m))
        err = np.maximum(err, errors)
    assert err.max() < 1e-8 and failures >= 12, (err, failures)
    print("GP88 moving observation, both precision derivatives, KL and mean")
    print("3 priors, 18 conditional derivatives, maximum error < 1e-8")
    print("dropping observation motion, errors above 1e-4:", failures, "of 18")


def periodic(size, leak=False):
    """Two starting angles and one opposite angle with two iid hidden arms."""
    x, y, z = np.meshgrid(*(3 * [2*np.pi*np.arange(size)/size]), indexing="ij")
    a = np.array([-.95, .24, 2.35])
    b = np.array([.35, -1.2, 1.21])
    r = np.array([.77, 2.6 if leak else .77, -1.9])
    field = (.46*np.cos(x[..., None]-a) + .35*np.cos(y[..., None]-b)
             + .27*np.cos(z[..., None]-r))
    weights = np.exp(field) * [.26, .41, .33]
    prob = weights / weights.sum(-1, keepdims=True)
    base = weights.sum(-1)**2
    base /= base.sum()
    q = base[..., None, None]*prob[..., None]*prob[..., None, :]
    force = np.stack([.46*np.sin(a-x[..., None]), .35*np.sin(b-y[..., None])], -1)
    m = (prob[..., None]*force).sum(-2)
    # An auxiliary sign on one arm. Average the posterior back at fixed arm.
    # For the main case q(Z) is constant within each observed class.
    # The other case deliberately lets the predictor read Z.
    obs = np.array([.07, .5, .91]) if leak else np.array([0., 0., 1.])
    g = np.zeros_like(force)
    for p in [obs, 1-obs]:
        w = prob*p
        post = (w[..., None]*force).sum(-2)/w.sum(-1, keepdims=True)
        g += p[:, None]*post[..., None, :]
    assert abs((prob[..., None]*g).sum(-2) - m).max() < 1e-14

    freq = np.fft.fftfreq(size, 1/size)

    def derivative(h, axis):
        shape = [1]*h.ndim
        shape[axis] = size
        return np.fft.ifft(np.fft.fft(h, axis=axis)*1j*freq.reshape(shape),
                           axis=axis).real

    def matrix(h):
        partials = [derivative(h, j) for j in range(2)]
        return np.stack(partials, -1)

    def dot(h, k):
        return (base*(h*k).sum((-2, -1))).sum()

    def moment(h, k):
        return np.einsum("...i,...ia,...ib->...ab", prob, h, k)

    def mean_derivative(h):
        return (prob[..., None, None]*matrix(h)).sum(-3)

    u = g-m[..., None, :]
    gamma = moment(u, force)
    sigma = moment(force-m[..., None, :], force)
    dm, ba, bg = matrix(m), mean_derivative(force), mean_derivative(g)
    assert abs(dm-ba-sigma).max() < 1e-8
    assert abs(dm-bg-gamma).max() < 1e-8
    assert abs(gamma @ sigma - sigma @ gamma).max() > 1e-6
    price = dot(gamma, sigma-gamma)
    signed = dot(dm, bg+ba)-dot(bg, ba)-2*dot(dm, bg)+dot(bg, bg)
    assert price > 1e-5 and abs(signed+price) < 1e-9

    total = force[..., :, None, :]+force[..., None, :, :]
    divergence = np.trace(matrix(u), axis1=-2, axis2=-1)
    test = divergence[..., None]+(u[..., :, None, :]*total).sum(-1)
    assert abs((test*q).sum()) < 1e-10
    correction = 2*(dot(bg, ba)-dot(dm, bg+ba))
    lap = sum(t*t for t in np.meshgrid(freq, freq, freq, indexing="ij"))

    def loss(t):
        def heat(h):
            w = np.exp(-t*lap).reshape(lap.shape+(1,)*(h.ndim-3))
            return np.fft.ifftn(np.fft.fftn(h, axes=(0, 1, 2))*w, axes=(0, 1, 2)).real

        full = heat(q)
        single = full.sum(-1)
        marginal = single.sum(-1)
        joined = single[..., None]*single[..., None, :]/marginal[..., None, None]
        assert min(full.min(), joined.min()) > 0
        kl = lambda a, b: np.sum(a*np.log(a/b))
        assert abs(kl(full, q)-kl(joined, q)-kl(full, joined)) < 1e-13
        change = ((full-joined)*test).sum()
        clean = (base*(m*m).sum(-1)).sum()
        prediction = (heat(base[..., None]*m)**2).sum(-1) / marginal
        return (change - (clean-prediction.sum())) / t

    approx = 2*loss(.0001)-loss(.0002)
    if leak:
        opposite = (prob[..., None]*derivative(g, 2)).sum(-2)
        missing = -2 * (base * (opposite * derivative(m, 2)).sum(-1)).sum()
        assert abs(approx-correction) > 1e-3
        assert abs(approx-correction-missing) < 2e-7, (approx, correction, missing)
        return missing
    assert abs(derivative(g, 2)).max() < 1e-12
    assert abs(approx-correction) < 2e-7, (approx, correction)
    assert abs(approx-correction+2*dot(bg, ba)) > 1e-4
    watch()
    return price, approx


if __name__ == "__main__":
    gaussian()
    first, second = periodic(24), periodic(32)
    assert np.max(np.abs(np.subtract(first, second))) < 2e-8
    print("QR88 circle grids 24^3 and 32^3, noncommuting covariances")
    print("trace price %.8f, heat correction %.8f" % second)
    print("relative entropy split error < 1e-13, heat slope error < 2e-7")
    print("omitting the mixed derivative term gives error > 1e-4")
    print("predictor reading the opposite row, missing slope %.8f" % periodic(32, True))
    print("finite floating controls only")
    print("nice", os.getpriority(os.PRIO_PROCESS, 0), "peak resident bytes", watch(),
          file=sys.stderr)
