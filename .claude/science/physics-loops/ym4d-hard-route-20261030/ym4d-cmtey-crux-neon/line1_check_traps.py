import math
import numpy as np

# --- Check 1: 4D Z_2 free-box lower bound on m(K*) for t in [0.25, 0.40] ---
# Consider the star of 4 unit 3-cubes in Z^4 sharing a central plaquette p0!
# Let's build the exact Z_2 partition function of:
#   (a) 1 cube (6 plaquettes, 12 edges, 8 vertices -> 5 independent Z_2 cycle vars -> 2^5 = 32 states? No, 1 closed 2-cycle = cube itself!)
#   Wait: on ANY finite set of plaquettes P_B, by the high-temperature expansion:
#   Z_B(t*) = sum_{S subset P_B, dS=0} (t*)^{|S|}, and <sigma_{p0}>_B = (sum_{S: dS = d(p0)} (t*)^{|S|}) / Z_B(t*)?
#   Careful! For a plaquette p0 in B:
#   <sigma_{p0}>_B(K*) = [sum_{S subset P_B: dS = 0, p0 in S} (t*)^{|S|-1} + sum_{S subset P_B: dS = 0, p0 not in S} (t*)^{|S|+1}] / Z_B(t*)
#   YES! Check: sigma_{p0} (1 + t* sigma_{p0}) = t* + sigma_{p0}.
#   So in the expansion of prod_{p in B} (1 + t* sigma_p):
#   - numerator of <sigma_{p0}> = sum_{S: dS=0, p0 not in S} t* * (t*)^{|S|} + sum_{S: dS=0, p0 in S} (t*)^{|S|-1}!
#   Let A = sum_{S: dS=0, p0 not in S} (t*)^{|S|}, B_sum = sum_{S: dS=0, p0 in S} (t*)^{|S|}.
#   Then Z = A + B_sum, and <sigma_{p0}> = (t* A + B_sum / t*) / (A + B_sum)!
#   Check on 1 cube (6 plaquettes): A = 1 (empty), B_sum = (t*)^6 (the cube).
#   <sigma_{p0}> = (t* + (t*)^5) / (1 + (t*)^6)! EXACT!
#   Wait: on a star of 4 cubes sharing p0 (1 + 4*5 = 21 plaquettes):
#   The closed 2-cycles are ALL 2^4 = 16 linear combinations (mod 2) of the 4 cubes C_1, C_2, C_3, C_4!
#   Any subset of k cubes (k = 0..4):
#     - k even: p0 is NOT in the XOR! Size = 5*k (if disjoint caps -> YES, the 4 caps are plaquette-disjoint!)
#     - k odd: p0 IS in the XOR! Size = 1 + 5*k!
#   Check:
#     A = 1 + 6 (t*)^{10} + (t*)^{20}
#     B_sum = 4 (t*)^6 + 4 (t*)^{16}
#   EVEN BETTER: What about a 2x2x2x2 free grid of unit 3-cubes (or 2x2x2x2 box of vertices = 1x1x1x1 hypercube -> 8 cubes = 24 plaquettes)?
#   Wait: a single 4D HYPERCUBE (1x1x1x1 = 16 vertices, 32 edges, 24 plaquettes, 8 unit 3-cubes, 1 relation sum of all 8 = 0 -> 2^7 = 128 closed 2-cycles!!)!
#   AND a 2x2x2x1 slab or 2x2x2x2 grid of 16 hypercubes? Let's test 1 hypercube (2^7 = 128 states) and 2x2x1x1 (4 hypercubes) and star of 4 hypercubes around p0!

def z2_plaq_expectation_from_basis(plaq_list, cycle_basis, p0_idx, t_star):
    """Exact <sigma_{p0}> on a finite plaquette set whose closed mod-2 2-cycles are spanned by cycle_basis (list of int bitmasks)."""
    n_basis = len(cycle_basis)
    A = 0.0
    B_sum = 0.0
    p0_bit = 1 << p0_idx
    # Iterate over all 2^n_basis XOR combinations using Gray code for speed!
    mask = 0
    for step in range(1 << n_basis):
        if step > 0:
            # lowest set bit of step
            lsb = (step & -step).bit_length() - 1
            mask ^= cycle_basis[lsb]
        sz = mask.bit_count()
        w = t_star ** sz
        if mask & p0_bit:
            B_sum += w
        else:
            A += w
    return (t_star * A + B_sum / t_star) / (A + B_sum)

def build_box_z2(dims):
    """Build all plaquettes and exact independent cycle basis (all 3-cubes modulo 4-hypercubes) of a free box [0..d0]x[0..d1]x[0..d2]x[0..d3]."""
    d0, d1, d2, d3 = dims
    plaqs = {}
    def get_p(pt, a, b):
        key = (pt, a, b)
        if key not in plaqs:
            plaqs[key] = len(plaqs)
        return plaqs[key]
    cubes = []
    # Every unit 3-cube in the box
    for x0 in range(d0 + 1):
        for x1 in range(d1 + 1):
            for x2 in range(d2 + 1):
                for x3 in range(d3 + 1):
                    pt = [x0, x1, x2, x3]
                    for omitted in range(4):
                        axes = [a for a in range(4) if a != omitted]
                        if all(pt[a] < dims[a] for a in axes):
                            mask = 0
                            for i in range(3):
                                a, b = axes[i], axes[(i+1)%3]
                                c = axes[(i+2)%3]
                                if a > b: a, b = b, a
                                mask ^= (1 << get_p(tuple(pt), a, b))
                                pt2 = list(pt); pt2[c] += 1
                                mask ^= (1 << get_p(tuple(pt2), a, b))
                            cubes.append(mask)
    # Gaussian elimination over F_2 to get exact basis of cycle space!
    basis = []
    for c in cubes:
        x = c
        for b in basis:
            lsb = b & -b
            if x & lsb:
                x ^= b
        if x:
            basis.append(x)
    return plaqs, basis

