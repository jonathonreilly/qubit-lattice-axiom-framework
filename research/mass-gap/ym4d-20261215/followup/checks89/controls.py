"""Small finite and quadrature checks for GS89, HS89 and IT89. Python 3."""
import math
import os
import resource
import sys
from collections import defaultdict
from fractions import Fraction
from itertools import product

if not __debug__ or os.getpriority(os.PRIO_PROCESS, 0) < 1:
    raise SystemExit("Use a positive nice value and enable assertions")
for name in ["OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS",
             "VECLIB_MAXIMUM_THREADS"]:
    if os.environ.get(name) != "1":
        raise SystemExit("Use one thread for each numerical library")

import numpy as np


def watch():
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    if sys.platform != "darwin":
        peak *= 1024
    if peak >= 1_500_000_000:
        raise MemoryError(peak)
    return peak


def entropy(p, indices):
    mass = defaultdict(Fraction)
    for state, prob in p.items():
        mass[tuple(state[j] for j in indices)] += prob
    assert sum(mass.values()) == 1
    return -math.fsum(float(x) * math.log(x) for x in mass.values() if x)


def array_test():
    # Three pairs by two tiles. Compare two noise levels with exact masses.
    def costs(flip):
        law = {}
        for bits in product(range(2), repeat=6):
            n = sum(bits)
            law[bits] = (flip**n * (1-flip)**(6-n) +
                         flip**(6-n) * (1-flip)**n) / 2
        full = entropy(law, range(6))
        one = sum(entropy(law, [j]) for j in range(6))
        rows = sum(entropy(law, [j, j+1]) for j in range(0, 6, 2))
        cols = sum(entropy(law, range(j, 6, 2)) for j in range(2))
        return np.array([one-rows, one-cols, cols-full, rows-full])

    before = costs(Fraction(1, 50))
    after = costs(Fraction(17, 50))
    row, col, space, time = before - after
    err = abs(row - (space + col - time))
    print(f"array identity {err:.3g}  row drop {row:.8f}  wall {before[2]:.8f}"
          f"  time drop {time:.8f}  omit time deficit {row-before[2]:.8f}")
    assert err < 2e-13 and row <= before[2] + time
    assert row - before[2] > 0.25
    for d in range(2, 164):
        for k in range(2, 83):
            p = max(1, 2*d//k)
            gaps = [(j+1)*(2*d)//p - j*(2*d)//p for j in range(p)]
            assert sum(gaps) == 2*d and d <= k*p
            if p > 1:
                assert min(gaps) >= k and k <= d


def gaussian_test(order):
    # A binary force in a fixed frame. Integrate the shared posterior directly.
    nodes, weights = np.polynomial.hermite.hermgauss(order)
    nodes *= math.sqrt(2)
    weights /= math.sqrt(math.pi)
    prior = np.array([0.24, 0.76])
    values = np.array([-1.2, 1.2])
    a = values - prior @ values
    var = prior @ (a*a)
    sig = var**2
    for r in [0.032, 0.008, 0.002, 0.0005]:
        likelihood = np.exp(np.outer(nodes, np.sqrt(r)*a) - 0.5*r*a*a)
        density = likelihood @ prior
        post = likelihood * prior / density[:, None]
        mass = weights * density
        gain = mass @ ((post @ a)**2)
        posterior_var = post @ (a*a) - (post @ a)**2
        v2 = mass @ (posterior_var**2)
        pair = (post.T * mass) @ post
        independent = np.outer(prior, prior)
        kl = np.sum(pair * np.log(pair / independent))
        cost = mass @ np.log(density)
        assert abs(a @ pair @ a - gain) < 3e-14
        quad = (0.5*r*var*(1+r*var) - 0.5*np.log1p(r*var) -
                0.5*r*r*var/(1+r*var) * np.sum(pair*(a[:, None]+a)**2))
        improved = r*gain-cost+quad
        assert improved >= kl - 2e-14
        print(f"Gaussian {order} r={r:.4g}  A/r {gain/r:.8f}  derivative {v2:.8f}"
              f"  target {sig:.8f}  KL/r^2 {kl/r**2:.8f}"
              f"  adjusted {improved/r**2:.8f}  omitted {(r*gain-cost)/r**2:.8f}")
    assert abs(gain/r - sig) < 0.003 and abs(v2 - sig) < 0.005
    assert abs(kl/r**2 - sig/2) < 0.001
    assert abs(improved/r**2 - sig/2) < 0.002 and -quad/r**2 > 0.18
    watch()


def sphere_test(size):
    # SU(2) class angle, one pin, two arcs, one hidden sign per arc.
    # Each sign is observed through a binary marker with full support.
    # A discrete sine transform applies the round S^3 heat semigroup.
    angle = np.pi*np.arange(1, size+1)/(size+1)
    measure = 2*np.sin(angle)**2/(size+1)
    freq = np.arange(1, size+1)
    basis = np.sin(np.outer(angle, freq)) / np.sin(angle[:, None])
    mark = np.array([0, 0, 1, 1])
    sign = np.array([-1., 1., -1., 1.])
    prior = np.array([0.28, 0.15, 0.09, 0.48])
    beta = 0.86
    masks = (mark[:, None] == mark).astype(float)
    def state(t):
        # The potential is beta * sign * Re(x). The marker has no pin derivative.
        mass = prior * np.exp(beta*np.cos(t)[:, None]*sign)
        a = -beta*np.sin(t)[:, None]*sign
        da = -beta*np.cos(t)[:, None]*sign
        post = mass / mass.sum(axis=1, keepdims=True)
        m = (post*a).sum(axis=1)
        var = (post*a*a).sum(axis=1)-m*m
        dm = (post*da).sum(axis=1)+var
        def group(f):
            return ((post*f) @ masks)/(post @ masks)
        b = group(a)
        db = group(da)+group(a*a)-b*b
        return mass, a, da, m, var, dm, b, db

    mass, a, da, m, var, dm, b, db = state(angle)
    raw = mass[:, :, None]*mass[:, None, :]
    q = raw / np.einsum("k,kij->", measure, raw)
    pin = measure * q.sum(axis=(1, 2))
    sig = pin @ (var*var)
    target = pin @ (dm*dm + 2*(m/np.sin(angle))**2)
    deriv = ((np.cos(np.outer(angle, freq))*freq - np.cos(angle[:, None])*basis)
             / np.sin(angle[:, None]))
    vector = deriv[:, 1:]/np.sqrt(freq[1:]**2-1)
    f = a[:, :, None]+a[:, None, :]
    df = da[:, :, None]+da[:, None, :]
    u = (b - m[:, None])[:, :, None]
    du = (db - dm[:, None])[:, :, None]
    w = f-4*u
    dw = df-4*du
    marker = ((b-m[:, None])**2*mass).sum(axis=1)/mass.sum(axis=1)
    target_h = pin @ (marker*var)
    h = du+2/np.tan(angle[:, None, None])*u+f*u
    ratio = df+2/np.tan(angle[:, None, None])*f+f*f
    assert abs(np.sum(measure[:, None, None]*q*ratio)) < 1e-12
    def avg(density, what):
        return np.sum(measure[:, None, None]*density*what)

    last = None
    for t in [0.004, 0.001, 0.00025, 0.0000625]:
        heat = ((basis*np.exp(-t*(freq*freq-1))) @ basis.T)*measure
        p = (heat @ q.reshape(size, -1)).reshape(q.shape)
        assert p.min() > 0
        marginal = p.sum(axis=2)
        display = marginal.sum(axis=1)
        joined = marginal[:, :, None]*marginal[:, None, :]/display[:, None, None]
        info = avg(p, np.log(p/joined))
        dp = avg(p, np.log(p/q))
        dr = avg(joined, np.log(joined/q))
        # Components of the invariant-frame score have angular degree one.
        # Their radial eigenfunctions are normalized derivatives of the characters.
        vheat = ((vector*np.exp(-t*(freq[1:]**2-1))) @ vector.T)*measure
        predicted = (vheat @ (q.sum(axis=(1,2))*m))/display
        d_heat = ((deriv*np.exp(-t*(freq*freq-1))) @ basis.T)*measure
        differentiated = (d_heat @ q.sum(axis=(1,2)))/(2*display)
        assert np.max(np.abs(predicted-differentiated)) < 5e-11
        loss = pin @ (m*m) - measure @ (display*predicted**2)
        delta = avg(p-joined, h)/(2*t)
        assert abs(dp-dr-info) < 1e-14
        assert abs(loss/(2*t)-pin @ (dm*dm)) > 0.1
        # Evaluate the exact normalized tilt after a change of pin coordinate.
        # Euler displacement gives a different map with the same initial velocity.
        moved = angle[:, None, None]+t*w
        jac = (1+t*dw)*(np.sin(moved)/np.sin(angle[:, None, None]))**2
        assert jac.min() > 0
        log_change = (beta*(np.cos(moved)-np.cos(angle[:, None, None])) *
                      (sign[:, None]+sign) + np.log(jac))
        tilt = np.empty_like(q)
        normalizer = np.empty_like(q)
        for i, j in product(range(4), repeat=2):
            weight, force, _, _, _, _, mean, _ = state(moved[:, i, j])
            residual = force-mean
            tilt[:, i, j] = -2*t*residual[:, i]*residual[:, j]
            norm = np.zeros(size)
            baseline = np.zeros(size)
            for k, ell in product(range(4), repeat=2):
                if masks[i, k] and masks[j, ell]:
                    pkl = weight[:, k]*weight[:, ell]
                    norm += pkl*np.exp(-2*t*residual[:, k]*residual[:, ell])
                    baseline += pkl
            normalizer[:, i, j] = np.log(norm/baseline)
        test = log_change+tilt-normalizer
        good = avg(q, np.exp(test))-1
        bad = (avg(q, np.exp(log_change+tilt))-1)/t**2
        assert abs(good) < 2e-12 and bad > 0.005
        assert dr >= avg(joined, test)-2e-13
        current = np.abs([info/t**2-2*sig, loss/(2*t)-target, delta-target_h])
        print(f"sphere {size} t={t:.5g}  I/t^2 {info/t**2:.8f} vs {2*sig:.8f}"
              f"  loss/(2t) {loss/(2*t):.8f} vs {target:.8f}"
              f"  delta {delta:.8f} vs {target_h:.8f}"
              f"  tilt {good:.3g}  omit norm /t^2 {bad:.8f}")
        if last is not None:
            assert np.all(current < 0.4*last)
        last = current
    assert max(last) < 0.001
    watch()


if __name__ == "__main__":
    print("Python", sys.version.split()[0], "numpy", np.__version__,
          "nice", os.getpriority(os.PRIO_PROCESS, 0))
    array_test()
    for grid in (40, 64):
        gaussian_test(grid)
        sphere_test(grid)
    print("finite controls passed")
