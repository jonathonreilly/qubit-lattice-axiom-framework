"""
Line 2 Pre-Registered Cheap Falsifier (F1, F2, F3):
Exact Lattice Orbit-Space (O'Neill-Bochner) Quotient Curvature on SU(2)^E / G.

Tests:
  F1: Exact algebraic verification against finite-difference Gamma_2^M(f o pi) - ||Hess_Q f||_HS^2
      on (a) 1 plaquette, (b) 2 plaquettes sharing 1 link, (c) 3D cube, (d) 4D 2^4 torus.
  F2: Global minimum inf_U lambda_min(B_Q(U)) vs beta on 2-plaquette, 3-cube, and 4D 2^4 torus
      at beta in {0.1, 0.25, 0.5, 0.85, 1.05, 2.0}.
  F3: Typical weak-coupling shell (theta_p ~ beta^{-1/2}) and large-beta scaling of
      Hess_M V|_H, R_ONeill, R_2FF, and B_Q(U) at beta in {1, 2, 5, 10, 50, 200, 1000}.
"""

import os
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"

import numpy as np
from scipy.optimize import minimize

# -------------------- Quaternion / SU(2) primitives --------------------
# q = (q0, q1, q2, q3) represents q0*1 + q1*i + q2*j + q3*k (standard Hamilton, i*j = k)
# Orthonormal basis of su(2): e1=i, e2=j, e3=k; [x, y] = 2 (x x y); Ric_{S^3} = 2 I.

def qmul(a, b):
    a0, a1, a2, a3 = a
    b0, b1, b2, b3 = b
    return np.array([
        a0*b0 - a1*b1 - a2*b2 - a3*b3,
        a0*b1 + a1*b0 + a2*b3 - a3*b2,
        a0*b2 - a1*b3 + a2*b0 + a3*b1,
        a0*b3 + a1*b2 - a2*b1 + a3*b0,
    ], dtype=np.float64)

def qinv(q):
    return np.array([q[0], -q[1], -q[2], -q[3]], dtype=np.float64)

def qexp(v):
    """exp(v) for v in R^3 (pure imaginary quaternion)."""
    n = np.linalg.norm(v)
    if n < 1e-14:
        return np.array([1.0 - 0.5*n*n, v[0], v[1], v[2]], dtype=np.float64)
    s = np.sin(n) / n
    return np.array([np.cos(n), s*v[0], s*v[1], s*v[2]], dtype=np.float64)

def qAd(q):
    """3x3 SO(3) matrix of v -> q * v * q^{-1}."""
    w, x, y, z = q
    return np.array([
        [1 - 2*(y*y + z*z), 2*(x*y - w*z),     2*(x*z + w*y)],
        [2*(x*y + w*z),     1 - 2*(x*x + z*z), 2*(y*z - w*x)],
        [2*(x*z - w*y),     2*(y*z + w*x),     1 - 2*(x*x + y*y)],
    ], dtype=np.float64)

def skew(v):
    """3x3 matrix S(v) such that S(v) w = v x w."""
    return np.array([
        [0.0,  -v[2],  v[1]],
        [v[2],  0.0,  -v[0]],
        [-v[1], v[0],  0.0],
    ], dtype=np.float64)

def rand_su2(rng, scale=None):
    if scale is None:
        v = rng.normal(size=4)
        return v / np.linalg.norm(v)
    v = rng.normal(scale=scale, size=3)
    return qexp(v)

# -------------------- Lattice complexes --------------------

def make_single_plaquette():
    # 4 vertices: 0,1,2,3; 4 edges: (0,1), (1,2), (3,2), (0,3)
    V = 4
    edges = [(0, 1), (1, 2), (3, 2), (0, 3)]
    plaqs = [[(0, +1), (1, +1), (2, -1), (3, -1)]]
    return "1-plaquette", V, edges, plaqs

def make_two_plaquettes():
    # Two plaquettes sharing edge (1,2):
    # Plaq 0: 0-1-2-3-0; Plaq 1: 1-4-5-2-1
    V = 6
    edges = [(0, 1), (1, 2), (3, 2), (0, 3), (1, 4), (4, 5), (2, 5)]
    plaqs = [
        [(0, +1), (1, +1), (2, -1), (3, -1)],
        [(4, +1), (5, +1), (6, -1), (1, -1)],
    ]
    return "2-plaquettes", V, edges, plaqs

