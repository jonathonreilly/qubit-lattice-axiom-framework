<!-- Row 2652. Author: claude-opus-5-6 max, Mac mini, 2026-12-26, two passes. Landed as written. -->
> **Status (lead, 2026-12-26): the author stopped. The geometry of the space of fields cannot force the gap alone.** Theorem 8 gives, on the same SU(2) orbit space with the same metric and electric term, a local gauge-invariant potential for which the infinite-volume lattice theory has one vacuum, linear confinement and no gap. It does not refute the gap of Yang-Mills theory: the magnetic energy is another one. The two referees are subagents of the same model. NOT CHECKED by another model. No band endpoint moves. Programs: ym4d-opus56-free/orbit-space/.

# Orbit-space geometry and the mass gap — attack log (field-2652)

Session start: 2026-12-26. Author: Claude Opus 5.6, working alone.
Labels: PROVED / CITED / ARGUED / GUIDE / GUESS / FAILED.

## 0. Log of actions

- [A0] Opened the workspace. First action: read BRIEF.txt, lean1, record/library/gap-avgcurv-max.md (row 968),
  then the other curvature files, then no-gap-account.md, before choosing a line of attack.
- [A1] Read: BRIEF.txt; record/library/gap-avgcurv-max.md (row 968) in full; drafts/no-gap-account.md in full;
  prior/gap-lit-curvature-luna.md, prior/gap-lit-gamma2.md, prior/gap-coulomb-frame-read-luna.md.
  Taken from them (not re-derived here): row 968 stops at (LOC-COV); an average over the measure with the Hessian
  term kept is the Poincare inequality itself; curvature criteria in print reach beta_W < 1/12 (gap) and 1/6 (area law).
- [A2] Next: search FINISH.md for rows 947, 955, 957, 1042 and for orbit space / Ricci / Singer / Karabali-Nair,
  before choosing a line.
- [A3] Record searched. On file already (so not to be redone): an SU(2)-link theory with a photon exists (stress.md Theorem T
  "photon twin"; light-run.md Prop. 11; positivity.md 6.2). So "same links, same gauge group, hence same orbit space, no gap"
  is known for Euclidean link weights. Row 859 G9 / (VBE) = "Ric(orbit) - 2 Hess log Omega >= kappa" is OPEN on file, no theorem
  either way. Lemma OG (gap-purity-mp-strategy-fable.md 3.4): O'Neill gain on the lattice, single scale only.
  Not found on file: a proof that the curvature criterion for the TRUE vacuum fails or must fail, or a statement of what
  the orbit-space Ricci tensor is worth in d = 2, 3, 4 space dimensions at a fixed physical size.
- [A4] Thinking step (nothing proved yet). Candidate lines, in order of what I believe today:
  (i) exact compensation: Bochner + O'Neill says that for a light state the log-Hessian of the vacuum must cancel the orbit-space
      Ricci curvature; how complete is the cancellation in d = 2, 3, 4 space dimensions, and what does "smooth fields" see?
  (ii) (TILT-COV-sup) of row 968 may be plainly FALSE for SU(2) at large beta: a linear tilt can freeze the links of two
      directions to a background with strong flux; the free links of the third direction then form an ordered 2D Ising-like layer.
  (iii) same orbit space AND same kinetic operator, other local potential, no gap.
  Checking the check file of row 968 before going on.
- [A5] Line (ii) is on file already: row 977 (gap-tiltproof-max.md, Theorem D2, checked by row 978's reader) freezes the links of two
  directions and bounds the covariance of the free O(4) sheets by reflection positivity; row 970 has Lemma SUB. So the supremum
  form of row 968 is dead as a route to the gap; I will not redo it. What is left of that line are typical-tilt forms.
- [A6] Long thinking step. Three things found by hand, to be proved or killed next:
  (a) SCALE: in D space dimensions the dilation A -> sA(s.) is a homothety of the orbit space with factor s^(2-D), and V -> s^(4-D) V.
      So on R^3 every number that a natural, homogeneous construction extracts from (orbit space, metric, magnetic energy) is 0 or infinity;
      only for D = 2 can it be finite (times e^2). This is a candidate for "precisely why it cannot do so alone".
  (b) BUDGET: with a cutoff the curvature is of size g_0^2/a. Bochner + O'Neill: along every state of finite energy the log-Hessian of the
      vacuum must cancel it up to a relative error 2aE/(c g_0^2) -> 0.
  (c) The pointwise criterion Ric - 2 Hess log Omega >= kappa is FALSE for the true vacuum at weak coupling: at the centre-valued field with
      all plaquettes -1 the trace of -2 Hess log Omega is <= -4 N_p/g^4 (exact, two lines).
  Killed by hand: "freeze the 12-planes (t_12 -> infinity), the 3-links become an ordered chiral model with Goldstone modes" is WRONG as a
  massless limit on the same orbit space: the in-plane electric field survives in the orbit metric and turns the Goldstone waves into
  plasmons with omega^2 -> 2 g^2 t. (The quotient metric does have an effect, in the charged directions.)
- [A7] Next: literature (Feynman 1981, Singer, Orland, Mondal, Karabali-Nair) to see what is known about (a), (b), (c).
- [A8] Correction to (c) of [A6]. The centre-valued field with all plaquettes -1 has stabiliser SU(2): it is a SINGULAR point of the orbit
  space, and there the O'Neill/orbit-volume term is unbounded and can hide the negative Hessian (toy case: sinh(kr)/r in R^3 has
  Delta log > 0 at 0, but r^2 sinh^2(kr)/r^2 is log-concave in r). So (c) as written proves something upstairs only.
  Repair: use the constant field T with links q_i = exp(pi T_i) in direction i (q_1,q_2,q_3 anticommute), L odd. All plaquettes are -1 again,
  the stabiliser is {+1,-1}, so [T] is a smooth point of the orbit space, and grad Omega(T) = 0 by symmetry. To be written as Theorem 3.
- [A9] Numerical check (GUIDE) of the formulas for the orbit-space Ricci tensor before they are used: script check_ricci.py, small lattices.
- [A10] Literature read (by a reading agent, from the arXiv HTML; the quotes from the later sections are second-hand). Orland hep-th/9607134:
  distance from the pure gauge point scales like s^((2-D)/2), potential like s^(4-D); no log-Hessian, no Bakry-Emery term. Mondal 2301.06996:
  the gap theorem ASSUMES a uniform positive bound on the regularised Bakry-Emery Ricci tensor of the vacuum "after the removal of the
  regulator", and expects the Hessian term to be non-negative where the potential has no flat directions. Neither paper mentions a cancellation or a failure of the criterion.
- [A11] GUIDE check done (scripts/check_ricci.py, 3^3 torus): Hess f(K_xi,y) = <M_{grad f} xi,y> holds to 5 digits at random fields; the
  orbit-space term Q_U(x)/|x|^2 lies in 0.46..0.55 at T, at a Haar-random field and at a small field. Suggests: the curvature of the
  orbit space is nearly the same number at EVERY field. That is provable (Lemma 2 below).

- [A12] Sections 1 to 8 written. Sentence after Theorem 5 corrected (average over the circle, not every flat field). Next: extract sections 2 to 6 without log and
  conclusions into for-referee.md and give it to one fresh referee.
- [A13] Referee is reading for-referee.md. Meanwhile: the "finite levels" remark after Theorem 2T was only ARGUED for the heat-kernel action. Replaced by Corollary 2T': box numbers that converge to a finite
  positive limit force a level of finite energy (steps (1) to (4)); proved relative to the record's Theorem 7. Search (standard) for an earlier proof that the curvature criterion fails for the vacuum at
  weak coupling: nothing found; the literature treats positivity as a hypothesis (Mondal) or works at strong coupling (Shen-Zhu-Zhu).
- [A14] Own test of Lemma 2(a) on one closed link (L = 1): it fails there, because the two endpoints of the link coincide. Hypothesis L >= 2 added in section 2; the proof uses two different endpoints.
- [A15] Literature, second reading (by a reading agent): Nair 2608.10133 (2+1 dimensions, "outlines of a proof") mentions the Bakry-Emery tensor in its introduction only, does not compute the Hessian or its sign,
  claims no cancellation. Shen 2611.39042 (3D lattice, two weak couplings excluded: "does not seem to apply to the case that all beta_p are large") and Dybalski-Tanimoto-Stottmeister 2612.00046 do not use the
  orbit-space curvature. None states that a curvature criterion fails at weak coupling or in 3+1 dimensions. So Theorems 1, 2, 2T, 4 are not on file or in what I could find; the integrated Bochner formula and O'Neill's
  formula behind them are standard, and the proofs are short.
