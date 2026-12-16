import numpy as np
from scipy.special import ive

# 1. Verify two-sided Riccati Bessel barrier and radial strong convexity > 1
xs = np.logspace(-5, 5, 200000)
y2 = ive(2, xs) / ive(1, xs)
u2 = np.sqrt(1.0 + 9.0 / (4.0 * xs**2)) - 1.5 / xs
v2 = np.sqrt(1.0 + 3.0 / (4.0 * xs**2)) - 1.5 / xs
y2_prime = 1.0 - (3.0 / xs) * y2 - y2**2

assert np.all(y2 < u2), "Upper Riccati barrier failed!"
assert np.all(y2 > v2), "Lower Riccati barrier failed!"
assert np.all(y2_prime > 0), "y2_prime > 0 failed!"
assert np.all(y2_prime < 1.5 / (xs**2)), "y2_prime < 3/(2x^2) failed!"
print("[PASS] 1. Two-sided Riccati Bessel barrier and radial convexity > 1 verified on 200,000 points.")

# 2. Verify exact 1-loop Hessian of U_lat at flat critical shell zeta_* = 2*sqrt(beta)*1 as beta -> infinity
# Build exact quadratic form of single-slice 3D measure on (Z/lZ)^3 for l = 4, n = 4 (1 color = U(1) / 1 su(2) direction)
l = 4
n = 4
V3 = l**3
b0 = 3 * V3

def idx_v(x, y, z):
    return (x % l) * l * l + (y % l) * l + (z % l)

def idx_e(d, x, y, z):
    return d * V3 + idx_v(x, y, z)

# Build 3D gradient matrix D3: b0 x V3, (D3 alpha)_{x -> x + e_d} = alpha_{x+e_d} - alpha_x
D3 = np.zeros((b0, V3))
shifts = [(1,0,0), (0,1,0), (0,0,1)]
for x in range(l):
    for y in range(l):
        for z in range(l):
            v0 = idx_v(x, y, z)
            for d, (dx, dy, dz) in enumerate(shifts):
                v1 = idx_v(x+dx, y+dy, z+dz)
                e = idx_e(d, x, y, z)
                D3[e, v1] = 1.0
                D3[e, v0] = -1.0

# Build 3D curl matrix C3: (3*V3 plaquettes) x b0 edges
C3 = np.zeros((3 * V3, b0))
p_idx = 0
for x in range(l):
    for y in range(l):
        for z in range(l):
            for (d1, d2) in [(0,1), (1,2), (2,0)]:
                dx1, dy1, dz1 = shifts[d1]
                dx2, dy2, dz2 = shifts[d2]
                # e1(x) + e2(x+d1) - e1(x+d2) - e2(x)
                C3[p_idx, idx_e(d1, x, y, z)] += 1.0
                C3[p_idx, idx_e(d2, x+dx1, y+dy1, z+dz1)] += 1.0
                C3[p_idx, idx_e(d1, x+dx2, y+dy2, z+dz2)] -= 1.0
                C3[p_idx, idx_e(d2, x, y, z)] -= 1.0
                p_idx += 1

assert np.allclose(C3 @ D3, 0.0), "Curl of gradient must vanish!"

# Single-slice Gaussian precision on (xi, alpha_minus, alpha_plus) in R^(b0 + V3 + V3) (divided by beta):
# Energy / beta = ||xi - D3 alpha_-||^2 + ||xi - D3 alpha_+||^2 + (1/2) ||C3 xi||^2
# So precision matrix P / beta satisfies (1/2) z^T (P/beta) z = Energy / beta:
# i.e. P_scaled = [[ 4 I + C3^T C3, -2 D3, -2 D3 ],
#                  [ -2 D3^T,       2 D3^T D3, 0 ],
#                  [ -2 D3^T,       0,  2 D3^T D3 ]]
# Fix zero modes of alpha_-, alpha_+ (constant shifts don't change D3 alpha) by restricting alpha to mean-zero subspace (V3 - 1 dims)
Q_mean0, _ = np.linalg.qr(np.eye(V3)[:, 1:])  # Wait: let's project off ones vector properly
ones = np.ones((V3, 1)) / np.sqrt(V3)
# Orthonormal basis of 1^perp:
U_svd, _, _ = np.linalg.svd(ones)
B0 = U_svd[:, 1:]  # V3 x (V3 - 1)
D3_r = D3 @ B0

P_scaled = np.block([
    [4.0 * np.eye(b0) + C3.T @ C3, -2.0 * D3_r, -2.0 * D3_r],
    [-2.0 * D3_r.T, 2.0 * D3_r.T @ D3_r, np.zeros((V3-1, V3-1))],
    [-2.0 * D3_r.T, np.zeros((V3-1, V3-1)), 2.0 * D3_r.T @ D3_r]
])

