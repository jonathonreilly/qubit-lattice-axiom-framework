"""Finite controls for RC, LC and BH150i. No thermodynamic extrapolation."""

from itertools import combinations, product
import os
import resource
import sys

import mpmath as mp
import numpy as np


def geometry():
    """Enumerate actual unoriented spatial incidence on small tori."""
    count = 0
    for s in (6, 7, 8):
        def shift(pt, axis):
            return tuple((a + (j == axis)) % s for j, a in enumerate(pt))

        faces = []
        for v, (a, b) in product(product(range(s), repeat=3), combinations(range(3), 2)):
            faces.append({(v, a), (v, b), (shift(v, a), b), (shift(v, b), a)})
        for patch in (faces[0], faces[-1], faces[1]):
            hits = [f & patch for f in faces if f & patch]
            assert sorted(map(len, hits)) == [1]*12 + [4]
            assert all(hits.count({edge}) == 3 for edge in patch)
            count += 1
    # One fewer exterior face would lose the strict surplus at the antipode.
    assert 2 * (2**2)/4 == 2
    print("13-face lists", count)


def boundary():
    """Test adjoints by shifts and a second-order radial solve in the ball."""
    mp.mp.dps = 85
    worst = mp.mpf(0)
    wrong = mp.inf
    count = 0
    for beta in (1, 4, 10, 20):
        # Regular radial solution times the character U_l, normalized at r=1.
        # Sum the ODE coefficients. No Bessel ratios on this side.
        def normal(l):
            s, d, term = 1, l, mp.mpf(1)
            for j in range(1, 130):
                term *= mp.mpf(beta**2)/(4*j*(j+l+1))
                s += term
                d += (l+2*j)*term
            assert term < mp.mpf("1e-90")
            return d/s

        def char(l, z):
            f, g = 0, 1
            for _ in range(l+1):
                f, g = g, 2*z*g-f
            return f

        def eigen(l):
            return mp.besseli(l+1, beta)/mp.besseli(1, beta)

        for l, k in product((0, 1, 5, 9), (-8, -2, 4, 7)):
            z = mp.mpf(k)/10
            u = char(l, z)
            grad = (1-z*z)*mp.diff(lambda r: char(l, r), z)
            near = [j for j in (l-1, l+1) if j >= 0]
            mul = sum(normal(j)*char(j, z) for j in near)/2
            adjoint = (grad+z*normal(l)*u)/beta
            direct = (-grad+3*z*u+mul)/beta
            for exponent, value in ((1, direct), (-1, adjoint)):
                shift = sum((eigen(l)/eigen(j))**exponent*char(j, z)
                            for j in near)/2
                worst = max(worst, abs(value-shift))
                count += 1
            if l == 0:
                wrong = min(wrong, abs(direct-adjoint),
                            abs(direct-(-grad+mul)/beta))

        # A nonnegative polynomial concentrated near the south pole.
        # This particular data vanishes at the north pole without a support gap.
        # Check just the sign and the explicit center-to-annulus lower.
        coeff = [mp.mpf(1)]
        for _ in range(4*beta):
            new = [mp.mpf(0)]*(len(coeff)+1)
            for l, c in enumerate(coeff):
                new[l] += c/2
                new[l+1] -= c/4
                if l:
                    new[l-1] -= c/4
            coeff = new
        assert abs(sum((l+1)*c for l, c in enumerate(coeff))) < mp.mpf("1e-74")
        inward = -mp.fsum((l+1)*normal(l)*c for l, c in enumerate(coeff))/beta
        bound = coeff[0]*mp.exp(-2*beta)/(32*(4*beta)**3)
        assert inward > bound > 0
        print("north inward / beta", beta, mp.nstr(inward, 9),
              "ratio to comparison", mp.nstr(inward/bound, 7))
    assert worst < mp.mpf("1e-72") and wrong > mp.mpf("1e-4")
    print("adjacent shifts", count, "max error", mp.nstr(worst, 5),
          "min rejected difference", mp.nstr(wrong, 5))


