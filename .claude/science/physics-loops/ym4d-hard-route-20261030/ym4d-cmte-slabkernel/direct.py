"""Direct real-space trace check for row 2212. Run as python direct.py n h m.

The real colour and coordinate matrices implement equations (1), (3) and (4)
of ../library/cmte-slabkernel-astra62.md. The source points along spatial
direction 1. The Wilson lattice spacing and the imaginary quaternion length
are one. The largest dense matrices have one row per scalar field coordinate.
"""

import argparse
import json
import os
import sys
from itertools import combinations

sys.dont_write_bytecode = True
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
for name in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
             "VECLIB_MAXIMUM_THREADS", "BLIS_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[name] = "1"

import numpy as np
from scipy import linalg as la
from scipy import sparse as sp


def periodic_shifts(n):
    sites = np.arange(n**3).reshape((n, n, n))
    rows = sites.ravel()
    return [sp.csr_matrix((np.ones(rows.size),
                           (rows, np.roll(sites, -1, axis=i).ravel())),
                          shape=(rows.size, rows.size)) for i in range(3)]


def real_hessian(shifts, h):
    """Assemble A, A' and A'' on all sites, including the common wall angle."""
    sites = shifts[0].shape[0]
    block_size = 3 * sites
    wall_index = 3 * (h - 1)
    dimension = block_size * (wall_index + 1)
    ident = sp.eye(block_size, format="csr")
    translations = [sp.kron(s, sp.eye(3), format="csr") for s in shifts]
    grad = [s - ident for s in translations]
    # [H,X] in real imaginary-quaternion coordinates, with H along colour 3.
    ad_h = sp.csr_matrix([[0., -2., 0.], [2., 0., 0.], [0., 0., 0.]])
    ad = sp.kron(sp.eye(sites), ad_h, format="csr")
    shifted_ad = translations[0] @ ad
    shifted_ad2 = shifted_ad @ ad
    rows = np.arange(block_size)

    def select(index):
        return sp.csr_matrix((np.ones(block_size), (rows, rows + index * block_size)),
                             shape=(block_size, dimension))

    phi = select(wall_index)
    bottom = [-g @ phi for g in grad]
    field = [bottom]
    for t in range(1, h):
        field.append([select(3 * (t - 1) + i) + (1 - t / h) * bottom[i]
                      for i in range(3)])
    field.append([sp.csr_matrix(phi.shape) for _ in range(3)])

    a = sp.csr_matrix((dimension, dimension))
    c = sp.csr_matrix(a.shape)
    # The wall bracket and temporal bracket each enter as a single pairing.
    brackets = (ad @ phi).T @ (translations[0] @ phi)
    for t in range(h):
        for i in range(3):
            step = field[t + 1][i] - field[t][i]
            energy = step.T @ step
            a = a + energy
            if i == 0:
                c = c - energy / h**2
        brackets = brackets - (ad @ field[t][0]).T @ field[t + 1][0]
    b = (brackets + brackets.T) / (2 * h)

    for t in range(1, h):
        y = field[t]
        fraction = t / h
        for i, j in combinations(range(3), 2):
            curl = grad[i] @ y[j] - grad[j] @ y[i]
            a = a + curl.T @ curl
            if i == 0:
                # In this ordered orientation, every twisted curl has i=0.
                first = fraction * (shifted_ad @ y[j])
                second = fraction**2 * (shifted_ad2 @ y[j])
                cross = curl.T @ first
                b = b + cross + cross.T
                cross = curl.T @ second
                c = c + cross + cross.T + 2 * (first.T @ first)
    return a.tocsr(), b.tocsr(), c.tocsr()


def apply_q(operator, rhs, m):
    """Evaluate Q_m(Z) rhs by a real-space Chebyshev recurrence at X=I-Z/8.

    The finite cosine expansion of the squared sine ratio gives
    Q_m(Z) = (2/m^2) sum_{k=1}^{m-1} (m-k) P_k,
    with P_k = (I-T_k(X))/Z, a polynomial evaluated also on the kernel.
    The recurrence reads P_{k+1} = I/4 + 2 X P_k - P_{k-1}.
    """
    previous = np.zeros_like(rhs)
    if m == 1:
        return previous
    twice_x = 2 * sp.eye(operator.shape[0], format="csr") - operator / 4
    current = rhs / 8
    result = (m - 1) * current
    constant = rhs / 4
    for k in range(2, m):
        following = constant + twice_x @ current - previous
        result += (m - k) * following
        previous, current = current, following
    return (2 / m**2) * result


