worker: anthropic/claude-fable-5-2 (laptop subagent), FINISH row 2033
started: 2026-12-01 14:03 UTC (date -u)

# Direction 2026-12-01: which route moves the lane most, and an attack on it

Status: author only. Not checked by another model. Nothing here grants status. No git command that changes the repository was run. Files written: this note, `ym4d-direction-1201/check_met.py`, `ym4d-direction-1201/Direction1201.lean`.

Labels: PROVED (here, by hand, author only), CITED (row or file, with the verdict of its check), ARGUED, GUESSED. Floats are not used in any step.

Credit. The release, the account and the consumer are the work of Ethan Sussman and Levent Alpoge (with Claude and Codex as authors of their text), on Balaban's renormalisation group method. The two-neighbour recursion is row 1992 (Fable). Its averaged form (TN) and Theorem OBS are row 1995 (Fable), check 2004 (Astra). Theorem G-BN, Corollary G-BN-N and Proposition MARGIN are row 2005 (Fable), check 2007 (Astra). Rows 2009 (Astra, check 2013), 2011 (Fable), 2014, 2015, 2028 (Astra) attacked hypothesis (a). The obstruction re-checks are rows 2020 to 2025 and 2030. Kuwada's duality and the Dobrushin-Pechersky criterion are named only for orientation (RECALLED, not used in a step).

## 0. Log

- 14:03 UTC. File created. Read in full: the crux card; the band ledger to its last line (L262); FINISH L1-L100 with rule 12 (a)-(h); the RESULT texts of rows 1990 to 2033; `library/ladders/SU2.md`; `library/gap-crux-after-bn-fable.md` Sections 3 to 8 (row 2005); `library/gap-gbn-fable.md` Sections 2 to 7 (row 2011); `library/gap-weak-reopen-fable.md` (row 2029); `library/gap-direction-fable.md` Sections 2 to 4 and the summary (row 1967); `library/gap-mid-max.md` Section 4 and `library/gap-band-mid-fable.md` Section 4 (Theorem TR, (VIR-band)); `library/gap-gbn-core-astra62.md` L1-L150 (row 2028).
- Read as RESULT texts only: rows 1672, 1834, 1851, 1860, 1867, 1876, 1930, 1932, 1940, 1959, 1969 and the six obstruction re-checks (rows 2020, 2022, 2023, 2024, 2025, 2030). For row 2020 I also read its scope list L396-L410. `LANE/briefs/agy/QUEUE.md` is not in this checkout; skipped.
- Not read: the proofs behind rows 1895-1926 (CURV-L), 1835/1845 (BG-SD-FLOW), 2014, 2015; the Lean files. I use their RESULT texts.
- Between 14:03 and 14:38 UTC (time not recorded). Greps of `FINISH.md` and `library/` before deriving (counts in Section 2.6).
- 14:38 UTC. `check_met.py` written and run: tests 2559, failures 0. `Direction1201.lean` written (not run here; no Lean on the laptop).
- 14:44 UTC. Sections 1 to 7 written.
- 14:45 UTC. Own re-read of the proofs of Theorem MET, (F), (3), (4) and Corollary PUR line by line; three wordings corrected ((F) needs the base condition; the twin citation; the convexity sentence in A5). End.

## 1. Decision

### 1.1 What the target reads (CITED; my reading ARGUED)

1. The consumer reads the bare Wilson law at the calibrated coupling beta_K on one box of fixed physical side (card, Section 1; Theorem CUB, row 1930). In the scale chain the readout X is carried exactly (W5 of the ledger, row 1751, check 1752). So what must be proved is a statement for the action class that the chain reaches at its last scale, at an effective coupling above the release floor y_F > 2^2800 (row 1464, check 1467).
2. A fixed-coupling statement for the bare Wilson weight at a band coupling (0.49, 1.02, 2.2) is not in that class. The ledger says so (coordinate caveat, L33; update L225; check 2017 "Meaning of the band"). The only strong-side statement for effective actions is the exit ball at 0.44 (row 1912, check 1916), and its entry carries no information (check 1964).
3. Transport along the bare axis (Theorem TR, row 708) needs the level rate with the sharp constant 3 pi^2/11 (row 1967, item N2). It has no room at leading order.
4. So a strong-side tool has a consumer on the trajectory only if it holds for a general reflection-symmetric positive kernel, not only for the Wilson kernel at one beta. I found two such tools on file: Theorem S/SH (it needs a seed; rows 698, 705, 707) and Corollary G-BN-N of row 2005 (check 2007). Row 2005 states this in its "Reading" paragraph.

### 1.2 The reopened routes (ARGUED; one line each; "first lemma" means a statement that is not the crux and can be attacked now)

