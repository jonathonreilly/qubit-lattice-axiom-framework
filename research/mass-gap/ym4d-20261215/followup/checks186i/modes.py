"""Finite linear checks for BF186i and SF186i. No Wilson sampling."""
from math import pi, sin, sinh, sqrt
import numpy as np
from numpy.linalg import eigh, norm, svd
from scipy.integrate import quad
from scipy.special import ive


def slab(R, p):
    """Curl on one spatial Fourier block, all free links and all relative faces."""
    n = 4 * R
    q = 2 * np.sin(np.array(p) / (2 * R))
    mass = norm(q)
    # Use the phases of the Fourier edge differences as basis phases.
    grad = np.diff(np.eye(n + 1), axis=0)[:, 1:-1]
    electric = np.hstack((np.kron(grad, np.eye(3)), -np.kron(np.eye(n), q[:, None])))
    cross = np.cross(np.eye(3), q).T
    magnetic = np.hstack((np.kron(np.eye(n - 1), cross), np.zeros((3*(n-1), n))))
    curl = np.vstack((electric, magnetic))
    # Start from isotropic white flux, impose membership in the range of curl.
    columns, values, _ = svd(curl, full_matrices=False)
    columns = columns[:, values > 1.e-10]
    cov = columns @ columns.T
    generator = curl @ curl.T
    force = np.eye(len(cov))[0]

    def predict(row):
        b = np.eye(len(cov))[3*(n + row - 1):3*(n + row)]
        return b.T @ np.linalg.pinv(b @ cov @ b.T, rcond=1.e-11) @ b @ cov @ force

    V = predict(R) - predict(2*R)
    assert abs(force @ cov @ V - V @ cov @ V) < 1.e-11
    ev, evec = eigh(generator)
    y = evec.T @ cov @ force
    z = evec.T @ cov @ V
    # A wrong extra restoring spring at the first electric face.
    wrong = generator + np.outer(force, force)
    bad, bad_vec = eigh(wrong)
    err = 0.
    omega = 2 * np.arcsinh(mass/2)
    longitudinal = (q[0]/mass)**2
    transverse = 1 - longitudinal
    for k in range(n):
        theta = k*pi/n
        freq = 2*sin(theta/2)
        c = (1 if k == 0 else 2)/n
        x = mass**2 + freq**2
        band = np.abs(ev-x) < 1.e-10
        weight = c*np.cos(theta/2)**2 * (longitudinal + transverse * freq**2/x)
        shift = sinh(omega)*(sin(theta*R)/sinh(omega*R)-sin(theta*2*R)/sinh(omega*2*R))
        signed = c*transverse*freq*np.cos(theta/2)*shift/x
        err = max(err, abs(y[band] @ y[band]-weight), abs(y[band] @ z[band]-signed))
        if k == 0:
            assert weight > 0 and abs(y[band] @ z[band]) < 1.e-12
    t = .2*R*R
    true_pair = (np.exp(-t*ev)*y) @ z
    wrong_pair = (np.exp(-t*bad)*(bad_vec.T @ cov @ force)) @ (bad_vec.T @ cov @ V)
    return err, abs(true_pair-wrong_pair)


def large_time():
    # Half-space heat from a boundary cell using continuous-time walk probabilities.
    # Sum squared differences without diagonalizing the derivative energy.
    target = 1/(64*pi**2)
    errors = []
    for t in (10, 100, 1000, 10000):
        j = np.arange(int(14*sqrt(t)) + 1)
        a = ive(j, 2*t)
        reflected = a[:-1] + a[1:]
        spatial = np.r_[a[:0:-1], a]
        s2 = spatial @ spatial
        energy = norm(np.diff(reflected))**2 * s2**3
        energy += norm(np.diff(spatial))**2 * s2**2 * (reflected @ reflected)
        errors.append(abs(t**3*energy/target - 1))
    assert errors[-1] < 2.e-5 and all(x > y for x, y in zip(errors, errors[1:]))
    return errors


def continuum():
    # Ordinary bridge inverse via interpolation. Do not subtract the two
    # predictions until their complete covariance has been computed.
    def integrand(r, omit):
        t = np.array([1., 2.])
        G = np.sinh(r*np.minimum.outer(t, t))*np.sinh(r*(4-np.maximum.outer(t, t)))
        G /= r*sinh(4*r)
        slopes = np.sinh(r*(4-t))/sinh(4*r)/G.diagonal()
        slopes[1] *= 0 if omit else -1
        return r*r*(slopes @ G @ slopes)/(3*pi*pi)

    full, bad = [quad(integrand, 0., 40., args=(omit,), epsabs=1.e-13)[0]
                 for omit in (False, True)]
    assert abs(full - pi*pi/384) < 1.e-12 and bad-full > .001

    def density(x):
        value = 0.
        for k in range(1, int(sqrt(x)*4/pi)+1):
            w = k*pi/4
            r = sqrt(x-w*w)
            value += r*r*w*(sin(w)/sinh(r)-sin(2*w)/sinh(2*r))/x
        return value/(12*pi*pi)

    samples = [density((k*pi/4)**2 + a) for k, a in [(0,.4), (1,.4), (85,1.5)]]
    assert samples[0] == 0 and samples[1] > 0 > samples[2]
    return full, bad, samples


def main():
    runs = [slab(R,p) for R in (2,3,5,8) for p in ((.7,.8,.9), (1.,.4,-.3), (.2,.7,.4))]
    error = max(x for x,_ in runs)
    contrast = min(x for _,x in runs)
    assert error < 1.e-10 and contrast > 1.e-6
    print("Relative curl blocks", len(runs), "max residual", error, "wrong boundary min", contrast)
    print("BF heat coefficient relative errors", large_time())
    print("SF endpoint, omit farther pin, signed densities", continuum())


if __name__ == "__main__":
    main()
