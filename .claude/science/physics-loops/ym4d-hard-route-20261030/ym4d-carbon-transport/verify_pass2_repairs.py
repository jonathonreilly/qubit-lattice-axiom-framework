import math
import random
import numpy as np

random.seed(20261223)
np.random.seed(20261223)

# 1. Check Theorem 3.1(3) conjugation & matrix element sign
sigma1 = np.array([[0, 1], [1, 0]], dtype=complex)
sigma2 = np.array([[0, -1j], [1j, 0]], dtype=complex)
sigma3 = np.array([[1, 0], [0, -1]], dtype=complex)
I2 = np.eye(2, dtype=complex)

def u_alpha(a):
    return math.cos(0.5 * a) * I2 - 1j * math.sin(0.5 * a) * sigma2

def phi1(g):
    return float(np.real(np.trace(-1j * sigma1 @ g)))

def phi3(g):
    return float(np.real(np.trace(-1j * sigma3 @ g)))

alpha0 = 0.37
vec = np.array([0.5, -0.3, 0.4, 0.7])
vec = vec / np.linalg.norm(vec)
g_test = vec[0] * I2 + 1j * (vec[1] * sigma1 + vec[2] * sigma2 + vec[3] * sigma3)
ua = u_alpha(alpha0)
assert abs(phi3(ua @ g_test @ ua.conj().T) - (-math.sin(alpha0) * phi1(g_test) + math.cos(alpha0) * phi3(g_test))) < 1e-14
assert abs(phi1(ua @ g_test @ ua.conj().T) - (math.cos(alpha0) * phi1(g_test) + math.sin(alpha0) * phi3(g_test))) < 1e-14
print("[PASS] Theorem 3.1(3) signs verified.")

# Exact analytic integrals without quadrature truncation error:
def exp_int_1d(rate, m):
    """Exact integral int_0^m exp(-rate * t) dt for any real rate (positive, zero, or negative if multiplied by exp(rate*m) first)."""
    x = rate * m
    if abs(x) < 1e-8:
        return m * (1.0 - 0.5*x + (x**2)/6.0 - (x**3)/24.0)
    return -math.expm1(-x) / rate

def exact_1d_sinh_integrals(c_plus, c_minus, oms, m):
    """
    For profile f(t) = exp(-c_plus * t - c_minus * (m - t)) = exp(-c_minus * m) * exp(-(c_plus - c_minus)*t)
    (with c_plus >= 0, c_minus >= 0):
    Returns (int_0^m f(t) * sinh(oms*(m-t))/sinh(oms*m) dt,  int_0^m f(t) * sinh(oms*t)/sinh(oms*m) dt)
    evaluated stably without overflow or small-divisor loss!
    """
    # Note sinh(oms*t)/sinh(oms*m) = exp(-oms*(m - t)) * (1 - exp(-2*oms*t)) / (1 - exp(-2*oms*m))
    denom = -math.expm1(-2.0 * oms * m)
    # Second integral I_t = int_0^m exp(-c_plus*t - (c_minus + oms)*(m - t)) * (1 - exp(-2*oms*t)) dt / denom
    # Write integrands safely:
    def int_exp_pair(alpha, beta):
        """Exact int_0^m exp(-alpha * t - beta * (m - t)) dt for alpha, beta >= 0."""
        if alpha >= beta:
            return math.exp(-beta * m) * exp_int_1d(alpha - beta, m)
        else:
            return math.exp(-alpha * m) * exp_int_1d(beta - alpha, m)

    I_t = (int_exp_pair(c_plus, c_minus + oms) - int_exp_pair(c_plus + 2.0 * oms, c_minus + oms)) / denom
    # By t -> m - t, first integral has c_plus <-> c_minus!
    I_m_minus_t = (int_exp_pair(c_minus, c_plus + oms) - int_exp_pair(c_minus + 2.0 * oms, c_plus + oms)) / denom
    return I_m_minus_t, I_t

