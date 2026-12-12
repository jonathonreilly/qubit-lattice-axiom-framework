"""
Core numerical library for the 3D SU(2) slice G1' strong-coupling guide on (Z/8)^3.
Implements:
  1. High-precision modified Bessel functions I_n(s) via convergent power series
     and independent 1D Simpson/Gauss quadrature verification.
  2. Unit-quaternion (S^3) <-> 2x2 complex SU(2) algebra and deterministic backgrounds.
  3. Exact 6-sublattice vectorized Kennedy-Pendleton + S^3-rejection Gibbs heatbath
     and microcanonical overrelaxation for nu_b and local tilted law mu_{b,s,U}.
  4. Independent sequential 2x2 complex SU(2) Metropolis-Hastings sampler and
     2x2 complex matrix observable evaluator for cross-checking.
  5. Six local gauge-invariant observables H_{U,1}..H_{U,6}, rank/zero pruning,
     Madras-Sokal tau_int, split-Rhat, blocked standard errors, delete-one-block
     jackknife, and two-sample block bootstrap.
"""

import os
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")

import hashlib
import math
import resource
import numpy as np

L_DEFAULT = 8


# ---------------------------------------------------------------------------
# 1. Exact/series Bessel functions and SU(2) class-function quadrature
# ---------------------------------------------------------------------------

def bessel_i(n: int, s: float, tol: float = 1e-18, max_terms: int = 80) -> float:
    """Modified Bessel function I_n(s) via exact Taylor series."""
    n = abs(int(n))
    half_s = 0.5 * float(s)
    if half_s == 0.0:
        return 1.0 if n == 0 else 0.0
    term = (half_s ** n) / math.factorial(n)
    total = term
    hs2 = half_s * half_s
    for m in range(1, max_terms):
        term *= hs2 / (m * (m + n))
        total += term
        if abs(term) <= tol * abs(total):
            break
    return total


def bessel_ratio_u(s: float) -> float:
    """Return u(s) = I_2(s) / I_1(s) (0 at s == 0)."""
    if s == 0.0:
        return 0.0
    return bessel_i(2, s) / bessel_i(1, s)


def z0_series(s: float) -> float:
    """Return Z_0(s) = int_{SU(2)} exp(s x(g)) dg = 2 I_1(s) / s."""
    if s == 0.0:
        return 1.0
    return 2.0 * bessel_i(1, s) / float(s)


def su2_class_quadrature(func, n_pts: int = 4000) -> float:
    """
    Composite Simpson integration of a class function func(cos_theta) against
    SU(2) probability Haar measure (2/pi) int_0^pi func(cos(theta)) sin^2(theta) dtheta.
    """
    if n_pts % 2 == 1:
        n_pts += 1
    theta = np.linspace(0.0, math.pi, n_pts + 1, dtype=np.float64)
    h = math.pi / n_pts
    vals = func(np.cos(theta)) * (np.sin(theta) ** 2) * (2.0 / math.pi)
    weights = np.ones(n_pts + 1, dtype=np.float64)
    weights[1:-1:2] = 4.0
    weights[2:-2:2] = 2.0
    return float(np.sum(weights * vals) * (h / 3.0))


# ---------------------------------------------------------------------------
# 2. Quaternion (S^3) and 2x2 complex SU(2) matrix algebra
# ---------------------------------------------------------------------------

