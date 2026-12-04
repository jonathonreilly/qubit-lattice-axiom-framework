# ym4d-crux-fable/w2_sign.py (row 2127).  Run: python3 -I w2_sign.py
# Sign of the even-site plaquette weight W2(a,b) = sum_k b_k chi_k(a) chi_k(b) at a = 1, b = -1:
# W2(1,-1) = sum_k (-1)^k (k+1)^3 r_k,  r_0 = 1, r_k = prod_{i=1..k} R_i, R_i = I_{i+1}/I_i.
from fractions import Fraction as Fr
def R_brackets(b, K=40):
    lo, hi = Fr(0), b/(2*K+2); out = {}
    for i in range(K-1, 0, -1):
        lo, hi = b/(2*i+2 + b*hi), b/(2*i+2 + b*lo)
        out[i] = (lo, hi)
    return out
def w2(b, N=24):
    R = R_brackets(b)
    rlo, rhi = Fr(1), Fr(1); slo = shi = Fr(1)
    for k in range(1, N+1):
        rlo *= R[k][0]; rhi *= R[k][1]
        t_lo, t_hi = (k+1)**3*rlo, (k+1)**3*rhi
        if k % 2: slo -= t_hi; shi -= t_lo
        else:     slo += t_lo; shi += t_hi
    # tail: for k > N the terms (k+1)^3 r_k decrease by a factor < 1/2 (R_k < b/(2k+2), ((k+2)/(k+1))^3 < 2)
    tail = (N+2)**3 * rhi * b/(2*N+4) * 2
    return slo - tail, shi + tail
for b in (Fr(7,10), Fr(4,5), Fr(1)):
    lo, hi = w2(b)
    print('beta = %s: W2(1,-1) in [%.9f, %.9f]  ->  %s' % (b, lo, hi, 'negative' if hi < 0 else ('positive' if lo > 0 else 'undecided')))