# Check sizes of free boxes!
for dims in [(1,1,1,1), (2,1,1,1), (2,2,1,1), (2,2,2,1)]:
    plaqs, basis = build_box_z2(dims)
    print(f"Box {dims}: {len(plaqs)} plaquettes, cycle-space dim = {len(basis)}")

# Compute exact <sigma_{p0}> for the central plaquette on (2,2,1,1) (dim 19 -> 524,288 states, <0.3 sec!)
# and on the 4-hypercube star around p0!
# Wait: on (1,1,2,2) = 4 hypercubes sharing the central plaquette p0 = ((0,0,1,1), 0, 1)!
# That plaquette p0 lies in ALL 4 hypercubes, surrounded symmetrically in BOTH transverse directions (2 and 3)!
plaqs_4h, basis_4h = build_box_z2((1, 1, 2, 2))
p0_4h = plaqs_4h[((0, 0, 1, 1), 0, 1)]
print(f"\n4-hypercube star (1,1,2,2) around central p0: {len(plaqs_4h)} plaqs, dim={len(basis_4h)}")
for t in [0.25, 0.30, 0.35, 0.38, 0.40]:
    t_star = (1.0 - t) / (1.0 + t)
    m_low = z2_plaq_expectation_from_basis(plaqs_4h, basis_4h, p0_4h, t_star)
    # Exact upper bound on m(K) and m*(t) from self-duality:
    # m(K) <= t + ((1-t^2)/(2t)) * (1 - m_low)
    m_high_ub = t + ((1.0 - t*t) / (2.0 * t)) * (1.0 - m_low)
    m_star_ub = (m_high_ub - t) / (1.0 - t * m_high_ub)
    eff_z = t / ((1.0 + t * m_star_ub) ** 9)
    print(f"  t={t:.2f} (t*={t_star:.4f}) | m(K*)>={m_low:.5f} | m*(t)<={m_star_ub:.5f} | eff_z=t/(1+tm*)^9={eff_z:.5f} (mu<={1/eff_z:.3f})")

# --- Check 2: 2x2x2 periodic 3-torus checkerboard of 4 cubes (24 faces, 24 edges ALL degree 4) ---
# Direct Monte Carlo of I_norm = E[ prod_{p=1}^{24} (2 chi_2(U_p)) ]
# Wait: each link is a random unit quaternion u in S^3.
rng = np.random.default_rng(42)
N_mc = 200000
# 2x2x2 torus has 8 sites, 24 edges (x,y,z in {0,1}, dir in {0,1,2})
# Wait: 4 even cubes at (0,0,0), (1,1,0), (1,0,1), (0,1,1) -> 24 distinct plaquettes?
# CHECK: total plaquettes on 2x2x2 3-torus is 3 * 8 = 24!
# Every single plaquette of the 2x2x2 torus appears ONCE among the 4 even cubes! (Because each plaquette borders 1 even cube and 1 odd cube!)
# WAIT A SECOND! The product of ALL 24 plaquettes on a 2x2x2 3-torus is a SINGLE 3-torus of 24 plaquettes!
def qmul(a, b):
    # quaternion mult, shape (..., 4)
    a0, a1, a2, a3 = a[...,0], a[...,1], a[...,2], a[...,3]
    b0, b1, b2, b3 = b[...,0], b[...,1], b[...,2], b[...,3]
    return np.stack([
        a0*b0 - a1*b1 - a2*b2 - a3*b3,
        a0*b1 + a1*b0 + a2*b3 - a3*b2,
        a0*b2 - a1*b3 + a2*b0 + a3*b1,
        a0*b3 + a1*b2 - a2*b1 + a3*b0,
    ], axis=-1)

def qinv(a):
    res = -a
    res[...,0] = a[...,0]
    return res

# Sample N_mc random configurations on 2x2x2 torus
U = rng.normal(size=(N_mc, 2, 2, 2, 3, 4))
U /= np.linalg.norm(U, axis=-1, keepdims=True)
# Compute product of 2*chi_2(U_p) = 4 * Re(U_p) over all 24 plaquettes!
prod_val = np.ones(N_mc)
for x in range(2):
    for y in range(2):
        for z in range(2):
            for (d1, d2) in [(0,1), (0,2), (1,2)]:
                p1 = [x, y, z]; p1[d1] = (p1[d1] + 1) % 2
                p2 = [x, y, z]; p2[d2] = (p2[d2] + 1) % 2
                u1 = U[:, x, y, z, d1]
                u2 = U[:, p1[0], p1[1], p1[2], d2]
                u3 = qinv(U[:, p2[0], p2[1], p2[2], d1])
                u4 = qinv(U[:, x, y, z, d2])
                up = qmul(qmul(u1, u2), qmul(u3, u4))
                prod_val *= (4.0 * up[:, 0])
mean_cb = np.mean(prod_val)
se_cb = np.std(prod_val) / math.sqrt(N_mc)
print(f"\nCheck 2 (2x2x2 torus 4-cube checkerboard, F=24, ALL 24 edges deg 4):")
print(f"  MC I_norm = {mean_cb:.2f} +/- {se_cb:.2f}  (compare 4^4 = 256, 2^24 * 4^4 = {2**24 * 256})")