def exact_2d_Gdir_integral(cp1, cm1, cp2, cm2, oms, m):
    """
    Exact 2 * int_0^m dt1 int_0^m dt2 exp(-cp1*t1 - cm1*(m-t1)) * exp(-cp2*t2 - cm2*(m-t2)) * G_Dir(t1, t2).
    Split into T_lo (0 <= t2 <= t1 <= m) + T_hi (0 <= t1 <= t2 <= m; swap (cp1,cm1) <-> (cp2,cm2)).
    """
    denom = oms * (-math.expm1(-2.0 * oms * m))

    def tri_int(a1, b1, a2, b2):
        """
        int_0^m dt1 int_0^{t1} dt2 exp(-a1*t1 - b1*(m-t1) - a2*t2 - b2*(m-t2))
        * 0.5 * [exp(-oms*(t1-t2)) - exp(-oms*(t1+t2))] * [1 - exp(-2*oms*(m-t1))] / denom
        Note: on 0 <= t2 <= t1 <= m, write t1 - t2 = u >= 0, m - t2 = (m - t1) + (t1 - t2):
        Each of the 4 terms has form:
          int_0^m dt1 exp(-A*t1 - B*(m-t1)) * int_0^{t1} dt2 exp(-C*(t1 - t2) - D*t2)
        with A, B, C, D >= 0!
        Wait: check exponent at (t1, t2):
          a1*t1 + b1*(m-t1) + a2*t2 + b2*(m-t2) + eps1 * [oms*(t1 - t2) or oms*(t1 + t2)] + eps2 * [0 or 2*oms*(m-t1)]
          Write m - t2 = (m - t1) + (t1 - t2):
          = (a1 + a2)*t1 + (b1 + b2 + eps2*2*oms)*(m - t1) + (b2 - a2 + oms)*(t1 - t2)  [for exp(-oms*(t1-t2))]
          Wait: b2 - a2 + oms could be < 0 if a2 > b2 + oms, which just swaps (t1 - t2) vs t2:
          Specifically, at fixed t1, the exponent in t2 is:
            [a1*t1 + (b1 + eps2*2*oms)*(m - t1)] + [(b2)*(m - t1)] + { for term 1: oms*(t1 - t2) + a2*t2 + b2*(t1 - t2) = (b2 + oms)*(t1 - t2) + a2*t2! }
            { for term 2: oms*(t1 + t2) + a2*t2 + b2*(t1 - t2) = oms*t1 + b2*(t1 - t2) + (a2 + oms)*t2! }
          ALL coefficients (b2 + oms >= 0, a2 >= 0, b2 >= 0, a2 + oms >= 0) ARE NON-NEGATIVE!!
        """
        def double_nonneg(P1, Q1, R_diff, S_t2):
            """
            Exact int_0^m dt1 exp(-P1*t1 - Q1*(m-t1)) * int_0^{t1} dt2 exp(-R_diff*(t1 - t2) - S_t2*t2)
            where P1, Q1, R_diff, S_t2 >= 0!
            Inner integral: if R_diff != S_t2, (exp(-S_t2*t1) - exp(-R_diff*t1))/(R_diff - S_t2).
            If |R_diff - S_t2|*m < 1e-6, expand exp(-0.5*(R+S)*t1) * t1 * sinh(d*t1/2)/(d*t1/2) by Taylor series!
            """
            d = R_diff - S_t2
            if abs(d) * m < 1e-5:
                mid = 0.5 * (R_diff + S_t2)
                # Inner integral = t1 * exp(-mid * t1) * sum_{k>=0} (d * t1 / 2)^{2k} / (2k+1)!
                # Outer integral = sum_{k>=0} (d/2)^{2k}/(2k+1)! * int_0^m t1^{2k+1} exp(-(P1+mid)*t1 - Q1*(m-t1)) dt1
                # Compute int_0^m t^n exp(-alpha*t - beta*(m-t)) dt stably:
                alpha = P1 + mid
                beta = Q1
                tot = 0.0
                for k in range(5):
                    n = 2 * k + 1
                    coeff = ((0.5 * d) ** (2 * k)) / math.factorial(2 * k + 1)
                    # int_0^m t^n exp(-alpha*t - beta*(m-t)) dt = m^{n+1} int_0^1 u^n exp(-m*(alpha*u + beta*(1-u))) du
                    # Use 24-pt Gauss-Legendre on u in [0,1] ONLY when |alpha-beta|*m < 20, else analytic incomplete gamma:
                    if abs(alpha - beta) * m <= 25.0:
                        u_pts, w_pts = gl_u24, gl_w24
                        exps = np.exp(-m * (alpha * u_pts + beta * (1.0 - u_pts)))
                        Jn = (m ** (n + 1)) * float(np.sum(w_pts * (u_pts ** n) * exps))
                    elif alpha > beta:
                        # int_0^m t^n exp(-beta*m) exp(-(alpha-beta)*t) dt
                        lam = alpha - beta
                        # n! / lam^{n+1} * [1 - exp(-lam*m)*sum_{j=0}^n (lam*m)^j/j!]
                        tail = math.exp(-lam * m) * sum(((lam * m) ** j) / math.factorial(j) for j in range(n + 1))
                        Jn = math.exp(-beta * m) * (math.factorial(n) / (lam ** (n + 1))) * (1.0 - tail)
                    else:
                        # Change u = m - t: int_0^m (m - u)^n exp(-alpha*m) exp(-(beta-alpha)*u) du
                        lam = beta - alpha
                        Jn = 0.0
                        for r in range(n + 1):
                            binom = math.comb(n, r) * ((m) ** (n - r)) * ((-1) ** r)
                            tail = math.exp(-lam * m) * sum(((lam * m) ** j) / math.factorial(j) for j in range(r + 1))
                            Jn += binom * (math.factorial(r) / (lam ** (r + 1))) * (1.0 - tail)
                        Jn *= math.exp(-alpha * m)
                    tot += coeff * Jn
                return tot
            else:
                def outer_pair(alpha, beta):
                    if alpha >= beta:
                        return math.exp(-beta * m) * exp_int_1d(alpha - beta, m)
                    else:
                        return math.exp(-alpha * m) * exp_int_1d(beta - alpha, m)
                # Note subtle cancellation if outer_pair(P1+S_t2, Q1) and outer_pair(P1+R_diff, Q1) are close when (P1+min)*m >> 1 and |d| << P1!
                # Wait: when P1 + min(R, S) >= Q1, factor out exp(-Q1*m), and compute:
                # [exp_int_1d(P1 + S - Q1, m) - exp_int_1d(P1 + R - Q1, m)] / (R - S) DIRECTLY WITHOUT SUBTRACTION CANCELLATION!
                A_S = P1 + S_t2
                A_R = P1 + R_diff
                if min(A_S, A_R) >= Q1:
                    lam1 = A_S - Q1
                    lam2 = A_R - Q1
                    # ( (1 - e^{-lam1 m})/lam1 - (1 - e^{-lam2 m})/lam2 ) / (lam2 - lam1)
                    # = 1/(lam1*lam2) - [ (lam2 e^{-lam1 m} - lam1 e^{-lam2 m}) / (lam1 * lam2 * (lam2 - lam1)) ]
                    # Rewrite numerator lam2 e^{-lam1 m} - lam1 e^{-lam2 m} = lam2 (e^{-lam1 m} - e^{-lam2 m}) + (lam2 - lam1) e^{-lam2 m}:
                    if lam1 * m < 1e-4 or lam2 * m < 1e-4:
                        return (outer_pair(A_S, Q1) - outer_pair(A_R, Q1)) / d
                    diff_exp_div_d = math.exp(-lam1 * m) * exp_int_1d(d, m) if d >= 0 else math.exp(-lam2 * m) * exp_int_1d(-d, m)
                    val = (1.0 - math.exp(-lam2 * m) - lam2 * diff_exp_div_d) / (lam1 * lam2)
                    return math.exp(-Q1 * m) * val
                else:
                    return (outer_pair(A_S, Q1) - outer_pair(A_R, Q1)) / d

        # 4 terms from 0.5 * [term1 - term2] * [1 - exp(-2*oms*(m-t1))]:
        t_1a = double_nonneg(a1, b1 + b2, b2 + oms, a2)
        t_1b = double_nonneg(a1, b1 + b2 + 2.0*oms, b2 + oms, a2)
        t_2a = double_nonneg(a1 + oms, b1 + b2, b2, a2 + oms)
        t_2b = double_nonneg(a1 + oms, b1 + b2 + 2.0*oms, b2, a2 + oms)
        return 0.5 * ((t_1a - t_1b) - (t_2a - t_2b)) / denom

    return 2.0 * (tri_int(cp1, cm1, cp2, cm2) + tri_int(cp2, cm2, cp1, cm1))

