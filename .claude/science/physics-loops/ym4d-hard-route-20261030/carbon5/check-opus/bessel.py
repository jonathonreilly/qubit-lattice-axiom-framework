"""Independent rigorous upper bounds on Lemma 2L-J(1) constants (Opus check).
Exact Fractions, no intermediate rounding except the final comparison.
I_n(x) = sum_k (x/2)^(2k+n) / (k! (k+n)!).  Upper bound: 40 terms + geometric tail
with ratio rho = (x/2)^2/((M+1)(M+1+n)) for k >= M (terms decrease in ratio).
"""
from fractions import Fraction as Fr
from math import factorial, isqrt

def I_bounds(n, x, M=40):
    x = Fr(x); h = (x / 2) ** 2
    t = (x / 2) ** n / factorial(n)
    s = Fr(0)
    for k in range(M):
        s += t
        t = t * h / ((k + 1) * (k + 1 + n))
    # t is now term k = M; ratio for k >= M bounded by rho
    rho = h / ((M + 1) * (M + 1 + n))
    assert rho < Fr(1, 2)
    return s, s + t / (1 - rho)

def a_upper(R):
    R = Fr(R)
    if R == 0: return Fr(1, 4)
    l1, _ = I_bounds(1, R)
    _, u2 = I_bounds(2, R)
    return min(Fr(1, 4), u2 / (R * l1))

def exp_upper(y, M=30):
    y = Fr(y); assert 0 <= y <= 1
    s = Fr(0); t = Fr(1)
    for k in range(M):
        s += t; t = t * y / (k + 1)
    return s + t / (1 - y / (M + 1))

def sqrt_upper(q, S=10**30):
    q = Fr(q)
    r = isqrt(q.numerator * S * S // q.denominator) + 1
    v = Fr(r, S); assert v * v >= q
    return v

def bounds(beta, K=64, Ma_univ=False):
    beta = Fr(beta)
    s12 = sqrt_upper(Fr(1, 12))
    cs_m = Fr(0); cc_m = Fr(0)
    for q in range(K):
        rm = Fr(5 * q, K) * beta; rp = Fr(5 * (q + 1), K) * beta
        Rlo = max(Fr(0), rm - beta)
        aR = a_upper(Rlo)
        if Rlo == 0 or Ma_univ:
            Ma = Fr(1, 48)
        else:
            Ma = min(Fr(1, 48), (Rlo * Rlo * aR * aR + 4 * aR - 1) / (Rlo * Rlo))
        eps = Fr(1, 4) * rp * rp * beta * beta * Ma
        e2 = exp_upper(2 * eps)
        a11 = (e2 + 1) / 8 + ((e2 - 1) / 2 + ((e2 - 1) / 2) ** 2) * s12
        cs = beta * a11; cc = beta * cs * aR
        cs_m = max(cs_m, cs); cc_m = max(cc_m, cc)
    return cs_m, cc_m

if __name__ == "__main__":
    claims = {
        Fr(229, 500): (Fr(1154914661367, 10**13), Fr(163976687213, 125 * 10**11)),
        Fr(12, 25): (Fr(12121594792079, 10**14), Fr(360264221823, 25 * 10**12)),
        Fr(63, 125): (Fr(127499874001858, 10**15), Fr(15890316114890, 10**15)),
        Fr(5041, 10000): (Fr(127526146741150, 10**15), Fr(15896634384474, 10**15)),
    }
    for b, (cs_c, cc_c) in claims.items():
        cs, cc = bounds(b)
        print("beta", b, "my cs_up %.15f claimed %.15f ok=%s" % (cs, cs_c, cs <= cs_c),
              "| my cc_up %.15f claimed %.15f ok=%s" % (cc, cc_c, cc <= cc_c))
        csu, ccu = bounds(b, Ma_univ=True)
        print("     with Ma=1/48 everywhere: cs %.15f cc %.15f" % (csu, ccu))
    # abs majorant at 51/100 with Ma = 1/48, r_max = 5 beta'
    bp = Fr(51, 100)
    eps = Fr(1, 4) * (5 * bp) ** 2 * bp ** 2 * Fr(1, 48)
    e2 = exp_upper(2 * eps)
    a11 = (e2 + 1) / 8 + ((e2 - 1) / 2 + ((e2 - 1) / 2) ** 2) * sqrt_upper(Fr(1, 12))
    print("abs 51/100: cs %.15f (claimed 0.129953077407)  cc<=beta'/4*cs %.15f (claimed 0.01656901737)" % (bp * a11, bp / 4 * Fr(129953077407, 10**12)))
