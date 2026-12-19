"""WC89 movement and covariance checks on a labelled circle. Python 3."""
import math
import os
import resource
import sys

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


def check(size, labelled, t):
    angle = np.arange(size) * (2*np.pi/size)
    # We know the marginal, and condition labels with a nonconstant propensity.
    density = np.exp(0.7*np.cos(angle)+0.13*np.sin(2*angle))
    density /= density.mean()
    b = -0.7*np.sin(angle)+0.26*np.cos(2*angle)
    db = -0.7*np.cos(angle)-0.52*np.sin(2*angle)
    dv = db + 0.23*np.cos(angle)
    propensity = 0.5 + 0.24*np.sin(angle)
    derivative = 0.24*np.cos(angle)
    data = [(propensity, derivative), (1-propensity, -derivative)]
    if not labelled:
        data = [(np.ones(size), np.zeros(size))]
    # Direct image sum for density and its output derivative.
    delta = angle[:, None] - angle
    heat = np.zeros_like(delta)
    dh = np.zeros_like(delta)
    for k in range(-3, 4):
        disp = delta + k*2*np.pi
        term = np.exp(-disp**2/(4*t))*math.sqrt(np.pi/t)/size
        heat += term
        dh -= term*disp/(2*t)
    assert np.max(abs(heat.sum(axis=0)-1)) < 5e-13
    x, weight = np.polynomial.hermite.hermgauss(32)
    x *= math.sqrt(2)
    weight /= math.sqrt(math.pi)

    def predict(q):
        sq = math.sqrt(q)
        shift = np.exp(sq*np.outer(b, x)-q*b[:, None]**2/2)
        movement = sq*db[:, None]*(x-sq*b[:, None])
        gain = second = lhs = rhs = wrong = change = 0.0
        for prob, dprob in data:
            joint = density*prob
            clean = b + dprob/prob
            base = heat @ joint
            ref = (heat @ (clean*joint))/base
            bmean = (heat @ (b*joint))/base
            dbmean = (dh @ (b*joint) - (dh @ joint)*bmean)/base
            raw = joint[:, None]*shift
            out = heat @ raw
            mass = out*weight/size
            score = (dh @ raw)/out-ref[:, None]
            response = dv[:, None]*(x-sq*bmean[:, None])
            def post(v):
                return (heat @ (v*raw))/out
            inc = post(clean[:, None])-ref[:, None]
            cov = post((clean*b)[:, None])-post(clean[:, None])*post(b[:, None])
            gain += np.sum(mass*inc**2)
            second += np.sum(mass*cov**2)
            lhs += np.sum(mass*score*response)
            rhs += sq*np.mean(base*dbmean*dv)
            wrong += np.sum(mass*(score-inc)**2)
            change += np.sum(mass*(score-inc-post(movement))**2)
        return gain, second, lhs, rhs, change, wrong

    q, step = 0.59, 0.00001
    gain, slope, lhs, rhs, change, wrong = predict(q)
    fd = (predict(q+step)[0]-predict(q-step)[0])/(2*step)
    print(f"grid {size} labelled {labelled} t={t} gain {gain:.9g} "
          f"slope error {abs(fd-slope):.3g} cross error {abs(lhs-rhs):.3g} "
          f"score error {math.sqrt(change):.3g} omit {math.sqrt(wrong):.5g}")
    assert abs(fd-slope) < 3e-9 and abs(lhs-rhs) < 5e-11
    assert math.sqrt(change) < 2e-10 and math.sqrt(wrong) > 0.1
    watch()


if __name__ == "__main__":
    print("Python", sys.version.split()[0], "numpy", np.__version__,
          "nice", os.getpriority(os.PRIO_PROCESS, 0))
    for grid in (80, 120):
        for label in (False, True):
            for time in (0.034, 0.27):
                check(grid, label, time)
    print("movement controls passed")