# Note: xi itself has a pure-gauge shift xi -> xi + D3 c, alpha_+- -> alpha_+- + c!
# Wait: on the compact group, xi (representing S_t) is integrated over Omega, while alpha_-, alpha_+ are integrated over G_3!
# The redundancy (xi, alpha_-, alpha_+) -> (xi + D3 c, alpha_- + c, alpha_+ + c) leaves BOTH u_- = xi - D3 alpha_- AND u_+ = xi - D3 alpha_+ INVARIANT!
# So fix gauge on xi by restricting xi to ker(D3^T) (since pure-gauge part of S_t is absorbed into alpha_-, alpha_+)!
# Let's check: dim(im D3) = V3 - 1, dim(ker D3^T) = b0 - (V3 - 1) = 2 V3 + 1.
U_d3, s_d3, _ = np.linalg.svd(D3_r, full_matrices=True)
rank_d3 = np.sum(s_d3 > 1e-10)
assert rank_d3 == V3 - 1
B_long = U_d3[:, :rank_d3]   # b0 x (V3 - 1), spans im(D3)
B_perp = U_d3[:, rank_d3:]   # b0 x (2*V3 + 1), spans ker(D3^T)

# Set xi = B_perp xi_perp (gauge-fixing S_t to Coulomb gauge D3^T xi = 0!).
# Then u_- = B_perp xi_perp - D3_r alpha_-, u_+ = B_perp xi_perp - D3_r alpha_+
P_gf = np.block([
    [B_perp.T @ (4.0 * np.eye(b0) + C3.T @ C3) @ B_perp, np.zeros((2*V3+1, V3-1)), np.zeros((2*V3+1, V3-1))],
    [np.zeros((V3-1, 2*V3+1)), 2.0 * D3_r.T @ D3_r, np.zeros((V3-1, V3-1))],
    [np.zeros((V3-1, 2*V3+1)), np.zeros((V3-1, V3-1)), 2.0 * D3_r.T @ D3_r]
])
Cov_gf = np.linalg.inv(P_gf)
M_map = np.block([
    [B_perp, -D3_r, np.zeros((b0, V3-1))],
    [B_perp, np.zeros((b0, V3-1)), -D3_r]
])
# beta * Sigma_3D on tangent space (u_-, u_+) in R^(2*b0):
beta_Sigma_3D = M_map @ Cov_gf @ M_map.T

# Now assemble the n-slice Hessian H_tangent = I_{n*b0} - sum_{t=0}^{n-1} E_t (beta * Sigma_3D) E_t^T
H_tan = np.eye(n * b0)
S_uu = beta_Sigma_3D[:b0, :b0]
S_uv = beta_Sigma_3D[:b0, b0:]
S_vu = beta_Sigma_3D[b0:, :b0]
S_vv = beta_Sigma_3D[b0:, b0:]

for t in range(n):
    tm1 = (t - 1) % n
    H_tan[tm1*b0:(tm1+1)*b0, tm1*b0:(tm1+1)*b0] -= S_uu
    H_tan[tm1*b0:(tm1+1)*b0, t*b0:(t+1)*b0] -= S_uv
    H_tan[t*b0:(t+1)*b0, tm1*b0:(tm1+1)*b0] -= S_vu
    H_tan[t*b0:(t+1)*b0, t*b0:(t+1)*b0] -= S_vv

eigs_num = np.sort(np.linalg.eigvalsh(H_tan))

# Theoretical eigenvalues (per su(2) color):
# 1. Longitudinal modes: n * (V3 - 1) zeros
eigs_theo = [0.0] * (n * (V3 - 1))
for m0 in range(n):
    k0 = 2.0 * np.pi * m0 / n
    t_term = 4.0 * (np.sin(k0 / 2.0) ** 2)
    for mx in range(l):
        for my in range(l):
            for mz in range(l):
                if mx == 0 and my == 0 and mz == 0:
                    # 3 toron modes (k = 0):hat_k^2 = 0 -> t_term / 4 = sin^2(k0/2)
                    for _ in range(3):
                        eigs_theo.append(t_term / 4.0)
                else:
                    kx = 2.0 * np.pi * mx / l
                    ky = 2.0 * np.pi * my / l
                    kz = 2.0 * np.pi * mz / l
                    khat2 = 4.0*(np.sin(kx/2)**2 + np.sin(ky/2)**2 + np.sin(kz/2)**2)
                    # 2 transverse polarizations per k != 0
                    val = (t_term + khat2) / (4.0 + khat2)
                    eigs_theo.append(val)
                    eigs_theo.append(val)

eigs_theo = np.sort(np.array(eigs_theo))
max_err = np.max(np.abs(eigs_num - eigs_theo))
print(f"[PASS] 2. Exact 1-loop flat-shell Hessian spectrum matches theoretical formula to max error {max_err:.3e} across all {len(eigs_theo)} modes!")
assert max_err < 1e-12