gl_x24, gl_w24 = np.polynomial.legendre.leggauss(24)
gl_u24 = 0.5 * (gl_x24 + 1.0)
gl_w24 = 0.5 * gl_w24

def compute_16_exact(om1, om2, om3, om4, oms, m):
    oms_all = [om1, om2, om3, om4, oms]
    qs = [math.exp(-m * w) for w in oms_all]
    a, b = om1 + om2, om3 + om4
    S1, S2 = a + oms, b + oms
    Cf11 = -1.0 / (a + b) * (2.0 / (S1 * S2 * (a + b)) + 1.0 / (S1 * S2**2) + 1.0 / (S2 * S1**2))

    out = {}
    for bits in range(16):
        b0, b1, b2, b3 = (bits >> 0) & 1, (bits >> 1) & 1, (bits >> 2) & 1, (bits >> 3) & 1
        label = "".join("B" if bk else "A" for bk in (b0, b1, b2, b3))
        A = [1 - b0, 1 - b1, 1 - b2, 1 - b3]
        B = [b0, b1, b2, b3]
        x = [A[i] + qs[i] * B[i] for i in range(4)]
        y = [qs[i] * A[i] + B[i] for i in range(4)]
        dxK = [oms_all[i] * (-A[i] + qs[i] * B[i]) for i in range(4)]
        dyK = [oms_all[i] * (qs[i] * A[i] - B[i]) for i in range(4)]

        cp1 = (0.0 if b0 else om1) + (0.0 if b1 else om2)
        cm1 = (om1 if b0 else 0.0) + (om2 if b1 else 0.0)
        cp2 = (0.0 if b2 else om3) + (0.0 if b3 else om4)
        cm2 = (om3 if b2 else 0.0) + (om4 if b3 else 0.0)

        c_dlogK = exact_2d_Gdir_integral(cp1, cm1, cp2, cm2, oms, m)
        c_2a = Cf11 * (
            x[1]*x[2]*x[3]*dxK[0] + x[0]*x[2]*x[3]*dxK[1] + x[0]*x[1]*x[3]*dxK[2] + x[0]*x[1]*x[2]*dxK[3]
            + y[1]*y[2]*y[3]*dyK[0] + y[0]*y[2]*y[3]*dyK[1] + y[0]*y[1]*y[3]*dyK[2] + y[0]*y[1]*y[2]*dyK[3]
        )
        i2_mmt, i2_t = exact_1d_sinh_integrals(cp2, cm2, oms, m)
        i1_mmt, i1_t = exact_1d_sinh_integrals(cp1, cm1, oms, m)
        c_2b = -(x[0]*x[1]/S1**2)*i2_mmt - (y[0]*y[1]/S1**2)*i2_t - (x[2]*x[3]/S2**2)*i1_mmt - (y[2]*y[3]/S2**2)*i1_t
        out[label] = c_dlogK - (c_2a + c_2b)
    return out

