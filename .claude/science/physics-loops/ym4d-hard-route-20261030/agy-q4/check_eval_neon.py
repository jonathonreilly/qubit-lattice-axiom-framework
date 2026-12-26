#!/usr/bin/env python3
"""Exact rational / integer sanity checks for the two propositions in
library/gap-approach-eval-neon.md (Q4). No floats are used in any assertion."""

from fractions import Fraction


def qmul(p, q):
    a0, a1, a2, a3 = p
    b0, b1, b2, b3 = q
    return (
        a0 * b0 - a1 * b1 - a2 * b2 - a3 * b3,
        a0 * b1 + a1 * b0 + a2 * b3 - a3 * b2,
        a0 * b2 - a1 * b3 + a2 * b0 + a3 * b1,
        a0 * b3 + a1 * b2 - a2 * b1 + a3 * b0,
    )


def qdot(p, q):
    return sum(x * y for x, y in zip(p, q))


def test_quaternion_averaging():
    """Verify (1/4) sum_{B in {1,i,j,k}} (pB)_0 (qB)_0 = (1/4) <p, q>."""
    units = [
        (1, 0, 0, 0),
        (0, 1, 0, 0),
        (0, 0, 1, 0),
        (0, 0, 0, 1),
    ]
    samples = [
        ((Fraction(3, 5), Fraction(4, 5), Fraction(0), Fraction(0)),
         (Fraction(1, 3), Fraction(-2, 3), Fraction(2, 3), Fraction(0))),
        ((Fraction(1, 2), Fraction(1, 2), Fraction(1, 2), Fraction(1, 2)),
         (Fraction(2, 7), Fraction(-3, 7), Fraction(6, 7), Fraction(0))),
        ((Fraction(7), Fraction(-5), Fraction(11), Fraction(13)),
         (Fraction(-2), Fraction(3), Fraction(-17), Fraction(19))),
    ]
    for p, q in samples:
        lhs = sum(qmul(p, b)[0] * qmul(q, b)[0] for b in units) * Fraction(1, 4)
        rhs = qdot(p, q) * Fraction(1, 4)
        assert lhs == rhs, f"Mismatch: {lhs} != {rhs}"
    print("PASS: quaternion right-averaging identity")


def test_quadratic_decoupling():
    """Verify ||d a||^2 + ||a||^2 + ||a + d theta||^2 == ||d b||^2 + 2||b||^2 + (1/2)||d theta||^2
    with b = a + (1/2) d theta on a 4x4x4 periodic torus, exact rationals."""
    L = 4
    sites = [(x, y, z) for x in range(L) for y in range(L) for z in range(L)]

    def step(s, mu):
        x, y, z = s
        if mu == 0:
            return ((x + 1) % L, y, z)
        if mu == 1:
            return (x, (y + 1) % L, z)
        return (x, y, (z + 1) % L)

    # Deterministic nontrivial rational fields (3 color components)
    theta = {
        s: tuple(Fraction((3 * s[0] + 5 * s[1] + 7 * s[2] + c + 1) % 11 - 5, 3) for c in range(3))
        for s in sites
    }
    a = {
        (s, mu): tuple(Fraction((2 * s[0] - s[1] + 4 * s[2] + 3 * mu + c) % 13 - 6, 5) for c in range(3))
        for s in sites for mu in range(3)
    }

    dtheta = {
        (s, mu): tuple(theta[step(s, mu)][c] - theta[s][c] for c in range(3))
        for s in sites for mu in range(3)
    }
    b = {
        k: tuple(a[k][c] + Fraction(1, 2) * dtheta[k][c] for c in range(3))
        for k in a
    }

    def curl_norm_sq(field):
        total = Fraction(0)
        for s in sites:
            for mu, nu in ((0, 1), (0, 2), (1, 2)):
                s_mu = step(s, mu)
                s_nu = step(s, nu)
                for c in range(3):
                    val = (
                        field[(s, mu)][c]
                        + field[(s_mu, nu)][c]
                        - field[(s_nu, mu)][c]
                        - field[(s, nu)][c]
                    )
                    total += val * val
        return total

    def edge_norm_sq(field):
        return sum(val * val for vec in field.values() for val in vec)

    a_plus_dt = {
        k: tuple(a[k][c] + dtheta[k][c] for c in range(3))
        for k in a
    }

    lhs = curl_norm_sq(a) + edge_norm_sq(a) + edge_norm_sq(a_plus_dt)
    rhs = curl_norm_sq(b) + 2 * edge_norm_sq(b) + Fraction(1, 2) * edge_norm_sq(dtheta)
    assert lhs == rhs, f"Decoupling mismatch: {lhs} != {rhs}"
    assert curl_norm_sq(dtheta) == 0, "d(d theta) != 0"
    print(f"PASS: 3D torus quadratic decoupling exact identity (LHS = RHS = {lhs})")


