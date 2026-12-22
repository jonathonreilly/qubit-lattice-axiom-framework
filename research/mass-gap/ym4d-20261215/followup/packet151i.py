"""MP151i and AC151i. Finite tests of normalization, transport and both periods."""
from math import asinh, cosh, exp, factorial, sinh, sqrt
import os
import resource
import sys

assert os.getpriority(os.PRIO_PROCESS, 0) > 0
assert all(os.getenv(k) == "1" for k in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS"))
import numpy as np
from numpy.polynomial.hermite import hermgauss


def gaussian():
    # Actual eigenpairs of a quadrature for a one-mode unprojected transfer.
    # Scalar potential r^2 x^2/4 on EACH end, increment variance one.
    errors, omitted, series = [], [], []
    z, w = hermgauss(80)
    for r in (.55, 1., 1.8, 3.):
        om = 2*asinh(r/2)
        x = z/sqrt(cosh(om))
        mass = w*np.exp(z*z)/sqrt(cosh(om))
        cost = (x[:, None]-x)**2/2
        half = r*r*(x[:, None]**2+x**2)/4
        def solve(k):
            val, vec = np.linalg.eigh(np.sqrt(np.outer(mass, mass))*np.exp(-cost-k*half))
            return val[-2]/val[-1], vec[:, -1]**2
        ratio, law = solve(1.)
        omitted.append(abs(solve(.5)[0]-exp(-om)))
        errors.extend((abs(ratio-exp(-om)), abs(law @ (r*x)**2-r*r/(2*sinh(om)))))
        mat = np.sqrt(np.outer(mass, mass))*np.exp(-cost-half)
        step = mat*np.sqrt(law)
        step /= step.sum(axis=1, keepdims=True)
        for j in (1, 2, 5):
            for k in range(1, 6):
                a = x*exp(-j*om)
                v = (1-exp(-2*j*om))/(2*sinh(om))
                pred = sum(factorial(k)/(factorial(k-2*l)*factorial(l)*2**l)
                           * a**(k-2*l)*v**l for l in range(k//2+1))
                err = np.linalg.matrix_power(step, j) @ x**k-pred
                errors.append(sqrt(law @ err**2))
        # Integrate the Gaussian pair in its principal axes, three colors.
        var = r*r/(2*sinh(om))
        for lag in (0, 1, 4):
            corr = var*exp(-om*lag)
            direct = np.prod([w @ np.exp(-2*(var+sign*corr)*z*z)/sqrt(np.pi)
                              for sign in (1, -1)])**3 - (1+2*var)**-3
            term = (1+2*var)**-3
            total = 0.
            for k in range(1, 121):
                term *= (k+.5)/k*(2*corr/(1+2*var))**2
                total += term
            series.append(abs(total-direct))
    print("transfer", len(errors), max(errors), "half-action change", min(omitted),
          "spectral comparisons", len(series), max(series))
    assert max(errors+series) < 2e-10 and min(omitted) > .01


def periods():
    rng = np.random.default_rng(432)
    changes, scaled, gaps, shifts = [], [], [], []
    for n in (4, 7):
        # Positive transfer with nonconstant top, distinct time scales.
        x = np.linspace(-2., 2., n)
        t = np.exp(-.8*(x[:, None]-x)**2-.06*(x[:, None]**2+x**2))
        t /= np.linalg.eigvalsh(t)[-1]
        for B in (2, 4, 6):
            for T in (5*B, 12*B):
                u = B//2
                c = T-u
                def power(l):
                    return np.linalg.matrix_power(t, l)
                p = power(u)*power(c)/np.trace(power(T))
                q = power(c)**2/np.trace(power(2*c))
                a = np.trace(power(B))*np.trace(power(2*c))/np.trace(power(T))**2
                scaled.append(abs(np.sum(p*p/q)/a-1))
                wrong = power(c+1)**2/np.trace(power(2*c+2))
                # At long waits an extra step can be invisible in binary64.
                shifts.append(abs(np.sum(p*p/wrong)/a-1))
                short = power(u)**2/np.trace(power(2*u))
                # Either complementary symmetric arc cancels exactly.
                scaled.append(abs(np.sum(p*p/short)/a-1))
                shifted = power(u+1)**2/np.trace(power(2*u+2))
                changes.append(abs(np.sum(p*p/shifted)/a-1))
                f = np.exp(-(x[:, None]**2+x**2))
                theta = .004
                bound = theta*np.sum(p*f)-np.log(np.sum(q*np.exp(theta*f)))
                d = np.sum(p*np.log(p/q))
                assert bound <= d+1e-13 and d <= np.log(a)+1e-13
                gaps.append(bound)
    # Independently solve a time-window tridiagonal problem with a boundary.
    for R in (2, 5, 8):
        for r in (.98/R, 1.85/R):
            j = np.arange(-12*R, 12*R+1)
            mat = (2+r*r)*np.eye(len(j))-np.eye(len(j), k=1)-np.eye(len(j), k=-1)
            om = 2*asinh(r/2)
            green = np.exp(-om*abs(j))/(2*sinh(om))
            src = (j == 0)*1.
            # Eliminate the exterior using its decaying solution.
            mat[0, 0] -= exp(-om)
            mat[-1, -1] -= exp(-om)
            scaled.append(np.max(abs(np.linalg.solve(mat, src)/green-1)))
            cut = np.clip(2-abs(j)/(4*R), 0., 1.)
            g = green*cut
            w = rng.normal(size=len(j))
            x = rng.normal(size=len(j))
            y = x-np.roll(x, -1)-w
            b = mat @ g-src
            rhs = g @ (r*r*x+y-np.roll(y, 1))+(g-np.roll(g, -1)) @ w
            scaled.append(abs(rhs-b @ x-src @ x))
            changes.append(abs(b @ x))
    print("period and Green comparisons", len(scaled), max(scaled),
          "wrong arc or missing boundary", min(changes), "min tilt bound", min(gaps))
    print("one-step shift range", min(shifts), max(shifts))
    assert max(shifts) > 1e-6
    assert max(scaled) < 2e-11 and min(changes) > 1e-10 and min(gaps) > 0


# SU(2) as complex matrices. Negative paths and winding lifts are intentional.
eye = np.eye(2, dtype=complex)
axes = np.array([[[1j, 0], [0, -1j]], [[0, 1], [-1, 0]], [[0, 1j], [1j, 0]]])
side = 6


def rotation(v):
    return np.cos(v)*eye + np.sin(v)*axes[0]


def imag(a):
    return np.array([(a[0, 0]-a[1, 1]).imag, (a[0, 1]-a[1, 0]).real,
                     (a[0, 1]+a[1, 0]).imag])/2


def adj(a):
    return np.stack([imag(a @ u @ a.conj().T) for u in axes], axis=1)


def bond(z, i):
    return tuple(int(x % side) for x in z)+(i,)


def line(links, z):
    u = eye
    cur = np.zeros(3, dtype=int)
    for i, n in enumerate(z):
        for _ in range(abs(n)):
            if n < 0:
                cur[i] -= 1
            v = links[bond(cur, i)]
            u = u @ (v if n > 0 else v.conj().T)
            if n > 0:
                cur[i] += 1
    return u


def face(links, z):
    a, b = z+[1, 0, 0], z+[0, 1, 0]
    return (links[bond(z, 0)] @ links[bond(a, 1)]
            @ links[bond(b, 0)].conj().T @ links[bond(z, 1)].conj().T)


def fields():
    rng = np.random.default_rng(715)
    # Constant commuting torons, then nonflat perturbations.
    base = np.array([rotation(x) for x in (.27, .1, .32)])
    coeff = rng.normal(size=(side, side, side, 3, 3))
    radius = np.linalg.norm(coeff, axis=-1)
    generator = np.einsum("...k,kij->...ij", coeff/radius[..., None], axes)
    def links(h):
        angle = (radius*h)[..., None, None]
        return (np.cos(angle)*eye+np.sin(angle)*generator) @ base
    zlist = [np.array(z) for z in ((0, 0, 0), (-3, 1, 1), (7, -2, 4), (4, 8, -9))]
    flat_errors, wrong, rates, gauge = [], [], [], []
    for z in zlist:
        for mu, offset, sign in ((0, [0, 0, 0], 1), (1, [1, 0, 0], 1),
                                 (0, [0, 1, 0], -1), (1, [0, 0, 0], -1)):
            e = z+offset
            def values(h):
                x = links(h)
                def read():
                    w = line(x, z)
                    return imag(w @ face(x, z) @ w.conj().T)
                j = bond(e, mu)
                saved = x[j].copy()
                cols = []
                step = 1e-5
                for axis in axes:
                    x[j] = (np.cos(step)*eye+np.sin(step)*axis) @ saved
                    up = read()
                    x[j] = (np.cos(step)*eye-np.sin(step)*axis) @ saved
                    cols.append((up-read())/(2*step))
                    x[j] = saved
                derivative = np.stack(cols, axis=1)
                predicted = sign*adj(line(x, e))
                shift = adj(line(x, e+[side, 0, 0]))
                return (np.linalg.norm(derivative-predicted),
                        np.linalg.norm(derivative @ shift.T-sign*np.eye(3)))
            err, changed = values(0.)
            flat_errors.append(err)
            wrong.append(changed)
            rates.append(values(1e-4)[0]/values(2e-4)[0])
        x = links(.1)
        g = np.array([rotation(rng.normal()) for _ in range(side**3)]).reshape((side,)*3+(2, 2))
        y = x.copy()
        for k in range(3):
            y[..., k, :, :] = g @ x[..., k, :, :] @ np.roll(g, -1, k).conj().swapaxes(-2, -1)
        v = adj(g[0, 0, 0]) @ adj(line(x, z)) @ imag(face(x, z))
        gauge.append(np.linalg.norm(v-adj(line(y, z)) @ imag(face(y, z))))
    print("frame derivatives", len(flat_errors), max(flat_errors),
          "ignored winding", min(wrong), "halving", min(rates), max(rates),
          "gauge change", max(gauge))
    # The centered finite difference has truncation O(step^2) and roundoff O(eps/step).
    assert max(flat_errors) < 2e-9 and min(wrong) > .5 and max(gauge) < 1e-12
    assert .48 < min(rates) <= max(rates) < .52


if __name__ == "__main__":
    fields()
    periods()
    gaussian()
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    peak *= 1 if sys.platform == "darwin" else 1024
    assert peak < 1_500_000_000
    print("PASS MP151i and AC151i finite controls, peak bytes", peak)