def compact_trial(shifts, h, m, wall_basis):
    """Construct the one-colour trial operator in the mean-zero coordinates."""
    sites = shifts[0].shape[0]
    grad = sp.vstack([s - sp.eye(sites, format="csr") for s in shifts], format="csr")
    lap = (grad.T @ grad).tocsr()
    wall = h * (wall_basis.T @ apply_q(lap, wall_basis, m))
    times = h - 1
    if times == 0:
        return wall
    time_lap = 2 * np.eye(times) - np.eye(times, k=1) - np.eye(times, k=-1)
    time_green = la.solve(time_lap, np.eye(times), assume_a="pos")
    spatial_lap = sp.kron(sp.eye(3), lap, format="csr")
    z = sp.kronsum(spatial_lap, sp.csr_matrix(time_lap), format="csr")
    longitudinal = sp.kron(time_green, grad @ grad.T, format="csr")
    rhs = (sp.eye(z.shape[0], format="csr") + longitudinal).toarray()
    interior = apply_q(z, rhs, m)
    return la.block_diag(interior, wall)


def weighted_square(cholesky, block):
    """tr(G block G block.T) from A=cholesky @ cholesky.T."""
    left = la.solve_triangular(cholesky, block, lower=True)
    whitened = la.solve_triangular(cholesky, left.T, lower=True)
    return float(np.sum(whitened**2))


def compute(n, h, m):
    sites = n**3
    n_interior = 3 * (h - 1) * sites
    shifts = periodic_shifts(n)
    a, b, c = real_hessian(shifts, h)

    wall_basis = la.helmert(sites, full=False).T
    projection = sp.block_diag((sp.eye(n_interior), wall_basis), format="csr")
    constants = np.zeros((a.shape[0], 3))
    constants[3 * n_interior:] = np.tile(np.eye(3), (sites, 1)) / np.sqrt(sites)
    gauge_residuals = [float(np.max(np.abs(matrix @ constants))) for matrix in (a, b, c)]

    def colour_block(matrix, i, j):
        block = matrix[i::3, j::3]
        return (projection.T @ block @ projection).toarray()

    # A and T at zero source are the same in all three real colours.
    precision = colour_block(a, 0, 0)
    cholesky = la.cholesky(precision, lower=True)
    green = la.cho_solve((cholesky, True), np.eye(precision.shape[0]))
    trial = compact_trial(shifts, h, m, wall_basis)
    at = precision @ trial
    trace_gc = sum(float(np.sum(green * colour_block(c, i, i).T)) for i in range(3))
    trace_gbgb = 0.0
    trace_glgl = 0.0
    for i in range(3):
        for j in range(i, 3):
            if b[i::3, j::3].count_nonzero() == 0:
                continue
            block = colour_block(b, i, j)
            score = block - (at @ block + block @ at.T) / 2
            multiplicity = 1 if i == j else 2
            trace_gbgb += multiplicity * weighted_square(cholesky, block)
            trace_glgl += multiplicity * weighted_square(cholesky, score)

    # Lift the inverse to redundant wall coordinates. A G must be the
    # projector that removes exactly the constant wall angle of each colour.
    lifted_green = (projection @ green) @ projection.T
    mean_projector = (projection @ projection.T).toarray()
    inverse_error = a[0::3, 0::3] @ lifted_green - mean_projector
    scale = h / (2 * sites)
    return dict(n=n, h=h, m=m, real_dimension=3 * precision.shape[0],
                F=scale * (trace_gc - trace_gbgb), excess=scale * trace_glgl,
                trace_GC=trace_gc, trace_GBGB=trace_gbgb, trace_GLGL=trace_glgl,
                mean_phi_basis="Helmert", constant_mode_max_abs_ABC=gauge_residuals,
                inverse_projector_max_abs=float(np.max(np.abs(inverse_error))))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("n", type=int, choices=(2, 4))
    parser.add_argument("h", type=int, choices=range(1, 5))
    parser.add_argument("m", type=int)
    args = parser.parse_args()
    if args.m < 1:
        parser.error("m must be a positive integer")
    print(json.dumps(compute(args.n, args.h, args.m), allow_nan=False, sort_keys=True))
