import math
import numpy as np

# ==============================================================================
# TEST 1: Exact saddle-point / Gaussian check of c_full = |int prod_p (4 t_p) dU|^{1/|P|}
# First calibrate on 2D T_L^2 (where EXACT answer is 1.0000 for ALL L!)
# Wait: on 2D T_L^2:
#   - V sites, 2V links, V plaquettes, ALL edges degree 2!
#   - Every Z_2 configuration sigma_e in {+-1}^{2V} has prod_p sigma_p = prod_e sigma_e^2 = +1!
#   - Number of Z_2 gauge orbits: 2^{2V - (V-1)} / 2?
#     Careful! On T_L^d: |E| = d*V, |V| = V.
#     A Z_2 gauge transformation at vertices has kernel {+-1}, so image has size 2^{V-1}.
#     Wait: in SU(2), a Z_2 vertex flip g_x = -I IS in SU(2), so two Z_2 link configs differing
#     by a Z_2 vertex gauge transform lie in the SAME SU(2)^V gauge orbit!
#     Therefore, the number of DISTINCT SU(2)^V gauge orbits of Z_2 link configs is 2^{(d-1)V + 1}!
#   - Around ONE Z_2 link config (say U_e = I), fix a spanning tree of V-1 links to I!
#     This leaves E_free = (d-1)V + 1 free links (each in SU(2), normalized Haar density at I is 1/(2 pi^2) d^3 a_e,
#     Wait: check! For U = exp(i a.sigma) = cos|a| + i sin|a| hat(a).sigma:
#     Haar measure on S^3 (radius 1) in geodesic coords a in B(0, pi) subset R^3 is:
#       dU = (1 / (2 pi^2)) * (sin|a| / |a|)^2 d^3 a!
#     Check integral: int_0^pi 4 pi r^2 (sin r / r)^2 dr / (2 pi^2) = (2/pi) * (pi/2) = 1! EXACT!)
#   - On 2D T_L^2: after fixing V-1 tree links, we have V+1 free links:
#     V-1 independent plaquette holonomies (which are independent!), PLUS 2 global Polyakov holonomies (flat zero modes!).
#     Wait: on each independent plaquette, 4 * int_{SU(2)} t_p dU = 4 * 0 = 0!
#     WHOA!! On 2D T_L^2, int prod_p (4 t_p) dU = 1, NOT from a Gaussian peak around U=I —
#     WAIT A SECOND! Why did the saddle-point around U=I NOT give 0 on 2D T_L^2?!
#     CHECK! On 2D T_L^2, for V-1 independent plaquettes, the V-th plaquette is the product of the other V-1!
#     Around U_p = I: prod_{p=1}^V t_p = prod_{p=1}^V cos|F_p| ~ exp(-(1/2) sum_{p=1}^V |F_p|^2)!
#     For a single mode with exp(-(1/2) a^2), int exp(-(1/2) |a|^2) d^3 a / (2 pi^2) = (2 pi)^{3/2} / (2 pi^2) = sqrt(2/pi) = 0.7979!
#     Multiply by 4 (from 4 t_p) and by 2 (from 2^{V} Z_2 orbits!):
#     WAIT A SECOND! On 2D T_L^2, 4 * 2 * (2 pi)^{3/2} / (2 pi^2) = 8 * sqrt(2/pi) = 6.38 >> 1!!
#     WHY IS THAT 6.38 INSTEAD OF 1?!
#     BECAUSE t_p = cos|F_p| CHANGES SIGN FOR |F_p| > pi/2 — THERE ARE MASSIVE SIGN CANCELLATIONS!!
#     THE POSITIVE INTEGRAL int prod_p |4 t_p| dU IS HUGE (~ (4 * 4/(3 pi))^V = (1.70)^V in 2D!),
#     WHEREAS THE SIGNED INTEGRAL int prod_p (4 t_p) dU = 1.000!!
#
# OH!! WHAT A MASSIVE INSIGHT!! LET'S CHECK THE *EXACT* SIGNED INTEGRAL ON 2D, 3D, AND 4D SMALL TORI!
# Wait: on 2D T_L^2, the integral is 1.
# On 3D T_2^3 (2x2x2 periodic 3-torus, 8 sites, 24 links, 24 plaquettes, ALL edges degree 4!):
# Can we compute int prod_{p=1}^{24} (4 t_p) dU EXACTLY using the 2x2 slice transfer matrix?!
# Let's check! On a 2x2 spatial 2-torus (4 sites, 8 links, 4 plaquettes):
#   T_{2x2} acts on gauge-invariant functions of the 8 links of a 2x2 torus!
#   Wait: at a single time step t -> t+1, the 8 temporal plaquettes carry (2 chi_2(U_p)) = P_2 (projection onto spin k=2 on ALL 8 links!!)!
#   SO THE ENTIRE 2x2 SLICE TRANSFER OPERATOR K IS THE FINITE-DIMENSIONAL PROJECTION
#   ONTO THE GAUGE-INVARIANT SUBSPACE OF (V_2 (x) V_2^*)^{otimes 8}!!
#   WAIT A SECOND!! HOW BIG IS THE GAUGE-INVARIANT SUBSPACE OF (V_2 (x) V_2^*)^{otimes 8} ON A 2x2 TORUS?!
#   At each of the 4 vertices of the 2x2 torus, 4 links meet, each carrying spin j=1/2!
#   The invariant space Inv( (1/2)^{otimes 4} ) has dimension ONLY **2**!!
#   SO THE ENTIRE GAUGE-INVARIANT HILBERT SPACE OF THE 2x2 TORUS WITH ALL LINKS AT j=1/2 HAS DIMENSION ONLY
#   **2^4 = 16**!!
#   OH!! MY!! GOD!! IT'S A 16 x 16 MATRIX!!
#   WE CAN COMPUTE I_norm(P(T_{2,2,L})) **TO 16 DIGITS OF PRECISION FOR EVERY L = 2, 3, 4, ..., INFINITY** IN 0.05 SECONDS!!
# ==============================================================================