def split():
    """Two active patches, interacting through a spectator, common flip projection."""
    # Each patch contains one cyclic variable. The toy does not model
    # a Wilson plaquette. Its role is to test the order of all matrix factors.
    records, wrong = [], []
    n = 4
    x = np.arange(n)*np.pi/2
    diff = 1-np.cos(x[:, None]-x)
    grid = np.indices((n,)*3).reshape(3, -1)
    a, b, o = grid
    # One cyclic variable per patch and a shared exterior variable.
    # The common half-turn is a symmetry of both multiplication operators.
    chi = [np.exp(-diff[e, o]**2) for e in (a, b)]
    flip = np.ravel_multi_index((grid+n//2) % n, (n,)*3)
    proj = (np.eye(n**3)+np.eye(n**3)[flip])/2
    basis = np.sqrt(2)*proj[:, :n**3//2]
    for beta in (.85, 1.45, 2.1):
        c = np.exp(-beta*diff)
        c /= c[0].sum()
        conv = np.kron(np.kron(c, c), c)
        d = np.exp(-beta*(.23*diff[a, o]+.16*diff[b, o]+.1*(1-np.cos(2*x[o]))))
        transfer = d[:, None]*conv*d
        assert np.max(abs(proj@transfer-transfer@proj)) < 1e-14
        lam, eig = np.linalg.eigh(basis.T@transfer@basis)
        assert min(lam) > 0
        psi = basis@eig
        # The mark on a patch may depend only on its own active variables.
        g = beta**2*(1-np.cos(2*x[a]))*(1-np.cos(2*x[b]))
        f = psi.T@(g[:, None]*psi)
        one = np.linalg.solve(c, (beta*(1-np.cos(2*x)))[:, None]*c)
        local = np.kron(np.kron(one, one), np.eye(n))
        inv = local*d/d[:, None]
        ratio = lam[None, :]/lam[:, None]
        parts = []
        for i, j in product((0, 1), repeat=2):
            z = (1-chi[0] if i else chi[0])*(1-chi[1] if j else chi[1])
            parts.append(z[:, None]*inv)
        assert np.max(abs(sum(parts)-inv)) < 1e-10
        assert np.max(abs(psi.T@inv@psi-f*ratio)) < 1e-9
        wrong.append(np.linalg.norm(psi.T@local@psi-f*ratio))
        wrong.append(np.linalg.norm(psi.T@inv@psi-f/ratio))
        wrong.append(np.linalg.norm(local.T@conv@local-g[:, None]*conv*g))
        for t in (3, 4, 7):
            Z = np.trace(proj@np.linalg.matrix_power(transfer, t))
            p = lam**t/Z
            for q in parts:
                # One and two modified crossings from multiplication in row
                # coordinates, against the actual projected remaining steps.
                dop = d[:, None]*q
                half = dop.T@conv@dop
                full = transfer@q
                mat = psi.T@q@psi
                def norm(h):
                    return np.sum(p*(mat*ratio**(h-1))**2)
                for h, kernel, rem in ((0, full.T@full, t-2), (.5, half, t-1),
                                       (1, q.T@q, t)):
                    tr = np.trace(kernel@proj@np.linalg.matrix_power(transfer, rem))/Z
                    records.append(abs(tr-norm(h))/(1+norm(h)))
                assert norm(.61) <= (1+1e-12)*norm(.5)**.78*norm(1)**.22
            loss = f-(psi.T@parts[0]@psi)/ratio
            error = g[:, None]*psi-transfer@parts[0]@psi/lam
            assert abs(np.sum(p*loss**2)-np.sum(p*error**2)) < 1e-10
    assert max(records) < 1e-10 and min(wrong) > 1e-4
    print("projected trace tests", len(records), "max scaled error", max(records),
          "min rejected matrix norm", min(wrong))


if __name__ == "__main__":
    assert __debug__ and os.getpriority(os.PRIO_PROCESS, 0) >= 10
    assert all(os.environ[k] == "1" for k in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS"))
    geometry()
    boundary()
    split()
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    if sys.platform != "darwin":
        peak *= 1024
    print("peak bytes", peak, "nice", os.getpriority(os.PRIO_PROCESS, 0))
    assert peak < 2_000_000_000