| Route | What a success gives on the trajectory | State and first lemma | Verdict |
|---|---|---|---|
| Uniform signed STEP-1 (W11; rows 1826, 1827, 1831, 1876, 1884, 2029) | A signed step of the consumer's own readout | On the purity boxes it is (PCAE) in four equivalent forms (row 2029). Row 2032 runs the cubic form now. A sign alone gives a gain kappa >= 0; an engine needs a size at every scale from the weak box to the exit (row 1876 Theorem 3.4 needs kappa(l) > 0 at each l) | Not chosen: a run is on it (row 2032); no new first lemma found |
| BG-SD-FLOW with separate SU(2) estimates (W13; rows 1834, 1835, 1845, 1851; checks 2023, 2024) | A signed decrement of one pinned mode | No step ties the mode to a coupling or to the readout (check 2023) | Not chosen: no consumer before a transport exists |
| Conditional CURV-L floor (W6; rows 1860, 1883, 1922, 1926; checks 2023, 2024, 2030) | An explicit weak endpoint near 2^19 to 2^21 in place of 2^2800, if the return and the transport are added | Price > 326700 stands; the interacting return is open (rows 1962, 1963, 1969) | Not chosen: the finite computation on file (loss slope) has no consumer yet (row 2029 Section 5) |
| Frame-space (BN'), (TN) above 1.19 and 1.35 (rows 1992, 1995, 2006; checks 2004, 2020, 2023) | A fixed-coupling Wilson endpoint | Proved floors stay: (BN') fails for beta >= sqrt 3 (row 1992); all-ends TN fails for beta >= 2 + 2 sqrt 3 (check 2004); F2 caps the rate at order 1/beta. TN-free: NO ROOM at 51/50 (row 2027; that estimator bounds the supremum from below, so it can refute) | Not chosen: bare Wilson only, and bounded by F2 |
| Hypothesis (a) of Theorem G-BN near 1.02 (rows 2009, 2011, 2014, 2015, 2028) | A fixed-coupling Wilson endpoint 1.02 | Open core is (2.2) of row 2011: an invariant gap and an end Fisher information of a three-dimensional gauge law at beta near 1, uniform in both ends. Carbon Q3 is queued on it | Not chosen as a target. Its consumer theorem is the object of Section 2 |
| Alternatives to row 1990 (check 2020 (A), check 2023 L4) | A rate certificate from other data | No statement on file to attack | Not chosen |
| Alternatives to ledger L257 (check 2023 W10): growing range, controlled tails, local auxiliary fields | The weak zone (W) with explicit constants | This is Balaban's class with explicit constants (rows 1859, 1959). It is a build, not one lemma | Not chosen for this row; it stays the weak-side build |
| Twin gates are guides (check 2022 G1) | Group-blind tools are allowed again | Used below: Theorem MET reads no group | Used |
| Row 1867 closes no family; CA-FAIL is narrow (check 2022 S1, S5) | Wilson edge above about 1.0 by block criteria | Bare Wilson only (item 2 of 1.1) | Not chosen |

### 1.3 Choice

**Direction chosen: the typical-end form of the kernel-general slab criterion (Theorem G-BN and Corollary G-BN-N of row 2005).**

Reasons (ARGUED).

1. By 1.1, it is the one strong-side criterion on file that (i) holds for every symmetric positive invariant kernel, so it can be stated for the last-scale kernels of a scale chain, (ii) has no floor in beta (Proposition MARGIN), and (iii) needs no seed.
2. Its defect is on file three times: the supremum over both ends. Row 2028 refutes the hypothesis at N = 1 for beta >= 2^23 with two explicit ends. Row 1995 Section 7 item 2 and row 2005 Section 6 item (3) name a weighted or typical-end form as "not built". Check 2020 lists "another metric on M" as not excluded (its L405).
3. A first component can be proved now (Section 2). It does not need the three-dimensional mixing input that stopped rows 2009 to 2028.

What this choice is not. It is a tool component for the exit and for the middle zone (M) of row 1967. It reads no group and no dimension. It is not an instance of the card's gate (card Section 3), and by the pre-filter (Q1) it concerns one law. It moves no endpoint. The open content of (M) stays open (Section 5).

## 2. Theorem MET: the recursion holds in every invariant metric, with both far ends averaged

### 2.1 Setting

M is a compact connected smooth manifold with a smooth positive measure sigma. K is a compact group that acts smoothly on M and preserves sigma. k is a smooth, strictly positive, symmetric function on M x M with k(x^h, y^h) = k(x, y) for h in K, and its integral operator T on L^2(sigma) is positive. This is the setting of row 2005 Section 5. For the Wilson chain: M = (S^3)^E for the links E of a spatial torus, k(x, y) = exp(beta <x, y> + beta (S(x) + S(y))/2), or its N-fold composition.

Notation of row 2005. h_m := T^m 1 (h_0 = 1). Q_n(x, dy) := k(x, y) h_(n-1)(y) sigma(dy)/h_n(x) is the law of the first slice of the free-end chain of length n that starts at x. P is the Doob transform of T, with stationary law nu. kbar(z, w) := integral over K of k(z^g, w) dg. nubar_(x,z)(dw) is proportional to kbar(x, w) kbar(z, w) sigma(dw). mubar_(x,z)(dw) is proportional to k(x, w) kbar(z, w) sigma(dw). "Invariant" means K-invariant. For invariant smooth f put Gbar_f(x, z) := nubar_(x,z)(f) = mubar_(x,z)(f). It is smooth, symmetric, and invariant in each argument.