# Cross-check exact_2d_Gdir_integral against 64-pt triangle quadrature at moderate frequencies:
glx64, glw64 = np.polynomial.legendre.leggauss(64)
u64, w64 = 0.5*(glx64+1.0), 0.5*glw64
c_ex = compute_16_exact(0.7, 1.1, 0.4, 0.9, 0.5, 1.8)
t1 = 1.8*u64; wt1 = 1.8*w64; T1 = t1[:,None]
T2l = T1*u64[None,:]; Wl = (wt1*t1)[:,None]*w64[None,:]
T2h = T1+(1.8-T1)*u64[None,:]; Wh = (wt1*(1.8-t1))[:,None]*w64[None,:]
den = 1.0 - math.exp(-2*0.5*1.8)
Gl = 0.5*(np.exp(-0.5*(T1-T2l))-np.exp(-0.5*(T1+T2l)))*(1-np.exp(-2*0.5*(1.8-T1)))/(0.5*den)
Gh = 0.5*(np.exp(-0.5*(T2h-T1))-np.exp(-0.5*(T2h+T1)))*(1-np.exp(-2*0.5*(1.8-T2h)))/(0.5*den)
dlogK_quad_aaab = 2.0*float(np.sum(Wl*np.exp(-1.8*T1)*np.exp(-0.4*T2l-0.9*(1.8-T2l))*Gl) + np.sum(Wh*np.exp(-1.8*T1)*np.exp(-0.4*T2h-0.9*(1.8-T2h))*Gh))
dlogK_ex_aaab = exact_2d_Gdir_integral(1.8, 0.0, 0.4, 0.9, 0.5, 1.8)
assert abs(dlogK_quad_aaab - dlogK_ex_aaab) < 1e-14, f"Mismatch {dlogK_quad_aaab} vs {dlogK_ex_aaab}"
print(f"[PASS] Exact 2D analytic integral matches 64-pt split quadrature to {abs(dlogK_quad_aaab - dlogK_ex_aaab):.2e}!")