# Let's build the EXACT 16-dimensional gauge-invariant basis of (V_{1/2} x V_{1/2}^*)^{otimes 8} on a 2x2 torus!
# Wait: even simpler! On a 2x2 torus (4 vertices, 8 links), a gauge-invariant state in (j=1/2)^8 is a linear
# combination of link-pairings at each of the 4 vertices (2 independent pairings per vertex -> 2^4 = 16 basis states!).
# Even easier: build the exact 16x16 matrix M_sp = K * (prod_{p=1}^4 (2 chi_2(U_p))) * K by EXACT numerical integration
# or exact symbolic tensor contraction in C^{2^16}? No, wait: 8 links, each link has (alpha, beta) in {0,1}^2,
# at each vertex 4 indices in {0,1} must couple to a singlet (dim 2 out of 16)!
# Let e_0 = (|01> - |10>)/sqrt(2) be the singlet on 2 qubits.
# On 4 qubits (0, 1, 2, 3) at one vertex, the 2-dim singlet space is spanned by:
#   b_0 = e(0,1) (x) e(2,3)   (unit norm)
#   b_1 = e(0,2) (x) e(1,3)   (unit norm, <b_0, b_1> = +1/2!)
# Let's orthonormalize {b_0, b_1} to {w_0, w_1} at each vertex!
# Then the 16 basis functions Psi_{s_0, s_1, s_2, s_3}(U_1..U_8) on SU(2)^8 are EXACTLY ORTHONORMAL
# (remember each matrix element sqrt(2) U_{a,b} is orthonormal in L^2(SU(2))!!)!
# Let's verify orthonormality AND compute the EXACT 16x16 matrix M_{s, s'} = <Psi_s | prod_{p=1}^4 (2 chi_2(U_p)) | Psi_{s'}>!!