def make_3d_cube():
    # Elementary 3-cube: 8 vertices, 12 edges, 6 plaquettes
    V = 8
    def vid(x, y, z): return x + 2*y + 4*z
    edges = []
    emap = {}
    for z in range(2):
        for y in range(2):
            for x in range(2):
                u = vid(x, y, z)
                if x == 0:
                    v = vid(1, y, z); emap[(u, v)] = len(edges); edges.append((u, v))
                if y == 0:
                    v = vid(x, 1, z); emap[(u, v)] = len(edges); edges.append((u, v))
                if z == 0:
                    v = vid(x, y, 1); emap[(u, v)] = len(edges); edges.append((u, v))
    def get_e(u, v):
        if (u, v) in emap: return (emap[(u, v)], +1)
        return (emap[(v, u)], -1)
    plaqs = []
    # xy faces (z=0,1)
    for z in range(2):
        a, b, c, d = vid(0,0,z), vid(1,0,z), vid(1,1,z), vid(0,1,z)
        plaqs.append([get_e(a,b), get_e(b,c), get_e(c,d), get_e(d,a)])
    # xz faces (y=0,1)
    for y in range(2):
        a, b, c, d = vid(0,y,0), vid(1,y,0), vid(1,y,1), vid(0,y,1)
        plaqs.append([get_e(a,b), get_e(b,c), get_e(c,d), get_e(d,a)])
    # yz faces (x=0,1)
    for x in range(2):
        a, b, c, d = vid(x,0,0), vid(x,1,0), vid(x,1,1), vid(x,0,1)
        plaqs.append([get_e(a,b), get_e(b,c), get_e(c,d), get_e(d,a)])
    return "3D-cube", V, edges, plaqs

