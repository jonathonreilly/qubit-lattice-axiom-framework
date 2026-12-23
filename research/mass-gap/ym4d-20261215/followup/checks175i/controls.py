"""Finite controls for MX, SW, RE, GL and FS175i. No continuum verification."""
from fractions import Fraction as Fr
from itertools import product
import math

import numpy as np

rng = np.random.default_rng(175)


def su2():
    a, b, c, d = (v := rng.normal(size=4)) / np.linalg.norm(v)
    return np.array([[a+1j*b, c+1j*d], [-c+1j*d, a-1j*b]])


def mixed():
    # Finite differences of the trace action in a pure gauge. The profile
    # multipliers use the positive edge bases even for reversed traversals.
    coords = np.array([[0, 0], [1, 0], [0, 1], [0, 0]], dtype=float)
    x, y = coords.T
    eye = np.eye(2)
    step = 0.004
    errors = []
    adverse = []
    for _ in range(48):
        g = [su2() for _ in range(4)]
        unperturbed = [g[i].conj().T @ g[(i+1) % 4] for i in range(4)]
        h, k = rng.uniform(0.4, 1.2, (2, 4))
        h[1::2] = k[::2] = 0

        def energy(u, wrong):
            w = eye
            for i, t in enumerate(u):
                a = t if i < 2 or (wrong and i == 2) else -t
                rot = np.diag(np.exp([1j*a, -1j*a]))
                base = g[i if i < 2 else (i+1) % 4]
                r = base.conj().T @ rot @ base
                w = w @ (r @ unperturbed[i] if i < 2 else unperturbed[i] @ r)
            return 1 - w.trace().real / 2

        def cross(u, v, wrong):
            return sum(s*t*energy(step*(s*u+t*v), wrong)
                       for s, t in product([-1, 1], repeat=2)) / (4*step**2)

        for wrong in (False, True):
            val = (cross(x*y*h, k, wrong) + cross(h, x*y*k, wrong)
                   - cross(x*h, y*k, wrong) - cross(y*h, x*k, wrong))
            (adverse if wrong else errors).append(abs(val-h[2]*k[1]))
    assert max(errors) < 2e-5 and min(adverse) > 0.3
    print("mixed", len(errors), "max error", max(errors), "wrong orientation min", min(adverse))


def split():
    # Exact mask retained across a partial block. No periodic wrap in its collar.
    n = 33
    a, b = rng.normal(size=(2, n, n, n))
    mask = np.zeros_like(a)
    mask[9:24, 9:24, 9:24] = rng.uniform(0.3, 1, (15, 15, 15))
    mask[9:15, 9:24, 9:24] = 0

    def walk(u, steps):
        for _ in range(steps):
            u = (26*u + sum(np.roll(u, i, ax)
                           for ax in range(3) for i in (-1, 1))) / 32
        return u

    worst = 0
    least = math.inf
    for s in (3, 5, 8):
        left = walk(a, s - s//2)
        direct = np.sum(walk(a, s) * mask**2 * b)
        moved = np.sum(left * walk(mask**2*b, s//2))
        wrong = np.sum(left * mask**2 * walk(b, s//2))
        worst = max(worst, abs(direct-moved))
        least = min(least, abs(direct-wrong))
    assert worst < 1e-11 and least > 1e-5
    print("split max error", worst, "mask outside min", least)
    # Keep a trace-norm perturbation separate in the log determinant.
    # Compare both determinants exactly on small rational matrices.
    def det(matrix):
        x = matrix.copy()
        answer = Fr(1)
        for i in range(len(x)):
            pivot = x[i, i]
            assert pivot != 0
            answer *= pivot
            for j in range(i+1, len(x)):
                x[j, i:] -= (x[j, i]/pivot)*x[i, i:]
        return answer

    for n in (5, 9, 13):
        d, e, f = rng.integers(-5, 6, (3, n, n)).astype(object)
        d, e, f = d*Fr(1, 40), e*Fr(1, 2000), f*Fr(1, 400)
        full = det(np.eye(2*n, dtype=int)+np.block([[0*d, d], [e, f]]))
        base = np.eye(n, dtype=int)+f
        assert full == det(base-e@d) and full > 0
        ratio = full/det(base)
        assert ratio != 1
        assert abs(math.log(ratio)) <= 2*math.sqrt(np.sum(d*d)*np.sum(e*e))
    print("exact Schur determinants agree at sizes 10, 18 and 26")


def tail():
    # Position space Green function. Each square edge is integrated with
    # Simpson weights. These are exact on its moments through degree two.
    # Shifted averaging laws need not be symmetric for the leading term.
    for b in (1, 2, 5):
        for shift in (True, False):
            atoms = []
            for center, prob in [((0, 2, 1), 2), ((-2, 1, 3), 1)]:
                for delta in range(1+int(shift)):
                    for k, weight in enumerate((1, 4, 1)):
                        for direction, side in product((0, 2), (0, 1)):
                            pos = list(center)
                            pos[direction] += Fr(k*b, 2)
                            pos[2-direction] += b*side
                            pos[1] += delta*b
                            sign = (-1)**(direction//2+delta+side)
                            atoms.append((pos, direction, Fr(prob*weight*sign*b, 18)))
            moments = [Fr(0)]*3
            for x, i, c in atoms:
                for y, j, d in atoms:
                    if i != j:
                        continue
                    r2 = sum((u-v)**2 for u, v in zip(x, y))
                    for power in range(3):
                        moments[power] += c*d*(-r2)**power
            if shift:
                assert moments == [0, 0, 16*b**6]
                # Independent momentum-space expression in units of pi^-2.
                assert moments[2]/4 == Fr(4*2*math.factorial(5), 15*2*8)*b**6
            else:
                assert moments[0] == 0 and moments[1] == 4*b**4
    # Hermite degree two versus exact determinant for a unit input variance.
    # E[(X^2-1)e^(-a |G|^2)] = -2a d^(-5/2) for each coordinate X.
    for a in (Fr(1, 2), Fr(3, 4), Fr(1)):
        d = 1 + 2*a
        assert 3*(2*a)**2/(2*d**5) == Fr(3, 2)*4*a*a/d**5
    print("position and Fourier leading constants agree for 3 lengths",
          "omitting the shift changes power 6 to 4")


def margins():
    q = Fr(36, 37)
    assert Fr(51, 100)+Fr(5, 6)-q < Fr(38, 100)
    assert q-Fr(88, 100) > Fr(9, 100) and q-Fr(89, 100) > Fr(8, 100)
    assert 2-Fr(1, 16) < 2*q < 2-Fr(1, 20)
    r = Fr(93, 10)
    schur = 1+r-18+4
    op = Fr(1, 2)-18+3+r
    assert op+5 < 0 < schur+5
    assert 4+4-18+8 == -2 and -9+2*4 == -1
    print("outer margin", 2*q-2+Fr(1, 16), "cubic powers", op+5, schur+5)


if __name__ == "__main__":
    mixed()
    split()
    tail()
    margins()
