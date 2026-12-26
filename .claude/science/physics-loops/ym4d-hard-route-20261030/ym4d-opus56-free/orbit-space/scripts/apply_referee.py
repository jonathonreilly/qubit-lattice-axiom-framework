import sys
p='attack.md'; s=open(p,encoding='utf-8').read()
def rep(old,new):
    global s
    if s.count(old)!=1: print("COUNT",s.count(old),old[:90]); sys.exit(1)
    s=s.replace(old,new)
def cut(a,b,new):
    global s
    i=s.index(a); j=s.index(b,i); s=s[:i]+new+s[j:]
# --- section 1
cut("## 1. What is claimed","## 2. Setting","""## 1. What is claimed

The question: does the curvature of the space of gauge fields modulo gauge transformations force the gap in four dimensions (D = 3 space dimensions)? "Curvature" means here the tensor that enters the spectrum of the
kinetic operator on gauge-invariant functions: the Bakry-Emery Ricci tensor of the orbit space B with the image of Haar measure, that is curvature plus the effect of the volume of the orbits.
Answer: a lower bound on curvature cannot do it, for this reason. With a cutoff a the curvature term is a number of order one times g0^2/a (at every field, for boxes with frozen boundary: Lemma 2). A finite mass is
infinitely small compared with that when a/g0^2 -> 0, as asymptotic freedom demands for D = 3. So in the vacuum the curvature term is cancelled by the Hessian of log(vacuum functional), averaged along the light states,
up to the relative accuracy a m/g0^2 (Theorem 1). Every argument that bounds the Hessian term by a fixed fraction of the curvature would exclude all states of finite energy (Theorems 2, 2T). Relative to the record
this happens in a box of fixed physical size in the Euclidean SU(2) theory, with an uncancelled fraction that is exponentially small in beta (Corollary 2T').
Without any assumption: no fixed fraction holds for all boxes and couplings (Theorem 3), and the pointwise criterion is false for the true lattice vacuum at a smooth point of the orbit space (Theorem 4).
What this is not: it does not decide whether the theory has a gap, and it says nothing about uses of the orbit space that do not go through a lower bound on curvature (section 9).

""")
# --- section 3
rep("## 3. The curvature of the orbit space is a cutoff-size constant","## 3. The curvature term is of cutoff size")
rep("""So the curvature term (1/2)|x|^2 + Q_U(x) of the orbit space lies between 1/2 and 1.178 times |x|^2 in D = 3, for all fields and all box sizes.
In energy units: between 1/2 and 1.178 times g0^2/(2a). It carries no information on the field and no scale except the cutoff.""",
"""So for these boxes the curvature term (1/2)|x|^2 + Q_U(x) lies between 1/2 and 1.178 times |x|^2 in D = 3, for all fields and all box sizes; in energy units between 1/2 and 1.178 times g0^2/(2a).
(This tensor contains the volume of the orbits. The Ricci tensor of B alone is (1/2)|x|^2 - sum_v (1/4)|[x,v]|^2 + 3|P_H M_x N^(-1/2)|^2, v an orthonormal basis of the vertical space. On the torus the upper bound
fails: near fields with a larger stabiliser N has small eigenvalues and Q_U is unbounded.)""")
rep("""Remark. In D = 2 the upper bound is lost: G(0) is replaced by (1/2 pi) log L. The orbit-space curvature then grows like the logarithm of the box.""",
"""Remark. In D = 2 the proof gives (1/2 pi) log L in place of G(0). For flat fields the logarithm is really there; for other fields Q_U can stay bounded (referee, numerically: constant links exp(2 T_i)).""")
# --- theorem 1
rep("""In words: along a light state the vacuum functional is, on average, log-CONVEX, and it uses up the whole curvature except the fraction lambda/k_D.""",
"""Since |Hess f|^2 >= Q_U(grad f), also 2 E[Hess log Omega(grad f,grad f)] >= (1 - lambda/k_D) E[(1/2)|grad f|^2 + Q_U(grad f)]: the comparison with the curvature term alone.
In words: along a light state the vacuum functional is, on average, log-CONVEX, and it uses up the whole curvature term except the fraction lambda/k_D.""")
# --- theorem 2
rep("**Theorem 2 (PROVED; curvature arguments prove too much in D = 3).**","**Theorem 2 (PROVED; what a uniform curvature bound would exclude).**")
cut("Where the dimension enters. In D space dimensions","## 5. Three statements","""How much is in this. (a) is an equivalence: E(Lf)^2 - cE|grad f|^2 + K E f^2 = sum over eigenvalues of (lambda^2 - c lambda + K)|f_lambda|^2. So (CI) holds if and only if no eigenvalue lies strictly between the roots; for
K >= c^2/4 it is always true and empty. With K = 0, (c) says no more than: the gap in units of g0^2/2a tends to 0. The content is the link with (b) and Lemma 2: this is the quantity that a curvature bound controls.
Where the dimension enters: only through the hypothesis a_n/g_n^2 -> 0.
  D = 3: asymptotic freedom, g0^2 ~ 1/log(1/a), so a/g0^2 -> 0 and the margin must close.
  D = 2: g0^2 = e^2 a, so a/g0^2 = 1/e^2: a fixed margin is compatible with a finite mass (the Feynman / Karabali-Nair case).
  D = 1: g0^2 = e^2 a^2: a/g0^2 -> infinity. V = 0, Omega = 1; the gap is the curvature term, there entirely the orbit-volume part (B is an interval).
  D = 4: no continuum limit of this kind is known. (My first text said "a/g0^2 -> 0 as well"; that was wrong: at fixed e^2 the lattice coupling g0^2 = e^2/a grows and the lattice theory is strongly coupled.) In the massless
  phase expected at weak coupling, lambda_1 -> 0 as L -> infinity at fixed a, and the margin closes for that reason, with the same curvature term (Lemma 2: 1/2 to 0.87).

""")
# --- theorem 3 comment
cut("What it does not say. The trial state is odd","**Theorem 4 (PROVED","""What it does not say. The trial state is odd under the centre symmetry and the boxes are tiny in physical units. The bound comes from the inertia of the zero mode: in D dimensions the same count gives 2 L^(2-D), empty for D = 2.
The centre-odd level is expected to close in D = 2 too, by tunnelling (ARGUED). So Theorem 3 must not be read as a difference between D = 2 and D = 3.

""")
# --- theorem 4
rep("""**Theorem 4 (PROVED; the pointwise criterion is false for the true vacuum).** D = 3, L >= 3 odd. Let T be the field U_(x,i) = q_i := exp(pi T_i) = -i sigma_i.
Then [T] is a smooth point""","""**Theorem 4 (PROVED; the pointwise criterion is false for the true lattice vacuum).** D = 3. L odd: let T be the field U_(x,i) = q_i := exp(pi T_i) = -i sigma_i. (Even L: see the end.)
Then [T] is a smooth point""")
cut("This is the hypothesis of the conditional gap theorem in the literature","**Theorem 5","""Even L (extension proposed by the referee, checked by me, scripts/check_even_twist.py): let T have links q_i on the slice x_i = 0 and 1 elsewhere, times a field of signs with all plaquettes -1. Then V(T) = 2|P|(1 - 1/L^2); in (iii)
multiply by -1 only the links (x,i) with x_i = 0, i != k; stabiliser and N are as before. So for every L >= 2 there is a smooth point of B where Ric_{B,mu} has an eigenvalue <= 6 G_L - (8/g0^4)(1 - 2/L^2) (even L), G_L < 0.41.
What it refutes: the lattice form of the assumption "Bakry-Emery tensor of the vacuum >= c > 0 on the whole orbit space" at weak coupling. The conditional theorem in the literature (Mondal 2301.06996) makes this assumption
after its own regulator is removed; T has no counterpart among smooth continuum fields, so his assumption is not literally refuted. The effect is not special to D = 3: for D = 2 the field (q_1,q_2) gives the average eigenvalue
<= (8/3)(2G_pa + G_aa) - 1/2 - 16/(3 g0^4), G_pa, G_aa the two-dimensional analogues of G_L with one or two half-integer momenta (they grow like log L).

""")
# --- theorem 5
rep("**Theorem 5 (PROVED; smooth fields never see the cancellation).**","**Theorem 5 (PROVED; on the circle of flat fields the Hessian averages to zero).**")
cut("So on average over this circle of flat fields","**Proposition 6","""So no vacuum functional can cancel the curvature term on average over this circle, in any dimension, with or without a gap, while by Theorem 1 it is cancelled on average along the light states: an average over flat fields
says nothing about the light states. (My first heading, "smooth fields never see the cancellation", was wrong pointwise: the referee finds, numerically, a negative integrand at holonomy angle pi for the vacuum of the one-site
D = 2 model at g0^2 <= 1.5. Also, these fields are reducible, so Ric_{B,mu} itself is not defined on the circle. For U(1) the term (1/2)|c'|^2 is absent.)

""")
# --- proposition 6
rep("""Riemannian (or metric) spaces in an isometry-invariant way and scales with a non-zero power of the metric (infimum of the Ricci tensor, spectral gap of the Laplacian, inverse
squared diameter, Cheeger constant, ...) is therefore 0 or infinity on it.""","""Riemannian (or metric) spaces in an isometry-invariant way and scales with a non-zero power of the metric (inverse squared diameter, bounds on the sectional curvature) is therefore 0 or
infinity on it. (Ricci tensor, Laplacian and Cheeger constant need a regulator or a measure in infinite dimensions; for them this is only a formal statement.)""")
# --- 2T
rep("""Hence Theorem 2 (b), (c) hold for the Euclidean theory with log Omega replaced by log Psi_sig: a margin 1 - theta implies 1 - theta <= 2aE/(k_D g0^2).""",
"""With a defect: if the left side is >= c int |grad h|^2 dnu_sig - K int h^2 dnu_sig for all sig and h, then lambda (c - lambda) <= K for lambda := 2aE/g0^2.
Hence Theorem 2 holds for the Euclidean theory with log Omega replaced by log Psi_sig: a margin 1 - theta implies 1 - theta <= 2aE/(k_D g0^2).""")
rep("""Under the hypothesis F' <= -2cF, so exp(-2aE) <= exp(-2c tau). QED""","""Under the hypothesis F' <= -2cF, so exp(-2aE) <= exp(-2c tau).
Defect (argument of the referee, checked by me): G(sig) = int f_sig^2 dnu_sig has G' = -2F, and F' <= -2cF + 2KG. So R = F/G satisfies R' <= 2(R^2 - cR + K). R(0) = R(tau), because F and G both change by exp(-2aE), and the mean of R over
[0,tau] is -(1/2 tau) log(G(tau)/G(0)) = aE/tau = lambda. So R takes the value lambda. If lambda^2 - c lambda + K < 0, R would decrease strictly at each passage through lambda, impossible with equal end values. QED""")
# --- table
rep("""| SU(2), D = 1 | all of it | V = 0, Omega = 1, identity (1) with zero left side: gap = curvature effect. The refutation does not touch it (a/g0^2 -> infinity) |""",
"""| SU(2), D = 1 | only the orbit-volume part (B is an interval) | V = 0, Omega = 1, identity (1) with zero left side: the gap is the curvature term. The refutation does not touch it (a/g0^2 -> infinity) |""")
rep("| SU(2), D = 2 | (1/2) + Q, Q up to log L |","| SU(2), D = 2 | (1/2) + Q, Q up to log L at flat fields |")
rep("""curvature as in D = 3, so curvature cannot be what decides; a^2/e^2 -> 0 closes the margin |""","""curvature term as in D = 3, so it cannot be what decides. If the weak-coupling phase is massless, lambda_1 -> 0 as L -> infinity at fixed a, and the margin closes there |""")
rep("Third: Lemma 2(b) is for boxes whose gauge transformations are 1 on the boundary. On the torus the upper bound fails near reducible fields (stabiliser larger than +-1), where N has small eigenvalues.",
"Third: Lemma 2(b) is for boxes whose gauge transformations are 1 on the boundary; Theorems 1 to 4 live on the torus, where only the lower bound 2(a) holds. The no-go uses only the lower bound.")
rep("Fourth: Theorem 4 is about one field, not about typical fields.","Fourth: Theorem 4 is about one field at the cutoff scale, not about typical or smooth fields.")
s+="""- [A16] Referee report received (one fresh referee, bare text of sections 2 to 6; scripts in referee-work/). Verdict: no error in the main line of any proof; Lemma 1, Theorems 2 to 5 and Proposition 6 hold, Lemma 2(a) and
  Theorem 1 need L >= 2 (already found, A14), Theorem 2T lacked a proof for the version with a defect. All objections accepted. Changes: defect proof added (referee's argument, checked); headings of section 3, Theorem 2
  and Theorem 5 corrected; the remark on D = 4 was wrong and is replaced; "curvature" now says that the orbit volume is included; Theorem 4 extended to even L (referee's field, checked by me) and its relation to
  the literature stated more carefully; comment on tunnelling in Theorem 3 weakened; the examples in Proposition 6 restricted. The objection that the finite levels were cited for the wrong action had been met by Corollary 2T'
  (written after the referee's copy was made, so NOT refereed).
"""
open(p,'w',encoding='utf-8').write(s)
print("ok",len(s))
