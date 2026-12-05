"""Row 2209: commutator source h(P,Q) = 1 - Re tr(PQP^-1Q^-1)/2 = 2|p_v x q_v|^2.
P = face a (plane 23, based at the origin). Q = the plaquette of the complementary plane 14
based at the origin. Q contains the chain link U_1(0) and three links outside the complex;
U_4(0) lies in no other weighted plaquette, so Q's holonomy is independent of the chain, with
density f_s(Q)/c_0 if Q's own Wilson factor is switched on (used here), Haar if it is off
(then replace (1-a_1) by 1). Hence E_Q[h(P,Q)] = (1-a_1)(3-chi_1(P))/4 and
<h ; P_{b_k}> = -(1-a_1)/4 <chi_1(P_a) ; P_{b_k}>. Exact rational intervals; the spin tail
for the chi_1 insertion uses a crude factor 3 (guide level for the tail, ~1e-80).
"""
import sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from fractions import Fraction as F
from chain import I, setup, kernel, chainZ, tail_bound
for s in [F(2,5), F(4,5), F(2)]:
    NM = 16
    a, d, I1 = setup(s, NM)
    K = kernel(a, d, NM)
    plain = [d[n]*a[n] for n in range(NM+1)]
    insP = [ (d[n+1]*a[n+1] + (d[n-1]*a[n-1] if n > 0 else I(0))) * F(1,2) for n in range(NM+1)]
    # chi_1 * chi_{n/2} = chi_{(n-2)/2} + chi_{n/2} + chi_{(n+2)/2} (n>=2); n=1: chi_{1/2}+chi_{3/2}; n=0: chi_1
    def c(m): return d[m]*a[m] if m >= 0 else I(0)
    ins1 = []
    for n in range(NM+1):
        if n == 0: ins1.append(c(2))
        elif n == 1: ins1.append(c(1) + c(3))
        else: ins1.append(c(n-2) + c(n) + c(n+2))
    out = []
    for k in (1, 2, 3):
        tb = tail_bound(s, NM, k, I1) * 3  # chi_1 insertion coefficient <= 3 d_n a_{n-2}; crude factor
        w = lambda x: I(x.lo, x.hi + tb)
        Z = w(chainZ(k, plain, plain, a, d, K, NM)); Z1 = w(chainZ(k, ins1, plain, a, d, K, NM))
        Zb = w(chainZ(k, plain, insP, a, d, K, NM)); Z1b = w(chainZ(k, ins1, insP, a, d, K, NM))
        cov = Z1b/Z - Z1*Zb/(Z*Z)
        h = (I(1) - a[2]) * F(-1, 4) * cov
        out.append(h)
        print("s=%s k=%d <chi_1(P_a);P_b>=%r  <h;P_b>=%r" % (s, k, cov, h))
    print("   ratios <h;P_b2>/<h;P_b1>=%r  <h;P_b3>/<h;P_b2>=%r" % (out[1]/out[0], out[2]/out[1]))
