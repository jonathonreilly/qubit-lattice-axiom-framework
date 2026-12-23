"""Finite pinned chains for the signs, scales and constants in FC187i."""
import numpy as np


def matrix_test():
    radius = 88
    n = 4 * radius
    ident = np.eye(n - 1)
    edge = np.eye(n - 1, k=1)
    normal = 2 + .00015
    precision = normal * ident - edge - edge.T
    cov = np.linalg.inv(precision)
    # Work on coefficients of linear readings. Row zero is Dirichlet.
    update = [ident - precision @ np.diag((np.arange(n - 1) % 2 == i) / normal)
              for i in range(2)]
    u = ident[:, 0]
    near, far = radius - 1, 2 * radius - 1
    pred = [ident[:, i] * cov[0, i] / cov[i, i] for i in (near, far)]
    v = pred[0] - pred[1]
    losses = [ident - .5 * (update[0] + update[1]),
              ident - update[1] @ update[0] @ update[1]]
    for b in losses:
        # q_2(t) = 1 - (1 - 4t/3)^2.
        qv = v - (ident - 4*b/3) @ ((ident - 4*b/3) @ v)
        weight = v @ cov @ qv
        error = (u-v) @ cov @ qv
        # A terminal hat extended to both sides. Split its score by parity.
        hat = np.maximum(1 - np.abs(np.arange(n - 1) - far)/2, 0)
        score = -precision @ hat
        colours = [precision @ (hat * (np.arange(n-1) % 2 == i)) for i in range(2)]
        cost = score @ cov @ score + 64 * sum(a @ cov @ a for a in colours) / 4
        resolvent = v @ cov @ np.linalg.solve(ident + 4*b, 4*b @ v)
        lower = (v @ cov @ score)**2 / cost
        contact = v @ cov @ score
        assert np.isclose(contact, pred[1][far], rtol=1e-10)
        print("positive", weight, "opposite sign residual", abs(1 + error/weight),
              "resolvent/lower", resolvent/lower)
        assert weight > 0 and abs(error/weight + 1) < 1e-10
        assert resolvent >= lower > 0


def finite_modes(radius, h):
    # Start from the finite Dirichlet chain. Spatial continuum frequencies
    # use radial Gauss quadrature. Keep all temporal frequencies to Nyquist.
    k = np.arange(1, 4 * radius, dtype=np.float64)
    omega = k * np.pi / 4
    pulses = [np.sin(omega), np.sin(2*omega)]
    diff = 4 * np.sin(omega/(2*radius))**2
    vals = np.zeros(3)
    nodes, weights = np.polynomial.legendre.leggauss(64)
    for r, weight in zip(12*(1+nodes), 12*weights):
        gamma = 2 * np.arcsinh(r/(2*radius))
        slope = [radius * np.sinh(gamma) / np.sinh(a*radius*gamma) for a in [1, 2]]
        precision = diff + (r/radius)**2
        t = precision/48
        scaled = (pulses[0]*slope[0] - pulses[1]*slope[1])**2 / (radius**2*precision)
        kappa = h*h*t / (1 + h*h*t)
        q = 1 - (np.sin((h+1)*np.arcsin(np.sqrt(t))) / ((h+1)*np.sqrt(t)))**2
        vals += (weight*r*r/(6*np.pi**2)) * np.array([scaled.sum(), scaled@kappa, scaled@q])
    delta = h/radius
    main = np.pi**2*(1+2**-5)/(180*np.sqrt(48))
    ratios = vals / [np.pi**2/384, delta*main, (2/3)*delta*main]
    print("radius", radius, "h", h, "mass and two ratios", ratios)
    return ratios


if __name__ == "__main__":
    matrix_test()
    first = finite_modes(1024, 128)
    last = finite_modes(32768, 512)
    assert abs(last[0]-1) < 1e-7
    assert max(abs(last[1:]-1)) < .01
    assert max(abs(last[1:]-1)) < max(abs(first[1:]-1))
