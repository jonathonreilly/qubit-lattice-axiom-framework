# Corollary 8.3: the size of the gap
import os,sys
base=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','new')
files={}
def load(n):
    files[n]=open(os.path.join(base,n)).read()
def rep(n,a,b,cnt=1):
    if n not in files: load(n)
    c=files[n].count(a)
    if c!=cnt:
        print('FAIL',n,'count',c,repr(a[:80])); sys.exit(1)
    files[n]=files[n].replace(a,b)
A='appB.md'
load(A)
if 'Corollary 8.3' in files[A]:
    print('already done'); sys.exit(0)
# relabel the formula of Remark 5
rep(A,"(B.8)","(B.10)",files[A].count("(B.8)"))
load('sec8.md')
rep('sec8.md',"(B.8)","(B.10)",files['sec8.md'].count("(B.8)"))

new = """**Corollary 8.3 (the size of the gap; PROVED from the same two inputs).** For every eta in (0,1) there is B_0(eta) such that for B >= B_0(eta), s as in Theorem 8 and every limit om of Corollary 8.2, the lowest point E_1 of the spectrum of H on the orthogonal complement of Om satisfies

  (1 - eta) pi/(2s) <= E_1 <= (1 + eta) pi/(2s).     (B.8)

The thin side is 2s. So as the thin side goes to 0 in physical units, the mass gap of the continuum theory is asymptotically pi divided by the thin side: the energy of one free gluon whose momentum is shifted by the twist.

*Proof. From below.* By the last part of Corollary 7.1 the flip-even gap is at least (1 - eta/2) omega_{2s} for all N and all base sides >= 2s m(eta/2). As in the proof of (c) this passes to the limit; and omega_{2s} = (pi/(2s))(1 + O(s^{-2})).

*From above: the observable.* Let u = U_0, and let Gamma(x) be the holonomy of u along the closed 1-line through x, 2s links. ga(x) = Re Gamma(x) is gauge invariant and does not depend on x_1. Let V be the vacuum with the value i on the 1-links that cross y_1 in 2s Z, and +-j on the 2-links that cross y_2 in 2s Z. For u = e^a V the product Gamma(x) contains the factor i once; conjugation by i does not change the i-component; so

  ga(x) = - sum_{0 <= k < 2s} a_1^{(i)}(x + k e_1) + O( (sum_k |a_1(x + k e_1)|)^2 ),     (B.9)

 a^{(i)} the component of a along i. Transport across y_2 in 2s Z multiplies this component by -1, because j i j^{-1} = -i. So the function om_2(x_2) = sin(pi (x_2 + 1/2)/(2s)), 0 <= x_2 < 2s, is an eigenfunction of the covariant Laplacian of the direction 2; it is the real form of the momenta k_2 = +-pi/(2s). Let q = [h, h + s) x [0, s) in the base, h an integer between c_0 and 2 ka_0 + 2, and

  F = f( kap B^{1/2} sum_{y in q} sum_{x_2} om_2(x_2) ga(x_2, y) ),   f(z) = max(-1, min(1, z)),

 with a number kap > 0 that is fixed below. F contains only 1-links with y_3 >= h, it is gauge invariant and |F| <= 1. So F is in AA_+^0.
 *Explicit law.* Let Lam, m' and the trial law be as in the proof of (d). Under it a = Y B^{-1/2}, and by (B.9) the argument of f is -kap <phi, Y> + o(1) in probability, where phi has only the component phi_1 = om_2 1_q, along i. (The signs of V^h in the directions 3, 4 play no role.) This is a Gaussian variable. On the infinite base its covariance with its translate by t in the direction 3 is a constant times

  int d^2p e^{i p_3 t} |1^_q(p)|^2 (1/2) sum_{+-} (Q(k)^{-1})_{11},   k = (0, +-pi/(2s), p_3, p_4).

 As k_1 = 0, the unit vector e_1 is orthogonal to D(k). So for W = w.1 the entry is 1/(w lap(k)). In general W(q) = w.1 + O(|q|), Q changes by O(|k|^3), and the entry is 1/(w lap(k)) + O(1/|k|). With p = P/s one finds: the correlation of the two variables at the distance t = T s is rho(T) + o(1) for s -> infinity, uniformly for T in bounded sets and over the class of (G2), where

  rho(T) = G_0(T)/G_0(0),   G_0(T) = int d^2P e^{i P_3 T} |b(P)|^2/((pi/2)^2 + |P|^2),

 b the Fourier transform of the indicator function of the unit square. For T >= 1 the P_3-integral can be done: G_0(T) is the integral over P_4 of a positive function times e^{-T E}, E = ((pi/2)^2 + P_4^2)^{1/2}. So rho(T) >= c T^{-1/2} e^{-pi T/2} for T >= 1. On Lam the integral over p is replaced by a sum with the mesh pi/(2sm'), which changes the correlation by O(e^{-m'}) + o(1) for bounded T (Poisson summation for the main part). Fix kap such that the variance is 1.
 *Conclusion.* Let K >= 2 be an integer and t the least even number >= Ks. The centres of the reflected square and of the square translated by t have the distance 2h + s + t <= (K + 2) s, for large B. For a pair of standard Gaussian variables X, X' with the correlation rho > 0, Cov(f(X), f(X')) >= rho f_1^2 with f_1 = E[X f(X)] = P(|X| < 1) > 0.68. As in the proof of (d) the passages from the trial law to the true law on Lam, and from there to <.>_N, cost o(1) + C Phi_+(2sm'), and Phi_+(2sm') <= Phi_G(2sm') + o(1) is as small as we like if m' is large, depending on K. So for B >= B_0(K) and all N, with v = [F] - om(F) Om,

  <v, e^{-tH} v> >= c K^{-1/2} e^{-pi (K+2)/2},  while  <v, e^{-tH} v> <= e^{-t E_1} |v|^2 <= e^{-t E_1}.

 Hence E_1 <= (pi/(2s)) (1 + 2/K) + (C + log K)/(K s), and this is <= (1 + eta) pi/(2s) if K is large. []
 (The proof shows (B.8) also for the flip-even gap of the lattice theories, for every N. Checks: (B.9), the eigenfunction, and the decay of the smeared correlation: rho(T) T^{1/2} e^{omega_{2s} s T} is 1.64, 1.68, 1.70, 1.71 at T = 2, 4, 8, 16 for s = 16; script `work/scripts/check_one_gluon.py`.)

*Remarks.*
1. *What this is.*"""
rep(A,"""*Remarks.*
1. *What this is.*""",new)
rep(A,"""a unique vacuum and the mass gap log(50/13)/(8s) of Corollary 8.1.""",
"""a unique vacuum and the mass gap log(50/13)/(8s) of Corollary 8.1. By Corollary 8.3 the lowest excitation has the energy (1 + o(1)) pi/(2s) for B -> infinity.""")
rep('sec0.md',"""| Corollary 8.2 | A continuum limit with a mass gap for SU(2) on R^2 x T^2_{2s} with twist, for small s: along a subsequence of cutoffs the lattice theories converge to a theory with a Hilbert space, a Hamiltonian H >= 0, a unique vacuum, no spectrum in (0, log(50/13)/(8s)), and some spectrum above |""",
"""| Corollaries 8.2, 8.3 | A continuum limit with a mass gap for SU(2) on R^2 x T^2_{2s} with twist, for small s: along a subsequence of cutoffs the lattice theories converge to a theory with a Hilbert space, a Hamiltonian H >= 0, a unique vacuum, no spectrum in (0, log(50/13)/(8s)), and some spectrum above. The gap is known up to a factor that tends to 1 as the thin side 2s goes to 0: it is (1 + o(1)) pi/(2s) |""")
rep('sec9.md',"""The continuum limit of Corollary 8.2 is a limit along a subsequence, for the blocked fields.""",
"""The continuum limit of Corollaries 8.2 and 8.3 is a limit along a subsequence, for the blocked fields.""")
for n in files:
    open(os.path.join(base,n),'w').write(files[n])
print('ok')