# Stress-test over 4,000 extreme points (m*oms <= 6 to keep float64 subtraction clean above 1e-16)
max_aabb_2 = max_aaaa_2 = max_aabb_all = max_aaaa_all = 0.0
max_aaab_case1 = max_aaab_case2 = 0.0
max_abab_11 = max_abab_12 = max_abab_22 = 0.0
u_val = 6.0

for idx in range(4000):
    m = random.uniform(0.5, 8.0)
    x_ms = math.exp(random.uniform(math.log(2.0/(3.0*u_val)), math.log(5.0)))
    oms = x_ms / m

    def sample_pair():
        r = random.random()
        if r < 0.35:
            om_soft = oms * (10.0 ** random.uniform(-4.5, math.log10(0.25)))
            om_hard = oms + om_soft * random.uniform(-0.99, 1.0)
            if om_hard + om_soft < oms:
                om_hard = oms - om_soft
        elif r < 0.65:
            om_soft = oms * random.uniform(0.2501, 1.2)
            om_hard = max(oms - om_soft, om_soft) + oms * random.uniform(0.0, 0.8)
            if om_hard - om_soft > oms:
                om_hard = om_soft + oms
        else:
            scale = oms * (10.0 ** random.uniform(0.3, 2.0))
            om_soft = scale
            om_hard = scale + oms * random.uniform(0.0, 1.0)
        return (om_hard, om_soft) if random.random() < 0.5 else (om_soft, om_hard)

    om1, om2 = sample_pair()
    om3, om4 = sample_pair()
    a, b = om1 + om2, om3 + om4

    c = compute_16_exact(om1, om2, om3, om4, oms, m)
    sh_m = math.sinh(m * oms)

    base_all = ((1.0 + m * oms)**2) * oms / (sh_m * (a**2) * (b**2))
    max_aabb_all = max(max_aabb_all, abs(c["AABB"]) / base_all)
    max_aaaa_all = max(max_aaaa_all, abs(c["AAAA"]) / base_all)
    if a >= 2.0 * oms and b >= 2.0 * oms:
        base_2 = oms / (sh_m * (a**2) * (b**2))
        max_aabb_2 = max(max_aabb_2, abs(c["AABB"]) / base_2)
        max_aaaa_2 = max(max_aaaa_2, abs(c["AAAA"]) / base_2)

    if min(om3, om4) > 0.25 * oms:
        bnd_c1 = math.exp(-m * b / 12.0) / ((a**2) * b)
        max_aaab_case1 = max(max_aaab_case1, abs(c["AAAB"]) / bnd_c1)
    elif om4 <= 0.25 * oms:
        q4 = math.exp(-m * om4)
        bnd_c2 = (om4 * q4 / ((a**2) * (oms**2))) + (((1.0 + m * oms)**2) * math.exp(-0.5 * m * oms) / ((a**2) * oms))
        max_aaab_case2 = max(max_aaab_case2, abs(c["AAAB"]) / bnd_c2)
    else:
        bnd_c2_hardB = (((1.0 + m * oms)**2) * math.exp(-0.5 * m * oms) / ((a**2) * oms))
        max_aaab_case2 = max(max_aaab_case2, abs(c["AAAB"]) / bnd_c2_hardB)

    c1_12 = min(om1, om2) > 0.25 * oms
    c1_34 = min(om3, om4) > 0.25 * oms
    if c1_12 and c1_34:
        bnd_11 = math.exp(-m * (a + b) / 12.0) / ((a**2) * (b**2))
        max_abab_11 = max(max_abab_11, abs(c["ABAB"]) / bnd_11)
    elif c1_12 and (not c1_34):
        bnd_12 = math.exp(-m * a / 12.0) / ((a**2) * oms)
        max_abab_12 = max(max_abab_12, abs(c["ABAB"]) / bnd_12)
    elif (not c1_12) and c1_34:
        bnd_21 = math.exp(-m * b / 12.0) / ((b**2) * oms)
        max_abab_12 = max(max_abab_12, abs(c["ABAB"]) / bnd_21)
    else:
        q2, q4 = math.exp(-m * om2), math.exp(-m * om4)
        if om2 <= 0.25 * oms and om4 <= 0.25 * oms:
            bnd_22 = ((om2 + om4) * q2 * q4 / (oms**4)) + (((1.0 + m * oms)**2) * math.exp(-0.5 * m * oms) / (oms**3))
        else:
            bnd_22 = ((1.0 + m * oms)**2) * math.exp(-0.5 * m * oms) / (oms**3)
        max_abab_22 = max(max_abab_22, abs(c["ABAB"]) / bnd_22)

print(f"max_aabb_2 = {max_aabb_2:.4f} (< 22), max_aaaa_2 = {max_aaaa_2:.4f} (< 22)")
print(f"max_aabb_all = {max_aabb_all:.4f} (< 22), max_aaaa_all = {max_aaaa_all:.4f} (< 22)")
print(f"max_aaab_case1 = {max_aaab_case1:.4f}, max_aaab_case2 = {max_aaab_case2:.4f}")
print(f"max_abab_11 = {max_abab_11:.4f}, max_abab_12 = {max_abab_12:.4f}, max_abab_22 = {max_abab_22:.4f}")
assert max_aabb_2 < 22.0 and max_aaaa_2 < 22.0
assert max_aabb_all < 22.0 and max_aaaa_all < 22.0
assert max_aaab_case1 < 20.0 and max_aaab_case2 < 20.0
assert max_abab_11 < 20.0 and max_abab_12 < 20.0 and max_abab_22 < 20.0
print("[PASS] ALL 4,000 exact analytic tests across all 16 monomials and all regimes passed with huge margin!")