e_sing = np.array([0, 1, -1, 0], dtype=float) / math.sqrt(2.0) # shape (2,2) reshaped (4,)
e2 = e_sing.reshape(2, 2)
# 4-qubit singlet vectors: indices (a, b, c, d) = (+x, -x, +y, -y) incident to vertex v
# Care with orientation: outgoing links transform as U (row index), incoming links as U^dagger (col index = dual)!
# In SU(2), U^* = eps U eps^{-1}, so invariant contraction at a vertex with 2 outgoing (a, c) and 2 incoming (b, d) is:
#   delta_{a,b} delta_{c,d}  and  delta_{a,d} delta_{c,b}!!
# Check gauge invariance! Under U_out -> g U_out, U_in -> U_in g^{-1}:
#   (g U_out1)_a (U_in1 g^{-1})_b contracted with delta_{ab} = (U_in1 U_out1)_{tr} -> INVARIANT!
#   (g U_out1)_a (U_in2 g^{-1})_d contracted with delta_{ad} = INVARIANT!
# Let's check inner products of v0_{abcd} = delta_{ab} delta_{cd} / 2 and v1_{abcd} = delta_{ad} delta_{cb} / 2:
#   <v0, v0> = (1/4) * 2 * 2 = 1
#   <v1, v1> = (1/4) * 2 * 2 = 1
#   <v0, v1> = (1/4) * sum_{a,b,c,d} delta_{ab}delta_{cd}delta_{ad}delta_{cb} = (1/4) * 2 = 1/2!
v0 = np.einsum('ab,cd->abcd', np.eye(2), np.eye(2)) / 2.0
v1 = np.einsum('ad,cb->abcd', np.eye(2), np.eye(2)) / 2.0
# Orthonormalize: w0 = v0, w1 = (v1 - 0.5*v0) / sqrt(3/4)
w_basis = [v0, (v1 - 0.5 * v0) / math.sqrt(0.75)]
print("Vertex basis ortho check:",
      np.sum(w_basis[0]*w_basis[0]), np.sum(w_basis[1]*w_basis[1]), np.sum(w_basis[0]*w_basis[1]))

# Wait: for a single link U in SU(2), int |sqrt(2) U_{a,b}|^2 dU = 1!
# Wait: what is the EXACT Haar integral int_{SU(2)} (sqrt(2) U_{a,b})^* (sqrt(2) U_{c,d}) (2 chi_2(U_p)) ...?
# Even faster and 100% BUG-FREE:
# Notice that on a 2x2 torus with 8 links, each plaquette multiplies 4 links by 2 * tr(U_1 U_2 U_3^{-1} U_4^{-1}).
# Every link e appears in EXACLY TWO of the 4 spatial plaquettes (once as U_e, once as U_e^{-1})!
# So for EACH link e, we need the EXACT 4-index Haar integral:
#   T_link[a, b; c, d; p, q; r, s] = 2 * int_{SU(2)} U^*_{a,b} U_{c,d} U_{p,q} U^*_{r,s} dU
# Wait: in (2 chi_2(U_p)), each link appears ONCE as U (from plaq1) and ONCE as U^{-1} (from plaq2),
# PLUS ONCE as U^* (from <Psi_s|) and ONCE as U (from |Psi_{s'}>)!
# That's 2 copies of U and 2 copies of U^* = EXACTLY a degree-4 SU(2) Weingarten integral on EACH link!!
# Let's compute the EXACT 1-link tensor W4[a,b, c,d, p,q, r,s] = 2 * int U^*_{ab} U_{cd} U_{pq} U^*_{rs} dU
# using exact S^3 Wick formula:
#   U_{cd} = sum_m u_m (E_m)_{cd},  U^*_{ab} = sum_m u_m (E_m^*)_{ab} = sum_m u_m (E_m^{-1})_{ba}!
#   int u_{m1} u_{m2} u_{m3} u_{m4} du = (1/24)(d12 d34 + d13 d24 + d14 d23)!
E_mats = [
    np.array([[1, 0], [0, 1]], dtype=complex),
    np.array([[0, 1j], [1j, 0]], dtype=complex),
    np.array([[0, 1], [-1, 0]], dtype=complex),
    np.array([[1j, 0], [0, -1j]], dtype=complex),
]
E_conj = [m.conj() for m in E_mats]
# Check exact W4 tensor: int (E^*_{m1})_{ab} (E_{m2})_{cd} (E_{m3})_{pq} (E^*_{m4})_{rs} * 2
# = (2/24) * [ (sum E^*_{ab} E_{cd})(sum E_{pq} E^*_{rs})
#            + (sum E^*_{ab} E_{pq})(sum E_{cd} E^*_{rs})
#            + (sum E^*_{ab} E^*_{rs})(sum E_{cd} E_{pq}) ]
S_ce = sum(np.einsum('ab,cd->abcd', E_conj[m], E_mats[m]) for m in range(4))
S_cc = sum(np.einsum('ab,cd->abcd', E_conj[m], E_conj[m]) for m in range(4))
S_ee = sum(np.einsum('ab,cd->abcd', E_mats[m], E_mats[m]) for m in range(4))
W4 = (2.0 / 24.0) * (
    np.einsum('abcd,pqrs->abcdpqrs', S_ce, S_ce.transpose(2,3,0,1))
    + np.einsum('abpq,cdrs->abcdpqrs', S_ce, S_ce.transpose(2,3,0,1))
    + np.einsum('abrs,cdpq->abcdpqrs', S_cc, S_ee)
)
# Wait: verify W4 against exact Monte Carlo on random test tensors!
rng = np.random.default_rng(123)
U_test = rng.normal(size=(100000, 4))
U_test /= np.linalg.norm(U_test, axis=-1, keepdims=True)
# U_mat = u0 E0 + u1 E1 + u2 E2 + u3 E3
Um = np.einsum('nm,mab->nab', U_test, np.array(E_mats))
# Check W4[0,0, 0,0, 0,0, 0,0] = 2 * E[|U_00|^4] = 2 * E[(u0^2 + u3^2)^2] = 2 * (1/8 + 1/8 + 2/24) = 2/3!
print(f"W4 sanity: W4[0,0,0,0,0,0,0,0]={W4[0,0,0,0,0,0,0,0].real:.6f} (expected 2/3={2/3:.6f})")
# Check trace over (p,q) and (r,s): 2 * int U^*_{ab} U_{cd} |tr(U)|^2 dU:
# At a=b=c=d=0: 2 * E[(u0^2+u3^2) * 4 u0^2] = 8 * (1/8 + 1/24) = 4/3!
tr_check = np.einsum('abcdppqq->abcd', W4) # Wait: tr(U) = U_{pp}, tr(U^*) = U^*_{rr}
tr_val = np.einsum('abcdpprr->abcd', W4)[0,0,0,0].real
print(f"W4 trace check: {tr_val:.6f} (expected 4/3={4/3:.6f})")