New data. Let g be a K-invariant Riemannian metric on M. For a covector xi at x write abs(xi)_x for its norm in g, and Gamma f(x) := abs(df(x))_x^2. If f is invariant, Gamma f is invariant.

Constants. For x, z in M:

    a_g(x, z) := sup over smooth invariant non-constant f of  abs(d_x Gbar_f(x, z))_x / ( nubar_(x,z)(Gamma f) )^(1/2).

a_g is bounded (each nubar_(x,z) has a Poincare inequality for Gamma, with a constant uniform in (x, z), because the densities are smooth and positive on a compact space; and d_x Gbar_f(x, z)[v] = Cov_(nubar_(x,z))(f, s_v) with s_v := d_x log kbar(x, .)[v] bounded). It is lower semicontinuous (a supremum of continuous functions of (x, z)), so it is Borel. It reads only the orbits of x and z. Put

    alpha_far  := sup over m >= 1 and x, y in M of ( integral of a_g(x, z)^2 Q_m(y, dz) )^(1/2),
    alpha_near := sup over m >= 1 and x, y in M of ( integral of a_g(z, x)^2 Q_m(y, dz) )^(1/2),
    abar_g := sup over x, z of a_g(x, z).

So alpha_far <= abar_g and alpha_near <= abar_g. In alpha_far the response is taken at x and the far end z is drawn from a free-end kernel. In alpha_near the end at which the response is taken is drawn. Let kappa_1 be the least constant with abs(d Q_1 f)_x <= kappa_1 (Q_1 Gamma f (x))^(1/2) for all x and all smooth invariant f.

### 2.2 Statement

**Theorem MET.** Assume D := 1 - 4 alpha_far alpha_near > 0 and alpha_near > 0. Put kappa_- := 2 alpha_far/(1 + sqrt D) and kappa_+ := (1 + sqrt D)/(2 alpha_near). Assume kappa_1 < kappa_+. Then for every smooth invariant f,

    Gamma(P f) <= kappa_-^2 P(Gamma f)   pointwise on M,

and every eigenvalue r of P on the invariant mean-zero part of L^2(nu) satisfies 0 <= r <= kappa_-. Also kappa_- <= 2 alpha_far, and kappa_- < 1 exactly when alpha_far + alpha_near < 1 or alpha_near > 1/2.

Special cases. (i) g the product round metric, and abar_g in place of both alphas: Theorem G-BN of row 2005 (cosh omega = 1/(2 abar_g), kappa_- = e^(-omega)). (ii) K trivial, round metric: the scalar case of Theorem TN of row 1995. (iii) k the kernel of T^N: P is replaced by P^N, so the eigenvalues of P on invariant mean-zero functions are at most kappa_-^(1/N) (Corollary G-BN-N with a metric and averaged ends).

### 2.3 Proof (PROVED by hand; the limit in Step 5 is CITED)

*Step 1 (bridge identity; this is row 2005 4.3 Step 1, with a general first factor).* Let n >= 2, A bounded Borel on M and B bounded Borel and invariant. Under the free-end chain of length n from x,

    E[ A(y_1) B(y_2) ] = E[ B(y_2) mubar_(x,y_2)(A) ].                                   (1)

Proof. The joint density of (y_1, y_2) is k(x, y_1) k(y_1, y_2) h_(n-2)(y_2)/h_n(x). h_(n-2) is invariant, because k is diagonally invariant and sigma is invariant. Replace y_2 by y_2^g, use the invariance of sigma, B and h_(n-2), and average over g in K. The factor k(y_1, y_2^g) = k(y_2^g, y_1) becomes kbar(y_2, y_1). So E[A(y_1) B(y_2)] = c integral of B(y_2) h_(n-2)(y_2) [ integral of A(w) k(x, w) kbar(y_2, w) sigma(dw) ] sigma(dy_2). The inner integral is Zbar(x, y_2) mubar_(x,y_2)(A), with Zbar the normaliser. With A = 1 the same line gives the law of y_2 on invariant test functions. B(y_2) mubar_(x,y_2)(A) is invariant in y_2. QED

Two uses. (1a) A = f invariant and B = 1: Q_n f(x) = E[ Gbar_f(x, y_2) ]. (1b) A = Gamma f with f invariant: E[ B(y_2) Gamma f(y_1) ] = E[ B(y_2) nubar_(x,y_2)(Gamma f) ] for every bounded invariant Borel B.

*Step 2 (two terms; row 2005 4.3 Step 2).* Given y_1, the later slices have the law of the free-end chain of length n - 1 from y_1. So the law of y_2 given y_0 = x' is (Q_n Q_(n-1))(x', .). Put phi_x := Gbar_f(x, .), an invariant smooth function, and Psi(x', x) := (Q_n Q_(n-1) phi_x)(x'). By (1a), Q_n f(x) = Psi(x, x). So d(Q_n f)(x) = T1 + T2 with T1 := E[ d_x Gbar_f(x, y_2) | y_0 = x ] and T2 := d(Q_n Q_(n-1) phi_x)(x), x frozen in phi_x.