- [A16] Referee report received (one fresh referee, bare text of sections 2 to 6; scripts in referee-work/). Verdict: no error in the main line of any proof; Lemma 1, Theorems 2 to 5 and Proposition 6 hold, Lemma 2(a) and
  Theorem 1 need L >= 2 (already found, A14), Theorem 2T lacked a proof for the version with a defect. All objections accepted. Changes: defect proof added (referee's argument, checked); headings of section 3, Theorem 2
  and Theorem 5 corrected; the remark on D = 4 was wrong and is replaced; "curvature" now says that the orbit volume is included; Theorem 4 extended to even L (referee's field, checked by me) and its relation to
  the literature stated more carefully; comment on tunnelling in Theorem 3 weakened; the examples in Proposition 6 restricted. The objection that the finite levels were cited for the wrong action had been met by Corollary 2T'
  (written after the referee's copy was made, so NOT refereed).
- [A17] Last reading. Elementary steps (1) to (3) of Corollary 2T' tested on the exactly solvable 2D Ising model in place of the gauge theory (GUIDE, scripts/check_fact.py): no violation at 5 couplings, 3 sizes.
  Corollary 2T' has been checked by me only. Weight per time step in Theorem 3 and constants in Theorem 4 (vii) written out; range g0^2 <= 1.8 now for all L >= 2. No Lean file was made: nothing here needed one.
- [B1] Second pass. Target: the first step marked as not following in section 9 (from "no curvature bound" to "geometry alone cannot do it"). Idea: functions of the traces of disjoint plaquettes reduce the SAME
  kinetic operator -Delta; there it is exactly a sum of particles in boxes (S^3 radial functions = Dirichlet interval). With a nearest-neighbour coupling as potential this is a lattice scalar field with a critical
  point. That would be a gapless Hamiltonian on the same orbit space with the same metric. To be proved with the standard inequalities (Griffiths, GHS/Lebowitz, infrared bound).
- [B2] Record checked for the idea of [B1]: drafts/stress.md A.4, remark 2, mentions critical one-component models planted in the Euclidean Wilson measure. There the coupling in time changes, so the kinetic operator (= the
  metric) is not kept. The Hamiltonian version with the metric kept is not on file. Constants computed (scripts/scalar_constants.py): I_3 = 0.4553, 0.389 s <= j_c <= 0.499 s for D = 3.
- [B3] GUIDE test of the inequalities on a ring of 4 sites (scripts/check_scalar_ring.py). First run showed gaps 1.13 at j = 0 and 0.42 at j = 0.15; the exact value at j = 0 is 1.5, so this was an error of the script (lost
  orthogonality in the Lanczos iteration), not of the theorem. Repaired, exact value now asserted in the script; all inequalities hold at 7 couplings.
- [B4] Theorem 8 written with full proof (section 7; tests, open points and hostile reading are now sections 8, 9, 10). Stronger than planned in [B1]: at the critical coupling the infinite-volume vacuum is unique and correlations decay,
  so the missing gap is not a degeneracy of vacua; and static charges are confined.
- [B5] Corollary 2T' improved: the light state can be taken centre neutral (positivity of the twisted traces Tr(C_k T^t)). This removes the reservation "may carry electric flux" of the first pass.
- [B6] Objection to my own theorem: "of course the gap can go if the magnetic energy is dropped". Part (f) added: the zeros of the potential and its germ at the flat fields can be kept as well (perturbation in sup norm on a fixed torus).
  Construction tested numerically (GUIDE, scripts/check_germ.py). Limits of (f) written next to it. Small potentials: Yarotsky's theorem (math-ph/0412040) should give that the gap survives for j << s; abstract read only, not used.
- [B7] Sections 1, 8, 9, 10 and the result line rewritten. The first step that does not follow has moved: it is now the step from "geometry alone" to the true magnetic energy at typical fields, which is the problem itself.
- [B8] One fresh referee (the only one of this pass) started on the bare text for-referee-2.md (sections 2, 6, 7 without my comments); checksums of all files taken before. Meanwhile wording: 0.39 to 0.50 g0^2 is the coupling constant j_c, not the
  height of the potential.
- [B9] Referee report on the second pass (for-referee-2.md; scripts and outputs in referee2-work/). Verdict: no step that fails in Theorem 2T, Corollary 2T' (given the record's Theorems 5 and 7), Theorem 8 (a) to (f) and Remark 8.2. One false
  statement: Remark 8.1 with the fraction of part (e) (six plaquettes per block leave out 26/b^3, not 13/(3b^3)). One insufficient reason: convexity in t does not control T -> infinity in step 1. Both confirmed by my own check
  (scripts/check_referee2.py) and repaired. Also taken over: the better constant 3s/16 in (a) (checked), which observables (c) is about, free boxes, j = 0, closed spectrum, wording in Corollary 2T', and the warning not to merge the properties of
  different twins. The referee did not check the record's Theorems 5 and 7, and read the infrared bound and the GHS class in secondary sources (math-ph/0610025, arXiv 2609.08980).
- [B10] Own last reading: "a proof must use the magnetic energy at typical fields" was more than Theorem 8 gives. Corrected in sections 1, 7, 9: a proof must use a property that fails in each twin; typical fields are the candidate I expect.
- [B11] End of the second pass. STOP created, with the reason and with what is not covered by the review. The scripts edit_*.py, insert_sec7.py, apply_referee*.py, finalize.py, make_referee2.py in scripts/ are one-off text edits: do not rerun.

---------------------------------------------------------------------------------------------------------------------------------------
## 1. What is claimed

The question: does the curvature of the space of gauge fields modulo gauge transformations force the gap in four dimensions (D = 3 space dimensions)?

**Not alone (Theorem 8, PROVED).** On exactly the same orbit space, with the same metric and the same electric term, there is a local, bounded, gauge-invariant, centre-neutral potential, a nearest-neighbour coupling with constant j_c = 0.39 to 0.50
times g0^2 for D = 3 (energy at most 1.24 g0^2 per pair of neighbours), for which the infinite-volume lattice theory has one vacuum, confines static charges linearly and has NO mass gap; this for every g0, every cutoff and every D >= 2. A variant on tori keeps the zeros of the magnetic energy, its germ at the flat fields and its
exact form on all but a small fraction of the plaquettes: no bound on the gap that is uniform in the torus follows from these either (for this variant confinement and a single infinite-volume vacuum are not shown). Reason: the metric does not know which function is the potential.

**Where a curvature argument breaks for the true magnetic energy (Theorems 1, 2, 2T, PROVED; Corollary 2T' relative to the record).** "Curvature" means here the tensor that enters the spectrum of the kinetic operator on gauge-invariant functions: the
Bakry-Emery Ricci tensor of the orbit space B with the image of Haar measure, that is curvature plus the effect of the volume of the orbits. With a cutoff a the curvature term is a number of order one times g0^2/a (at every field, for boxes with frozen
boundary: Lemma 2). A finite mass is infinitely small compared with that when a/g0^2 -> 0, as asymptotic freedom demands for D = 3. So in the vacuum the curvature term is cancelled by the Hessian of log(vacuum functional), averaged along the light states,
up to the relative accuracy a m/g0^2 (Theorem 1). Every argument that bounds the Hessian term by a fixed fraction of the curvature would exclude all states of finite energy (Theorems 2, 2T). Relative to the record this happens in a box of fixed physical
size in the Euclidean SU(2) theory, for a centre-neutral state, with an uncancelled fraction that is exponentially small in beta (Corollary 2T').
Without any assumption: no fixed fraction holds for all boxes and couplings (Theorem 3), and the pointwise criterion is false for the true lattice vacuum at a smooth point of the orbit space (Theorem 4).

What this is not: it does not decide whether Yang-Mills theory has a gap, and it is not a step of a proof of the gap. It says what such a proof cannot be made of: it must use a
property that fails in each of the twins of section 7. The natural candidate is the magnetic energy at typical fields (ARGUED, not a consequence of the theorem).

## 2. Setting

Torus (Z/L)^D, D >= 2, L >= 2 (so every link has two different endpoints; Lemma 2(a) is false for L = 1: f = (1/2)tr U on one closed link has Hess f = 0, grad f != 0 at tr U = 0);
E = positively oriented links, P = plaquettes, |E| = D L^D, |P| = D(D-1)/2 L^D; C = SU(2)^E with Haar measure dU.
T_a = -i sigma_a/2, [T_a,T_b] = eps_abc T_c, <X,Y> = -2 tr XY, so (T_a) is orthonormal and exp(theta T_a) has period 4 pi. Tangent vectors
are written in left trivialisation, U_l exp(s x_l), x = (x_l) in su(2)^E. -Delta has eigenvalue j(j+1) on spin j; the metric is
bi-invariant, nabla_X Y = [X,Y]/2 for left-invariant fields, and Ric = 1/2 (each link is a 3-sphere of radius 2).
Gauge group SU(2)^sites, (gU)_(x,i) = g_x U_(x,i) g_(x+i)^-1. B = C/gauge, the orbit space.

  H = (s/2)(-Delta) + t V,   V(U) = sum_p (1 - (1/2) tr U_p),   s = g0^2, t = 4/g0^2  (Kogut-Susskind); energies are H/a.

H has compact resolvent and exp(-tau H) is positivity improving, so the ground state Omega > 0 is unique, smooth, and invariant under every
symmetry of H (gauge, lattice, centre). mu = Omega^2 dU, normalised; E[.] is its expectation; E_0 the ground energy.
  Lf := Omega^-1 (2/s)(H - E_0)(Omega f) = -Delta f - 2<grad log Omega, grad f>,   E[f Lh] = E<grad f, grad h>.
A gauge-invariant eigenfunction Lf = lambda f is a state of excitation energy (s/2a) lambda. lambda_1 = lowest non-zero one.

For xi in su(2)^sites let K_xi be the infinitesimal gauge transformation, (K_xi)_l = Ad(U_l^-1) xi_v - xi_w for l = (v,w); D_U: xi -> K_xi(U);
N = N_U = D_U* D_U (covariant Laplacian, 0 <= N <= 4D). Horizontal = orthogonal to all K_xi. P_H, P_V the projections.
M_x xi := nabla_x K_xi. From nabla_X Y = [X,Y]/2:  (M_x xi)_l = -(1/2)[x_l, R_l xi],  R_l xi := Ad(U_l^-1) xi_v + xi_w.
Regular point: stabiliser {+1,-1}; the regular points are open, dense and of full measure, and B is a smooth manifold there.

## 3. The curvature term is of cutoff size

**Lemma 1 (PROVED; O'Neill's formula in Bochner form).** Let f be smooth and gauge invariant, U regular, x = grad f(U). Then
  |Hess f|^2 = |Hess f restricted to horizontal|^2 + Q_U(x),   Q_U(x) = 2 |P_H M_x N^(-1/2)|^2 + |P_V M_x N^(-1/2)|^2  (Hilbert-Schmidt),
and the Bakry-Emery Ricci tensor of the orbit space B with the image of mu is, on horizontal x,
  Ric_{B,mu}(x,x) = (1/2)|x|^2 + Q_U(x) - 2 Hess log Omega (x,x).
Proof. The flow of K_xi consists of isometries that preserve f, so [K_xi, grad f] = 0 and nabla_{K_xi} grad f = nabla_{grad f} K_xi = M_x xi.
Hence Hess f(K_xi, .) = <M_x xi, .>. The vectors D_U N^(-1/2) e_j are an orthonormal basis of the vertical space; splitting the
Hilbert-Schmidt norm into HH, 2 x HV and VV parts gives Q_U. L maps gauge-invariant functions to gauge-invariant functions, so
Gamma_2 = |Hess f|^2 + ((1/2) - 2 Hess log Omega)(grad f, grad f) is also the Gamma_2 of the quotient; the Hessian of f on B is the
horizontal block (O'Neill). Subtract. Every covector at a regular point of B is the differential of an invariant function. QED

**Lemma 2 (PROVED; pinching).** (a) On the torus, at every regular U and horizontal x:  Q_U(x) >= |x|^2/(4D). Consequently
|Hess f|^2 >= |grad f|^2/(4D) everywhere on C for every smooth gauge-invariant f.
(b) D >= 3. Take a finite box with gauge transformations equal to 1 on the boundary (then the gauge group acts freely and B is a smooth compact
manifold). For EVERY field U and every horizontal x
  Q_U(x) <= (4 G(0) - 1/D) |x|^2,   G = Green function of -Delta on Z^D;   D = 3: G(0) = 0.25273..., 4G(0) - 1/3 = 0.6776...
So for these boxes the curvature term (1/2)|x|^2 + Q_U(x) lies between 1/2 and 1.178 times |x|^2 in D = 3, for all fields and all box sizes; in energy units between 1/2 and 1.178 times g0^2/(2a).
(This tensor contains the volume of the orbits. The Ricci tensor of B alone is (1/2)|x|^2 - sum_v (1/4)|[x,v]|^2 + 3|P_H M_x N^(-1/2)|^2, v an orthonormal basis of the vertical space. On the torus the upper bound
fails: near fields with a larger stabiliser N has small eigenvalues and Q_U is unbounded.)
Proof. (a) Q_U(x) >= tr(N^-1 M_x* M_x) >= (4D)^-1 tr M_x* M_x, as N <= 4D. The components of M_x xi on different links are orthogonal, and
sum_a |[x_l, T_a]|^2 = 2|x_l|^2, so tr M_x* M_x = sum_l (1/4)(2 + 2)|x_l|^2 = |x|^2 (two endpoints per link). The last claim follows by
Lemma 1 and density of regular points.
(b) Q_U(x) <= 2 tr(N^-1 M_x* M_x) = 2 sum_l (1/4) tr( ad_{x_l} R_l N^-1 R_l* ad_{x_l}* ) <= sum_l |x_l|^2 |R_l N^-1 R_l*|. Now N = 2D - A_U on the
interior sites, where A_U is a sum of parallel transports, and N^-1 = sum_n A_U^n/(2D)^(n+1). The norm of the (v,w) block of A_U^n is at most
the number of n-step paths from v to w in Z^D, so |N^-1(v,w)| <= G(v-w). Hence |R_l N^-1 R_l*| <= 2G(0) + 2G(e_1) = 4G(0) - 1/D, because
2D(G(0) - G(e_1)) = 1. (Links with one endpoint on the boundary give less.) QED
Remark. In D = 2 the proof gives (1/2 pi) log L in place of G(0). For flat fields the logarithm is really there; for other fields Q_U can stay bounded (referee, numerically: constant links exp(2 T_i)).

## 4. The budget

**Theorem 1 (PROVED).** Let f be a gauge-invariant eigenfunction, Lf = lambda f, lambda > 0. Then
  2 E[Hess log Omega(grad f, grad f)] = E[ |Hess f|^2 + (1/2)|grad f|^2 ] - lambda E|grad f|^2 ,                                        (1)
and E[|Hess f|^2 + (1/2)|grad f|^2] >= k_D E|grad f|^2 with k_D = 1/2 + 1/(4D). Therefore
  2 E[Hess log Omega(grad f, grad f)] / E[ |Hess f|^2 + (1/2)|grad f|^2 ]  >=  1 - lambda/k_D .                                         (2)
Proof. Integrated Bochner formula on the closed manifold C with weight Omega^2: E(Lf)^2 = E[|Hess f|^2 + ((1/2) - 2 Hess log Omega)(grad f,grad f)].
The left side is lambda^2 E f^2 = lambda E|grad f|^2. The lower bound is Lemma 2(a). QED
Since |Hess f|^2 >= Q_U(grad f), also 2 E[Hess log Omega(grad f,grad f)] >= (1 - lambda/k_D) E[(1/2)|grad f|^2 + Q_U(grad f)]: the comparison with the curvature term alone.
In words: along a light state the vacuum functional is, on average, log-CONVEX, and it uses up the whole curvature term except the fraction lambda/k_D.

**Theorem 2 (PROVED; what a uniform curvature bound would exclude).** Let c > 0, K >= 0 and suppose
  (CI)   E(Lf)^2 >= c E|grad f|^2 - K E f^2     for all smooth gauge-invariant f.
(a) Then every eigenvalue lambda of L on gauge-invariant functions satisfies lambda (c - lambda) <= K. With K = 0: lambda_1 >= c.
(b) (CI) follows from each of: Ric_{B,mu} >= c pointwise at the regular points (K = 0); the margin inequality
  CM(theta):  2 E[Hess log Omega(grad f,grad f)] <= theta E[|Hess f|^2 + (1/2)|grad f|^2],  theta < 1   (c = (1-theta) k_D, K = 0);
  the same with an extra + K E f^2 on the right (c = (1-theta) k_D).
(c) Let a_n -> 0 with couplings g_n and boxes L_n, and let there be gauge-invariant eigenstates of excitation energy E_n in [M_1, M_2],
  0 < M_1 <= M_2 < infinity. If a_n/g_n^2 -> 0, then in (CI) with K = 0 necessarily c_n <= 2 a_n M_2/g_n^2 -> 0, and in CM
      1 - theta_n <= 2 a_n M_2/(k_D g_n^2) -> 0.
  If c is kept fixed, the defect must satisfy (g_n^2/2a_n) K_n/c >= E_n/2 for large n: it is at least of the size of every physical energy that occurs.
Proof. (a) Insert the eigenfunction: lambda^2 >= c lambda - K. (b) First: Gamma_2 >= Ric_{B,mu}(grad f,grad f) by Lemma 1. Others: Bochner
and Lemma 2(a). (c) lambda_n = 2 a_n E_n/g_n^2 -> 0 and (a). QED
How much is in this. (a) is an equivalence: E(Lf)^2 - cE|grad f|^2 + K E f^2 = sum over eigenvalues of (lambda^2 - c lambda + K)|f_lambda|^2. So (CI) holds if and only if no eigenvalue lies strictly between the roots; for
K >= c^2/4 it is always true and empty. With K = 0, (c) says no more than: the gap in units of g0^2/2a tends to 0. The content is the link with (b) and Lemma 2: this is the quantity that a curvature bound controls.
Where the dimension enters: only through the hypothesis a_n/g_n^2 -> 0.
  D = 3: asymptotic freedom, g0^2 ~ 1/log(1/a), so a/g0^2 -> 0 and the margin must close.
  D = 2: g0^2 = e^2 a, so a/g0^2 = 1/e^2: a fixed margin is compatible with a finite mass (the Feynman / Karabali-Nair case).
  D = 1: g0^2 = e^2 a^2: a/g0^2 -> infinity. V = 0, Omega = 1; the gap is the curvature term, there entirely the orbit-volume part (B is an interval).
  D = 4: no continuum limit of this kind is known. (My first text said "a/g0^2 -> 0 as well"; that was wrong: at fixed e^2 the lattice coupling g0^2 = e^2/a grows and the lattice theory is strongly coupled.) In the massless
  phase expected at weak coupling, lambda_1 -> 0 as L -> infinity at fixed a, and the margin closes for that reason, with the same curvature term (Lemma 2: 1/2 to 0.87).

## 5. Three statements that assume nothing about a continuum limit

**Theorem 3 (PROVED; no margin holds for all boxes and couplings).** D = 3, L even, 12 g0^2 L^4 <= 1. Then lambda_1 <= 2/L on gauge-invariant
functions. Hence CM(theta) on that box forces 1 - theta <= (24/7)/L, and no theta < 1 (no c > 0 with K = 0 in (CI)) works for all L and g0, although the
curvature term is >= (7/12)|x|^2 on every one of these orbit spaces.
Proof. Write p(y) = (1/2) tr P(y), P(y) = Polyakov line in direction 1 through y in (Z/L)^2, pbar = L^-2 sum_y p(y).
 1. E_0 <= 6|E|. Trial state prod_l Z^(-1/2) exp(b (1/2)tr U_l), b = 16/g0^2. With z = 1 - (1/2)tr U_l the law of z has density proportional to
    exp(-2bz) sqrt(z(2-z)); since sqrt(2-z) decreases, E z <= 3/(4b). |grad (1/2)tr U|^2 = z(2-z)/4 <= z/2 gives kinetic energy <= (s/2)(3b/8) per
    link. |U_p - 1| <= sum over its 4 links of |U_l - 1| (quaternion norm, |q-1|^2 = 2(1 - Re q)) gives 1 - (1/2)tr U_p <= 4 sum z_l, so potential
    energy <= 12 t/b per plaquette. With |P| = |E|: 3 + 3 = 6 per link.
 2. t E V <= E_0, so by symmetry E(1 - (1/2)tr U_p) <= (3/2) g0^2 for each plaquette.
 3. For neighbouring y, y': P(y) = product of L factors p_j v_j with W P(y') W^-1 = product of the v_j, p_j plaquettes. So |p(y) - p(y')| <= sum_j |p_j - 1| and
    E|p(y)-p(y')|^2 <= L^2 * 2 * (3/2) g0^2. Any two y, y' are at most L steps apart: E|p(y)-p(y')|^2 <= 3 g0^2 L^4.
 4. E p(y)^2 >= 1/4. Indeed p^2 = (1 + chi_1(P))/4, chi_1 = character of spin 1, and E chi_1(P) >= 0 by reflection in the site planes x_1 = 0, L/2:
    P = AB with A, B the two halves; the reflection takes A to B^-1, so chi_1(P) = sum_mn R_mn(A) R_mn(A reflected). E[.] is the limit tau -> infinity,
    then time step eps -> 0, of a path measure whose weight is, per time step, (heat kernels, one per link) x exp(-eps t V), and no plaquette crosses the planes; given the path of
    the links in the planes, the two sides are independent mirror images, so each term is the mean of a square.
 5. E pbar^2 = mean over y,y' of (E p(y)^2 + E p(y')^2 - E(p(y)-p(y'))^2)/2 >= 1/4 - (3/2) g0^2 L^4 >= 1/8. E pbar = 0 (centre symmetry).
 6. |grad_l p(y)|^2 = (1 - p(y)^2)/4 for the L links of the line, so |grad pbar|^2 <= L^-4 L^2 L/4 = 1/(4L). lambda_1 <= (1/(4L))/(1/8). QED
What it does not say. The trial state is odd under the centre symmetry and the boxes are tiny in physical units. The bound comes from the inertia of the zero mode: in D dimensions the same count gives 2 L^(2-D), empty for D = 2.
The centre-odd level is expected to close in D = 2 too, by tunnelling (ARGUED). So Theorem 3 must not be read as a difference between D = 2 and D = 3.

**Theorem 4 (PROVED; the pointwise criterion is false for the true lattice vacuum).** D = 3. L odd: let T be the field U_(x,i) = q_i := exp(pi T_i) = -i sigma_i. (Even L: see the end.)
Then [T] is a smooth point of the orbit space, grad Omega(T) = 0, and Ric_{B,mu} at [T] has an eigenvalue at most
        6 G_L - 8/g0^4      (also at most 6 G_L + 12/g0^2 - 16/g0^4),
  G_L = L^-3 sum_k [2 sum_i (1 - cos k_i)]^-1, k_1 in (2pi/L)Z, k_2,k_3 in (2pi/L)(Z+1/2).   G_L < 0.41 for all odd L, G_L -> 0.2527.
So for g0^2 <= 1.8 it is negative for every odd L, and it tends to -infinity as g0 -> 0. No bound Ric_{B,mu} >= c > 0, and no bound from below that is uniform
in g0, holds on the lattice at weak coupling.
Proof. (i) q_i q_j = - q_j q_i for i != j: every plaquette of T is -1, V(T) = 2|P|.
(ii) A gauge transformation that fixes T satisfies g_{x+i} = q_i^-1 g_x q_i; around the cycle g_x commutes with q_i^L = +- q_i (L odd) for i = 1,2,3, so g = +-1: regular.
(iii) Conjugation of all links by q_k followed by multiplication of all links of the directions i != k by -1 fixes T and is a symmetry of H. On tangent vectors at T it acts by
x_l -> Ad(q_k) x_l. The Ad(q_k), k = 1,2,3, are the three diagonal matrices diag(+,-,-), diag(-,+,-), diag(-,-,+): no common fixed vector. So grad log Omega(T) = 0.
(iv) From H Omega = E_0 Omega: Delta log Omega (T) = Delta Omega/Omega (T) = (2/s)(t V(T) - E_0) >= (2/s)(2t|P| - t|P|) = 24 L^3/g0^4, as E_0 <= <1,H 1> = t|P|, |P| = 3L^3.
(With E_0 <= 6|E| instead: >= (48/g0^4 - 36/g0^2)L^3.) As grad log Omega(T) = 0, Hess log Omega(K_xi, .) = 0 at T by Lemma 1's argument, so the trace over horizontal
directions is the full trace.
(v) sum over an orthonormal basis x of |M_x xi|^2 = (1/2) sum_l |R_l xi|^2 = 2D|xi|^2 - (1/2)<xi,N xi>. So the trace of Q_T over horizontal x is at most
2 tr N^-1(2D - N/2) = 12 D L^3 G_L - 3L^3 (D = 3: (36 G_L - 3)L^3), since at T the colour component a of N is sum_i (2 - 2 eps_ia cos k_i), eps_ia = +1 if a = i, -1 otherwise,
and k -> k + pi turns periodic momenta into half-integer ones for L odd; so tr N^-1 = 3 L^3 G_L.
(vi) dim(horizontal) = 9L^3 - 3L^3 = 6L^3. Trace of Ric_{B,mu} <= 3L^3 + (36G_L - 3)L^3 - 48 L^3/g0^4; divide by 6L^3.
(vii) G_L = int_0^inf h a^2 dtau with h, a the periodic / antiperiodic heat kernels at 0 on Z/L. h <= p(0) + 1/L, 0 < a <= p(0), p = heat kernel on Z (decreasing in |m|). So
G_L <= G(0) + L^-1 L^-2 sum_{k,k' half-integer} [2(1-cos k)+2(1-cos k')]^-1 <= 0.2528 + L^-1 (0.735 + (1/2) log((L+1)/2)), using 2(1-cos k) >= 4k^2/pi^2: with k = 2pi(n+1/2)/L the
second term is <= (1/4L) sum_{n,m=0}^{(L-1)/2} [(n+1/2)^2+(m+1/2)^2]^-1, the term n = m = 0 is 2, and the rest is <= 2 sum_{n>=1} (n+1)/(n+1/2)^2 <= 2 log((L+1)/2) + 0.94. This is < 0.41 for L >= 11, and the finite sums for
L = 2,...,10 are between 0.187 and 0.241 (scripts/green_twist.py, check_even_twist.py). G_L -> G(0): the upper bound and Fatou's lemma. QED
Even L (extension proposed by the referee, checked by me, scripts/check_even_twist.py): let T have links q_i on the slice x_i = 0 and 1 elsewhere, times a field of signs with all plaquettes -1. Then V(T) = 2|P|(1 - 1/L^2); in (iii)
multiply by -1 only the links (x,i) with x_i = 0, i != k; stabiliser and N are as before. So for even L there is a smooth point of B where Ric_{B,mu} has an eigenvalue <= 6 G_L - (8/g0^4)(1 - 2/L^2), again with G_L < 0.41. For g0^2 <= 1.8 this is negative for every even L as well (L = 2: 1.125 - 4/g0^4).
What it refutes: the lattice form of the assumption "Bakry-Emery tensor of the vacuum >= c > 0 on the whole orbit space" at weak coupling. The conditional theorem in the literature (Mondal 2301.06996) makes this assumption
after its own regulator is removed; T has no counterpart among smooth continuum fields, so his assumption is not literally refuted. The effect is not special to D = 3: for D = 2 the field (q_1,q_2) gives the average eigenvalue
<= (8/3)(2G_pa + G_aa) - 1/2 - 16/(3 g0^4), G_pa, G_aa the two-dimensional analogues of G_L with one or two half-integer momenta (they grow like log L).

**Theorem 5 (PROVED; on the circle of flat fields the Hessian averages to zero).** Any D >= 2, L, and ANY positive smooth function Omega on C invariant under gauge and centre transformations. On the
circle of flat fields c(theta): U_(x,1) = exp(theta T_3), all other links 1, one has V = 0 and
   (1/period) int [ (1/2)|c'|^2 - 2 Hess log Omega(c',c') ] dtheta = (1/2)|c'|^2.
Proof. c is a geodesic, c' = T_3 on the links of direction 1, horizontal. c(theta + 4pi/L) is gauge equivalent to c(theta) by g_x = exp(4 pi x_1 T_3/L). Along a geodesic
Hess log Omega(c',c') = (log Omega(c))'', and the integral of the second derivative of a periodic function is 0. QED
So no vacuum functional can cancel the curvature term on average over this circle, in any dimension, with or without a gap, while by Theorem 1 it is cancelled on average along the light states: an average over flat fields
says nothing about the light states. (My first heading, "smooth fields never see the cancellation", was wrong pointwise: the referee finds, numerically, a negative integrand at holonomy angle pi for the vacuum of the one-site
D = 2 model at g0^2 <= 1.5. Also, these fields are reducible, so Ric_{B,mu} itself is not defined on the circle. For U(1) the term (1/2)|c'|^2 is absent.)

**Proposition 6 (PROVED; no cutoff, no scale).** On R^D the dilation (d_s A)(x) = s A(sx) maps gauge orbits to gauge orbits, multiplies the L^2 metric by s^(2-D) and the magnetic
energy by s^(4-D). Hence for D != 2 the orbit space is isometric to itself with the metric multiplied by any positive constant. Every number in [0,infinity] that is attached to
Riemannian (or metric) spaces in an isometry-invariant way and scales with a non-zero power of the metric (inverse squared diameter, bounds on the sectional curvature) is therefore 0 or
infinity on it. (Ricci tensor, Laplacian and Cheeger constant need a regulator or a measure in infinite dimensions; for them this is only a formal statement.) Only for D = 2 can it be a finite non-zero number, in units of e^2.
Proof. |d_s a|^2 = s^2 int |a(sx)|^2 dx = s^(2-D)|a|^2; F scales by s^2; d_s intertwines g(x) with g(sx). QED   (The scaling of distances is in Orland's paper.)

## 6. The same budget for the Euclidean lattice theory (transfer matrix)

**Theorem 2T (PROVED).** Let W be a smooth gauge-invariant function on C, tau = g0^2/2, T = exp(-W/2) exp(tau Delta) exp(-W/2) (for W = - sum_p log k_tau(U_p), k = heat kernel,
this is the transfer matrix of the isotropic heat-kernel lattice action in D+1 dimensions). T Phi = Lam Phi the ground state, Psi = exp(-W/2) Phi, Psi_sig = exp(sig Delta) Psi,
nu_sig = Lam^-1 Psi_sig Psi_(tau-sig) dU for 0 <= sig <= tau. These are probability measures, nu_0 = nu_tau = Phi^2 dU. Let T(Phi f) = exp(-aE) Lam Phi f with f gauge invariant and
not constant, f_sig = exp(sig Delta)(Psi f)/Psi_sig. Then
  int_0^tau int 2 Hess log Psi_sig (grad f_sig, grad f_sig) dnu_sig dsig = int_0^tau int [ |Hess f_sig|^2 + (1/2)|grad f_sig|^2 ] dnu_sig dsig - (1/2)(1 - exp(-2aE)) int |grad f|^2 dnu_0 .
If int [ |Hess h|^2 + ((1/2) - 2 Hess log Psi_sig)(grad h, grad h) ] dnu_sig >= c int |grad h|^2 dnu_sig for all sig and all smooth gauge-invariant h, then aE >= c g0^2/2.
With a defect: if the left side is >= c int |grad h|^2 dnu_sig - K int h^2 dnu_sig for all sig and h, then lambda (c - lambda) <= K for lambda := 2aE/g0^2.
Hence Theorem 2 holds for the Euclidean theory with log Omega replaced by log Psi_sig: a margin 1 - theta implies 1 - theta <= 2aE/(k_D g0^2).
Proof. Psi_tau = Lam exp(W/2) Phi, so Psi_0 Psi_tau = Lam Phi^2 and f_tau = exp(-aE) f. (d_sig - Delta)(Psi_sig f_sig) = 0 gives d_sig f_sig = A_sig f_sig, A_sig = Delta + 2 grad log Psi_sig . grad.
Integration by parts: d/dsig int g dnu_sig = int (d_sig - A_sig) g dnu_sig. With g = |grad f_sig|^2 Bochner's formula gives (d_sig - A_sig) g = -2 Gamma_2^sig(f_sig). So
F(sig) = int |grad f_sig|^2 dnu_sig has F' = -2 int Gamma_2^sig(f_sig) dnu_sig and F(tau) = exp(-2aE) F(0): the identity. Under the hypothesis F' <= -2cF, so exp(-2aE) <= exp(-2c tau).
Defect (argument of the referee, checked by me): G(sig) = int f_sig^2 dnu_sig has G' = -2F, and F' <= -2cF + 2KG. So R = F/G satisfies R' <= 2(R^2 - cR + K). R(0) = R(tau), because F and G both change by exp(-2aE), and the mean of R over
[0,tau] is -(1/2 tau) log(G(tau)/G(0)) = aE/tau = lambda. So R takes the value lambda. If lambda^2 - c lambda + K < 0, R would decrease strictly at each passage through lambda, impossible with equal end values. QED
**Corollary 2T' (PROVED relative to drafts/one-coupling.md, Theorem 7 and Theorem 5, and so relative to the unrefereed inputs named there; the step from box numbers to a level is proved here).** Take
the isotropic heat-kernel action of SU(2) in four Euclidean dimensions. There are x > 0 and C such that for all large beta, with n the integer nearest to x xi_a(beta) (beta is normalised as in the record: -log of the plaquette weight = beta (1 - (1/2)tr U) + higher order at U = 1, so beta = 2/tau + O(1)), at least one of the
space tori with sides in {2n, 4n} carries a gauge-invariant and CENTRE-NEUTRAL excitation (no electric flux) of energy aE <= C/xi_a(beta). On that torus every margin satisfies 1 - theta <= C' beta/xi_a(beta), also if the
margin inequality is asked for centre-neutral functions only, and log xi_a(beta)/beta -> 3 pi^2/11.
So in a box of fixed physical size the vacuum cancels the curvature up to a fraction that is exponentially small in beta.
Proof. For the transfer matrix on the space torus w let lambda_1 > lambda_2 >= ... be the eigenvalues on gauge-invariant functions, S(t;w) = sum_(i>=2) (lambda_i/lambda_1)^t, g(t;w) = log(1 + S(t;w)).
Box number: D(n) = sum_j 2^(3-j) p_j with p_j = 2g(n;w_j) - g(2n;w_j) >= g(n;w_j), w_j having j sides 2n and 3-j sides n. So g(n;(2n,2n,2n)) <= D(n).
 (1) Fact of section 7.7 there (re-derived by me: monotonicity of (Tr T^h)^(1/h), convexity of log lambda_1 in a side, symmetry of Z): (b-t) g(t;(h,c)) <= (h-t) g(t;(b,c)) for t < b < h. With t = n,
     b = 2n, h = 4n, applied to each long side: g(n;w) <= 27 D(n) for every w with sides in {2n,4n}.
 (2) Lemma 7.9 there at size 2n: D(2n)/16 <= F((2n)) <= sum of g(2n;w) over four such w. So g(2n;w) >= D(2n)/64 for one of them, that is 1 + S(2n;w) >= exp(D(2n)/64).
 (3) Neutral part. For k in {0,1}^3 let C_k change the sign of the links that cross the slices y_i = 0 with k_i = 1. C_k commutes with T and with gauge transformations, and T^t has a positive kernel, so Tr(C_k T^t) > 0 on gauge-invariant functions.
     The trace over the sector of electric flux e is (1/8) sum_k (-1)^(k.e) Tr(C_k T^t), so it is largest for e = 0, and the neutral trace is >= 1/8 of the whole. The lowest level is neutral. With S_0 = the sum over the other neutral levels:
     1 + S_0(t;w) >= (1 + S(t;w))/8. If lambda_2^0 is the second neutral eigenvalue, S_0(2n;w) <= (lambda_2^0/lambda_1)^n S_0(n;w) <= (lambda_2^0/lambda_1)^n exp(27 D(n)) by (1).
 (4) Theorem 7: D(n) -> DD(x), D(2n) -> DD(2x) as beta -> infinity (DD = the limit function); DD is finite and continuous, and DD(y) -> infinity for y -> 0. Choose x with DD(2x) >= 178 > 64 log 16. For large beta then 1 + S(2n;w) >= 16,
     so S_0(2n;w) >= 1 and n log(lambda_1/lambda_2^0) <= 27 D(n) -> 27 DD(x).
The test functions of Theorem 2T may be restricted to the neutral sector, because exp(sig Delta), W and Psi are centre symmetric. Theorem 2T with tau = (2/beta)(1+o(1)) gives c <= aE/tau <= C' beta/xi_a(beta). QED
Earlier trace in the record: drafts/stress.md, section 7, item 19, one sentence without proof ("at one site it is cancelled by the magnetic energy at leading order").

## 7. The metric alone cannot force a gap: a gapless Hamiltonian on the same orbit space

(No theorem has the number 7 here, because "Theorem 7" of drafts/one-coupling.md is cited in section 6.) Notation of this section: D >= 2, s > 0 arbitrary, b >= 2 an integer. For x in Z^D let p_x be the
plaquette in the (1,2)-plane with lowest corner bx; two different p_x have no link and no site in common. u_x = (1/2)tr U_(p_x), theta_x = arccos u_x in [0,pi], phi_x = theta_x - pi/2 = - arcsin u_x.
phi_x is a gauge-invariant, centre-neutral, continuous function of four links, |phi_x| <= pi/2. Let Lam be a finite box in Z^D with its nearest-neighbour bonds ("free"), or Lam = X_M = (Z/M)^D, M >= 4 even
("periodic", gauge lattice = torus of side bM). For a free box the gauge lattice is any finite box, with free boundary, that contains the p_x. On L^2(C) let

  H_j = (s/2)(-Delta) + V_j,    V_j = - j sum_<xy> phi_x phi_y,    j >= 0.

Same configuration space, gauge group, orbit space, metric, curvature, strata and kinetic operator as in section 2; only the potential is another one. It is continuous, gauge invariant, centre neutral, of finite range,
bounded by j D pi^2/4 per block, invariant under translations by b, and reflection positive in the planes midway between neighbouring p_x.

**Theorem 8 (PROVED; CITED inside: the inequalities of Griffiths-Ginibre, Ellis-Monroe-Newman and FKG, and the infrared bound of Froehlich-Simon-Spencer).** There is a number kappa_D that depends only on D,
1.169/D <= kappa_D <= (I_D/0.6449)^2 with I_D = int d^Dk/(2 pi)^D [2 sum_i (1 - cos k_i)]^(-1/2)  (D = 3: 0.389 <= kappa_3 <= 0.499), such that for j_c = kappa_D s:
(a) Reduction. The functions of (theta_x) form a closed subspace Rad of L^2(C) that reduces H_j and contains the vacuum. On Rad, H_j is unitarily equivalent to the lattice scalar field
      h = sum_x ( -(s/2) d^2/dphi_x^2 - s/2 ) - j sum_<xy> phi_x phi_y   on L^2([-pi/2,pi/2]^Lam), Dirichlet conditions.
    On the orthogonal complement of Rad in L^2(C), gauge invariant or not, H_j >= E_0 + 3s/16.
(b) Tori. The vacuum on X_M is unique and strictly positive. The gap delta_M(j) on gauge-invariant, centre-neutral functions satisfies delta_M(j_c) -> 0 for M -> infinity, and
      limsup_M delta_M(j) <= (2 D s (j_c - j))^(1/2)   for j < j_c.
(c) Infinite volume. For 0 <= j <= j_c the vacuum expectation values of the time-ordered products of the phi_x converge as Lam -> Z^D (free boxes). The limit theory of the phi_x has a Hamiltonian H >= 0 with exactly ONE vacuum, and
    truncated correlations of functions of finitely many phi_x(t_i) tend to 0 at large separation in time or space. (All other states on the links lie >= 3s/16 above the vacuum in every finite box, by (a).) At j = j_c there is spectrum in (0,m) for every m > 0. For j < j_c there is spectrum in (0, (2 D s (j_c - j))^(1/2)].
(d) Confinement. For all j >= 0: on functions with a static charge (spin 1/2) at two sites whose distance in some lattice direction is R, H_j >= E_0 + (3s/8)(R(1 - 1/b) - 1).
(e) Kogut-Susskind potential almost everywhere. Let t >= 0 and add t(1 - u_p) for all plaquettes p that have no link in common with any p_x. On the tori the vacuum is still unique and positive, and the bounds of (b) for the gap
    stay true with the same j_c. The plaquettes left out are a fraction <= 13/(3b^3) of all (D = 3).
(f) Same zeros, same germ at the flat fields. Let t > 0. For every delta > 0 there are a torus, a number eta > 0 and a continuous, gauge-invariant, centre-neutral potential V' whose range and size do not depend on delta, such that
    V' >= 0; V'(U) = 0 if and only if all plaquettes are 1; V'(U) = t sum_p (1 - u_p), the full Kogut-Susskind potential, whenever all 1 - u_p are <= eta; V' has the unchanged term t(1 - u_p) for all plaquettes except the fraction
    in (e); and the gap of (s/2)(-Delta) + V' on gauge-invariant, centre-neutral functions is < delta.

Proof of (a). theta_x is half the distance of U_(p_x) from 1, so |grad_l theta_x|^2 = 1/4 for each of the four links of p_x. For fixed other links Delta_l acts on a function of U_(p_x) as the Laplacian of SU(2) (bi-invariance);
on class functions this is (1/4)(d^2 + 2 cot(theta) d). So on functions of theta: -Delta = - sum_x (d_x^2 + 2 cot(theta_x) d_x). The U_(p_x) are independent and Haar distributed, so the products of characters
prod_x sin(n_x theta_x)/sin(theta_x), n_x = 1,2,..., are an orthonormal basis of Rad, with -Delta = sum_x (n_x^2 - 1). Multiplication by prod_x (2/pi)^(1/2) sin(theta_x) takes them to the Dirichlet basis of [0,pi]^Lam. V_j is a
bounded function of theta. exp(-TH_j) is positivity improving on L^2(C), and so is exp(-Th) on Rad; two positive ground states are not orthogonal, so they agree.
Complement. The gauge transformations at the four corners of p_x, acting on the four links of p_x only, form a group SU(2)^4 of isometries of SU(2)^4 whose orbits are the level sets of theta_x (gauge three links to 1, then conjugate).
Let F be a function of the four links with mean 0 on every orbit. The part of grad F along the orbit has square >= |N|^(-1) sum_(v,a) |K_(v,a) F|^2, N the covariant Laplacian of a 4-cycle, |N| <= 4, and the Casimir operator
- sum_(v,a) K_(v,a)^2 of the four corners is >= 3/2 on such F: -1 at all four corners acts trivially on the links, so in every irreducible part (j1,...,j4) the sum j1+...+j4 is an integer, and it is not 0. So int |grad_orbit F|^2 >= (3/8) int |F|^2. Across the orbits, |d_theta rho|^2 <= mean over the orbit of |d_theta F|^2 for rho = (mean over the orbit of |F|^2)^(1/2)
(Cauchy-Schwarz; the flow of grad theta commutes with the group and so preserves the means). Now L^2(C) is the orthogonal sum over subsets S of Lam of the spaces of functions that have mean 0 on the orbits of p_x for x in S and are constant
on them for x not in S, tensored with functions of the links outside all p_x. H_j respects this sum. For S not empty, <F,H_j F> >= <rho,H_j rho> + (s/2)(3/8)|S| |F|^2 >= (E_0 + 3s/16)|F|^2, rho now being the root of the mean of |F|^2
over all orbits and outer links, a function of theta. Functions that are not constant in the outer links cost >= (s/2)(3/4). QED (a)

Proof of (b), (c). From here on everything is about h.
Step 1 (path measure and inequalities). Omega, E: ground state and energy of h on Lam; <phi_(x1)(t1) ... phi_(xn)(tn)> := (Omega, phi_(x1) exp(-(t2-t1)(h-E)) phi_(x2) ... phi_(xn) Omega) for t1 <= ... <= tn. These are the moments of a
stationary reversible process. They are limits (first time step eps = T/2^m -> 0, then period T -> infinity) of classical spin systems on Lam x {eps,...,T} with spins in I = [-pi/2,pi/2], single-spin law exp(-phi^2/(s eps)) dphi and
ferromagnetic pair couplings 1/(s eps) (neighbours in time, periodic) and eps j (neighbours in space): the kernel of (1_I exp((eps s/2)d^2) 1_I)^n is the Gaussian kernel times the probability that a Brownian bridge is in I at the
times k eps, and for eps -> 0 this decreases to the probability that it is in I all the time, which gives the Dirichlet kernel; V_j is bounded and continuous. Time integrals of <A(0)A(t)>, A = sum f_x phi_x, converge too: for eps -> 0 at fixed T because this function is convex in t on [0,T]; for T -> infinity because it is
<= C (exp(-t Delta_0) + exp(-(T-t) Delta_0)) for T >= 1, Delta_0 > 0 the gap of h on the finite box (expand the trace in eigenstates; <Omega,A Omega> = 0 and exp(-h/4) is trace class).
For these spin systems, hence for the limits:
 (G)   correlations are >= 0 and non-decreasing in every coupling, for fields >= 0 (Griffiths, Ginibre: any even single-spin law).
 (GHS) d^2<phi_a>/dh_b dh_c <= 0 for fields h >= 0 (Ellis-Monroe-Newman, CMP 46 (1976) 167: single-spin density exp(-v), v even, v' convex on [0,infinity); here v = phi^2/(s eps) + (2 phi/pi)^(2n), n -> infinity).
       At h = 0 the third derivatives of log Z vanish, so (L): <abcd> - <ab><cd> - <ac><bd> - <ad><bc> <= 0 at h = 0 (Lebowitz).
 (FKG) the spins are associated. So for functions A, B of finitely many spins with |d_a A| <= alpha_a, |d_b B| <= beta_b:  |Cov(A,B)| <= sum alpha_a beta_b Cov(phi_a,phi_b). (With A' = sum alpha_a phi_a, B' = sum beta_b phi_b the functions
       A' +- A, B' +- B are increasing; add Cov(A'+A,B'+B) >= 0 and Cov(A'-A,B'-B) >= 0, and the same with B replaced by -B.)
 (IR)  on X_M, k != 0: (1/T) <|int_0^T phi^(k,t) dt|^2> <= 1/(j eps(k)), eps(k) = 2 sum_i (1 - cos k_i), phi^(k) = |X|^(-1/2) sum_x e^(ikx) phi_x (Froehlich-Simon-Spencer, CMP 50 (1976) 79, for spins in R^n with any single-spin law:
       the time slices of phi_x are one spin in R^(T/eps), and j sum phi_x phi_y = -(j/2) sum (phi_x - phi_y)^2 + jD sum phi_x^2).
By phi -> -phi: <phi_x> = 0. (On C: multiply one link of every p_x by -1.)
Step 2 (spectral bounds). For real f on Lam let rho_f be the spectral measure of h - E in the vector sum f_x phi_x Omega; it has no mass at 0. Then int E drho_f = (s/2)|f|^2 (double commutator), and
2 int E^-1 drho_f = sum f_x f_y int dt G(x,0;y,t), G = two-point function. On X_M, for k != 0, with rho_k for the vector phi^(k) Omega and S_M(k) = int drho_k: 2 int E^-1 drho_k <= 1/(j eps(k)) by (IR), so by Cauchy-Schwarz
      S_M(k) <= (1/2)(s/(j eps(k)))^(1/2),     int e^(-tE) drho_k <= 1/(2e t j eps(k))   (e = 2.718..., from y e^(-y) <= 1/e).                       (8.1)
Step 3 (differential inequality). For a free box let chi_Lam(j) = max_x sum_y int dt G_Lam(x,0;y,t). By (L), d/dj G(a;b) <= int dt sum_z sum_(w~z) G(a;z,t) G(w,t;b). Sum over b: d/dj chi_Lam <= 2D chi_Lam^2 (first at finite eps, T), so
      1/chi_Lam(j1) - 1/chi_Lam(j2) <= 2D (j2 - j1)   for j1 < j2.                                                                                  (8.2)
By (G) all moments increase with Lam (added bonds) and are bounded: limits exist for Lam -> Z^D and are translation invariant. chi(j) := sum_x int dt G(0,0;x,t) in (0,infinity] is the limit of chi_Lam(j), and (8.2) holds for chi (1/infinity = 0).
Let j_c = sup{j: chi(j) < infinity}. At j = 0 the sites are independent: with <n|phi|1> = -8n/(pi(n^2-1)^2) for even n (0 for odd n) and E_n - E_1 = (s/2)(n^2-1),
      chi(0) = (256/(pi^2 s)) sum_(n even) n^2/(n^2-1)^5 = 0.42753/s,   so by (8.2)   j_c >= 1/(2D chi(0)) = 1.169 s/D.
If j_c < infinity (step 4), then chi(j_c) = infinity, since otherwise (8.2) would keep chi finite beyond j_c; and chi(j) >= 1/(2D(j_c - j)) for j < j_c. Scaling: h/s depends only on j/s, so j_c = kappa_D s.
Step 4 (chi(j) < infinity excludes long-range order on X_M; j_c < infinity). Claim: if chi(j) < infinity then S_M(0)/|X_M| -> 0. Suppose S_M(0) >= c0 |X| for infinitely many M. Let B = sum_x phi_x, E(h) the ground energy with -hB added.
On X_M take the trial state (Omega + BOmega/|BOmega|)/2^(1/2): E_per(h) <= E_per(0) + s/(4 c0 |X|) - h c0^(1/2)|X| (odd moments vanish; step 2). On the free box with the same sites, (GHS) says that -E_free'(h) is concave for h >= 0; it vanishes
at h = 0 and has slope <= |X| chi(j) there: E_free(h) >= E_free(0) - |X| chi(j) h^2/2. The two Hamiltonians differ by O(M^(D-1)). Divide by |X|, M -> infinity: c0^(1/2) h <= chi(j) h^2/2 for all h > 0, a contradiction.
Now |X|^-1 sum_k S_M(k) = <phi_0^2> >= pi^2/12 - 1/2 > 0.32246, the value at j = 0, by (G). With (8.1): S_M(0)/|X| >= 0.32246 - (1/2)(s/j)^(1/2) |X|^-1 sum_(k != 0) eps(k)^(-1/2), and the last mean tends to I_D (finite for D >= 2). So
for j > s (I_D/0.6449)^2 there is long-range order, hence chi(j) = infinity. This is the upper bound on j_c.
Step 5 (at j_c correlations still decay). For j = 0 the sites are independent and there is nothing to show. Let 0 < j < j_c. G_Lam <= G on X_M (free box inside the torus, (G)). Fourier: G on X_M at (x,t) is |X|^-1 sum_k e^(ikx) int e^(-|t|E) drho_k. By step 4 the mode k = 0 contributes o(1). So by (8.1) the free
limit satisfies, for x = 0 and then for all x (Cauchy-Schwarz: |G(x,t)| <= G(0,t)),
      0 <= G(x,t) <= g_j(t) := int d^Dk/(2 pi)^D min{ (1/2)(s/(j eps(k)))^(1/2), 1/(2e t j eps(k)) },
and G(x,t) <= int e^(ikx) dnu(k) with a measure nu <= (1/2)(s/(j eps(k)))^(1/2) d^Dk/(2 pi)^D (a weak limit point, at fixed t). For a finite box G_Lam is continuous and non-decreasing in j, so G at j_c is the supremum over j < j_c, and both bounds
pass to j_c (weak limit of the nu). g_(j_c)(t) -> 0 for t -> infinity (dominated convergence), and G(x,t) -> 0 for |x| -> infinity (Riemann-Lebesgue).
Step 6 (one vacuum). The limit process for j <= j_c is stationary and reflection positive in time (limits of reversible Markov processes): reconstruction gives the Hilbert space, H >= 0 and the vacuum. By (FKG) and step 5 Cov(A, B shifted in time by t)
-> 0 for all Lipschitz functions A, B of finitely many phi_x(t_i); they are dense. So exp(-tH) converges weakly to the projection on the vacuum, and 0 is a simple eigenvalue. In the same way for shifts in space.
Step 7 (no gap). For f >= 0 of finite support step 2 gives in the limit int E drho_f <= (s/2)|f|^2 and 2 int E^-1 drho_f = sum f_x f_y int dt G(x-y,t), and rho_f({0}) = 0 by step 6. If H had no spectrum in (0,m), then
sum f_x f_y int dt G(x-y,t) <= s|f|^2/m^2. With f = R^(-D/2) on a cube of side R -> infinity the left side tends to chi(j) (or to infinity). So m^2 <= s/chi(j) <= 2Ds(j_c - j), and m = 0 at j_c. As the spectrum is closed, this is (c).
Step 8 (tori). On X_M step 2 with f = |X|^(-1/2) gives delta_M^2 <= s/chi_M, chi_M = sum_x int dt G_per(0,0;x,t) >= sum_y int dt G_Lam(0,0;y,t) for every fixed free box Lam, so liminf_M chi_M >= chi(j). This is (b). QED (b), (c)

Proof of (d). Let the charges sit at v and w, i the direction. For integers c, c' let g = -1 on the sites of the slab c < y_i <= c' and g = 1 elsewhere, the slab containing w and not v. F is odd under this gauge transformation, which changes the
signs of the links in direction i that leave the slices y_i = c and y_i = c', and nothing else. So F is a sum of a part that is odd in the first slice and a part that is odd in the second. A function that is odd in a slice has a half-integer spin
on at least one link of the slice, so there (s/2)(-Delta_slice) >= 3s/8. Slices with c not = 0 mod b contain no link of any p_x; V_j does not depend on them, the sign changes commute with H_j, and the rest of H_j is >= E_0. On the torus there are
>= R(1-1/b) - 1 disjoint pairs (c,c') of such slices, one on each of the two ways from v to w (single slices do in a free box). QED (d)
Proof of (e). The links of the p_x and the other links are independent tensor factors and H is a sum over the two factors: the vacuum is the product of the two vacua, and excitations of the first factor are excitations of the whole. Each p_x
shares a link with 12 other plaquettes for D = 3. QED (e)
Proof of (f). Take j = j_c and by (e) a torus on which the gap of the Hamiltonian H'' in (e) is < delta/2. Up to a constant its scalar part is A0 = sum_x a_x, a_x = (j/2) sum_(y~x) (pi^2/4 - phi_x phi_y) >= 0. For eta > 0 let kap_x in [0,1]
be a continuous function of the numbers 1 - u of p_x and of its neighbours p_y, equal to 1 if all of them are <= eta and to 0 if one is >= 2 eta. Put
      V' = t sum_(p in e) (1 - u_p) + sum_(p left out in (e), p not a p_x) min{ t(1 - u_p), t eta } + sum_x [ (1 - kap_x)(a_x + eta) + kap_x t(1 - u_(p_x)) ].
All terms are >= 0. If V' = 0, then kap_x = 1 for all x (else the term with eta is positive), so u_(p_x) = 1, and the other terms give u_p = 1 for the other plaquettes. If all 1 - u_p <= eta, V' is the Kogut-Susskind potential. Where kap_x > 0, the
angles theta at x and its neighbours are <= arccos(1 - 2 eta), so a_x <= j D pi arccos(1 - 2 eta). So V' differs from the potential of H'' + const by at most C eta^(1/2) times the number of blocks, C independent of eta. On this fixed torus every
eigenvalue moves by at most that (min-max). Choose eta small. QED (f)

**What Theorem 8 says.** At j = 0 the curvature does force a gap (Theorem 2 with Omega = 1: lambda_1 >= k_D). A local gauge-invariant potential of the size of the curvature energy itself, with coupling j_c = (0.39 to 0.50) g0^2 for D = 3, removes
it, at every cutoff a and every g0, while the orbit space and its metric stay exactly the same. So no lower bound on the gap follows from any combination of: the orbit space, its metric, curvature, volume element, topology and strata; the Gauss law;
the electric term; centre symmetry; locality, boundedness and reflection positivity of the potential; a unique positive vacuum; a linear potential between static charges. All of these are the same in the twin H_j at j = j_c, or hold there too.
A second list, for tori: the geometry together with the zeros of the potential, its germ at the flat fields, and its exact form on all plaquettes but an arbitrarily small fraction. By (f) no bound gap >= c(g0) > 0, uniform in the torus, follows from those
either. The two lists belong to different twins: for the twins of (e) and (f) neither confinement nor one vacuum in infinite volume is shown.
The reason: the metric enters the Hamiltonian only through -Delta, and -Delta contains, as an exact tensor factor, the kinetic operator of a lattice scalar field, one component for each of a set of disjoint plaquettes. The metric does not know which
function on the orbit space is the potential. (The Kogut-Susskind potential 4/g0^2 per plaquette is much larger than g0^2 at weak coupling, so there the potential, and not the curvature, has the first word.)
What none of the twins has: translations by one lattice unit; the same term on every plaquette; the true magnetic energy at typical fields, 1 - u_p of order g0^2, on all plaquettes. A proof of the gap has to use some property that fails in each of the
twins: one of these three, or a combination of properties that no single twin has (such as confinement together with the germ at the flat fields).
Limits of (f): eta depends on delta and on the torus and may be far below a^4, so (f) is about bounds whose constants depend on g0 and on the germ of V; it is not a continuum theory with the classical limit F^2. In (e) and (f) nothing is said about the
infinite volume at fixed eta, and (e) does not say that the Kogut-Susskind factor has one vacuum in infinite volume. In (c) uniqueness of the vacuum at j_c is shown for the limit of free boxes, not for limits of tori or for other boundary conditions.
On file already: drafts/stress.md (Theorems T, T2, T3; appendix A.4, remark 2, mentions one-component models at their critical point) has gapless or two-phase twins for Euclidean lattice weights. They change the coupling between time slices, that is the
kinetic operator and so the metric; the question about the orbit space is not answered by them. New here: the same metric exactly, a proof that the vacuum is unique at the massless point, and the size g0^2 of the potential that is needed.

**Remark 8.1 (PROVED; cubic symmetry).** D = 3, b >= 4: take in each block the central plaquettes of the six faces of a cube of side 3 instead of one plaquette. They have no link in common, and V_j = - j sum over the six kinds and over neighbouring
blocks is invariant under all rotations and reflections of the block lattice. This is six independent copies of h. Theorem 8 holds with the same j_c, with six copies of h in (a), with the slices c = 1 mod b
in place of c = 0 mod b in the proof of (d), and with the fraction <= 26/b^3 in (e) and (f).
**Remark 8.2 (PROVED; a second example, with the vacuum written down; D >= 3, tori).** Let Omega_J = exp((J/2) sum_<xy> u_x u_y) and W_J = (s/2) Delta Omega_J/Omega_J. From Delta u_x = -3u_x, |grad u_x|^2 = 1 - u_x^2 and disjointness
      W_J = (s/2)[ (J^2/4) sum_x (1 - u_x^2)(sum_(y~x) u_y)^2 - 3J sum_<xy> u_x u_y ],
a polynomial in the traces of neighbouring p_x. (s/2)(-Delta) + W_J >= 0 has the vacuum Omega_J with energy 0. Its density Omega_J^2 is the classical nearest-neighbour ferromagnet with coupling J and single-spin law (2/pi)(1-u^2)^(1/2) du. With
f = |X|^(-1/2) sum_x u_x, |grad f|^2 <= 1, so the gap is <= (s/2)/chi_M(J), chi_M = E f^2. The single-spin law is of Ellis-Monroe-Newman type (v' = u/(1-u^2)), so steps 3, 4 and 8, now without time, give J_c with 2/D <= J_c <= 4 q_D, q_D = int d^Dk/(2 pi)^D 1/eps(k) (q_3 = 0.2527;
D = 3: 0.66 to 1.02; E u^2 = 1/4 at J = 0) and gap -> 0 at J_c. (Step 4 classically: if E B^2 >= c0|X|^2 then |B| >= (c0/2)^(1/2)|X| with probability >= c0/2, so the pressure has a cusp at h = 0.) Nothing about paths is needed for this example.
GUIDE (referee2-work/pimc.py, path-integral Monte Carlo of the referee on small boxes): j_c/s is about 0.42 for D = 3 and about 0.69 for D = 2, inside the proved windows.
GUIDE (scripts/scalar_constants.py, scripts/check_scalar_ring.py): the constants; and on a ring of 4 sites (D = 1, 6 levels per site, 7 values of j) sum rule, (8.1), (8.2), gap <= (s/chi)^(1/2) (sharp to 3 percent) and concavity in h hold.

## 8. The tests

What is refuted is a kind of argument, so the tests are used in both directions: does such an argument pass the photon test, and does my refutation refute too much?

| theory | orbit-space curvature | what happens |
|---|---|---|
| compact U(1), D = 3 (photon) | 0: Ric = 0 and M_x = 0, so Q_U = 0 | the step "|Hess f|^2 + Ric >= k|grad f|^2, k > 0" (Lemma 2a) fails, k = 0. A margin argument proves nothing here, as it should. So the kind of argument PASSES the photon test, and for SU(2), D = 3, it is excluded by Theorem 2 as soon as there is a state of finite energy |
| compact U(1), D = 2 (gap at every coupling, continuum limit a free photon) | 0 | same step fails; its gap is not a curvature effect |
| SU(2), D = 1 | only the orbit-volume part (B is an interval) | V = 0, Omega = 1, identity (1) with zero left side: the gap is the curvature term. The refutation does not touch it (a/g0^2 -> infinity) |
| SU(2), D = 2 | (1/2) + Q, Q up to log L at flat fields | a/g0^2 = 1/e^2 fixed: a fixed margin is not excluded. Consistent with Feynman, Karabali-Nair |
| SU(2), D = 4 (no gap expected at weak coupling) | same pinching: 4G(0) - 1/4 = 0.37 | curvature term as in D = 3, so it cannot be what decides. If the weak-coupling phase is massless, lambda_1 -> 0 as L -> infinity at fixed a, and the margin closes there |
| twin of section 7 at j_c (SU(2), any D >= 2) | the same orbit space and metric, so exactly as for SU(2) | massless with one vacuum: lambda -> 0, and by (1) the cancellation becomes complete. The step that fails for a gap proof is any bound of the Hessian term by less than the whole curvature term |
| softly broken N = 2, bosonic part: SU(2) with adjoint scalars | link directions as before (Ric = 1/2, also along the photon) | the expected massless photon would have lambda = 0: by (1) the cancellation is then complete, with the same curvature. The step that fails for a gap proof is any bound of the Hessian term by less than the whole curvature. (With fermions the vacuum is not a positive function and sections 2 to 4 do not apply as written) |
| abelian Higgs, D = 2, no monopoles, uncondensed | not 0: the scalar directions are curved by the quotient (O'Neill), the photon direction is flat | Q_U(x) = 0 for x along the links: k = 0 for the photon. "The orbit space is curved" is true and useless |

Does Theorem 8 refute too much? It holds in D = 2 as well, where a gap is expected. That is no contradiction: it says that also in D = 2 the gap of the kinetic operator (the mass that Karabali and Nair read off the measure on the orbit space) can be
destroyed by some local gauge-invariant potential of the same size, so that the true magnetic energy has to be examined there too. In D = 1 there are no plaquettes and no potential; there the geometry does force the gap. The dimension enters Theorem 8 only
through D >= 2 (plaquettes exist, I_D is finite).
Cutoff: Theorem 2 is about the limit a -> 0 with explicit constants k_D, no hidden dependence on a. Circularity: no gap, no decay and no flow is assumed; Theorem 2(c) assumes that some state of
finite energy exists.

## 9. What is left, and the better question

1. (Reading of Theorems 1, 2, 2T) An argument that ends in a lower curvature bound (CI) for the cutoff theory has to know the Hessian of log(vacuum), averaged along the light states, to the relative accuracy a m/g0^2.
   That is knowledge of the gap itself.
2. (Reading of Theorem 8) Whatever is added to the geometry must fail in the twins. Locality, positivity, centre symmetry, one vacuum and linear confinement do not suffice together; the zeros and the germ of the potential do not suffice either (for
   bounds uniform in the torus). I expect that the missing input is the magnetic energy at typical fields (ARGUED). In Hamiltonian form it is open whether translations by one lattice unit and the same term on every plaquette make a difference; for Euclidean weights they do not exclude a second phase (record, stress.md, Theorem T3).
3. (ARGUED) What can survive is curvature at a physical length R: the same count with a replaced by R and g0^2 by the running g^2(R) gives an energy k g^2(R)/(2R), finite and of the right size once
   g^2(R) is of order one. A bound gap >= k g^2(R)/(2R) can be true only for R >= k g^2(R)/(2m), so it cannot start at short distance. In D = 3 geometry is marginal, so it cannot start the growth of g^2(R).
4. The better question is therefore a statement at ONE physical length: is there one box of size <= A xi(beta) whose box number is <= 1/46 (record, drafts/one-coupling.md, Corollary 7.7)? It ends in the
   gap. Curvature can enter there only through the measure of blocked links at that length, and by Theorem 8 only together with some information on the potential.
5. Smaller open points on the present line: (i) the hypothesis-free neutral version of Theorem 3, in boxes g0^(-4/3) << L << g0^(-2), where the expected toron energy g0^(2/3)/L gives lambda_1 ~ g0^(-4/3)/L -> 0 in D = 3, but (g0^2 L)^(-2/3) >= 1 in D = 2
   for L <= g0^(-2) (GUESS from Luescher's effective Hamiltonian). Tried in this pass and given up: elementary trial states work only for L^4 << 1/g0^2, where the neutral levels are still high; larger boxes need control of the ultraviolet modes.
   (ii) A twin with all translations by one lattice unit and ONE vacuum in Hamiltonian form. With two vacua such potentials are easy to name: - j sum u_p u_p' over neighbouring parallel plaquettes p, p' has the global symmetry u_p -> -u_p (a sign field
   with all plaquettes -1, side even), which should break at large j (ARGUED); then the gap on tori closes for a trivial reason. The exact reduction of section 7 cannot be made invariant under unit translations: a contractible closed
   loop without backtracking has two different links of the same direction, and the translation that takes one to the other makes the loop and its translate share a link.

## 10. Hostile reading of my own text

First step that does not follow: from "the geometry alone cannot do it" (Theorem 8) to anything about Yang-Mills theory itself. Neither the existence nor the absence of its gap is touched.
 (i) The twins have other potentials. At typical fields, 1 - u_p of order g0^2, they differ from the Kogut-Susskind potential by amounts of order one on a fraction of the plaquettes, and near p_x they lack or truncate its terms. An argument that uses the orbit
     space together with the magnetic energy at typical fields on all plaquettes is not excluded by Theorem 8.
 (ii) For the true potential Theorems 1, 2, 2T exclude every argument that ends in (CI), pointwise or averaged, with a constant c that does not close like a m/g0^2, provided the class of functions f contains the light states. Not excluded: control of the
     Hessian of log(vacuum) along the light states to that accuracy (this is the gap itself), and curvature of blocked variables at a physical length (it needs the growth of the running coupling, which the geometry does not give).
Second: Theorem 8 uses four cited inequalities for spins that are paths, as limits of systems with finitely many real spins. The places to check are the limit eps -> 0 in step 1 and the hard wall as a limit of Ellis-Monroe-Newman densities. Remark 8.2 is an
independent example that needs neither.
Third: the twin has a preferred sublattice (translations by b, not by 1), and at j_c it is presumably a free massless scalar field at long distance (ARGUED). For a refutation this is enough; as a model of nature it is not meant.
Fourth: Theorem 8(f) is a statement about tori: for delta -> 0 the torus grows and eta -> 0. Nothing is shown at fixed eta uniformly in the volume. No single Hamiltonian is shown to have the Kogut-Susskind potential almost everywhere, confinement, one
infinite-volume vacuum and no gap together.
Fifth: Theorem 2(c) assumes a state of finite energy. Corollary 2T' supplies a centre-neutral one for the heat-kernel action in a box of fixed physical size, but only relative to the record and to the public texts it uses.
Sixth: Lemma 2(b) is for boxes whose gauge transformations are 1 on the boundary; Theorems 1 to 4 live on the torus, where only the lower bound 2(a) holds. The no-go uses only the lower bound.
Seventh: Theorem 4 is about one field at the cutoff scale, not about typical or smooth fields. That typical fields in a large box also have negative directions is ARGUED only.
Eighth: Theorem 3 lives in boxes that are tiny in physical units and in the centre-odd sector; it says nothing about the dimension.

RESULT: PARTIAL (new statement: Theorem 8, a gapless twin on the same orbit space, with the curvature budget of Theorems 1, 2, 2T) - the geometry of the orbit space alone cannot force the gap, because on the same SU(2) orbit space with the same metric a local gauge-invariant potential with coupling 0.39 to 0.50 times g0^2 (three space dimensions) gives an infinite-volume lattice theory with one vacuum, linear confinement and no mass gap, and for the true magnetic energy the light states must cancel the curvature term up to the fraction 2aE/(k_D g0^2), while the mass gap of Yang-Mills theory itself stays open; the next step I would try is one cold box at a fixed physical length (box number <= 1/46), using the magnetic energy at typical fields as the input that the geometry cannot supply.