def q_mul(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """
    Multiply arrays of SU(2) quaternions under M(a) = a0 I + i (a1 s1 + a2 s2 + a3 s3):
      M(a) M(b) = M(c) with
      c0 = a0 b0 - a_vec . b_vec
      c_vec = a0 b_vec + b0 a_vec - (a_vec x b_vec)
    """
    a0, a1, a2, a3 = a[..., 0], a[..., 1], a[..., 2], a[..., 3]
    b0, b1, b2, b3 = b[..., 0], b[..., 1], b[..., 2], b[..., 3]
    c0 = a0 * b0 - (a1 * b1 + a2 * b2 + a3 * b3)
    c1 = a0 * b1 + b0 * a1 - (a2 * b3 - a3 * b2)
    c2 = a0 * b2 + b0 * a2 - (a3 * b1 - a1 * b3)
    c3 = a0 * b3 + b0 * a3 - (a1 * b2 - a2 * b1)
    return np.stack((c0, c1, c2, c3), axis=-1)


def q_dag(a: np.ndarray) -> np.ndarray:
    """Conjugate/inverse quaternion M(a)^(-1) = M(a)^dagger."""
    out = np.empty_like(a)
    out[..., 0] = a[..., 0]
    out[..., 1:] = -a[..., 1:]
    return out


def q_dot(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """Return x(M(a) M(b)^dagger) = <a, b>_{R^4}."""
    return np.sum(a * b, axis=-1)


def q_normalize(a: np.ndarray) -> np.ndarray:
    """Project onto S^3."""
    nrm = np.linalg.norm(a, axis=-1, keepdims=True)
    return a / nrm


def q_to_matrix(a: np.ndarray) -> np.ndarray:
    """
    Convert quaternion array (..., 4) to 2x2 complex SU(2) matrices (..., 2, 2):
      M(a) = [[a0 + i a3,  a2 + i a1],
              [-a2 + i a1, a0 - i a3]]
    """
    a0, a1, a2, a3 = a[..., 0], a[..., 1], a[..., 2], a[..., 3]
    m = np.empty(a.shape[:-1] + (2, 2), dtype=np.complex128)
    m[..., 0, 0] = a0 + 1j * a3
    m[..., 0, 1] = a2 + 1j * a1
    m[..., 1, 0] = -a2 + 1j * a1
    m[..., 1, 1] = a0 - 1j * a3
    return m


def matrix_to_q(m: np.ndarray) -> np.ndarray:
    """Convert 2x2 complex SU(2) matrix array (..., 2, 2) to quaternion array (..., 4)."""
    a0 = 0.5 * np.real(m[..., 0, 0] + m[..., 1, 1])
    a3 = 0.5 * np.imag(m[..., 0, 0] - m[..., 1, 1])
    a2 = 0.5 * np.real(m[..., 0, 1] - m[..., 1, 0])
    a1 = 0.5 * np.imag(m[..., 0, 1] + m[..., 1, 0])
    return np.stack((a0, a1, a2, a3), axis=-1)


def random_haar_q(rng: np.random.Generator, shape: tuple) -> np.ndarray:
    """Draw i.i.d. probability Haar elements on SU(2) as unit quaternions of shape + (4,)."""
    z = rng.standard_normal(shape + (4,))
    return q_normalize(z)


def apply_gauge_q(links: np.ndarray, g: np.ndarray) -> np.ndarray:
    """
    Apply vertex gauge transformation (A^g)_{x, x+e_d} = g_x^(-1) A_{x, x+e_d} g_{x+e_d}.
    links: (L, L, L, 3, 4), g: (L, L, L, 4).
    """
    g_inv = q_dag(g)
    out = np.empty_like(links)
    for d in range(3):
        g_head = np.roll(g, shift=-1, axis=d)
        out[..., d, :] = q_mul(q_mul(g_inv, links[..., d, :]), g_head)
    return q_normalize(out)


# ---------------------------------------------------------------------------
# 3. Deterministic Background Configurations on (Z/L)^3
# ---------------------------------------------------------------------------

def build_background(name: str, L: int = L_DEFAULT) -> np.ndarray:
    """
    Construct preregistered background U of shape (L, L, L, 3, 4) in unit quaternions.
    Supported names:
      'identity', 'centre', 'noncomm_pi4', 'noncomm_pi3', 'rough_haar', 'rough_z2',
      and 'const_neg_isigma' (for gauge-equivalence validation against 'centre').
    """
    U = np.zeros((L, L, L, 3, 4), dtype=np.float64)
    if name == "identity":
        U[..., 0] = 1.0
        return U
    elif name == "centre":
        coords = np.arange(L)
        X0, X1, X2 = np.meshgrid(coords, coords, coords, indexing="ij")
        # d = 0 (i=1): sum_{j<1} x_j = 0 -> (+I)
        U[..., 0, 0] = 1.0
        # d = 1 (i=2): (-I)^{x_1}
        U[..., 1, 0] = np.where((X0 % 2) == 0, 1.0, -1.0)
        # d = 2 (i=3): (-I)^{x_1 + x_2}
        U[..., 2, 0] = np.where(((X0 + X1) % 2) == 0, 1.0, -1.0)
        return U
    elif name == "noncomm_pi4":
        alpha = math.pi / 4.0
        c, s = math.cos(alpha), math.sin(alpha)
        for d in range(3):
            U[..., d, 0] = c
            U[..., d, d + 1] = s
        return U
    elif name == "noncomm_pi3":
        alpha = math.pi / 3.0
        c, s = math.cos(alpha), math.sin(alpha)
        for d in range(3):
            U[..., d, 0] = c
            U[..., d, d + 1] = s
        return U
    elif name == "const_neg_isigma":
        # U_d = -i sigma_{d+1}
        for d in range(3):
            U[..., d, d + 1] = -1.0
        return U
    elif name == "rough_haar":
        rng = np.random.Generator(np.random.PCG64(20262439))
        return random_haar_q(rng, (L, L, L, 3))
    elif name == "rough_z2":
        rng = np.random.Generator(np.random.PCG64(20262440))
        signs = rng.choice(np.array([-1.0, 1.0]), size=(L, L, L, 3))
        U[..., 0] = signs
        return U
    else:
        raise ValueError(f"Unknown background name: {name}")


def array_sha256(arr: np.ndarray) -> str:
    """Deterministic SHA-256 hex digest of contiguous float64 bytes."""
    c = np.ascontiguousarray(arr, dtype=np.float64)
    return hashlib.sha256(c.tobytes()).hexdigest()


# ---------------------------------------------------------------------------
# 4. Precomputed Background Weights and Vectorized Gauge-Invariant Observables
# ---------------------------------------------------------------------------

def compute_plaquettes_q(A: np.ndarray) -> np.ndarray:
    """
    Compute half-traces x(A_p) for all 3 * L^3 geometric plaquettes.
    Planes: p_idx 0 -> (0,1), 1 -> (0,2), 2 -> (1,2).
    Returns array of shape (L, L, L, 3).
    """
    L = A.shape[0]
    xp = np.empty((L, L, L, 3), dtype=np.float64)
    planes = ((0, 1), (0, 2), (1, 2))
    for idx, (d1, d2) in enumerate(planes):
        # Path 1: A_{d1}(x) A_{d2}(x + e_{d1})
        p1 = q_mul(A[..., d1, :], np.roll(A[..., d2, :], shift=-1, axis=d1))
        # Path 2: A_{d2}(x) A_{d1}(x + e_{d2})
        p2 = q_mul(A[..., d2, :], np.roll(A[..., d1, :], shift=-1, axis=d2))
        # x(p1 p2^dagger) = <p1, p2>
        xp[..., idx] = q_dot(p1, p2)
    return xp


def compute_rectangles_q(A: np.ndarray) -> np.ndarray:
    """
    Compute half-traces x(A_r) for all 6 * L^3 planar 1x2 rectangles
    (ordered pairs (d1, d2) with length 2 along d1, width 1 along d2).
    Returns array of shape (L, L, L, 6).
    """
    L = A.shape[0]
    # Double links A^{(2)}_d(x) = A_d(x) A_d(x + e_d)
    A2 = [q_mul(A[..., d, :], np.roll(A[..., d, :], shift=-1, axis=d)) for d in range(3)]
    xr = np.empty((L, L, L, 6), dtype=np.float64)
    pairs = ((0, 1), (1, 0), (0, 2), (2, 0), (1, 2), (2, 1))
    for idx, (d1, d2) in enumerate(pairs):
        # Path 1: A^{(2)}_{d1}(x) A_{d2}(x + 2 e_{d1})
        p1 = q_mul(A2[d1], np.roll(A[..., d2, :], shift=-2, axis=d1))
        # Path 2: A_{d2}(x) A^{(2)}_{d1}(x + e_{d2})
        p2 = q_mul(A[..., d2, :], np.roll(A2[d1], shift=-1, axis=d2))
        xr[..., idx] = q_dot(p1, p2)
    return xr


def compute_chairs_q(A: np.ndarray) -> np.ndarray:
    """
    Compute half-traces x(A_c) for all 4 * 3 * L^3 = 12 * L^3 perpendicular
    two-plaquette 6-link bent chairs (4 orientations per hinge edge (x, d0)).
    Returns array of shape (L, L, L, 3, 4).
    """
    L = A.shape[0]
    xc = np.empty((L, L, L, 3, 4), dtype=np.float64)
    transverse = ((1, 2), (0, 2), (0, 1))
    for d0 in range(3):
        d1, d2 = transverse[d0]
        s1_plus, s1_minus = _staple_pair_full(A, d0, d1)
        s2_plus, s2_minus = _staple_pair_full(A, d0, d2)
        xc[..., d0, 0] = q_dot(s1_plus, s2_plus)
        xc[..., d0, 1] = q_dot(s1_plus, s2_minus)
        xc[..., d0, 2] = q_dot(s1_minus, s2_plus)
        xc[..., d0, 3] = q_dot(s1_minus, s2_minus)
    return xc


def _staple_pair_full(A: np.ndarray, d0: int, dj: int):
    """
    Return forward and backward staples S^+_{dj}(e), S^-_{dj}(e) connecting x -> x + e_{d0}
    in plane (d0, dj) for all x in (Z/L)^3.
      S^+_{dj}(x) = A_{dj}(x) A_{d0}(x + e_{dj}) A_{dj}(x + e_{d0})^dagger
      S^-_{dj}(x) = A_{dj}(x - e_{dj})^dagger A_{d0}(x - e_{dj}) A_{dj}(x - e_{dj} + e_{d0})
    """
    a_dj = A[..., dj, :]
    a_d0 = A[..., d0, :]
    # Forward staple
    s_plus = q_mul(
        q_mul(a_dj, np.roll(a_d0, shift=-1, axis=dj)),
        q_dag(np.roll(a_dj, shift=-1, axis=d0)),
    )
    # Backward staple: let y = x - e_{dj} (shift=+1 along axis dj)
    a_dj_y = np.roll(a_dj, shift=1, axis=dj)
    a_d0_y = np.roll(a_d0, shift=1, axis=dj)
    a_dj_y_p0 = np.roll(a_dj_y, shift=-1, axis=d0)
    s_minus = q_mul(q_mul(q_dag(a_dj_y), a_d0_y), a_dj_y_p0)
    return s_plus, s_minus


class BackgroundContext:
    """Precomputed holonomy weights for a fixed background U."""

    def __init__(self, name: str, U: np.ndarray):
        self.name = name
        self.U = U.copy()
        self.L = U.shape[0]
        self.x_Up = compute_plaquettes_q(self.U)
        self.x_Ur = compute_rectangles_q(self.U)
        self.x_Uc = compute_chairs_q(self.U)
        self.chi1_Up = 4.0 * (self.x_Up ** 2) - 1.0


def evaluate_observables_q(A: np.ndarray, bg: BackgroundContext) -> np.ndarray:
    """
    Evaluate the 6 preregistered real gauge-invariant observables H_{U,1}..H_{U,6}:
      H1: sum_p x(U_p) x(A_p)
      H2: sum_p x(A_p)
      H3: sum_r x(U_r) x(A_r)
      H4: sum_r x(A_r)
      H5: sum_c x(U_c) x(A_c)
      H6: sum_p chi_1(U_p) chi_1(A_p),  chi_1(g) = 4 x(g)^2 - 1
    """
    xp = compute_plaquettes_q(A)
    xr = compute_rectangles_q(A)
    xc = compute_chairs_q(A)
    chi1_Ap = 4.0 * (xp ** 2) - 1.0
    h1 = float(np.sum(bg.x_Up * xp))
    h2 = float(np.sum(xp))
    h3 = float(np.sum(bg.x_Ur * xr))
    h4 = float(np.sum(xr))
    h5 = float(np.sum(bg.x_Uc * xc))
    h6 = float(np.sum(bg.chi1_Up * chi1_Ap))
    return np.array([h1, h2, h3, h4, h5, h6], dtype=np.float64)


# ---------------------------------------------------------------------------
# 5. Exact SU(2) Single-Link Heatbath + Microcanonical Overrelaxation Sampler
# ---------------------------------------------------------------------------

def sample_su2_radial_r0(rng: np.random.Generator, alpha: np.ndarray) -> np.ndarray:
    """
    Exact draw of r0 in [-1, 1] with density proportional to sqrt(1 - r0^2) exp(alpha * r0)
    for arbitrary non-negative array alpha >= 0:
      - alpha <= 1.5: exact S^3 rejection sampling (draw uniform on S^3, accept with
        prob exp(alpha * (r0 - 1)) in (0, 1]). Exact down to alpha = 0 (100% acceptance).
      - alpha > 1.5: exact Kennedy-Pendleton (1985) Gamma(3/2, 1) transformation
        delta^2 = (-ln U1 - ln U2 cos^2(2 pi U3)) / (2 alpha), accept iff delta^2 <= 1
        and U4^2 <= 1 - delta^2, r0 = 1 - 2 delta^2.
    """
    flat_alpha = alpha.ravel()
    n = flat_alpha.shape[0]
    r0_out = np.empty(n, dtype=np.float64)

    # Branch 1: alpha <= 1.5
    idx_low = np.nonzero(flat_alpha <= 1.5)[0]
    if idx_low.size > 0:
        rem = idx_low.copy()
        while rem.size > 0:
            z = rng.standard_normal((rem.size, 4))
            z0 = z[:, 0] / np.linalg.norm(z, axis=1)
            a_rem = flat_alpha[rem]
            u = rng.random(rem.size)
            acc = u <= np.exp(a_rem * (z0 - 1.0))
            if np.any(acc):
                r0_out[rem[acc]] = z0[acc]
                rem = rem[~acc]

    # Branch 2: alpha > 1.5 (Kennedy-Pendleton)
    idx_high = np.nonzero(flat_alpha > 1.5)[0]
    if idx_high.size > 0:
        rem = idx_high.copy()
        while rem.size > 0:
            m = rem.size
            # random() is in [0.0, 1.0); 1.0 - random() is strictly in (0.0, 1.0]
            u1 = 1.0 - rng.random(m)
            u2 = 1.0 - rng.random(m)
            u3 = rng.random(m)
            u4 = rng.random(m)
            c2 = np.cos(2.0 * math.pi * u3) ** 2
            y = -np.log(u1) - np.log(u2) * c2
            d2 = y / (2.0 * flat_alpha[rem])
            acc = (d2 <= 1.0) & ((u4 * u4) <= (1.0 - d2))
            if np.any(acc):
                r0_out[rem[acc]] = 1.0 - 2.0 * d2[acc]
                rem = rem[~acc]

    return r0_out.reshape(alpha.shape)


def sample_su2_from_field(rng: np.random.Generator, w: np.ndarray) -> np.ndarray:
    """
    Draw exact conditional link quaternions a in S^3 from density proportional to
    exp(<a, w>_{R^4}) for arbitrary field w of shape (..., 4).
    """
    alpha = np.linalg.norm(w, axis=-1)
    r0 = sample_su2_radial_r0(rng, alpha)
    # Draw uniform direction on S^2 for (r1, r2, r3)
    vec = rng.standard_normal(w.shape[:-1] + (3,))
    vec /= np.linalg.norm(vec, axis=-1, keepdims=True)
    rad = np.sqrt(np.maximum(0.0, 1.0 - r0 * r0))[..., None]
    r = np.concatenate((r0[..., None], rad * vec), axis=-1)

    # For alpha > 0, A = R * W where W = w / alpha; for alpha == 0, R is already uniform on S^3
    out = r.copy()
    pos = alpha > 0.0
    if np.any(pos):
        w_hat = w[pos] / alpha[pos][..., None]
        out[pos] = q_mul(r[pos], w_hat)
    return out


class ParityMasks:
    """Cached boolean masks for checkerboard parity c = (x0 + x1 + x2) mod 2."""

    def __init__(self, L: int = L_DEFAULT):
        coords = np.arange(L)
        X0, X1, X2 = np.meshgrid(coords, coords, coords, indexing="ij")
        parity = (X0 + X1 + X2) % 2
        self.masks = (parity == 0, parity == 1)


def compute_link_field_dir(A: np.ndarray, U: np.ndarray, b: float, s: float, d0: int) -> np.ndarray:
    """
    Compute w_e = b * sum_{k=1}^4 s_k(e) + s * u_e for all links in direction d0.
    Returns shape (L, L, L, 4).
    """
    L = A.shape[0]
    w = np.zeros((L, L, L, 4), dtype=np.float64)
    if b != 0.0:
        transverse = ((1, 2), (0, 2), (0, 1))[d0]
        staple_sum = np.zeros((L, L, L, 4), dtype=np.float64)
        for dj in transverse:
            sp, sm = _staple_pair_full(A, d0, dj)
            staple_sum += sp + sm
        w += b * staple_sum
    if s != 0.0:
        w += s * U[..., d0, :]
    return w


def heatbath_sweep(
    A: np.ndarray,
    U: np.ndarray,
    b: float,
    s: float,
    rng: np.random.Generator,
    pmasks: ParityMasks,
) -> None:
    """One full-lattice exact Gibbs heatbath sweep over the 6 conditionally independent sublattices."""
    if b == 0.0:
        # At b = 0 all 3*L^3 links are mutually independent!
        w_all = (s * U) if (s != 0.0) else np.zeros_like(A)
        A[...] = sample_su2_from_field(rng, w_all)
        return

    for d0 in range(3):
        for c in (0, 1):
            mask = pmasks.masks[c]
            w_dir = compute_link_field_dir(A, U, b, s, d0)
            A[mask, d0, :] = sample_su2_from_field(rng, w_dir[mask])


def overrelaxation_sweep(
    A: np.ndarray,
    U: np.ndarray,
    b: float,
    s: float,
    pmasks: ParityMasks,
) -> None:
    """One full-lattice microcanonical overrelaxation sweep over the 6 sublattices."""
    for d0 in range(3):
        for c in (0, 1):
            mask = pmasks.masks[c]
            w_sub = compute_link_field_dir(A, U, b, s, d0)[mask]
            alpha = np.linalg.norm(w_sub, axis=-1, keepdims=True)
            pos = (alpha[..., 0] > 1e-14)
            if np.any(pos):
                a_cur = A[mask, d0, :]
                w_hat = np.zeros_like(w_sub)
                w_hat[pos] = w_sub[pos] / alpha[pos]
                dot = np.sum(a_cur[pos] * w_hat[pos], axis=-1, keepdims=True)
                a_cur[pos] = 2.0 * dot * w_hat[pos] - a_cur[pos]
                A[mask, d0, :] = a_cur


def compound_sweep(
    A: np.ndarray,
    U: np.ndarray,
    b: float,
    s: float,
    rng: np.random.Generator,
    pmasks: ParityMasks,
    n_overrelax: int = 3,
    step_idx: int = 0,
) -> None:
    """1 exact heatbath sweep + n_overrelax overrelaxation sweeps (+ periodic S^3 reprojection)."""
    heatbath_sweep(A, U, b, s, rng, pmasks)
    if b != 0.0 and n_overrelax > 0:
        for _ in range(n_overrelax):
            overrelaxation_sweep(A, U, b, s, pmasks)
    if (step_idx + 1) % 50 == 0:
        A[...] = q_normalize(A)


def run_ensemble(
    bg_measure: np.ndarray,
    eval_contexts: list,
    b: float,
    s: float,
    n_chains: int,
    n_burn: int,
    n_meas: int,
    seed_base: int,
    n_overrelax: int = 3,
) -> dict:
    """
    Run n_chains independent starts (alternating cold ordered start and hot Haar start).
    bg_measure: U array (L, L, L, 3, 4) defining the measure mu_{b,s,U} (ignored if s == 0).
    eval_contexts: list of BackgroundContext objects whose 6 observables are measured on every sweep.
    Returns dict with per-context series of shape (n_chains, n_meas, 6).
    """
    L = bg_measure.shape[0]
    pmasks = ParityMasks(L)
    n_ctx = len(eval_contexts)
    data = [np.empty((n_chains, n_meas, 6), dtype=np.float64) for _ in range(n_ctx)]

    for ch in range(n_chains):
        rng = np.random.Generator(np.random.PCG64(seed_base + 1009 * ch))
        if (ch % 2) == 0:
            # Cold start: identity if s == 0, else U
            if s == 0.0:
                A = np.zeros((L, L, L, 3, 4), dtype=np.float64)
                A[..., 0] = 1.0
            else:
                A = bg_measure.copy()
        else:
            # Hot start: i.i.d. Haar random
            A = random_haar_q(rng, (L, L, L, 3))

        for t in range(n_burn):
            compound_sweep(A, bg_measure, b, s, rng, pmasks, n_overrelax=n_overrelax, step_idx=t)

        for t in range(n_meas):
            compound_sweep(A, bg_measure, b, s, rng, pmasks, n_overrelax=n_overrelax, step_idx=n_burn + t)
            if n_ctx == 1:
                data[0][ch, t, :] = evaluate_observables_q(A, eval_contexts[0])
            else:
                # Share xp, xr, xc computation across all contexts!
                xp = compute_plaquettes_q(A)
                xr = compute_rectangles_q(A)
                xc = compute_chairs_q(A)
                chi1_Ap = 4.0 * (xp ** 2) - 1.0
                h2 = float(np.sum(xp))
                h4 = float(np.sum(xr))
                for k, ctx in enumerate(eval_contexts):
                    data[k][ch, t, 0] = float(np.sum(ctx.x_Up * xp))
                    data[k][ch, t, 1] = h2
                    data[k][ch, t, 2] = float(np.sum(ctx.x_Ur * xr))
                    data[k][ch, t, 3] = h4
                    data[k][ch, t, 4] = float(np.sum(ctx.x_Uc * xc))
                    data[k][ch, t, 5] = float(np.sum(ctx.chi1_Up * chi1_Ap))

    return {ctx.name: data[k] for k, ctx in enumerate(eval_contexts)}


# ---------------------------------------------------------------------------
# 6. Independent 2x2 Complex Matrix Sequential Metropolis Checker
# ---------------------------------------------------------------------------

def evaluate_observables_matrix_slow(Am: np.ndarray, Um: np.ndarray) -> np.ndarray:
    """
    Completely independent observable evaluator using explicit 2x2 complex matrix
    multiplications and 0.5 * Re(tr(.)) on loops (no quaternion formulas).
    Am, Um: shape (L, L, L, 3, 2, 2) complex128.
    """
    L = Am.shape[0]
    planes = ((0, 1), (0, 2), (1, 2))

    def half_tr(M):
        return 0.5 * np.real(M[..., 0, 0] + M[..., 1, 1])

    def dag(M):
        return np.swapaxes(np.conj(M), -1, -2)

    h1 = 0.0
    h2 = 0.0
    h6 = 0.0
    for d1, d2 in planes:
        Ap = (
            Am[..., d1, :, :]
            @ np.roll(Am[..., d2, :, :], -1, axis=d1)
            @ dag(np.roll(Am[..., d1, :, :], -1, axis=d2))
            @ dag(Am[..., d2, :, :])
        )
        Up = (
            Um[..., d1, :, :]
            @ np.roll(Um[..., d2, :, :], -1, axis=d1)
            @ dag(np.roll(Um[..., d1, :, :], -1, axis=d2))
            @ dag(Um[..., d2, :, :])
        )
        xA = half_tr(Ap)
        xU = half_tr(Up)
        h1 += float(np.sum(xU * xA))
        h2 += float(np.sum(xA))
        h6 += float(np.sum((4.0 * xU * xU - 1.0) * (4.0 * xA * xA - 1.0)))

    h3 = 0.0
    h4 = 0.0
    pairs = ((0, 1), (1, 0), (0, 2), (2, 0), (1, 2), (2, 1))
    for d1, d2 in pairs:
        A_d1_2 = Am[..., d1, :, :] @ np.roll(Am[..., d1, :, :], -1, axis=d1)
        U_d1_2 = Um[..., d1, :, :] @ np.roll(Um[..., d1, :, :], -1, axis=d1)
        Ar = (
            A_d1_2
            @ np.roll(Am[..., d2, :, :], -2, axis=d1)
            @ dag(np.roll(A_d1_2, -1, axis=d2))
            @ dag(Am[..., d2, :, :])
        )
        Ur = (
            U_d1_2
            @ np.roll(Um[..., d2, :, :], -2, axis=d1)
            @ dag(np.roll(U_d1_2, -1, axis=d2))
            @ dag(Um[..., d2, :, :])
        )
        xAr = half_tr(Ar)
        xUr = half_tr(Ur)
        h3 += float(np.sum(xUr * xAr))
        h4 += float(np.sum(xAr))

    h5 = 0.0
    transverse = ((1, 2), (0, 2), (0, 1))
    for d0 in range(3):
        d1, d2 = transverse[d0]

        def staples_m(M, ax0, axj):
            sp = (
                M[..., axj, :, :]
                @ np.roll(M[..., ax0, :, :], -1, axis=axj)
                @ dag(np.roll(M[..., axj, :, :], -1, axis=ax0))
            )
            Mj_y = np.roll(M[..., axj, :, :], 1, axis=axj)
            M0_y = np.roll(M[..., ax0, :, :], 1, axis=axj)
            Mj_yp0 = np.roll(Mj_y, -1, axis=ax0)
            sm = dag(Mj_y) @ M0_y @ Mj_yp0
            return sp, sm

        As1p, As1m = staples_m(Am, d0, d1)
        As2p, As2m = staples_m(Am, d0, d2)
        Us1p, Us1m = staples_m(Um, d0, d1)
        Us2p, Us2m = staples_m(Um, d0, d2)
        for As1, Us1 in ((As1p, Us1p), (As1m, Us1m)):
            for As2, Us2 in ((As2p, Us2p), (As2m, Us2m)):
                xAc = half_tr(As1 @ dag(As2))
                xUc = half_tr(Us1 @ dag(Us2))
                h5 += float(np.sum(xUc * xAc))

    return np.array([h1, h2, h3, h4, h5, h6], dtype=np.float64)


def metropolis_matrix_sweep(
    Am: np.ndarray,
    Um: np.ndarray,
    b: float,
    s: float,
    rng: np.random.Generator,
    pmasks: ParityMasks,
    eps_prop: float = 0.85,
) -> float:
    """
    Independent 2x2 complex matrix Metropolis-Hastings sweep using symmetric
    SU(2) random-walk proposals R = exp(i theta (n . sigma)) with R and R^dagger
    equally distributed. Returns acceptance fraction.
    """
    def dag(M):
        return np.swapaxes(np.conj(M), -1, -2)

    def half_tr(M):
        return 0.5 * np.real(M[..., 0, 0] + M[..., 1, 1])

    transverse = ((1, 2), (0, 2), (0, 1))
    n_acc = 0
    n_tot = 0

    for d0 in range(3):
        d1, d2 = transverse[d0]
        for c in (0, 1):
            mask = pmasks.masks[c]
            m_cnt = int(np.sum(mask))
            # Build sum of 2x2 complex staple matrices W_dagger such that action term is Re tr(A_e W_dagger)/2
            W = np.zeros((m_cnt, 2, 2), dtype=np.complex128)
            if b != 0.0:
                for dj in (d1, d2):
                    sp = (
                        Am[..., dj, :, :]
                        @ np.roll(Am[..., d0, :, :], -1, axis=dj)
                        @ dag(np.roll(Am[..., dj, :, :], -1, axis=d0))
                    )
                    Mj_y = np.roll(Am[..., dj, :, :], 1, axis=dj)
                    M0_y = np.roll(Am[..., d0, :, :], 1, axis=dj)
                    Mj_yp0 = np.roll(Mj_y, -1, axis=d0)
                    sm = dag(Mj_y) @ M0_y @ Mj_yp0
                    W += b * (sp[mask] + sm[mask])
            if s != 0.0:
                W += s * Um[mask, d0, :, :]

            # Symmetric random SU(2) increment: draw theta uniform in [-eps_prop, eps_prop]
            # and axis n uniform on S^2 -> inverse has same law!
            theta = rng.uniform(-eps_prop, eps_prop, size=m_cnt)
            nvec = rng.standard_normal((m_cnt, 3))
            nvec /= np.linalg.norm(nvec, axis=1, keepdims=True)
            ct = np.cos(theta)
            st = np.sin(theta)
            Rq = np.stack((ct, st * nvec[:, 0], st * nvec[:, 1], st * nvec[:, 2]), axis=-1)
            Rm = q_to_matrix(Rq)

            A_cur = Am[mask, d0, :, :]
            A_new = Rm @ A_cur
            W_dag = dag(W)
            delta_S = half_tr((A_new - A_cur) @ W_dag)
            u = rng.random(m_cnt)
            acc = np.log(np.maximum(u, 1e-300)) <= delta_S
            A_upd = A_cur.copy()
            A_upd[acc] = A_new[acc]
            # Project 2x2 unitary to avoid drift
            det = np.sqrt(A_upd[:, 0, 0] * A_upd[:, 1, 1] - A_upd[:, 0, 1] * A_upd[:, 1, 0])
            A_upd /= det[:, None, None]
            Am[mask, d0, :, :] = A_upd
            n_acc += int(np.sum(acc))
            n_tot += m_cnt

    return n_acc / max(1, n_tot)


# ---------------------------------------------------------------------------
# 7. Diagnostics: Madras-Sokal tau_int, Split-Rhat, Rank Pruning, Blocked Errors
# ---------------------------------------------------------------------------

def integrated_autocorr_time(chains: np.ndarray, c_window: float = 5.0) -> float:
    """
    Estimate integrated autocorrelation time tau_int = 0.5 + sum_{t=1}^M rho(t)
    from multi-chain array `chains` of shape (n_chains, n_steps) using pooled-mean
    FFT autocovariance and Madras-Sokal self-consistent window M >= c_window * tau_int.
    """
    n_chains, n_steps = chains.shape
    grand_mean = float(np.mean(chains))
    centered = chains - grand_mean
    var = float(np.mean(centered * centered))
    if var <= 1e-30:
        return 0.5

    n_fft = 1 << (2 * n_steps - 1).bit_length()
    cov_sum = np.zeros(n_steps, dtype=np.float64)
    for ch in range(n_chains):
        f = np.fft.rfft(centered[ch], n=n_fft)
        ac = np.fft.irfft(f * np.conj(f), n=n_fft)[:n_steps]
        ac /= np.arange(n_steps, 0, -1, dtype=np.float64)
        cov_sum += ac
    rho = (cov_sum / n_chains) / var
    rho[0] = 1.0

    tau = 0.5
    max_lag = n_steps // 4
    for lag in range(1, max_lag):
        tau += float(rho[lag])
        if lag >= c_window * max(tau, 0.5):
            break
    return max(0.5, tau)


def split_rhat(chains: np.ndarray) -> float:
    """Gelman-Rubin split-Rhat across (n_chains, n_steps)."""
    n_chains, n_steps = chains.shape
    half = n_steps // 2
    if half < 4:
        return 1.0
    split = np.concatenate((chains[:, :half], chains[:, half:2 * half]), axis=0)
    m, n = split.shape
    chain_means = np.mean(split, axis=1)
    chain_vars = np.var(split, axis=1, ddof=1)
    W = float(np.mean(chain_vars))
    if W <= 1e-30:
        return 1.0
    B = float(n * np.var(chain_means, ddof=1))
    var_plus = ((n - 1.0) / n) * W + (1.0 / n) * B
    return math.sqrt(max(1.0, var_plus / W))


def select_linear_combination_split_a(
    H_nu_chains: np.ndarray,
    H_mu_chains: np.ndarray,
    sd_floor: float = 1e-10,
    resid_tol: float = 1e-4,
    eig_floor: float = 1e-3,
) -> dict:
    """
    Preregistered rank/zero resolution and linear combination selection on Split A.
    H_nu_chains, H_mu_chains: shape (n_chains, n_steps, 6).
    Returns dict with active_indices, dropped_reasons, weights_full (len 6),
    projection_onto_base (len 6), base_idx, train_shifts, train_cov.
    """
    X_nu = H_nu_chains.reshape(-1, 6)
    X_mu = H_mu_chains.reshape(-1, 6)
    mean_nu = np.mean(X_nu, axis=0)
    mean_mu = np.mean(X_mu, axis=0)
    delta = mean_mu - mean_nu
    sd_nu = np.std(X_nu, axis=0, ddof=1)

    active = []
    dropped = {}
    Z_nu = np.zeros_like(X_nu)
    surviving = []
    for k in range(6):
        if sd_nu[k] < sd_floor:
            dropped[k] = f"zero/near-zero std ({sd_nu[k]:.3e} < {sd_floor:.1e})"
        else:
            Z_nu[:, k] = (X_nu[:, k] - mean_nu[k]) / sd_nu[k]
            surviving.append(k)

    corr_full = (Z_nu.T @ Z_nu) / max(1, X_nu.shape[0] - 1)

    for k in surviving:
        if not active:
            active.append(k)
        else:
            C_aa = corr_full[np.ix_(active, active)]
            c_ak = corr_full[active, k]
            beta = np.linalg.solve(C_aa, c_ak)
            r2 = float(c_ak @ beta)
            resid_frac = 1.0 - r2
            if resid_frac < resid_tol:
                dropped[k] = f"collinear with {active} (1 - R^2 = {resid_frac:.3e} < {resid_tol:.1e})"
            else:
                active.append(k)

    while len(active) > 1:
        C_aa = corr_full[np.ix_(active, active)]
        lam_min = float(np.min(np.linalg.eigvalsh(C_aa)))
        if lam_min >= eig_floor:
            break
        k_drop = active.pop()
        dropped[k_drop] = f"ill-conditioned correlation submatrix (lambda_min = {lam_min:.3e} < {eig_floor:.1e})"

    if not active:
        raise RuntimeError("All 6 candidate observables vanished under nu_b!")

    base_idx = active[0]
    cov_full = np.cov(X_nu, rowvar=False, ddof=1)
    cov_act = cov_full[np.ix_(active, active)]
    delta_act = delta[active]

    if np.linalg.norm(delta_act) == 0.0:
        w_act = np.zeros(len(active), dtype=np.float64)
        w_act[0] = 1.0
    else:
        w_raw = np.linalg.solve(cov_act, delta_act)
        nrm = float(np.linalg.norm(w_raw))
        if nrm == 0.0:
            w_act = np.zeros(len(active), dtype=np.float64)
            w_act[0] = 1.0
        else:
            w_act = w_raw / nrm

    weights_full = np.zeros(6, dtype=np.float64)
    for idx_pos, k in enumerate(active):
        weights_full[k] = w_act[idx_pos]

    # Projection scalars onto base observable for orthogonal extra-shift tests:
    # H_{k perp base} = H_k - proj_k * H_{base}
    var_base = float(cov_full[base_idx, base_idx])
    proj_onto_base = cov_full[:, base_idx] / var_base

    # In-sample Split A plug-in quotient (for diagnostic comparison against held-out Split B)
    r_train_opt = float(delta_act @ np.linalg.solve(cov_act, delta_act))
    r_train_base = float((delta[base_idx] ** 2) / var_base)

    return {
        "active_indices": active,
        "dropped_reasons": dropped,
        "base_idx": base_idx,
        "weights_full": weights_full,
        "proj_onto_base": proj_onto_base,
        "train_delta": delta,
        "train_sd_nu": sd_nu,
        "train_cov_active": cov_act,
        "train_corr_active": corr_full[np.ix_(active, active)],
        "r_train_base": r_train_base,
        "r_train_opt": r_train_opt,
    }


def blocked_scalar_ratio_stats(
    nu_chains: np.ndarray,
    mu_chains: np.ndarray,
    block_len: int = 500,
    n_boot: int = 10000,
    boot_seed: int = 987654,
) -> dict:
    """
    Compute shift, variance, plug-in ratio, bias-adjusted ratio, and blocked uncertainties
    for a single FIXED scalar observable evaluated on independent nu_chains (C_nu, T_nu)
    and mu_chains (C_mu, T_mu).
    """
    c_nu, t_nu = nu_chains.shape
    c_mu, t_mu = mu_chains.shape
    if t_nu % block_len != 0 or t_mu % block_len != 0:
        raise ValueError("Run length per chain must be a multiple of block_len.")

    b_nu = t_nu // block_len
    b_mu = t_mu // block_len
    k_nu = c_nu * b_nu
    k_mu = c_mu * b_mu

    nu_blocks = nu_chains.reshape(k_nu, block_len)
    mu_blocks = mu_chains.reshape(k_mu, block_len)

    blk_means_nu = np.mean(nu_blocks, axis=1)
    blk_means_mu = np.mean(mu_blocks, axis=1)

    mean_nu = float(np.mean(blk_means_nu))
    mean_mu = float(np.mean(blk_means_mu))
    delta = mean_mu - mean_nu

    se_nu = math.sqrt(float(np.var(blk_means_nu, ddof=1)) / k_nu)
    se_mu = math.sqrt(float(np.var(blk_means_mu, ddof=1)) / k_mu)
    se_delta = math.hypot(se_mu, se_nu)

    # Total sample variance under nu_b and delete-one-block jackknife SE of V_nu
    nu_all = nu_chains.ravel()
    n_nu_tot = nu_all.size
    var_nu = float(np.var(nu_all, ddof=1))
    if var_nu <= 0.0:
        raise RuntimeError("Non-positive variance encountered before ratio inversion.")

    blk_sum = np.sum(nu_blocks, axis=1)
    blk_sum2 = np.sum(nu_blocks * nu_blocks, axis=1)
    tot_sum = float(np.sum(blk_sum))
    tot_sum2 = float(np.sum(blk_sum2))
    n_loo = n_nu_tot - block_len
    sum_loo = tot_sum - blk_sum
    sum2_loo = tot_sum2 - blk_sum2
    var_loo = (sum2_loo - (sum_loo * sum_loo) / n_loo) / (n_loo - 1.0)
    var_loo_mean = float(np.mean(var_loo))
    se_var_nu = math.sqrt(((k_nu - 1.0) / k_nu) * float(np.sum((var_loo - var_loo_mean) ** 2)))
    rel_se_var = se_var_nu / var_nu
    if rel_se_var >= 0.05:
        raise RuntimeError(f"Relative SE of Var_nu ({rel_se_var:.4f}) >= 5% safety gate.")

    r_plugin = (delta * delta) / var_nu
    r_adj = (delta * delta - se_delta * se_delta) / var_nu

    # Preregistered blocked SE of R (delta method + second-order floor at delta ~ 0)
    term1 = ((2.0 * delta / var_nu) ** 2) * (se_delta ** 2)
    term2 = (((delta * delta) / (var_nu * var_nu)) ** 2) * (se_var_nu ** 2)
    term3 = 2.0 * (se_delta ** 4) / (var_nu * var_nu)
    se_r = math.sqrt(term1 + term2 + term3)

    # Block-size stability check across {250, 500, 1000} where divisible and chain-level SE
    se_delta_by_blk = {}
    for L_test in (250, 500, 1000):
        if (t_nu % L_test == 0) and (t_mu % L_test == 0):
            kn = c_nu * (t_nu // L_test)
            km = c_mu * (t_mu // L_test)
            if kn >= 4 and km >= 4:
                bmn = np.mean(nu_chains.reshape(kn, L_test), axis=1)
                bmm = np.mean(mu_chains.reshape(km, L_test), axis=1)
                se_delta_by_blk[L_test] = math.sqrt(
                    float(np.var(bmm, ddof=1)) / km + float(np.var(bmn, ddof=1)) / kn
                )

    chain_means_nu = np.mean(nu_chains, axis=1)
    chain_means_mu = np.mean(mu_chains, axis=1)
    se_delta_chain = math.sqrt(
        float(np.var(chain_means_mu, ddof=1)) / c_mu + float(np.var(chain_means_nu, ddof=1)) / c_nu
    )

    # Two-sample stratified block bootstrap for asymmetric CI check
    # Each block k has sufficient statistics (block_mean, block_mean_sq)
    blk_mean2_nu = blk_sum2 / block_len
    rng_b = np.random.Generator(np.random.PCG64(boot_seed))
    idx_nu = rng_b.integers(0, k_nu, size=(n_boot, k_nu))
    idx_mu = rng_b.integers(0, k_mu, size=(n_boot, k_mu))
    boot_m_nu = np.mean(blk_means_nu[idx_nu], axis=1)
    boot_m_mu = np.mean(blk_means_mu[idx_mu], axis=1)
    boot_m2_nu = np.mean(blk_mean2_nu[idx_nu], axis=1)
    boot_v_nu = (boot_m2_nu - boot_m_nu * boot_m_nu) * (n_nu_tot / (n_nu_tot - 1.0))
    boot_r = ((boot_m_mu - boot_m_nu) ** 2) / boot_v_nu
    ci99_low, ci99_high = np.quantile(boot_r, [0.005, 0.995])
    # Family-wise one-sided upper/lower quantiles at alpha = 0.01 / 12
    fwer_q = 0.01 / 12.0
    ci_fwer_low, ci_fwer_high = np.quantile(boot_r, [fwer_q, 1.0 - fwer_q])

    return {
        "mean_nu": mean_nu,
        "se_mean_nu": se_nu,
        "mean_mu": mean_mu,
        "se_mean_mu": se_mu,
        "delta": delta,
        "se_delta": se_delta,
        "se_delta_chain": se_delta_chain,
        "se_delta_by_blk": se_delta_by_blk,
        "var_nu": var_nu,
        "se_var_nu": se_var_nu,
        "r_plugin": r_plugin,
        "r_adj": r_adj,
        "se_r": se_r,
        "boot_se_r": float(np.std(boot_r, ddof=1)),
        "boot_ci99": (float(ci99_low), float(ci99_high)),
        "boot_ci_fwer": (float(ci_fwer_low), float(ci_fwer_high)),
        "tau_int_nu": integrated_autocorr_time(nu_chains),
        "tau_int_mu": integrated_autocorr_time(mu_chains),
        "rhat_nu": split_rhat(nu_chains),
        "rhat_mu": split_rhat(mu_chains),
    }


def peak_rss_mb() -> float:
    """Return peak resident set size in MiB (macOS ru_maxrss is in bytes)."""
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    # On macOS ru_maxrss is bytes; on Linux KiB. Heuristic threshold:
    if rss > (1 << 24):
        return rss / (1024.0 * 1024.0)
    return rss / 1024.0