*Step 3 (the first term).* Let kappa_n be the least constant with abs(d Q_n f)_x <= kappa_n (Q_n Gamma f(x))^(1/2) for all x and all smooth invariant f. It is finite (as for a_g). By the definition of a_g, the Cauchy-Schwarz inequality for the law of y_2, and (1b) with B = a_g(x, .)^2:

    abs(T1)_x^2 <= ( E[ a_g(x, y_2) (nubar_(x,y_2)(Gamma f))^(1/2) ] )^2 <= E[ a_g(x, y_2)^2 nubar_(x,y_2)(Gamma f) ] = E[ a_g(x, y_2)^2 Gamma f(y_1) ].

Given y_1, the law of y_2 is Q_(n-1)(y_1, .). So E[ a_g(x, y_2)^2 | y_1 ] <= alpha_far^2, and abs(T1)_x <= alpha_far (Q_n Gamma f(x))^(1/2).

*Step 4 (the second term and the recursion).* Q_(n-1) phi_x is smooth and invariant. Apply the definition of kappa_n to it, then that of kappa_(n-1) to phi_x:

    abs(T2)_x^2 <= kappa_n^2 Q_n( Gamma(Q_(n-1) phi_x) )(x) <= kappa_n^2 kappa_(n-1)^2 E[ Gamma phi_x(y_2) | y_0 = x ].

By the symmetry Gbar_f(x, z) = Gbar_f(z, x): Gamma phi_x(z) = abs(d_z Gbar_f(z, x))_z^2 <= a_g(z, x)^2 nubar_(x,z)(Gamma f). By (1b) with B = a_g(., x)^2, the mean is E[ a_g(y_2, x)^2 Gamma f(y_1) ] <= alpha_near^2 Q_n Gamma f(x). Hence

    kappa_n <= alpha_far + alpha_near kappa_n kappa_(n-1)      (n >= 2).                      (2)

If alpha_near kappa_(n-1) < 1 then kappa_n <= F(kappa_(n-1)), F(k) := alpha_far/(1 - alpha_near k) (kappa_n is finite, so the linear inequality can be solved). F is increasing on [0, 1/alpha_near). Its fixed points are the roots kappa_- < kappa_+ of alpha_near k^2 - k + alpha_far = 0, and kappa_+ < 1/alpha_near. F(k) < k on (kappa_-, kappa_+) and F(k) > k on [0, kappa_-). Since kappa_1 < kappa_+, induction gives kappa_n <= F^(n-1)(max(kappa_1, kappa_-)) < kappa_+, and these iterates decrease to kappa_-. So limsup kappa_n <= kappa_- (the form of the induction that check 2007 requires). kappa_- = 2 alpha_far/(1 + sqrt D) <= 2 alpha_far. The value of the quadratic at k = 1 is alpha_far + alpha_near - 1, and its vertex is at 1/(2 alpha_near); so kappa_- >= 1 exactly when alpha_far + alpha_near >= 1 and alpha_near <= 1/2.

*Step 5 (limit and spectrum; row 2005 4.3 Step 4).* h_m/lambda_0^m converges uniformly with its first derivatives to a multiple of the positive ground state Omega (the kernel is smooth and strictly positive, T is compact with a simple top eigenvalue; CITED: row 1992 3.3 "Limit", check 1993 Sections 3 and 6, used in the same way in row 2005 Section 5). So Q_n f -> P f in C^1 and Q_n Gamma f -> P Gamma f uniformly, and abs(d P f)_x^2 <= kappa_-^2 P Gamma f(x). Let f be an invariant eigenfunction, P f = r f with r > 0, not constant. Then f = P f/r is smooth, Gamma f <= (kappa_-/r)^2 P Gamma f, and integration against the stationary law nu gives nu(Gamma f) <= (kappa_-/r)^2 nu(Gamma f). nu(Gamma f) > 0. So r <= kappa_-. P is positive, so r >= 0. QED

Steps 1 to 5 use the metric in three ways only: Gamma f is invariant when f is; the Cauchy-Schwarz inequality; and the definition of the constants. No curvature, volume form or product structure of g is used. sigma stays the reference measure.

### 2.4 Three consequences (PROVED from Theorem MET and the definitions)

**(N) The neutral sector is a legal choice of K.** For the Wilson chain let K_0 be the group generated by the gauge group and the eight centre translations along the three spatial axes (multiply by -1 all links of one direction that cross one plane). Each centre translation is an isometry of the round metric, preserves sigma and S (each plaquette holds zero or two flipped links), and preserves <x, y> when applied to both slices. So K_0 satisfies 2.1. The K_0-invariant functions are the gauge-invariant functions in the range of the neutral projection P_0 of the card. Winding loops of odd winding number are not K_0-invariant. So for (PUR-io) the hypothesis is needed for K_0 only: fewer test functions, and bridge laws with the far end pinned up to K_0. The strongest test in the scans of rows 2010 and 2012 was the uniform winding-trace sum; its odd part is not a test for K_0. (Not found on file: grep of the files of rows 2005, 2009, 2028 and check 2007 for "centre translation" and "P_0" has no hit.)