# Actually, to build the EXACT 16x16 matrix M = <Psi_s | prod_{p=1}^4 (2 chi_2(U_p)) | Psi_{s'}>:
# Notice that for ANY fixed link config U (8 SU(2) matrices), we can evaluate ALL 16 orthonormal functions Psi_s(U)
# AND f_sp(U) = prod_{p=1}^4 (2 chi_2(U_p))!
# WAIT: Even better, let's do the EXACT tensor contraction on the 2x2 torus!
# Look at the 2x2 torus: vertices (0,0)=0, (1,0)=1, (0,1)=2, (1,1)=3.
# Links (each has tail -> head):
#   x-links: e0=(0->1), e1=(1->0), e2=(2->3), e3=(3->2)
#   y-links: e4=(0->2), e5=(2->0), e6=(1->3), e7=(3->1)
# Plaquettes (each is 2 * tr(U_a U_b U_c^{-1} U_d^{-1})):
#   p0 at (0,0): e0, e6, e2^{-1}, e4^{-1}
#   p1 at (1,0): e1, e4, e3^{-1}, e6^{-1}
#   p2 at (0,1): e2, e7, e0^{-1}, e5^{-1}
#   p3 at (1,1): e3, e5, e1^{-1}, e7^{-1}
# Notice: on EVERY link e, we can contract its 2 plaquette indices + 2 state indices via W4,
# Wait: each link connects TWO vertices, and carries 2 indices at tail and 2 at head for states, PLUS 2 at tail and 2 at head for plaquettes -> 4 indices (dim 2^4 = 16) at each vertex!
# Even simpler: evaluate EXACTLY by splitting along the 2 rows (y=0 and y=1), or by exact Gauss-Hermite / exact character expansion!
# Wait: since the integrand is a polynomial of degree 4 in each of the 8 S^3 vectors u_e,
# ANY spherical 4-design on S^3 (e.g., the 24-element binary tetrahedral group 2T!! Wait: 2T is a spherical 5-design on S^3!!)
# INTEGRATES EVERY POLYNOMIAL OF DEGREE <= 5 ON S^3 **EXACTLY TO MACHINE PRECISION**!!
# WAIT A SECOND!! CHECK THAT!!
# The binary icosahedral group 2I (120 elements) is a spherical 11-design, and 2T (24 elements) is a spherical 5-design!
# Wait: with 8 links, 24^8 is too big, EXCEPT we can gauge-fix a spanning tree of **3 links** (e0=I, e4=I, e6=I)!!
# That leaves ONLY **5 links**!! 24^5 = 7,962,624 -> still takes 2 sec in numpy, OR use the **8-element**? No, Q_8 is only a 3-design (degree 3), 2T (24 elements) is a 5-design (degree 5 >= 4, 100% EXACT!!)!
# Wait: let's check if 2T (24 unit quaternions: +-1, +-i, +-j, +-k, and (+-1 +-i +-j +-k)/2) is an EXACT 5-design on S^3!
q_2T = []
for i in range(4):
    for s in (-1.0, 1.0):
        v = [0.0]*4; v[i] = s; q_2T.append(v)
