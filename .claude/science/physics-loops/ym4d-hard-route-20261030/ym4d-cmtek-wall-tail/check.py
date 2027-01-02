"""Floating-point guides for row 2303. No numerical value is a proof input."""

from itertools import product
from math import cos, cosh, dist, exp, log, pi, sin, sqrt, tanh
from os import PRIO_PROCESS, environ, getpriority
from random import Random
from resource import RUSAGE_SELF, getrusage
from sys import platform


def dot(p, q):
    return sum(x * y for x, y in zip(p, q))


def conj(p):
    r, i, j, k = p
    return r, -i, -j, -k


def mul(p, q):
    r, i, j, k = p
    s, x, y, z = q
    return (
        r*s - i*x - j*y - k*z, r*x + i*s + j*z - k*y,
        r*y - i*z + j*s + k*x, r*z + i*y - j*x + k*s,
    )


def word(*factors):
    p = (1, 0, 0, 0)
    for q in factors:
        p = mul(p, q)
    return p


def haar(rng):
    p = tuple(rng.gauss(0, 1) for _ in range(4))
    return tuple(x / sqrt(dot(p, p)) for x in p)


def eigen_coordinates(v, u, a):
    # In these coordinates M acts by +1 on the first block and -1 on the other.
    h = mul(u, conj(a))
    return [(x + sign*y) / sqrt(2) for sign in (1, -1) for x, y in zip(v, h)]


def log_packet_integral(p, q, g, h, beta):
    # Integrate the two packets as written, before completing the square.
    radius, steps = 14.0, 1024
    dz = 2 * radius / steps
    result = 0.0
    for j, (x, y) in enumerate(zip(p, q)):
        sign = 1 if j < 4 else -1
        c, d = exp(sign*g), exp(sign*h)
        integral = 0.0
        for k in range(steps + 1):
            z = -radius + k*dz
            weight = 1 if k in (0, steps) else 4 if k % 2 else 2
            integral += weight * exp(-beta * ((c*z-x)**2 + (d*z-y)**2))
        result += log(sqrt(2*beta/pi) * integral * dz/3)
    return result


def check_bonds():
    rng = Random(2303)
    energy_error = angle_error = packet_error = magnetic_error = 0.0
    for _ in range(24):
        bottom_x, top_x, bottom_y, top_y, link, a = (haar(rng) for _ in range(6))
        # Two time-space plaquettes in the original orientation.
        lower = word(bottom_y, conj(link), conj(bottom_x))
        upper = word(link, top_y, conj(top_x))
        energy = 2 - lower[0] - upper[0]
        ux, uy = conj(bottom_x), conj(bottom_y)
        qv, qu = mul(link, top_y), mul(link, uy)
        chord = (dist(top_x, qv)**2 + dist(ux, qu)**2) / 2
        wx, wy = word(conj(top_x), ux), word(conj(top_y), uy)
        b = word(conj(top_x), link, top_y)
        framed = (dist((1, 0, 0, 0), b)**2 + dist(wx, mul(b, wy))**2) / 2
        loop = word(conj(top_x), conj(bottom_x), bottom_y, top_y)
        energy_error = max(energy_error, abs(energy - chord), abs(energy - framed))
        angle_error = max(angle_error, abs(dot(wx, wy) - loop[0]))

        beta = rng.uniform(0.8, 3)
        g, h = rng.uniform(-0.6, 0.6), rng.uniform(-0.6, 0.6)
        s = g - h
        actual = log_packet_integral(eigen_coordinates(top_x, ux, a),
                                     eigen_coordinates(qv, qu, a), g, h, beta)
        expected = (-beta*energy - 4*log(cosh(s))
                    + beta*tanh(s)*(dot(a, wx) - dot(a, wy))
                    - beta*(1 - 1/cosh(s))*(dot(top_x, qv) + dot(ux, qu)))
        packet_error = max(packet_error, abs(actual - expected))

        left, right, kz, ky = (haar(rng) for _ in range(4))
        plaquette = word(left, ky, conj(right), conj(kz))
        transported = word(kz, right, conj(ky))
        magnetic_error = max(magnetic_error, abs(1 - plaquette[0]
                                                  - dist(left, transported)**2 / 2))
    return energy_error, angle_error, packet_error, magnetic_error


def check_resistance(n, x):
    sites = list(product(range(n), repeat=3))
    site_id = {site: i for i, site in enumerate(sites)}
    neighbors = []
    for site in sites:
        adjacent = []
        for axis in range(3):
            for offset in (-1, 1):
                target = list(site)
                target[axis] = (site[axis] + offset) % n
                adjacent.append(site_id[tuple(target)])
        neighbors.append(adjacent)
    # Ground the origin, inject one unit at x, and use conjugate gradients.
    size = len(sites)
    f, residual = [0.0]*size, [0.0]*size
    target = site_id[x]
    residual[target] = 1.0
    direction = residual[:]
    norm = dot(residual, residual)
    for _ in range(size):
        lap = [6*direction[i] - sum(direction[j] for j in near)
               for i, near in enumerate(neighbors)]
        lap[0] = 0.0
        alpha = norm / dot(direction, lap)
        f = [y + alpha*d for y, d in zip(f, direction)]
        residual = [v - alpha*w for v, w in zip(residual, lap)]
        next_norm = dot(residual, residual)
        if next_norm < 1e-24:
            break
        direction = [v + (next_norm/norm)*d for v, d in zip(residual, direction)]
        norm = next_norm
    else:
        raise RuntimeError("Grounded Poisson solve did not converge")
    fourier = sum((2 - 2*cos(2*pi*dot(k, x)/n))
                  / (4*sum(sin(pi*j/n)**2 for j in k)) for k in sites[1:]) / size
    return abs(f[target] - fourier)


if __name__ == "__main__":
    print(f"Niceness {getpriority(PRIO_PROCESS, 0)}, "
          f"OPENBLAS_NUM_THREADS={environ.get('OPENBLAS_NUM_THREADS')}, "
          f"OMP_NUM_THREADS={environ.get('OMP_NUM_THREADS')}")
    errors = list(check_bonds())
    errors.append(max(check_resistance(n, x) for n in (3, 4, 5)
                      for x in ((1, 0, 0), (n//2, n//2, n//2))))
    names = ("electric action", "wall loop cosine", "log packet integral",
             "crossing magnetic action", "grounded versus Fourier resistance")
    for name, error in zip(names, errors):
        print(f"Maximum absolute discrepancy in {name}: {error:.3e}")
    rss = getrusage(RUSAGE_SELF).ru_maxrss
    rss_bytes = rss if platform == "darwin" else rss * 1024
    print(f"Peak resident memory {rss_bytes / (1024**2):.1f} MiB")
    if max(errors) > 1e-10:
        raise SystemExit("Guide discrepancy exceeds tolerance")