**(F) Floor in every metric.** Let r_1 be the largest eigenvalue of P on invariant mean-zero functions. If kappa_1 < kappa_+ (the base condition, with abar_g in place of both alphas), then abar_g >= r_1/(1 + r_1^2). (If abar_g >= 1/2 there is nothing to prove. If abar_g < 1/2, Theorem MET gives r_1 <= kappa_- with kappa_- + 1/kappa_- = 1/abar_g, and t -> t + 1/t decreases on (0, 1].) So no metric gives the N = 1 criterion a margin above (m a)^2/4 at weak coupling. Row 2005 4.4 item 5 has this for the round metric.

**(W) Weighted form (a Lyapunov reading).** Let Gamma_0 be the co-metric of a K-invariant metric g_0 (for example the round one), chi a smooth invariant function with values in [chi_0, 1], chi_0 > 0, and g := g_0/chi, so Gamma f = chi Gamma_0 f. Fix x, z and a tangent vector v at x with unit g_0-length. Let u_v be the invariant solution of -L u_v = s_v - nubar_(x,z)(s_v), where L is the generator of the form nubar_(x,z)(<df, dh>_0) (it exists by the Poincare inequality; row 2011 Form 1 has the Riesz form). Then for invariant f

    Cov(f, s_v)^2 = ( nubar<df, du_v>_0 )^2 <= nubar(chi Gamma_0 f) nubar(Gamma_0 u_v/chi),

and 1/chi <= 1 + (1/chi_0 - 1) 1_(chi < 1). With a_0 := a_(g_0) and e_chi(x, z) := sup over such v of nubar_(x,z)( 1_(chi < 1) Gamma_0 u_v ) <= a_0(x, z)^2 this gives

    a_g(x, z)^2 <= chi(x) [ a_0(x, z)^2 + (1/chi_0 - 1) e_chi(x, z) ].                         (3)

Reading. An end x with a large round response a_0 is admitted if chi(x) is small there. The price is the energy e_chi that the Poisson solution carries on middle slices with chi < 1. For an end with chi(x) = 1 the price must stay below about chi_0/4. For an end with chi(x) = chi_0 the bound is chi_0 a_0^2 + (1 - chi_0) e_chi: the weight helps only if the middle slice between a bad end and any far end is typically good. This is a relaxation (drift) condition. With (3), "typical end" has an exact meaning inside Theorem MET: weight for the end where the response is taken, mean over the other end.

### 2.5 Example CHART: the hypothesis depends on the metric; the conclusion does not (PROVED computation; exact arithmetic in the script and the Lean file)