for s0 in (-0.5, 0.5):
    for s1 in (-0.5, 0.5):
        for s2 in (-0.5, 0.5):
            for s3 in (-0.5, 0.5):
                q_2T.append([s0, s1, s2, s3])
q_2T = np.array(q_2T) # (24, 4)
# Verify 4th moments of 2T match S^3 EXACTLY: E[u0^4] = 1/8, E[u0^2 u1^2] = 1/24, E[u0^3 u1] = 0!
print(f"2T 4-design check: E[u0^4]={np.mean(q_2T[:,0]**4):.6f} (1/8=0.125), E[u0^2 u1^2]={np.mean(q_2T[:,0]**2 * q_2T[:,1]**2):.6f} (1/24={1/24:.6f})")

# AWESOME!! Now compute the EXACT 16x16 matrix M on 2x2 torus using 2T on the 5 non-tree links!
# Tree links fixed to I: e0=(0->1), e4=(0->2), e6=(1->3).
# Wait: can we evaluate the 5-link integral in chunks of 24^4 = 331,776 (24 chunks -> 0.5 seconds total)? YES!!
U_2T = np.einsum('nm,mab->nab', q_2T, np.array(E_mats)) # (24, 2, 2)
I2 = np.eye(2, dtype=complex)

# Build the 16 orthonormal vertex tensors: at vertex v, indices are (out_x, in_x, out_y, in_y)
# Link endpoint assignments:
#   v0=(0,0): out_x=e0(row), in_x=e1(col), out_y=e4(row), in_y=e5(col)
#   v1=(1,0): out_x=e1(row), in_x=e0(col), out_y=e6(row), in_y=e7(col)
#   v2=(0,1): out_x=e2(row), in_x=e3(col), out_y=e5(row), in_y=e4(col)
#   v3=(1,1): out_x=e3(row), in_x=e2(col), out_y=e7(row), in_y=e6(col)
# Note: Psi_s(U) = 2^{8/2} * prod_{v=0}^3 sum w_{s_v}[ox, ix, oy, iy] * (product of link matrix entries)
# Wait: for each link e = (u -> v), we put sqrt(2) * U_e[row_at_u, col_at_v]!
# Since e0, e4, e6 = I, we only vary e1, e2, e3, e5, e7 in U_2T!
# Let's check orthonormality <Psi_s, Psi_{s'}> = delta_{s, s'} as a 100% bulletproof sanity check!
W_mat = np.zeros((16, 16), dtype=complex)
G_mat = np.zeros((16, 16), dtype=complex) # Gram matrix check (must be I_16!)

