# Size of the constants that the PRINTED proof of (258') would give.
# Every choice below is the most favourable one the text allows, so the true
# printed constants are worse.  Logarithms are natural.
import math

def trace(zeta, eps0, Kstar, label):
    b1 = zeta / 8.0                 # S 4196: box |t_j| <= b1 h, b1 = zeta/8
    c = b1 * b1 / 2                 # S 4200: tail exp(-b1^2 D1 a h/2), m_i <= D1^2 = J+1
    delta = eps0 / 4                # D 33717
    K = Kstar / delta               # S 4241: K > K_*/delta
    Kp = 8 * (K + 2) + 8            # S 4221: K' = 8K+8, and K+2 is used (S 4234)
    need = Kp / 2 + 4               # S 4228-4232: K'/2 - c(1+J/8)/sqrt(J+1) < -4
    J = (8 * need / c) ** 2         # leading large-J solution
    # energy cut: exp(-r E) exp(2 C2 a h N) <= 1/2 with r = u_j/8 >= 4^-J alpha h/8 (D 33565-33569, S 4232)
    # C2 >= (2K+1) alpha  =>  C3 = 2 C2 h/r >= 16 (2K+1) 4^J ;  beta_* C3 < b/2, b <= log 2
    ln_beta = math.log(math.log(2) / 2) - math.log(16 * (2 * (K + 2) + 1)) - J * math.log(4)
    ln_chi = ln_beta - math.log(Kstar)          # S 4241: chi K_* < beta_*
    ln_cprime = ln_chi - math.log(4)            # S 4245: gap >= A/4, A = chi/t
    ln_L0 = -ln_chi - math.log(delta)           # (265') at a = delta A, using only C_* >= 1
    ln_c = math.log(math.log(2) / 64) - 3 * ln_L0   # c = c2/L0^3, c2 <= log2/64
    print(label)
    print("   b1=%.4g  c in (263')<=%.3g  K>=%.0f  K'>=%.0f  J>=%.2g" % (b1, c, K, Kp, J))
    print("   ln beta_* <= %.2g   ln c' <= %.2g   ln L_0 >= %.2g   ln c <= %.2g" % (ln_beta, ln_cprime, ln_L0, ln_c))

print("eps0<1/8 and K_*=5 are D 33712-33717; zeta<1/16 is D 32306")
trace(1 / 16, 1 / 8, 5, "limits printed in D and S:")
trace(1.0, 1 / 8, 5, "if zeta could be 1:")
trace(1.0, 1.0, 5, "if also eps0 could be 1:")
print()
c2 = math.log(2) / 64
print("Counting alone (S 4213, D 32649: at most one cell per (4h)^3, at most log 2 per cell):")
print("  c <= c2 <= ln2/64 = %.4f;  one free massless scalar has Pi = %.4f = %.1f times that" % (c2, math.pi ** 2 / 90, math.pi ** 2 / 90 / c2))
