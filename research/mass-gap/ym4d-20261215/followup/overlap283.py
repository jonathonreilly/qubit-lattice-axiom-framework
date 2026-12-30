"""Small exact-enumeration designs in floating arithmetic for OV283."""
from itertools import product
import numpy as np


def observed_words(length, mu, step):
    words = list(product(range(2), repeat=length))
    prob = [mu[w[0]] * np.prod([step[i, j] for i, j in zip(w, w[1:])])
            for w in words]
    return np.array(words), np.array(prob)


def test(retain, mass, shift, extra):
    mu = np.array([mass, 1 - mass])
    step = retain * np.eye(2) + (1-retain) * np.ones((2, 1)) @ mu[None, :]
    length = shift + extra + 1
    full, law = observed_words(length + shift, mu, step)
    block, prob = observed_words(length, mu, step)
    assert np.isclose(law.sum(), 1.)
    binary = 2**np.arange(length-1, -1, -1)
    joint = np.zeros((len(prob), len(prob)))
    np.add.at(joint, (full[:, :length] @ binary, full[:, shift:] @ binary), law)
    assert np.allclose(joint.sum(axis=1), prob)
    sq = np.sqrt(prob)
    centered = ((joint + joint.T)/2 - np.outer(prob, prob)) / np.outer(sq, sq)
    values = np.linalg.eigvalsh(centered)
    # The static product of the process with an independent frozen bit has
    # both the centered spectrum and the full spectrum, including level 1.
    full_spec = np.linalg.eigvalsh(centered + np.outer(sq, sq))
    assert abs(full_spec[-1] - 1) < 1e-12
    assert abs(full_spec[0] - values[0]) < 1e-12
    top = {1: values[-1], -1: -values[0]}
    signal = ((block == 0) - mass) / np.sqrt(mass * (1-mass))
    for sign in (1, -1):
        if sign == 1:
            trial = signal[:, 0] + signal[:, shift]
            t1, t2 = retain**shift, retain**(2*shift)
        else:
            trial = signal[:, 0] - signal[:, 1] - signal[:, shift] + signal[:, shift+1]
            t1 = retain**(shift-1) * (1-retain)/2
            t2 = retain**(2*shift-1) * (1-retain)/2
        reading = sign * trial @ joint @ trial / (prob @ (trial**2))
        assert abs(reading - (.5 + (t1 + sign*t2)/(2*(1+t1)))) < 1e-12
        assert top[sign] >= reading - 1e-12
        assert top[sign] <= .5 + retain**(shift-extra)/(1-retain**shift) + 1e-12
        if retain == 0:
            assert abs(top[sign] - .5) < 1e-12
        else:
            assert reading > .5
            # Using a plus in place of the odd-parity Laplace difference.
            if sign == -1:
                assert abs(reading - (.5 + (t1 + t2)/(2*(1+t1)))) > 1e-6
    return tuple(float(top[s]) for s in (1, -1))


if __name__ == '__main__':
    for keep in (0, .4, .8):
        print(keep, test(keep, .07, 4, 1))
    # A third disjoint-innovation translate fits if the overlap reaches
    # one whole shift. This deliberately violates the width restriction.
    signs = np.array(list(product((-1, 1), repeat=4)))
    taper = [1, np.sqrt(2), 1]
    f, later = signs[:, :3] @ taper, signs[:, 1:] @ taper
    assert np.mean(f * later) > .5 * np.mean(f*f)
    for radius in range(3, 21):
        weight = np.sin(np.pi*np.arange(1, 2*radius+1)/(2*radius+1))
        diff = np.diff(np.r_[0, weight, 0])
        assert np.isclose((diff@diff)/(2*(weight@weight)),
                          1-np.cos(np.pi/(2*radius+1)))
        # Independent finite diagonalization of the extremal coefficient bound.
        half = np.diag(np.full(2*radius-1, .5), 1)
        top = np.linalg.eigvalsh(half + half.T)[-1]
        assert np.isclose(top, 1 - (diff@diff)/(2*(weight@weight)))
        assert top > np.cos(np.pi/(2*radius))
    # Trapezoidal finite check of the endpoint sign on one positive
    # exponential covariance. The proof integrates over free momenta.
    time = np.linspace(-1., 1., 601)
    taper, deriv = np.cos(np.pi*time/2), -np.pi/2*np.sin(np.pi*time/2)
    wt = np.full(len(time), time[1]-time[0])
    wt[[0, -1]] /= 2
    cov = np.exp(-np.abs(time[:, None]-time[None, :]))
    f, df = wt*taper, wt*deriv
    interior = np.pi**2/4*(f @ cov @ f)
    boundary = np.pi/2*(f @ (cov[:, 0]+cov[:, -1]))
    assert boundary > 0 and abs((df @ cov @ df) - interior + boundary) < 1e-4
    assert abs((df @ cov @ df) - interior) > .1
    print("raw overlap controls passed")