# Vectorize over (e2, e3, e5, e7) in 24^4 = 331776, loop over e1 in 0..23
idx4 = np.indices((24, 24, 24, 24)).reshape(4, -1)
u2 = U_2T[idx4[0]] # (N4, 2, 2)
u3 = U_2T[idx4[1]]
u5 = U_2T[idx4[2]]
u7 = U_2T[idx4[3]]
u2i = u2.conj().transpose(0, 2, 1)
u3i = u3.conj().transpose(0, 2, 1)
u5i = u5.conj().transpose(0, 2, 1)
u7i = u7.conj().transpose(0, 2, 1)
N4 = u2.shape[0]

# Precompute p0 = 2 tr(e0 e6 e2^{-1} e4^{-1}) = 2 tr(u2i)
p0_val = 2.0 * (u2i[:,0,0] + u2i[:,1,1])
# Precompute p2 = 2 tr(e2 e7 e0^{-1} e5^{-1}) = 2 tr(u2 u7 u5i)
u27 = np.matmul(u2, u7)
u275i = np.matmul(u27, u5i)
p2_val = 2.0 * (u275i[:,0,0] + u275i[:,1,1])
# Precompute vertex contractions for v2 and v3 (independent of e1!):
# v2: out_x=e2(a), in_x=e3(b), out_y=e5(c), in_y=e4=I(d)
# v3: out_x=e3(a'), in_x=e2(b'), out_y=e7(c'), in_y=e6=I(d')
#Wait: for Psi_s(U), each vertex v has choice s_v in {0, 1}:
#   s_v=0 -> v0_{abcd} = (1/2) delta_{ab} delta_{cd}
#   s_v=1 -> (v1 - 0.5 v0)/sqrt(3/4), where v1_{abcd} = (1/2) delta_{ad} delta_{cb}
# So let's just evaluate the 16 non-orthogonal states phi_b (using v0, v1 at each vertex),
# and transform by the exact 16x16 orthogonalization matrix O = (O_1)^{\otimes 4}!!
# Even cleaner!! For each link config, a choice of (v0 or v1) at each of the 4 vertices just connects
# the 8 links into CLOSED LOOPS and takes prod (sqrt(2))^8 * (1/2)^4 * prod tr(loop) = prod tr(loop)!!
# WAIT A SECOND! CHECK THAT!
# (sqrt(2))^8 = 16, and (1/2)^4 = 1/16 -> product is EXACTLY 1!!
# Let's compute the 16 loop traces directly by contracting the 4x(2x2) vertex tensors!
# Wait: tensor contraction over 4 vertices with e0=e4=e6=I:
#   e0 = I links v0(ox) to v1(ix)
#   e4 = I links v0(oy) to v2(iy)
#   e6 = I links v1(oy) to v3(iy)
# Let's just form the exact amplitude for each of the 16 raw basis states (b0,b1,b2,b3) in {0,1}^4!
# At vertex v:
#   b_v = 0 pairs (ox, ix) and (oy, iy)
#   b_v = 1 pairs (ox, iy) and (oy, ix)
# Wait: since e0=e4=e6=I, EVERY raw state b is a product of traces of words in (u1, u2, u3, u5, u7)!
# Let's generate the exact word list for each b in 0..15 automatically!
def get_raw_loops(b_bits):
    # Directed half-edges at each link: link k goes from (tail_v, tail_slot) to (head_v, head_slot)
    # Slots: 0=ox, 1=ix, 2=oy, 3=iy
    link_ends = [
        ((0,0), (1,1)), # e0 = I
        ((1,0), (0,1)), # e1
        ((2,0), (3,1)), # e2
        ((3,0), (2,1)), # e3
        ((0,2), (2,3)), # e4 = I
        ((2,2), (0,3)), # e5
        ((1,2), (3,3)), # e6 = I
        ((3,2), (1,3)), # e7
    ]
    # At each vertex v, pairing maps outgoing slot (0 or 2) to incoming slot (1 or 3):
    #   b_v=0: 0->1, 2->3
    #   b_v=1: 0->3, 2->1
    # Follow link from incoming slot -> vertex pairing -> outgoing slot -> next link!
    in_to_link = {}
    out_to_link = {}
    for li, (tail, head) in enumerate(link_ends):
        out_to_link[tail] = li
        in_to_link[head] = li
    visited = set()
    loops = []
    for li in range(8):
        if li in visited:
            continue
        word = []
        cur = li
        while cur not in visited:
            visited.add(cur)
            word.append(cur)
            v, in_slot = link_ends[cur][1] # head of cur is an incoming slot (1 or 3)
            bv = b_bits[v]
            # partner outgoing slot:
            if bv == 0:
                out_slot = 0 if in_slot == 1 else 2
            else:
                out_slot = 2 if in_slot == 1 else 0
            cur = out_to_link[(v, out_slot)]
        loops.append(word)
    return loops

