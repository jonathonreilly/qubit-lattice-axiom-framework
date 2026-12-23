"""Independent tilted-coordinate quadrature and a literal axial Wilson star."""
import numpy as np
from scipy.integrate import quad
from scipy.linalg import eigvalsh_tridiagonal


def latitude(h, angle):
    # Marginal along the test direction. Uniform S^2 conditionals.
    def moment(f):
        def integrand(t):
            y = h * np.sin(angle) * np.cos(t)
            tilt = np.exp(h*np.cos(angle)*np.sin(t))
            return f(t) * np.cos(t)**2 * tilt * (np.sinh(y)/y if y else 1.)
        return quad(integrand, -np.pi/2, np.pi/2, epsabs=1e-12, epsrel=1e-12)[0]
    mass = moment(lambda t: 1.)
    m = moment(np.sin) / mass
    return (moment(lambda t: t*(np.sin(t)-m))/mass,
            moment(lambda t: (np.sin(t)-m)**2)/mass)


def star():
    # The central edge goes from 0 to e0. Track the individually
    # oriented matrix factors on all four three-link detours.
    unit = np.eye(3, dtype=int)
    origin = unit[0]*0
    def edge(x, direction):
        return (0, tuple(x % 4), direction)
    paths = []
    for d in (1, 2):
        paths.append([(edge(origin, d), 1), (edge(unit[d], 0), 1), (edge(unit[0], d), -1)])
        paths.append([(edge(-unit[d], d), -1), (edge(-unit[d], 0), 1),
                      (edge(unit[0]-unit[d], d), 1)])
    for j in (-1, 1):
        paths.append([((j, tuple(origin), 0), 1)])
    signs = {e: 1 for path in paths for e, _ in path}
    assert len(signs) == 14
    for path in paths[:3]:
        signs[path[0][0]] = -1
    def field(changed, theta):
        # A single common imaginary axis in SU(2), in diagonal coordinates.
        return sum(np.prod([signs[e] * np.exp(1j*r*theta*(e == changed))
                           for e, r in path]) for path in paths)
    assert field(None, 0) == 0
    step = 1.e-5
    err = max(abs(abs(field(e, step).imag/step) - 1) for e in signs)
    print("14 individual field speeds, maximum discrepancy", err)
    assert err < 1e-10


def run():
    star()
    constants = np.array([8/(9*np.pi), 0.25])
    data = np.array([latitude(h, a) for h in (0, 0.1, 0.7, 1.7, 2.44, 2.46, 4, 9)
                     for a in np.linspace(0, np.pi/2, 11)])
    print("latitude and linear maxima", data.max(0))
    assert np.max(abs(data.max(0) - constants)) < 1.e-12
    for l in [1, 4, 17, 128]:
        radius = eigvalsh_tridiagonal(np.full(l, 12.), np.ones(l-1))[-1]
        assert abs(radius - 12 - 2*np.cos(np.pi/(l+1))) < 1.e-12
    print("128 interior rows at beta 0.29, chord radius", radius*0.29/4)
    assert radius*0.29/4 > 1


if __name__ == "__main__":
    run()