def test_adjoint_gradient_identity():
    """Verify |grad_w (2 (Re W)^2 - 1)|^2 = 16 (Re W)^2 (1 - (Re W)^2) = 4 (1 - (2 (Re W)^2 - 1)^2)
    on rational unit quaternions W."""
    # Pythagorean unit quaternions: (p^2+q^2+r^2+s^2 = m^2)
    # e.g., 1^2 + 2^2 + 2^2 + 0^2 = 3^2; 1^2 + 2^2 + 4^2 + 2^2 = 5^2; 1^2 + 1^2 + 1^2 + 1^2 = 2^2
    quats = [
        (Fraction(1, 3), Fraction(2, 3), Fraction(2, 3), Fraction(0)),
        (Fraction(1, 5), Fraction(2, 5), Fraction(4, 5), Fraction(2, 5)),
        (Fraction(1, 2), Fraction(1, 2), Fraction(1, 2), Fraction(1, 2)),
        (Fraction(3, 7), Fraction(2, 7), Fraction(6, 7), Fraction(0)),
    ]
    basis = [
        (0, 1, 0, 0),
        (0, 0, 1, 0),
        (0, 0, 0, 1),
    ]
    for w in quats:
        assert qdot(w, w) == 1
        # Left-invariant orthonormal tangent frame at w: {w * tau_a}
        # Directional derivative of f(W) = 2 W_0^2 - 1 along w * tau_a is 4 W_0 (w * tau_a)_0
        grad_sq = Fraction(0)
        for tau in basis:
            dW = qmul(w, tau)
            df = 4 * w[0] * dW[0]
            grad_sq += df * df
        f_val = 2 * w[0] * w[0] - 1
        expected = 4 * (1 - f_val * f_val)
        assert grad_sq == expected, f"Grad sq mismatch: {grad_sq} != {expected}"
        assert grad_sq <= 4
    print("PASS: adjoint Polyakov loop gradient norm identity")


def test_criterion12_budget():
    """Check the exact rational share of 48 r^4 in row 2009 (12) at beta = 51/50."""
    # From row 2015 (three-level Bessel lower bound): r(51/50) > 8/33
    r_lo = Fraction(8, 33)
    # Row 2009: 48 r^4 vs budget 1/2
    lead_lo = 48 * (r_lo ** 4)
    # Row 2009 upper bound: 27/128
    lead_hi = Fraction(27, 128)
    assert lead_lo > Fraction(16, 100), f"Unexpected lead_lo = {float(lead_lo)}"
    assert lead_lo < lead_hi
    print(f"PASS: at beta=51/50, 48 r^4 in ({lead_lo} = {float(lead_lo):.6f}, {lead_hi} = {float(lead_hi):.6f}) against budget 1/2")


if __name__ == "__main__":
    test_quaternion_averaging()
    test_quadratic_decoupling()
    test_adjoint_gradient_identity()
    test_criterion12_budget()
    print("ALL CHECKS PASSED")