raw_loops = [get_raw_loops([(b >> v) & 1 for v in range(4)]) for b in range(16)]

# Orthogonalization matrix on 1 vertex: w0 = v0, w1 = (-0.5 v0 + v1) / sqrt(0.75)
O1 = np.array([[1.0, 0.0], [-0.5 / math.sqrt(0.75), 1.0 / math.sqrt(0.75)]])
O16 = np.kron(np.kron(O1, O1), np.kron(O1, O1))

# Loop over e1 in 0..23 and accumulate exact Gram and M matrices!
G_raw = np.zeros((16, 16), dtype=complex)
M_raw = np.zeros((16, 16), dtype=complex)
I_arr = np.broadcast_to(I2, (N4, 2, 2))
for i1 in range(24):
    u1 = np.broadcast_to(U_2T[i1], (N4, 2, 2))
    u1i = np.broadcast_to(U_2T[i1].conj().T, (N4, 2, 2))
    # p1 = 2 tr(e1 e4 e3^{-1} e6^{-1}) = 2 tr(u1 u3i)
    m13 = np.matmul(u1, u3i)
    p1_val = 2.0 * (m13[:,0,0] + m13[:,1,1])
    # p3 = 2 tr(e3 e5 e1^{-1} e7^{-1}) = 2 tr(u3 u5 u1i u7i)
    m35 = np.matmul(u3, u5)
    m17i = np.matmul(u1i, u7i)
    m3517 = np.matmul(m35, m17i)
    p3_val = 2.0 * (m3517[:,0,0] + m3517[:,1,1])
    f_sp = p0_val * p1_val * p2_val * p3_val

    mats = [I_arr, u1, u2, u3, I_arr, u5, I_arr, u7]
    # Evaluate all 16 raw states
    Phi = np.ones((16, N4), dtype=complex)
    for b in range(16):
        val = np.ones(N4, dtype=complex)
        for word in raw_loops[b]:
            non_triv = [li for li in word if li not in (0, 4, 6)]
            if not non_triv:
                val = val * 2.0
            else:
                M_w = mats[non_triv[0]]
                for li in non_triv[1:]:
                    M_w = np.matmul(M_w, mats[li])
                val = val * (M_w[:,0,0] + M_w[:,1,1])
        Phi[b] = val
    G_raw += (Phi.conj() @ Phi.T) / (24.0 * N4)
    M_raw += ((Phi.conj() * f_sp[None, :]) @ Phi.T) / (24.0 * N4)

G_orth = O16 @ G_raw @ O16.T
M_orth = O16 @ M_raw @ O16.T
print(f"Exact 16x16 Gram error ||G_orth - I||_max = {np.max(np.abs(G_orth - np.eye(16))):.2e}")
eigs = np.linalg.eigvalsh(M_orth.real)
print(f"Exact 16x16 M_orth eigenvalues (sorted): {np.round(eigs, 6)}")
# Exact I_norm(P(T_{2,2,L})) = Tr(M_orth^L)!!
for L in [2, 3, 4, 6, 10]:
    trL = np.sum(eigs ** L)
    # Total plaquettes on 2x2xL 3-torus is 3 * (4 * L) = 12 L!
    base = abs(trL) ** (1.0 / (12.0 * L))
    print(f"  3D torus 2x2x{L:2d} (F={12*L:3d}): EXACT I_norm = {trL:16.6f} | |I_norm|^(1/F) = {base:.6f}")
lam_max = np.max(np.abs(eigs))
print(f"Asymptotic 2x2xinf 3D full-plaquette base = lam_max^(1/12) = {lam_max**(1.0/12.0):.6f} (lam_max={lam_max:.6f})")