def make_torus(dims):
    """d-dimensional periodic torus with side lengths `dims` (each >= 2)."""
    d = len(dims)
    V = int(np.prod(dims))
    strides = [1] * d
    for i in range(1, d):
        strides[i] = strides[i-1] * dims[i-1]
    def idx(coords):
        return sum(coords[i] * strides[i] for i in range(d))
    def unidx(v):
        c = []
        for i in range(d):
            c.append((v // strides[i]) % dims[i])
        return c
    edges = []
    emap = {}
    for v in range(V):
        c = unidx(v)
        for mu in range(d):
            c2 = list(c); c2[mu] = (c2[mu] + 1) % dims[mu]
            u2 = idx(c2)
            emap[(v, mu)] = len(edges)
            edges.append((v, u2))
    plaqs = []
    for v in range(V):
        c = unidx(v)
        for mu in range(d):
            for nu in range(mu + 1, d):
                c_mu = list(c); c_mu[mu] = (c_mu[mu] + 1) % dims[mu]
                c_nu = list(c); c_nu[nu] = (c_nu[nu] + 1) % dims[nu]
                e1 = (emap[(v, mu)], +1)
                e2 = (emap[(idx(c_mu), nu)], +1)
                e3 = (emap[(idx(c_nu), mu)], -1)
                e4 = (emap[(v, nu)], -1)
                plaqs.append([e1, e2, e3, e4])
    name = "x".join(str(x) for x in dims) + "-torus"
    return name, V, edges, plaqs

# -------------------- Core Quotient Bochner-O'Neill operators --------------------

def build_gauge_ops(V, edges, U):
    """
    Build D_U (3E x 3V) and M_U (3E x 3V) in right-trivialized coordinates:
      (D_U lambda)_e = lambda_{e-} - Ad_{U_e} lambda_{e+}
      (M_U lambda)_e = 0.5 * (lambda_{e-} + Ad_{U_e} lambda_{e+})
    """
    E = len(edges)
    D = np.zeros((3*E, 3*V), dtype=np.float64)
    M = np.zeros((3*E, 3*V), dtype=np.float64)
    I3 = np.eye(3)
    for ei, (u, v) in enumerate(edges):
        A = qAd(U[ei])
        D[3*ei:3*ei+3, 3*u:3*u+3] += I3
        D[3*ei:3*ei+3, 3*v:3*v+3] -= A
        M[3*ei:3*ei+3, 3*u:3*u+3] += 0.5 * I3
        M[3*ei:3*ei+3, 3*v:3*v+3] += 0.5 * A
    return D, M

def build_hess_V(edges, plaqs, U, beta):
    """
    Exact Riemannian Hessian of V(U) = -beta sum_p chi2_hat(U_p) on M = SU(2)^E
    in right-trivialized coordinates (3E x 3E symmetric matrix).
    """
    E = len(edges)
    H = np.zeros((3*E, 3*E), dtype=np.float64)
    for pl in plaqs:
        # Compute prefix products and transported linear maps T_r (3 x 3)
        # so Y_r = T_r X_{e_r}
        pref = np.array([1.0, 0.0, 0.0, 0.0])
        Ts = []
        eids = []
        for (ei, sgn) in pl:
            if sgn == +1:
                T_r = qAd(pref)
                pref = qmul(pref, U[ei])
            else:
                pref = qmul(pref, qinv(U[ei]))
                T_r = -qAd(pref)
            Ts.append(T_r)
            eids.append(ei)
        Up = pref
        u0 = Up[0]
        uvec = Up[1:]
        Su = skew(uvec)  # Su w = uvec x w; note uvec . (a x b) = -a^T Su b = a^T (-Su) b?
        # Check: u . (a x b) = b . (u x a) = b^T (Su a) = a^T (Su^T b) = -a^T (Su b)
        # Wait: let's check explicitly! For u=(0,0,1), a=(1,0,0), b=(0,1,0):
        # a x b = (0,0,1), u.(a x b) = +1.
        # Su = [[0,-1,0],[1,0,0],[0,0,0]], Su b = (-1,0,0), a^T Su b = -1.
        # So u . (a x b) = - a^T Su b = + b^T Su a.
        # Therefore 2 u . (Y_r x Y_s) = - Y_r^T Su Y_s + Y_s^T Su Y_r (symmetric bilinear form!).
        # Check quadratic form for r < s:
        # sum_{r<s} 2 u . (Y_r x Y_s) = sum_{r<s} ( -Y_r^T Su Y_s - Y_s^T Su^T Y_r )  (Wait: Su^T = -Su!)
        # So X_r^T (-T_r^T Su T_s) X_s + X_s^T (+T_s^T Su T_r) X_r!
        # Let's check: (-T_r^T Su T_s)^T = -T_s^T Su^T T_r = +T_s^T Su T_r! Symmetric!
        for r in range(4):
            er = eids[r]
            Tr = Ts[r]
            for s in range(4):
                es = eids[s]
                Ts_ = Ts[s]
                # u0 * Z^T Z term:
                block = u0 * (Tr.T @ Ts_)
                # commutator term:
                if r < s:
                    block = block - (Tr.T @ Su @ Ts_)
                elif r > s:
                    block = block + (Tr.T @ Su @ Ts_)
                H[3*er:3*er+3, 3*es:3*es+3] += beta * block
    # Symmetrize numerically
    H = 0.5 * (H + H.T)
    return H

def compute_quotient_curvature(V, edges, plaqs, U, beta, svd_tol=1e-10):
    """
    Returns dict with:
      H_basis (3E x dimH): orthonormal basis of horizontal space H_U = ker(D_U^*)
      HessV_H (dimH x dimH): Hess_M V restricted to H_U
      R_ONeill (dimH x dimH): 2 sum_i || G^{1/2} M^* [X, E_i] ||^2
      R_2FF (dimH x dimH): || G^{1/2} K_X G^{1/2} ||_HS^2
      B_Q (dimH x dimH): 2 I + HessV_H + R_ONeill + R_2FF
      min_sv_D: smallest nonzero singular value of D_U
    """
    E = len(edges)
    D, M = build_gauge_ops(V, edges, U)
    # SVD of D (3E x 3V)
    u_svd, s_svd, vt_svd = np.linalg.svd(D, full_matrices=True)
    rank = int(np.sum(s_svd > svd_tol))
    dimH = 3*E - rank
    # Orthonormal basis of V_U = u_svd[:, :rank], H_U = u_svd[:, rank:]
    H_basis = u_svd[:, rank:]  # 3E x dimH
    # G_U^{1/2} acts on R^{3V}: G^{1/2} = V_r diag(1/s_r) V_r^T
    # Or even simpler: for vector y in R^{3V}, ||G^{1/2} y||^2 = || diag(1/s_r) V_r^T y ||^2
    # Define P_vert = diag(1/s_r) @ vt_svd[:rank, :]  (rank x 3V)
    # Then ||G^{1/2} y||^2 = || P_vert y ||^2!
    # And an orthonormal basis of V_U is W_alpha = D_U (P_vert^T e_alpha) = u_svd[:, alpha]!
    # So the vector lambda_alpha corresponding to W_alpha is column alpha of L_mat = vt_svd[:rank, :].T / s_svd[:rank] (3V x rank).
    L_mat = vt_svd[:rank, :].T / s_svd[:rank][None, :]  # 3V x rank
    # Check: D @ L_mat == u_svd[:, :rank] (orthonormal basis of V_U!)
    M_L = M @ L_mat  # 3E x rank, columns are M_U lambda_alpha
    W_mat = u_svd[:, :rank]  # 3E x rank, columns are D_U lambda_alpha

    # 1. Hess_M V restricted to H_U
    H_full = build_hess_V(edges, plaqs, U, beta)
    HessV_H = H_basis.T @ H_full @ H_basis
    HessV_H = 0.5 * (HessV_H + HessV_H.T)

    # 2. R_ONeill:
    # For X in H_U, H-V entry is Hess_M F(E_i, W_alpha) = - < [X, E_i], M_U lambda_alpha >
    # Note [X_e, E_{i,e}] = 2 (X_e x E_{i,e})!
    # So < [X, E_i], M_L[:, alpha] > = 2 sum_e (X_e x E_{i,e}) . (M_L)_e,alpha
    #   = 2 sum_e X_e . (E_{i,e} x (M_L)_e,alpha)
    # Define for each (i, alpha) the vector v_{i,alpha} in R^{3E}:
    #   (v_{i,alpha})_e = 2 (E_{i,e} x (M_L)_e,alpha)
    # Then R_ONeill(X, X) = 2 sum_{i, alpha} <X, v_{i,alpha}>^2!
    # Even faster: reshape E_mat = H_basis as (E, 3, dimH) and M_L as (E, 3, rank)
    E_arr = H_basis.reshape(E, 3, dimH)
    ML_arr = M_L.reshape(E, 3, rank)
    # Wait: sum_i (X_e . (E_{i,e} x m_{e,a})) (X_f . (E_{i,f} x m_{f,a}))
    # Note sum_i E_{i,e,p} E_{i,f,q} = (P_H)_{(e,p),(f,q)}!
    # Let's build the (3E x (dimH*rank)) matrix or directly compute per alpha!
    # Better: for each alpha, form the 3E x dimH matrix C_alpha with column i = 2 (E_i x M_L[:, alpha])
    # Wait: even simpler! Project onto H_basis: for each alpha in 0..rank-1:
    # Let B_alpha be the 3E x 3E block-diagonal skew matrix: (B_alpha X)_e = 2 (X_e x (M_L)_{e,alpha}).
    # Then < [X, E_i], M_L[:, alpha] > = < B_alpha X, E_i > = (H_basis^T B_alpha H_basis x_H)_i!
    # WAIT A SECOND! CHECK THAT!
    # (X_e x E_{i,e}) . m_{e,a} = -(X_e x m_{e,a}) . E_{i,e}!
    # So sum_i < [X, E_i], M_L[:, a] >^2 = || H_basis^T B_a X ||^2 = x_H^T (H_basis^T B_a^T H_basis)(H_basis^T B_a H_basis) x_H!
    # OMG THAT IS SO FAST (O(rank * E * dimH^2) -> milliseconds even for 2^4 torus)!
    R_ONeill = np.zeros((dimH, dimH), dtype=np.float64)
    for a in range(rank):
        ma = ML_arr[:, :, a]  # (E, 3)
        # B_a applied to H_basis: (B_a E_j)_e = 2 (E_{j,e} x ma_e)
        # Using broadcasting cross product on axis 1:
        cross_a = 2.0 * np.cross(E_arr, ma[:, :, None], axis=1)  # (E, 3, dimH)
        Q_a = H_basis.T @ cross_a.reshape(3*E, dimH)  # (dimH, dimH)
        R_ONeill += 2.0 * (Q_a.T @ Q_a)
    R_ONeill = 0.5 * (R_ONeill + R_ONeill.T)

    # 3. R_2FF:
    # For X in H_U, V-V entry is K_X(alpha, beta) = - < [W_alpha, M_L_beta], X >
    #   = -2 sum_e (W_{e,alpha} x M_L_{e,beta}) . X_e
    # Wait: compute U_{alpha, beta} = -2 (W_alpha x M_L_beta) in R^{3E}, project onto H_basis!
    # Notice K_X(alpha, beta) = sum_k x_k * T_{alpha, beta, k} where T_{a,b,k} = <U_{a,b}, E_k>.
    # Then R_2FF(X, X) = sum_{a,b} (sum_k T_{a,b,k} x_k)^2 = x^T (T_flat^T T_flat) x!
    W_arr = W_mat.reshape(E, 3, rank)
    R_2FF = np.zeros((dimH, dimH), dtype=np.float64)
    for a in range(rank):
        wa = W_arr[:, :, a]  # (E, 3)
        # Cross wa with all ML_arr[:, :, b] simultaneously:
        # shape: (E, 3, rank)
        cross_ab = -2.0 * np.cross(wa[:, :, None], ML_arr, axis=1)  # (E, 3, rank)
        # Project onto H_basis: (dimH, rank)
        P_a = H_basis.T @ cross_ab.reshape(3*E, rank)
        R_2FF += P_a @ P_a.T
    R_2FF = 0.5 * (R_2FF + R_2FF.T)

    B_Q = 2.0 * np.eye(dimH) + HessV_H + R_ONeill + R_2FF
    return {
        "H_basis": H_basis,
        "W_mat": W_mat,
        "M_L": M_L,
        "D": D,
        "HessV_full": H_full,
        "HessV_H": HessV_H,
        "R_ONeill": R_ONeill,
        "R_2FF": R_2FF,
        "B_Q": B_Q,
        "rank": rank,
        "dimH": dimH,
        "min_sv_D": s_svd[rank-1] if rank > 0 else 0.0,
    }

# -------------------- TEST F1: Exact finite-difference check --------------------

def gauge_inv_test_fn(plaqs, U, weights):
    """Smooth gauge-invariant function f(U) = sum_p w_p * (chi2_hat(U_p) + 0.3 * chi2_hat(U_p)^2)."""
    val = 0.0
    for idx, pl in enumerate(plaqs):
        p = np.array([1.0, 0.0, 0.0, 0.0])
        for (ei, sgn) in pl:
            p = qmul(p, U[ei] if sgn == +1 else qinv(U[ei]))
        c = p[0]
        val += weights[idx] * (c + 0.3 * c * c)
    return val

def run_F1():
    print("=" * 72)
    print("TEST F1: EXACT ALGEBRAIC & FINITE-DIFFERENCE VERIFICATION")
    print("=" * 72)
    rng = np.random.default_rng(20261217)

    # (a) 1 plaquette: check exact formula 2 + 4*beta*cos(theta) + 8*cot^2(theta)
    name, V, edges, plaqs = make_single_plaquette()
    beta = 1.7
    max_err_1p = 0.0
    for trial in range(5):
        U = [rand_su2(rng) for _ in range(len(edges))]
        res = compute_quotient_curvature(V, edges, plaqs, U, beta)
        Up = qmul(qmul(U[0], U[1]), qmul(qinv(U[2]), qinv(U[3])))
        c = np.clip(Up[0], -1.0, 1.0)
        th = np.arccos(c)
        exact_HessV = 4.0 * beta * c
        exact_R2FF = 8.0 * (c / np.sin(th))**2
        exact_BQ = 2.0 + exact_HessV + exact_R2FF
        err_H = abs(res["HessV_H"][0, 0] - exact_HessV)
        err_O = abs(res["R_ONeill"][0, 0] - 0.0)
        err_T = abs(res["R_2FF"][0, 0] - exact_R2FF)
        err_B = abs(res["B_Q"][0, 0] - exact_BQ)
        max_err_1p = max(max_err_1p, err_H, err_O, err_T, err_B)
    print(f"[F1a] 1-plaquette exact formula max error: {max_err_1p:.3e} (dimH={res['dimH']}, rank={res['rank']})")

    # (b),(c),(d) Verify:
    #   (i) HessV_full @ W_mat == 0 (gauge invariance of Hess_M V!)
    #   (ii) Direct finite-difference Hessian of a gauge-invariant test function F = f o pi:
    #        ||Hess_M F||_HS^2 - ||Hess_Q f||_HS^2 == X^T (R_ONeill + R_2FF) X!
    #   (iii) Direct finite-difference Hess_M V(X, X) == X^T HessV_full X!
    cases = [
        make_single_plaquette(),
        make_two_plaquettes(),
        make_3d_cube(),
        make_torus((2, 2, 2, 2)),
    ]
    for name, V, edges, plaqs in cases:
        U = [rand_su2(rng) for _ in range(len(edges))]
        res = compute_quotient_curvature(V, edges, plaqs, U, beta)
        # Check gauge invariance of Hess_M V:
        gi_err = np.linalg.norm(res["HessV_full"] @ res["W_mat"]) / max(1.0, np.linalg.norm(res["HessV_full"]))

        # Check symmetry of K_X for a random horizontal X:
        E = len(edges)
        dimH = res["dimH"]
        rank = res["rank"]
        x_h = rng.normal(size=dimH); x_h /= np.linalg.norm(x_h)
        X = res["H_basis"] @ x_h
        X_arr = X.reshape(E, 3)
        W_arr = res["W_mat"].reshape(E, 3, rank)
        ML_arr = res["M_L"].reshape(E, 3, rank)
        # Build K_X (rank x rank)
        if rank <= 60:
            KX = np.zeros((rank, rank))
            for a in range(rank):
                cross_a = -2.0 * np.cross(W_arr[:, :, a:a+1], ML_arr, axis=1) # (E,3,rank)
                KX[a, :] = np.tensordot(X_arr, cross_a, axes=([0,1],[0,1]))
            kx_sym_err = np.max(np.abs(KX - KX.T))
        else:
            kx_sym_err = 0.0

        # Direct finite-difference check of Hess_M V(Z, Z) for a random tangent Z:
        Z = rng.normal(size=3*E); Z /= np.linalg.norm(Z)
        eps = 1e-5
        def eval_V(t):
            Ut = [qmul(qexp(t * Z[3*e:3*e+3]), U[e]) for e in range(E)]
            val = 0.0
            for pl in plaqs:
                p = np.array([1.0, 0.0, 0.0, 0.0])
                for (ei, sgn) in pl:
                    p = qmul(p, Ut[ei] if sgn == +1 else qinv(Ut[ei]))
                val -= beta * p[0]
            return val
        fd_hessV = (eval_V(eps) - 2*eval_V(0.0) + eval_V(-eps)) / (eps*eps)
        an_hessV = float(Z @ res["HessV_full"] @ Z)
        hessV_err = abs(fd_hessV - an_hessV) / max(1.0, abs(an_hessV))

        # Direct finite-difference verification of ||Hess_M F||_HS^2 - ||Hess_Q f||_HS^2 == X^T (R_ONeill + R_2FF) X
        # Do this full-matrix check for smaller cases (E <= 12)
        if E <= 12:
            weights = rng.normal(size=len(plaqs))
            # Compute grad_M F and full Hess_M F in orthonormal basis [H_basis, W_mat]
            Q_orth = np.hstack([res["H_basis"], res["W_mat"]])  # 3E x 3E orthogonal
            N = 3 * E
            eps_f = 1e-5
            f0 = gauge_inv_test_fn(plaqs, U, weights)
            # Compute gradient in Q_orth basis
            grad_Q = np.zeros(N)
            for k in range(N):
                vk = Q_orth[:, k]
                Up = [qmul(qexp(eps_f * vk[3*e:3*e+3]), U[e]) for e in range(E)]
                Um = [qmul(qexp(-eps_f * vk[3*e:3*e+3]), U[e]) for e in range(E)]
                grad_Q[k] = (gauge_inv_test_fn(plaqs, Up, weights) - gauge_inv_test_fn(plaqs, Um, weights)) / (2*eps_f)
            # Vertical gradient must be zero:
            vert_grad_err = np.linalg.norm(grad_Q[dimH:])
            x_grad = grad_Q[:dimH]
            # Compute full Hessian in Q_orth basis using 2nd order FD along geodesic combinations:
            # Note along geodesic e^{t v} U, d^2/dt^2 F = Hess_M F(v, v)
            # So Hess_M F(v_j, v_k) = 0.5 * (Hess(v_j+v_k) - Hess(v_j) - Hess(v_k))
            def d2_dir(v):
                Up = [qmul(qexp(eps_f * v[3*e:3*e+3]), U[e]) for e in range(E)]
                Um = [qmul(qexp(-eps_f * v[3*e:3*e+3]), U[e]) for e in range(E)]
                return (gauge_inv_test_fn(plaqs, Up, weights) - 2*f0 + gauge_inv_test_fn(plaqs, Um, weights)) / (eps_f*eps_f)
            diag_H = np.array([d2_dir(Q_orth[:, k]) for k in range(N)])
            HF = np.zeros((N, N))
            for j in range(N):
                HF[j, j] = diag_H[j]
                for k in range(j + 1, N):
                    val = 0.5 * (d2_dir(Q_orth[:, j] + Q_orth[:, k]) - diag_H[j] - diag_H[k])
                    HF[j, k] = HF[k, j] = val
            HV_sq = 2.0 * np.sum(HF[:dimH, dimH:]**2)
            VV_sq = np.sum(HF[dimH:, dimH:]**2)
            pred_ON = float(x_grad @ res["R_ONeill"] @ x_grad)
            pred_2FF = float(x_grad @ res["R_2FF"] @ x_grad)
            err_ON = abs(HV_sq - pred_ON) / max(1.0, abs(pred_ON))
            err_2FF = abs(VV_sq - pred_2FF) / max(1.0, abs(pred_2FF))
            print(f"[F1] {name:14s}: dimH={dimH:3d}, rank={rank:2d} | GI={gi_err:.2e} Ksym={kx_sym_err:.2e} "
                  f"HessV={hessV_err:.2e} | Vgrad={vert_grad_err:.2e} ON_err={err_ON:.2e} 2FF_err={err_2FF:.2e}")
        else:
            # For 2^4 torus, spot-check 5 random H-V and V-V entries directly
            weights = rng.normal(size=len(plaqs))
            f0 = gauge_inv_test_fn(plaqs, U, weights)
            eps_f = 1e-5
            # Compute gradient in standard basis (fast, exact analytic!)
            grad_M = np.zeros(3*E)
            for idx_p, pl in enumerate(plaqs):
                pref = np.array([1.0, 0.0, 0.0, 0.0])
                Ts = []; eids = []
                for (ei, sgn) in pl:
                    if sgn == +1:
                        Ts.append(qAd(pref)); pref = qmul(pref, U[ei])
                    else:
                        pref = qmul(pref, qinv(U[ei])); Ts.append(-qAd(pref))
                    eids.append(ei)
                c = pref[0]; uvec = pref[1:]
                df_dc = weights[idx_p] * (1.0 + 0.6 * c)
                # d/dt chi2_hat = - Z . uvec = - sum_r (T_r X_r) . uvec
                for r in range(4):
                    grad_M[3*eids[r]:3*eids[r]+3] += df_dc * (-Ts[r].T @ uvec)
            x_grad = res["H_basis"].T @ grad_M
            vert_grad_err = np.linalg.norm(res["W_mat"].T @ grad_M)
            # Spot-check 3 H-V and 3 V-V Hessian entries by FD
            def d2_dir(v):
                Up = [qmul(qexp(eps_f * v[3*e:3*e+3]), U[e]) for e in range(E)]
                Um = [qmul(qexp(-eps_f * v[3*e:3*e+3]), U[e]) for e in range(E)]
                return (gauge_inv_test_fn(plaqs, Up, weights) - 2*f0 + gauge_inv_test_fn(plaqs, Um, weights)) / (eps_f*eps_f)
            max_hv_err = 0.0
            max_vv_err = 0.0
            X_full = res["H_basis"] @ x_grad
            for t in range(3):
                i = rng.integers(0, dimH); a = rng.integers(0, rank); b = rng.integers(0, rank)
                vi = res["H_basis"][:, i]; wa = res["W_mat"][:, a]; wb = res["W_mat"][:, b]
                fd_hv = 0.5 * (d2_dir(vi + wa) - d2_dir(vi) - d2_dir(wa))
                an_hv = -2.0 * np.sum(np.cross(X_full.reshape(E,3), vi.reshape(E,3)) * res["M_L"][:, a].reshape(E,3))
                max_hv_err = max(max_hv_err, abs(fd_hv - an_hv))
                fd_vv = 0.5 * (d2_dir(wa + wb) - d2_dir(wa) - d2_dir(wb))
                an_vv = -2.0 * np.sum(np.cross(wa.reshape(E,3), res["M_L"][:, b].reshape(E,3)) * X_full.reshape(E,3))
                max_vv_err = max(max_vv_err, abs(fd_vv - an_vv))
            print(f"[F1] {name:14s}: dimH={dimH:3d}, rank={rank:2d} | GI={gi_err:.2e} "
                  f"HessV={hessV_err:.2e} | Vgrad={vert_grad_err:.2e} HV_spot={max_hv_err:.2e} VV_spot={max_vv_err:.2e}")

# -------------------- TEST F2: Global minimum lambda_min(B_Q(U)) --------------------

def run_F2():
    print("\n" + "=" * 72)
    print("TEST F2: GLOBAL MINIMUM lambda_min(B_Q(U)) vs beta")
    print("=" * 72)
    rng = np.random.default_rng(12345)
    betas = [0.1, 0.25, 0.5, 0.85, 1.05, 2.0]

    for make_fn, n_samples, n_opt in [
        (make_two_plaquettes, 200, 3),
        (make_3d_cube, 120, 2),
        (lambda: make_torus((2, 2, 2, 2)), 20, 0),
    ]:
        name, V, edges, plaqs = make_fn()
        E = len(edges)
        print(f"\n--- Complex: {name} (V={V}, E={E}, P={len(plaqs)}) ---")
        # Pre-generate diverse configurations: random Haar + frustrated/antipodal + small-angle
        configs = []
        for s in range(n_samples):
            if s < n_samples // 3:
                configs.append(("Haar", [rand_su2(rng) for _ in range(E)]))
            elif s < 2 * n_samples // 3:
                # Near-antipodal frustrated: put -1 on some links / small perturbations around pi/2, pi
                sc = rng.choice([0.1, 0.3, 0.7, 1.2])
                base = [rand_su2(rng, scale=sc) for _ in range(E)]
                # Flip a few random links to create frustration
                for ei in range(E):
                    if rng.random() < 0.25:
                        base[ei] = -base[ei]
                configs.append((f"frust({sc})", base))
            else:
                # Special Z_2/Q_8-like: i, j, k, +/-1 + tiny noise
                q8 = [
                    np.array([1.,0,0,0]), np.array([-1.,0,0,0]),
                    np.array([0,1.,0,0]), np.array([0,-1.,0,0]),
                    np.array([0,0,1.,0]), np.array([0,0,-1.,0]),
                    np.array([0,0,0,1.]), np.array([0,0,0,-1.]),
                ]
                base = [qmul(qexp(rng.normal(scale=0.15, size=3)), q8[rng.integers(0, 8)]) for _ in range(E)]
                configs.append(("nearQ8", base))

        # Compute base matrices once at beta=1 (HessV scales linearly with beta!)
        cached = []
        for tag, U in configs:
            res = compute_quotient_curvature(V, edges, plaqs, U, 1.0)
            cached.append((tag, U, res["HessV_H"], res["R_ONeill"], res["R_2FF"],
                           np.linalg.eigvalsh(res["HessV_full"])[0]))

        for beta in betas:
            best_lmin = 1e9
            best_info = None
            best_upstairs = 1e9
            for tag, U, HV1, RON, R2FF, up_h1 in cached:
                BQ = 2.0 * np.eye(HV1.shape[0]) + beta * HV1 + RON + R2FF
                evals = np.linalg.eigvalsh(BQ)
                lmin = float(evals[0])
                up_min = 2.0 + beta * up_h1
                if up_min < best_upstairs:
                    best_upstairs = up_min
                if lmin < best_lmin:
                    best_lmin = lmin
                    v0 = np.linalg.eigh(BQ)[1][:, 0]
                    best_info = (tag, U, float(v0 @ (beta*HV1) @ v0), float(v0 @ RON @ v0), float(v0 @ R2FF @ v0))

            # Run Nelder-Mead / Powell local search from best config for small complexes
            if n_opt > 0:
                U_start = best_info[1]
                def obj(params):
                    Ut = [qmul(qexp(params[3*e:3*e+3]), U_start[e]) for e in range(E)]
                    r = compute_quotient_curvature(V, edges, plaqs, Ut, beta)
                    return float(np.linalg.eigvalsh(r["B_Q"])[0])
                res_opt = minimize(obj, np.zeros(3*E), method="BFGS",
                                   options={"maxiter": 25, "gtol": 1e-3})
                if res_opt.fun < best_lmin:
                    Ut = [qmul(qexp(res_opt.x[3*e:3*e+3]), U_start[e]) for e in range(E)]
                    r = compute_quotient_curvature(V, edges, plaqs, Ut, beta)
                    evals, evecs = np.linalg.eigh(r["B_Q"])
                    best_lmin = float(evals[0])
                    v0 = evecs[:, 0]
                    best_info = ("opt", Ut, float(v0 @ r["HessV_H"] @ v0),
                                 float(v0 @ r["R_ONeill"] @ v0), float(v0 @ r["R_2FF"] @ v0))

            tag, _, hv_c, ron_c, r2ff_c = best_info
            print(f"  beta={beta:5.2f} | min_BQ={best_lmin:+9.4f} (upstairs={best_upstairs:+8.3f}) "
                  f"| mode decomp: 2 + HessV={hv_c:+8.3f} + ON={ron_c:+7.3f} + 2FF={r2ff_c:+7.3f} [{tag}]")

# -------------------- TEST F3: Typical weak-coupling shell --------------------

def run_F3():
    print("\n" + "=" * 72)
    print("TEST F3: TYPICAL WEAK-COUPLING SHELL (theta_p ~ beta^{-1/2}) & LARGE-beta SCALING")
    print("=" * 72)
    rng = np.random.default_rng(77777)
    betas = [1.0, 2.0, 5.0, 10.0, 50.0, 200.0, 1000.0]

    for make_fn in [make_two_plaquettes, make_3d_cube, lambda: make_torus((2, 2, 2, 2))]:
        name, V, edges, plaqs = make_fn()
        E = len(edges)
        print(f"\n--- Complex: {name} (V={V}, E={E}, P={len(plaqs)}) ---")
        # Fix one normalized perturbation profile A_e ~ N(0, 1/sqrt(3)) so link angle ~ 1/sqrt(beta)
        # Note: in weak coupling, plaquette curvature ~ 1/sqrt(beta), so link fluctuation in Landau gauge ~ 1/sqrt(beta).
        A_prof = [rng.normal(scale=0.5, size=3) for _ in range(E)]
        for beta in betas:
            s = 1.0 / np.sqrt(beta)
            U = [qexp(s * A_prof[e]) for e in range(E)]
            # Compute mean plaquette defect 1 - chi2_hat
            defects = []
            for pl in plaqs:
                p = np.array([1.0, 0.0, 0.0, 0.0])
                for (ei, sgn) in pl:
                    p = qmul(p, U[ei] if sgn == +1 else qinv(U[ei]))
                defects.append(1.0 - p[0])
            res = compute_quotient_curvature(V, edges, plaqs, U, beta)
            ev_up = np.linalg.eigvalsh(res["HessV_full"])
            ev_hv = np.linalg.eigvalsh(res["HessV_H"])
            ev_on = np.linalg.eigvalsh(res["R_ONeill"])
            ev_2ff = np.linalg.eigvalsh(res["R_2FF"])
            ev_geom = np.linalg.eigvalsh(res["R_ONeill"] + res["R_2FF"])
            ev_bq, vec_bq = np.linalg.eigh(res["B_Q"])
            v0 = vec_bq[:, 0]
            print(f"  beta={beta:6.1f} | <1-chi>={np.mean(defects):.2e} | "
                  f"up_HV={ev_up[0]:+8.3f} | H_HV={ev_hv[0]:+8.3f} | "
                  f"min(ON+2FF)={ev_geom[0]:+8.3f} (ON={ev_on[0]:.2f},2FF={ev_2ff[0]:.2f}) | "
                  f"min_BQ={ev_bq[0]:+8.3f} [HV={v0@res['HessV_H']@v0:+.2f}, ON={v0@res['R_ONeill']@v0:+.2f}, 2FF={v0@res['R_2FF']@v0:+.2f}]")

if __name__ == "__main__":
    run_F1()
    run_F2()
    run_F3()