Take the stationary Gaussian chain on R with unit variance and correlation r in (0, 1), K trivial. (R is not compact. So Theorem MET is not applied; the constants are computed.) Given Y_0 = y and Y_2 = z, Y_1 is Gaussian with mean c (y + z), c := r/(1 + r^2), and variance s^2 := (1 - r^2)/(1 + r^2). So d_y Gbar_f(y, z) = c E[f'(Y_1)]. Let g = W(y) dy^2 with W > 0 smooth. Then Gamma f = f'^2/W and, by the Cauchy-Schwarz inequality with equality at f' = W,

    a_g(y, z)^2 = c^2 E[ W(Y_1) | Y_0 = y, Y_2 = z ] / W(y).                                 (4)

- Flat metric, W = 1: a_g = c = r/(1 + r^2) < 1/2 for every r < 1, and kappa_- = r. The criterion is sharp.
- W = 1 + y^2 (this is the flat metric of the chart x with dx = (1 + y^2)^(1/2) dy): a_g(y, z)^2 = c^2 (1 + s^2 + c^2 (y + z)^2)/(1 + y^2). At r = 1/2 and (y, z) = (0, 5): c^2 = 4/25 < 1/4, and a_g^2 = (4/25)(28/5) = 112/125 > 1/4. The supremum over z is infinite. So hypothesis (a), written in the chart x with its flat metric, fails for a chain with spectral gap 1/2.
- For every W: sup over (y, z) of E[W(Y_1) | y, z]/W(y) >= 1 (take y_n with W(y_n) -> inf W). So the flat metric is optimal among conformal ones for this chain, in agreement with (F).
- The Fisher form of the family x -> Q_1(x, .), I_x(v, v) := Var_(Q_1(x,.))( d_x log k(x, .)[v] ), is a tensor in x and does not depend on the chart of the second variable. For the Gaussian kernel it is a constant times dy^2. So for every smooth conjugate of this chain the Fisher metric of its own kernel is the good metric. (ARGUED beyond this example: the Fisher form of kbar is a canonical K-invariant candidate for g; it is zero on gauge directions, which invariant f do not read. Not developed here.)

What the example shows. The round metric on (S^3)^E has no special role in Theorem G-BN. A refutation of (a) in the round metric by ends far from typical (row 2028: constant non-commuting pins; the middle field has abs(1 - U_P) = 2 sin s sin t, about 0.23, on the plaquettes of one of the three planes, at beta >= 2^23) does not refute the hypothesis of Theorem MET for another metric or for averaged ends. This is a scope remark on row 2028, not a claim that MET holds there: by (F), every N = 1 form has a margin of at most (m a)^2/4 at such couplings, so the slab form with N of order 1/(m a) is the object in any case.

### 2.6 Prior work (greps of 2026-12-01, lane folder)

- `grep -i "any Riemannian\|every Riemannian\|change of metric\|other metric"`: 1 FINISH hit (row 688, unrelated) and 6 library files. The relevant ones: check 2020 L405 ("another metric on M" is not excluded by row 2014); `gap-shape-exercise-astra.md` L219 (a table entry "another metric", no theorem). No statement of the recursion in a general metric.
- Weighted or Lyapunov form: row 1995 Section 7 item 2 ("not built"); row 2005 Section 6 item (3) ("left"). `grep -i "Pechersk"`: 6 library files, each a name in a list (rows 1858, 1915 and readers), no theorem. `grep -i "Kuwada"`: literature row 1996 only.
- Orbit-space form with a drawn far end: Theorem TN of row 1995 is the frame-space form (K trivial); row 2005 keeps the supremum over both ends. The combination is not on file.
- `grep -i "Fisher metric"`: no hit. The Fisher information of an end is row 2011 Form 3.

## 3. The trajectory form and the named input

### 3.1 Corollary PUR (PROVED from Theorem MET, case (iii), and consequence (N); the arithmetic is in the Lean file)

Fix a spatial cube of side n, a coupling beta, and K = K_0. Let rho_1 >= rho_2 >= ... be the ratios lambda_i/lambda_0 of the eigenvalues of T on the neutral sector (card, Section 1), and s(t) := sum over i >= 1 of rho_i^t. Assume the hypotheses of Theorem MET for the kernel of T^N, with constant kappa_- < 1. Then rho_1 <= kappa_-^(1/N), and for integers u > u_0 >= 1

    s(u) <= kappa_-^((u - u_0)/N) s(u_0),      purity at time u >= 1/(1 + s(u))^2.

If s(u) <= 1/6 then the purity is at least 36/49 >= 457/625 (49 x 457 = 22393 <= 22500 = 36 x 625; theorem `purity_sixth`). So the cutoff k passes on this cube when, with u = n/512,

    ((u - u_0)/N) log(1/kappa_-) >= log(6 s(u_0)).                                            (5)

Proof. P is unitarily equivalent to T/lambda_0 through f -> f Omega, and Omega is K_0-invariant (it is the unique positive ground state). Each rho_i^u <= rho_1^(u - u_0) rho_i^(u_0). The purity is (1 + sum rho_i^(2u))/(1 + s(u))^2 >= 1/(1 + s(u))^2. QED

Assumption stated, not checked: that the Lean operator `transfer` has its nonzero spectrum on gauge-invariant functions (the time-like links are integrated in the kernel). I did not read `Transfer.lean`.

### 3.2 The named input

**(H-typ).** For one admissible L, the calibrated M and g_0, one l with 1024 | l, and infinitely many cutoffs k: on every cube of side n = l L^k at beta_k there are an integer N, a K_0-invariant metric g on the slice space and a time u_0 < n/512 such that the kernel of T^N satisfies the hypotheses of Theorem MET and (5) holds.

(H-typ) implies (PUR-io) by Corollary PUR. It has two parts of different kinds:
- a trace bound s(u_0) at an earlier time. This is a count of states. Row 1876 Theorem 3.2 claims a K-uniform cap for J at every l from release declarations (check 1884: ARGUED, five hypothesis checks open). It is not a cap for s at a second time; that port is open.
- the response part. By (F) and Proposition MARGIN it holds on each fixed cube for large N. Its content is that N/n can be taken small enough for (5), uniformly in k. With log(6 s(u_0)) of order 20 (ledger 4.3) this is the statement that the neutral gap is of order 10^4/l in physical units (card, Section 2: m l about 12,000).

So (H-typ) is not weaker than the crux in its content. What it changes is the form: the strong-side statement is now written for the consumer's own kernel, in the neutral sector only, with the end where the response is taken weighted and the other end drawn. Equivalent is not progress; I claim none on the crux.

## 4. Attacks on the named input, and where each stops

Each attack is on the response part of (H-typ) or on its fixed-coupling model (a) at 51/50.

**A1. Does the new freedom remove the stop at 51/50? No (ARGUED).** At 51/50 the GUIDE lower bounds for abar_G are near 1e-4 (rows 2008, 2012; they bound the supremum from below and show only "not refuted"). The proof attempts did not stop at an atypical end. They stopped at the bridge law itself: a lower bound for its invariant gap and an upper bound for the end Fisher information, uniform in the ends (row 2011 (2.2) and its Section 4, eight methods). Inequality (3) keeps a_0 for ends with chi = 1, and a drawn far end does not change the middle law for a fixed pair. So Theorem MET gives no new range at 51/50. First failing line: the Poincare constant of nubar_(x,z) for a typical pair. The numbers of row 2011 Section 4 item 6 locate the wall: the hopping parameter r = I_2/I_1 times the connective constant exceeds 1 from about beta = 1. Above it a proof must sum loops with their holonomy signs.

**A2. Is the metric form complete at N = 1? Not decided.** Question: for a kernel with r_1 < 1, is there a metric with abar_g < 1/2? Example CHART: yes for every conjugate of a Gaussian chain (the Fisher metric). In general (F) gives the necessary floor abar_g >= r_1/(1 + r_1^2), which is below 1/2. I found no construction of g from the kernel in general. First failing line: the pointwise form Gamma(P f) <= kappa^2 P Gamma f is a transport contraction of the kernel in the distance of g (Kuwada's duality; RECALLED, not used), and a spectral gap gives such a contraction only for a norm that is not the gradient norm of a metric. The slab form does not need this (MARGIN).

**A3. Can the middle slice be weighted too? Only through (3) (PROVED part), and Theorem OBS marks the limit.** In Step 3 the mean E[a_g(x, y_2)^2 | y_1] is taken given the worst middle slice y_1, and f is one function for all far ends. A function f whose gradient sits on the middle slices where this mean is large is a legal test. In the two-well chain of Theorem OBS (row 1995) the slow mode is such a function: its gradient sits on the saddle. So a form that averages over the middle slice needs a hypothesis that excludes this, for example a Poincare inequality for the bridge laws in which only the gradient on good slices counts. Inequality (3) is that statement with chi in place of an indicator: the price term e_chi is the energy of the Poisson solution on the bad slices. In the two-well chain e_chi is not small for any chi that is small on the saddle (ARGUED: the Poisson solution of a score across the saddle has its energy there). So (3) does not contradict Theorem OBS. I did not prove a closed three-slice theorem with a drift condition in place of e_chi. First failing line: Step 3 needs one constant for all far ends given y_1; a drift inequality for a function of one slice controls a mean over y_2, not the supremum over y_1.

**A4. Volume-uniform use needs local weights (ARGUED).** A scalar chi on the whole slice is enough on a fixed coarse torus, which is what (H-typ) reads after the chain. For a statement uniform in the spatial torus at fixed coupling, such as (M-1r), bad spots occur somewhere in every large slice, and chi must be a product or a field of local factors (a metric g that scales each link by a local invariant function). Theorem MET allows this (any invariant metric). Inequality (3) then needs its link-local form, with the Poisson energy counted link by link. Not written.

**A5. A soft engine from the entry sign fails for a twin on file (ARGUED; cap on obstruction work respected: this is one paragraph).** One could hope to turn the entry sign of STEP-1 into an engine by a second-order property in the scale, for example that log X is concave in log l (then a negative slope at one weak scale gives a power-law fall at all larger scales). In the thermodynamic reading (row 2029 A3) the slope of log X in log l is minus (energy density minus three times pressure) over pressure, and concavity says that this ratio does not rise with temperature. It reads the absence of light matter: an asymptotically free gauge theory with many massless flavours has the same entry sign and no gap (the Banks-Zaks twin; on file in `gap-crux-direction-fable.md` L85; its masslessness is numerical and perturbative, a guide only, and its gauge marginal is non-local). Reflection positivity and convexity in each period give only non-negative energy and specific heat. With sigma := energy density over pressure and b := 1/T, convexity of p/T in b is the inequality d sigma/d log b <= sigma (sigma + 1): an upper bound on the growth of the ratio in the scale, and no lower bound. So I found no soft second-order property. Not an obstruction claim.

## 5. What this row did not do

- No statement on the calibrated trajectory is proved. No band endpoint moved. (PUR-io), (W), (CUB-SEED), calibrated ExpClusters, (M-1r), (a) at 51/50: all open, unchanged.
- No Monte Carlo was run. No GUIDE is claimed.
- Theorem MET is unchecked. Its Step 5 cites the limit lemma of row 1992 (check 1993) for the Wilson kernel; for a general kernel it uses the same facts (smooth strictly positive kernel, compact positive T).
- The Fisher metric, the three-slice drift theorem and the link-local form of (3) are named, not built.
- I did not read the proofs of rows 2014, 2015 and the second half of row 2028. The scope remark on row 2028 in 2.5 rests on its Section "Uniform counterexample" and "Two preferred middle fields" (L36-L150): the proof compares a path length of pins with a displacement of the bridge mean, both in the round metric.

## 6. For the lead (ARGUED)

1. Rows on (a) should take K = K_0 (consequence (N)) when the consumer is (PUR-io). It removes odd winding tests and costs nothing.
2. A refutation of a supremum form by named ends (row 2028) should be read with rule 12 (g) scope "round metric, both ends worst case, N = 1". It does not bear on Theorem MET with another metric or drawn ends. No check of row 2028 is needed for this.
3. The fixed-coupling Wilson edge has no consumer on the trajectory (1.1). I would not fund more hand attacks on (a) at 51/50 beyond Carbon Q3. The wall there is the three-dimensional loop sum above r mu = 1 (A1), and it is the same wall as zone (M) one dimension down.
4. Recommended next rows.
   - **Row A (GUIDE, rule 12 (e)).** Slab scaling of the response in the middle of the band, bare Wilson, K = K_0, round metric: lower bounds for the response constant of the kernel of T^N at N = 1, 2, 4 and beta = 2.30, 2.60, 3.00 on tori 4^3 to 8^3, with the ends of rows 2010 and 2012 and the constant non-commuting pins of row 2028 scaled to these couplings. The estimator bounds the supremum from below, so it can only refute. Decision: if NO ROOM at 3.00 (row 2010) persists at N = 4 for typical ends, the slab criterion is not the exit form and this direction stops; if it disappears at N = 2 or 4 and the worst ends are far from typical, the object of proof rows is the weighted slab form, and Row B runs.
   - **Row B (proof).** The three-slice theorem named in A3: Theorem MET with a drift condition for a slice function V in place of the price term e_chi of (3), in a link-local form (A4). Kill test fixed before the run: the two-well chain of Theorem OBS must violate the hypothesis. First estimate for the Wilson kernel: the weight from the plaquette tail bound of Theorem GD (row 1949, check 1954). If the theorem is false in every form that the two-well chain violates, that is the obstruction to record.

## 7. Summary

| Item | Statement | Label | Check |
|---|---|---|---|
| Decision | Among the reopened routes none has a first lemma that is not the crux; chosen: the typical-end form of the kernel-general slab criterion, the one strong-side tool with a consumer on the trajectory | ARGUED | none |
| Theorem MET | The two-neighbour recursion holds for every K-invariant Riemannian metric, with the far end drawn from the free-end kernels in the first term and the near end drawn in the second: 4 alpha_far alpha_near < 1 and a base condition give Gamma(P f) <= kappa_-^2 P Gamma f and r_1 <= kappa_- <= 2 alpha_far | PROVED by hand; Step 5 limit CITED (row 1992, check 1993) | script (scalar recursion only); no second reader |
| (N) | K may hold the eight centre translations; then the invariant functions are the neutral sector of the card | PROVED | none |
| (F) | In every metric for which the base condition holds, abar_g >= r_1/(1 + r_1^2) | PROVED from MET | none |
| (W), inequality (3) | a_g^2 <= chi(x) [a_0^2 + (1/chi_0 - 1) e_chi] for g = g_0/chi | PROVED (Riesz form CITED from row 2011 Form 1) | none |
| Example CHART, (4) | Gaussian chain: a_g^2 = c^2 E[W | y, z]/W(y); flat metric sharp; the metric (1 + y^2) dy^2 fails at (0, 5) for r = 1/2 (112/125 > 1/4) | PROVED computation | `check_met.py` C2; Lean `chart_*` |
| Corollary PUR | MET for the kernel of T^N in the neutral sector plus a trace bound at an earlier time gives a passing cutoff when (5) holds | PROVED from MET; one stated assumption on the Lean operator | Lean `purity_sixth` |
| (H-typ) | Named input; implies (PUR-io); same content as the crux in another form | implication PROVED; input OPEN | none |
| A1-A5 | Five attacks, each stopped at a named line | ARGUED | none |
| Scope remark on row 2028 | Its refutation is for the round metric, worst-case ends, N = 1 | ARGUED from its L36-L150 | none |
| (PUR-io), (W), (CUB-SEED), ExpClusters, band endpoints | OPEN, unchanged (strong 123/250, weak y_F > 2^2800) | CITED | - |

Computation and Lean. `ym4d-direction-1201/check_met.py` (python3 -I, exact fractions, under one second): "tests 2559 failures 0 PASS". It tests the purity arithmetic, the Gaussian bridge constants of Example CHART and the scalar recursion of Step 4 on three samples. It does not touch the Wilson kernel. `ym4d-direction-1201/Direction1201.lean` (Init only, `decide`, no `native_decide`): six closed statements on natural numbers; not run on the laptop.

RESULT: NOT SOLVED; no band endpoint moved; (PUR-io), (W), (CUB-SEED) and calibrated ExpClusters stay OPEN. Direction: none of the reopened routes has a first lemma that is not the crux; the route with a consumer on the trajectory is the kernel-general slab criterion (Corollary G-BN-N), and its defect is the supremum over both ends. PROVED by hand (author only, unchecked): Theorem MET - the two-neighbour recursion holds in every K-invariant Riemannian metric with the far end drawn in the first term and the near end drawn in the second (4 alpha_far alpha_near < 1 gives r_1 <= kappa_- <= 2 alpha_far); K may include the eight centre translations, so the hypothesis is needed in the neutral sector only; in every metric with the base condition the constant is at least r_1/(1 + r_1^2); the weighted bound (3) gives the exact price of admitting bad ends (Poisson energy on bad middle slices); Example CHART shows that hypothesis (a) depends on the metric (a Gaussian chain with gap 1/2 fails it in one chart, 112/125 > 1/4) while the conclusion does not, so row 2028's refutation has scope "round metric, worst ends, N = 1"; Corollary PUR turns the slab form plus a trace bound into a passing cutoff. Named input (H-typ) implies (PUR-io) and has the content of the crux. Five attacks stop at named lines: at 51/50 the stop is the three-dimensional bridge law itself (loop sum above r mu = 1), which the new freedom does not touch; completeness at N = 1 and a three-slice drift theorem are open. Tool component only; group-blind; not a gate instance.
