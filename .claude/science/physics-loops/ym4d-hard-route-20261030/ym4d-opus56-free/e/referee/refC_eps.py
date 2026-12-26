#!/usr/bin/env python3
"""refC: how small is eps_L from the proof?  Only lower bounds for the constants of the proof are used,
so the printed number is a LOWER bound for log(1/eps_L) of the proof as written (not of the best possible eps_L)."""
import math
b_slit = 1/16.
def c_kappa(B):   # kappa = value * eta
    w1 = (2/math.pi)*math.atan(b_slit/(2*B)); w2 = 1/(math.log(B)+1+math.log(1/b_slit)); w3 = 2*math.log(2)/(2.8008*B)
    return w1*w2*w3
for L in (5, 6, 8):
    # Lemma 6: the bound for ||H'F xi|| contains 2*N'(2) <= 2*2*3^L ; K = max(1, 2 C_L)
    K = 2*(2*2*3**L)
    # Lemma 2: b = ||(d_t -+ d_i) h||_1 >= 2/(width along the null line) = 2/(1/16) for h>=0 of integral 1 in |t|+|x|<1/16
    b = 2/(1/16.); Ca = 27*3*4*b
    X = 64*Ca/(4*math.pi)*K       # (Ca K/(4 pi X))^(1/2) <= 1/8
    B = 8*(X+1); eta = 1/(128.*K)
    logM = 5/(c_kappa(B)*eta)
    print("L=%d: K>=%d, X>=%.3g, log M >= %.3g  => log(1/eps_L) of the proof is at least about %.1g" % (L, K, X, logM, logM))
