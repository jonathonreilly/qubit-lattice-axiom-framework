> Row 2609. Author: Claude Opus 5.6 at max effort, stopped by the safeguard at 2026-12-24T06:44:56Z (false alarm). UNFINISHED and NOT CHECKED by another model. No proof of the mass gap. The files it names under work/, notes/ or agents/ are not copied here.

# Attack on the Yang-Mills mass gap from the December logs

Author: Claude (Opus 5.6). Started 2026-12-23. Work in progress; this file is updated as I go.

Marks: **PROVED** = complete argument in this file. **CITED** = somebody else's statement, used as they state it. **ARGUED** = reasons, not a proof. **GUESS**. **FAILS**. **GUIDE** = a number for orientation only.

## Status

- [22:20] Reading plan made: 45 ranges of about 400 KB each (work/notes/split.txt), one reader per range, notes in work/notes/. First eight readers running.
- [22:45] My own first round of thinking is written down in section 1. No claim yet.
- [23:05] Six ranges read (A04, A05, B04, B18, C01, D02), eight running. The lines considered so far are in the Log below. No claim yet.
- [23:55] 15 ranges read. Main line: the sign inequality of L2 and what it can and cannot give (types I and II). First Monte Carlo look (L2a).
- [00:20] 21 ranges read (plus A14, D03, D05). Log D has grown by 1.4 MB since I started (new sections GE-NL, four more ranges). Its last sections prove that the pairwise form of my sign inequality is false; the form for sums survives (L5).
- [00:54, 24 Dec] 24 of 49 ranges read and condensed in findings.md (207 entries), eight more being read. New since [00:20]: L5.4 (Monte Carlo of the pairwise signs up to beta = 1024) and L6 (third round of thinking). No proof of a gap, no claim.
- [00:14] 18 ranges read (plus A16, B13, D01). Two of my own candidates dropped because they are on file (L4.1). New entries L4.2 to L4.8. No proof of a gap, no claim.

## 1. Before the readers report: what a proof can and cannot use (all ARGUED)

**1.1 Theories every argument must fail on.** Weakly coupled U(1); SU(2) with an adjoint Higgs field in its Coulomb phase; SU(2) with light matter in the conformal window; SU(2) in five dimensions; the fundamental-adjoint mixed action at its critical end point (neutral states massless, flux confined); SU(2) at theta = pi (two vacua or massless). Together they show that no combination of these is enough: reflection positivity, exchange of axes, a gauge group that does not commute, asymptotic freedom at short distance, the centre symmetry, a stress tensor. What separates pure SU(2) at theta = 0 from all of them at once is only (a) a positive measure on gauge fields alone, so that a shift of A costs nothing except through F^2 (no matter term), and (b) d = 4, where the coupling is dimensionless.

**1.2 The two-dimensional mechanism and why it does not carry over (checked against the record).** In 2D the gap at every coupling is proved by the twist estimate: rotations about two axes do not commute, their commutators sum up over log N scales, and the stiffness is at most C(1+beta)^2/log N (drafts/run-c.md, Lemma A.4 and Proposition A.5; OpenAI's O(n) paper). The natural 4D copy uses shifts of the gauge field by two one-forms a J_1 + b J_2. Their commutator a^b J_3 is a two-form flux, and the sum over scales is again a logarithm exactly in d = 4 (sum of |k|^-4). I found this independently and then found it on file: rows 1011, 1013, 1016 (library/gap-pinned-cell-gauge-max.md, gap-invent-selective-max.md, gap-global-reform-max.md). The reason given there for dropping it holds: d_A a contains the rough field A, so a shift with a fixed colour direction costs beta times the L^2 norm of a, not of da (their Proposition SEAG, tested numerically). The only link symmetries are central (Lemma CEN), and a one-form symmetry is always abelian. So the logarithm has nothing to act on. A version with a colour frame built from smoothed fields works only while the coupling is small, that is above the hard stretch.

**1.3 The size of the box cannot be reduced much further.** Any criterion that uses only torus partition functions must fail in a box with one side shorter than 1/T_c (deconfined phase: several nearly degenerate flux states). In units of the lightest mass m this is about 5.3/m for SU(2) (GUIDE: m/T_c about 5.3). Proposition G of drafts/run-e.md needs sides of about 5.9/m and 8.8/m. So better criteria can gain at most a factor of about 1.1 to 1.7 in the length. The stretch from weak coupling to 1/T_c has to be crossed by a statement about the dynamics.

**1.4 The vortex cost (open even in one direction).** F_tw(L) = -log Z_tw(L)/Z(L). One would like F_tw(L) <= C beta uniformly in L, because a pure gauge field has no term that resists spreading the flux. For U(1) this is one line (Jensen with the spread twist). For SU(2) that line FAILS: with a fixed colour axis the spread twist costs beta times the sum of the squared link angles, of order beta L^2, not beta (Lemma JEN in library/gap-invent-selective-max.md; my first version of this paragraph had this wrong). So already the statement "at weak coupling pure SU(2) is not in a Z_2-topological phase with thin vortices" (equivalently: electric flux in a cube of side L costs at least c/L) is not on the shelf.

## Log

### L1. Lines considered up to [23:05] and what became of them

(All ARGUED unless marked. "Row" = FINISH.md, letters + numbers in brackets = equation numbers of the logs.)

**L1.1 Thin torus with a 't Hooft flux, doubling in the two long directions only.** Fibre (Z/n)^2 with twist, base (Z/D)^2, project on even base flux; the vacuum is isolated because the two holonomies anticommute, so finite-dimensional Laplace asymptotics gives a small one-box number and doubling in the base gives every base size without a cluster expansion. ON FILE: run d (library/opus56-free-d.md, Theorems 2, 7, 8, not checked by another model) has exactly this, with uniformity in n and at a fixed small physical size. What it does not have is a way to enlarge the thin torus. Dropped as an idea of mine; kept as a possible *starting point* (a proven gap on R^2 x T^2_{2s}, s small).

**L1.2 Stefan-Boltzmann bound at all scales, T^3 p_F(T) <= C.** Best proved in the logs: p_F(T) <= C/T in physical units (B, (2820) and around; A, (1689)-(1692)). It would follow from a scale-free bound on the information between a patch and its whole exterior. B proves the bound for two bounded boxes only ((2900)-(2905)). Obstacle: the seams between neighbouring cells. It cannot come from reflection positivity, exchange and scaling alone: stacks of decoupled 1+1-dimensional massless sheets satisfy all of these with p ~ T^-2 (reader A05). Use if true: a one-scale first-gap criterion. True for photons, so it is an input, not a gap.

**L1.3 Trace budget.** (2460) says that the normalised trace weight summed over dyadic scales is at most A_UV = 31 dim g/(12960 pi^5). So at most A_UV/eps octaves have trace weight >= eps: an a-priori bound on the length of the strongly running stretch. Alternative form: a gap within N(eps) octaves, or a scale at which the theory is nearly conformal but not free. Open: turning "nearly conformal at one scale" into a contradiction.

**L1.4 First-gap transport (773) with the unique scaling function (483)/(518).** Gives little: the scenario "first gaps on cubes but no full gap" lives in the hot region, where covariance is no contradiction; Theorem 933 already needs only limsup of the first excitation on cubes > 0.

**L1.5 A better threshold in the one-box test.** An extremal problem for arrays of torus partition functions with integer multiplicities. Could shorten the box by at most about 1.45 (GUIDE). Low value by 1.3.

**L1.6 Range-K no-go.** An RP, SU(2)-invariant change of the action at the physical range can produce coexistence or a critical point with the same ultraviolet behaviour. So ultraviolet control plus soft properties cannot be enough (relative of Theorem TWIN, FINISH.md line 2000).

**L1.7 Rejected quickly.** Twisted one-box criterion in all directions (doubling kills the twist; twists become electric and lose positivity). The 4D copy of the commutator engine (1.2). Convexity in beta plus the initial slope. An inequality bounding neutral states by flux states (FALSE at the end point of the mixed action). Transfer of run-c Lemma A.2 to gauge theory (specific to O(4)).

### L2. A sign inequality in place of a small number [23:28] (all ARGUED; inputs CITED from log B and not yet re-checked by me)

> **Correction [00:20].** For two SINGLE plaquettes the inequality below is FALSE at weak coupling, and this is now proved on file: log D (its file was replaced by a longer version during this session), (MD.1) and (MY.1), see L5. Read (SIGN) from here on only for the SUMS E and B defined in the next paragraph: Cov(E(x), B(0)) >= 0 for x on the time axis. Everything below uses only the sums. The motivation ("bound the spin-two part by a sign of mixed plaquette responses") is also stated there, in MD.

**The observation.** Let p_mn = 1 - Re tr U_mn / 2, and at a point x let E = p_01+p_02+p_03 (plaquettes with a side in the time direction) and B = p_12+p_13+p_23. Two facts fix the long-distance meaning of these two bare lattice quantities:

- E + B is the action density. In the scaling limit it is the trace of the stress tensor divided by gamma = 11/(3 pi^2) (log B, (499)-(500), 2456:9297-9339). This is where the non-commuting group enters: for U(1) the trace vanishes and there is no such identity.
- E - B is purely spin two (hypercubic symmetry exchanges E and B up to sign), and beta (E - B) becomes the traceless part of T_00.

If there is no gap, log B says: the spin-two two-point function stays of order |x|^-8 at every scale ((2405) below, (2446) above), while the trace has a finite moment ((2460)), so |x|^8 <theta theta> tends to 0 in the averaged sense. Hence at long distance <E+B ; E+B> is much smaller than <E-B ; E-B>, that is

  <E(x) ; B(0)>  is about  - (1/4) <(E-B)(x) (E-B)(0)>,   <B(x);B(0)> and <E(x);E(0)> about + (1/4) of the same.

With <T_00 T_00> = C_T |x|^-8 [ (1-2c^2)^2 - 1/4 ], c = cos(angle between x and the time axis): the bracket is +3/4 on the axes and -1/4 on the diagonals c^2 = 1/2. So **a gapless phase forces: electric and magnetic plaquettes perfectly anticorrelated at long distance on the axes, and magnetic-magnetic (and electric-electric) covariances negative on the diagonals.** In words: every local scalar observable is, at long distance, a multiple of T_00, and by the exchange of axes the multiples for E and for B are opposite.

**The consequence.** A second Griffiths type inequality for two single plaquettes,

  (SIGN)   Cov( Re tr U_P , Re tr U_Q ) >= 0  for P with a time side, Q without, separated along the time axis,

is incompatible with a gapless phase. The same input is TRUE for compact U(1) (Ginibre), which is gapless: there the argument stops at the first fact, because the trace vanishes and E+B is an exactly marginal operator with its own |x|^-8. So the reduction would read "gap = asymptotic freedom (proved) + an inequality that has nothing to do with the gap for abelian groups". In perturbation theory, for a << x << l, one finds on the axis <E;B> = (3 C/16 |x|^8) (1/beta_x^2 - 1/beta^2): the sign of the covariance is the sign of the running. (SIGN) says that the response coupling at scale x never becomes weaker than the bare coupling.

**What is not needed.** Not the sign itself: any bound <E+B;E+B> >= eps(beta) <E-B;E-B> at large separations with eps(beta) larger than lattice artefacts would do for a gap at that beta.

**Where it is weak.**
 (w1) At a fixed physical distance and beta to infinity (SIGN) is trivially true, because T_00/beta drops out against theta/gamma. The contradiction appears only at x/l where |x|^8<theta theta>/gamma^2 < |x|^8<TT>/beta^2, so at distances growing with beta. The log B theorems are statements about the limit at fixed physical size. Repair: use r x r Wilson loops of a fixed small physical size r instead of plaquettes; then 1/beta is replaced by the running coupling at r, the window for x is bounded, and everything takes place in the continuum theory. Price: E_r + B_r is theta/gamma only up to operators of higher dimension, which could have a slowly decaying part if the infrared theory has an accidental relevant scalar; this is harmless for r small, unless the approach to the infrared theory is only logarithmic.
 (w2) (SIGN) is open. What is on file: association (FKG) and Griffiths inequalities for PRODUCTS of plaquette traces fail for SU(2) at every coupling on large tori (rows 1213, 1304, 1308); Ginibre's pair inequalities fail for general nonnegative couplings; for two powers of single plaquettes on one cube the covariance is proved nonnegative for beta <= 2 (row 2229). For two single plaquettes on Z^4 at homogeneous coupling I found neither a proof nor a counterexample. For O(N) spins with N >= 3 the corresponding inequality is, as far as I know, also open.
 (w3) Positivity of the measure and reflection positivity do not imply it. Golden-chain (Fibonacci anyon) models have positive local weights, reflection positivity and a stable massless phase with an isolated conformal limit; there the analogue of (SIGN) must fail.
 (w4) The usual pointwise trick (|E-B| <= E+B, as in West's "lightest glueball" argument) bounds full, not connected, correlations and is spoiled by the vacuum expectation value.

**Not on file.** FINISH.md, the library (search for anticorrelation, electric/magnetic covariances, Griffiths) and the four log files do not contain the link. Closest: row 2579 (estimate L asks for a lower bound on the *three-point* response of the shear signal to two trace insertions; open), row 784 ("a seed needs a correlation inequality of Griffiths type"), run-c entry (i) (monotonicity of loops in one coupling would give confinement in d = 3).

**Exact consequences checked by hand.** In the Hamiltonian limit the zero-momentum version is a theorem and carries no information: H Omega = 0 gives sum_y <B(0); E(t,y)> = const * sum_y <B(0);B(t,y)> >= 0 for t > 0, and the conformal T_00 correlation integrates to zero over a slice; so does its second moment (checked: integral of sin^4 cos^2 (cos^2 2phi - 1/4) over (0, pi/2) is 0). The static version (sum over t at spatial distance r) has the definite sign -(pi/8) C_T/(4 beta^2 r^7) in a gapless phase, so the static inequality "d <electric energy at l> / d lambda_P >= 0" is an equivalent target: raising the magnetic coupling at one plaquette raises the electric energy everywhere.

### L3. Other items of this round [23:28] (ARGUED)

**L3.1 First-gap theorem on one lattice.** Two varying directions x, y; the other two fixed. x kappa(y) + g(x;y) = y kappa(x) + g(y;x) (one torus partition function read in two directions; kappa = excess of the largest eigenvalue, g = log of the multiplicity sum). If the second level satisfies E_2 >= m on sections of length x >= x_1 and kappa(x_1) <= m/2, then M(x) - 1 <= exp(-(m/2) x + m x_1 + g(x;x_1)) for all larger x, so no counting of light levels is needed. To be written out with constants; relatives in log A: Theorems 799, 801, 826.

**L3.2 Soft analogue of the 2D engine.** 2D: stiffness budget <= C(1+beta)^2 spread over log N scales. 4D: the budget exists, it is the trace sum rule (2460). Missing: a lower bound on the trace strength per scale relative to the spin-two strength. L2 is one way to ask for it.

**L3.3 Finite list of free infrared limits.** From (2460) with log B's infrared limits: N_0 + 11 N_1 + 62 N_2 <= 186 for SU(2) (real scalars, Dirac fermions, photons).

**L3.4 Rejected.** Semidefinite bootstrap or Monte Carlo certificates (precision about 10^-2/(96 D^4 beta) needed, and no proof); West / Muzinich-Nair inequality (w4); unfreezing the frozen wires of run c (perturbative only to length sqrt(beta)); a complex-shift version of the commutator engine for diffeomorphisms (free photons satisfy the same algebra); index and anomaly arguments (cannot forbid gapless); climbing in beta from one seed (|d Phi/d beta| <= C (D/l)^4 grows with the box).

**L2a. A quick look at (SIGN) in SU(2) [23:40] (GUIDE, Monte Carlo, not a proof).** Program work/calc/su2eb.c, 8^4, heat bath + 2 over-relaxation, 30000 measurements. E = time-like sum, plaquette occupying [r, r+1]; B at time 0; so the separation is r + 1/2.

| beta | sep 1.5 | sep 2.5 | sep 3.5 | BB on the diagonal (1,1) | (2,2) |
|---|---|---|---|---|---|
| 2.0 | 1.49(2)e-3 | 0.99(16)e-4 | 4(1)e-5 | 2.56(2)e-3 | 1.6(1.6)e-5 |
| 2.3 | 1.69(1)e-3 | 1.88(10)e-4 | 2.4(1.1)e-5 | 2.41(2)e-3 | 9.4(1.3)e-5 |
| 2.5 | 9.56(8)e-4 | 0.59(8)e-4 | 0.9(0.8)e-5 | 1.22(1)e-3 | 2.8(1.0)e-5 |

Positive wherever there is a signal. The normalised number rho(r) = <E;B>/sqrt(<E;E><B;B>) at beta = 2.3 is 0.22 at 1.5 and 0.33 at 2.5: it grows with the distance. For orientation: rho -> +1 if the lightest state is a scalar, rho = 0 on the axis for free photons (leading order), rho -> -1 in every gapless phase without an exactly marginal scalar. So rho is a clean diagnostic with three different values, and (SIGN) is far from violated where one can look.

**L2b. Two corrections to L2, found on a second look [23:50].**

*(w5) The improvement loophole.* L2 says that without a gap |x|^8 <theta theta> tends to 0. Log B does NOT prove that. It bounds the moment of the null-energy distribution of the trace state ((2460)), which does not see a term theta = Box O; the log says itself (48243) that "an improvement could be much larger". So there are two kinds of gapless phase:

 - **Type I (stable).** No gauge invariant scalar of dimension <= 2 in the infrared theory is seen by the plaquettes. Then theta drops out against the spin-two part and (SIGN) is violated. Free photons, and conformal theories of the kind found in the conformal window, are of this type.
 - **Type II (accidental).** The infrared theory has a scalar O of dimension <= 2. Then theta contains Box O, all plaquette covariances are positive at long distance (Box Box |x|^-4 = 192 |x|^-8), and (SIGN) holds. Such a theory has a relevant operator allowed by all symmetries: it is a critical point that needs tuning.

So the honest form of the reduction is: **(SIGN) at all scales implies a gap, or an accidental critical point with a relevant scalar.** The second alternative is real for relatives of the theory: the end point of the fundamental-adjoint mixed action has positive couplings, reflection positivity and gauge group SU(2), it is massless, and it satisfies (SIGN).

*Consequence for every "soft" plan.* A sign or symmetry argument can at best exclude type I. Excluding type II is a statement about one trajectory and needs a number (compare Theorem TWIN, and L1.6). This is a sharper form of "why everything stops at the same place": the two types need two different kinds of input, and no argument on file distinguishes them.

*(w2') For independent nonnegative couplings (SIGN) is FALSE (on file: record/library/gap-positivity-astra-check-opus.md, R3 and S23; the homogeneous two-plaquette form is listed there and in gap-loop-eq-opus.md l. 138, 254 as OPEN).* Short proof, for completeness (PROVED). Let S be a projective plane made of F plaquettes of Z^4 (row 737 has an explicit one with F = 92). Coupling eps on S, 0 elsewhere. Write the weight of a plaquette as sum_j c_j chi_j with c_0 = 1, c_{1/2} of order eps, c_j = O(eps^{2j}). Integrating the links one after another, with int chi_j(AU) chi_k(U^{-1}B) dU = delta_{jk} chi_j(AB)/d_j and int chi_j(a^2) da = (-1)^{2j}, gives int prod_{F in S} chi_{j_F} = 0 unless all j_F are equal, and = (-1)^{2j} d_j^{1-F} if they are. Hence, with P, Q two plaquettes of S,
 Cov(chi_{1/2}(U_P), chi_{1/2}(U_Q)) = - 2^{1-F} c_{1/2}^{F-2} (1 + O(eps^2)) + O(eps^F) < 0
for small eps (the product of the two means, c_{1/2}^2 + O(eps^F), cancels against the j = 0 term). So no proof of (SIGN) can treat the couplings of different plaquettes as independent nonnegative parameters, which all proofs of Griffiths-Ginibre type do; homogeneity has to be used. For U(1) the same surface contributes nothing.

*What is new in L2, as far as I can see:* not the inequality (open on file since row 738), but what it would give: its link to the gap through the identity "E+B = trace / gamma" and the splitting into type I and type II.

**L2c. The same sign on very small and very smooth lattices [23:55] (GUIDE).** To look where it could fail most easily: 4^4 at beta = 1, 2, 3, 4, 8; 3^4 at beta = 3; 2^4 at beta = 2, 4, 8 (2 to 15 times 10^5 measurements each). All on-axis covariances <E;B> are positive or zero within one to one and a half standard errors (smallest signal: 4^4, beta = 8, separation 2.5 lattice units: 3.2(1)e-5). No violation.

### L4. Second round [00:14]

**L4.1 Two of my candidates are on file. Dropped as new.**
 - First-gap theorem on one lattice (L3.1): Theorem 933 of log A (2453:30927) is already weaker in its hypothesis.
 - "Only moving states have to be small": on the box (2b, b, b), if log Z has a bounded fold and all but k of the states that are odd under the half translation are small, there is a gap; nothing is asked about states at rest. I had proposed this as a combination of three results of log A. It is (2060) and (2075) of log B (2456:36346-36420, 36580-36604), proved there by the same steps. What is still missing is only explicit constants.

**L4.2 Thermal form of the sign (ARGUED; the substance is on file: log A, Theorem 1405, 2453:46120-46165; new here is only the version for loops of fixed size).** Put the theory in a box with one short period 1/T_phys. By the two facts of L2, the change of the space-like plaquette action is (1/2)[-(e-3p)/gamma + (e+p)/beta] and that of the time-like one (1/2)[-(e-3p)/gamma - (e+p)/beta], with e, p energy density and pressure. So "heating orders the space-like loops of a fixed small physical size r, for all T_phys <= T_0" would give e-3p >= (gamma/beta_r)(e+p), hence p/T_phys^4 decays like a power of T_phys and a gap follows. For bare plaquettes the statement is false when 1/T_phys is of the order of the lattice spacing and beta is large (free gluons disorder the space-like plaquettes), so it can only hold for 1/T_phys >> r. For U(1) the first term is missing and the sign is the opposite one.

**L4.3 The sign as a cone condition on the flow (ARGUED).** One step of coarse graining changes (E, B) by the matrix (1/2)[[1+b'/b, 1-b'/b],[1-b'/b, 1+b'/b]], b and b' the couplings before and after. Its entries are >= 0 exactly if b' <= b. So (SIGN) is preserved by a step as long as the coupling does not become weaker at larger distance. It says "no antiscreening is ever undone". That is why it cannot see an exactly marginal coupling (U(1), b' = b) and why it excludes stable conformal phases.

**L4.4 Weaker forms that would still do (ARGUED).** (a) (SIGN) only at N consecutive dyadic distances with relative strength eps^2 >= C/N, by the trace budget (2460). (b) The trace of the transfer matrix M(n) = Tr T^n/||T||^n nondecreasing in beta on every lattice: this gives p(T)/T^4 bounded at all scales, not a gap. As a general principle it is false (2D Ising model below its critical temperature). (c) Reflection in a diagonal plane proves Cov(p_02(x), p_12(theta x)) >= 0 for mirror pairs at every beta (also noted by the reader of D01). Conformal theories satisfy it, so it does not decide anything.

**L4.5 The sign is true for each fixed pair at large beta (reader D01, from (AF.7) of log D).** beta^2 Cov(tr U_p, tr U_q) tends to a square; for an electric and a magnetic plaquette with a common direction at a fixed lattice separation it is strictly positive, e.g. 4.4e-5 at separation 2 and 8.6e-8 at separation 4 (sums of three, SU(2)). So a violation could only sit at order-one coupling or at distances that grow with beta.

**L4.6 An integrated version is a theorem, and an empty one (reader B13, from (2083) of log B).** For SU(2) at every coupling: the integral over the magnetic coupling x from 0 to beta of sum_Q Cov_x(tr U_P, tr U_Q) over all magnetic Q is >= 0. Reason: at x = 0 the electric plaquette has its smallest value I_2/I_1, because in the operator language it measures a nonnegative function of the electric Casimir of a link, which vanishes at x = 0. So this only says "a Casimir is nonnegative". It shows what (SIGN) really asks: in the vacuum, more electric flux through a link should go together with more order in distant magnetic plaquettes.

**L4.7 The missing Stefan-Boltzmann bound: why every proof stops at p <= C T_phys^2 (ARGUED).** Best on file: T p_F(T) nonincreasing, where T is the period and p_F the bulk-subtracted log Z per spatial volume ((1689) of log A, (712) of log B), that is e >= p. Wanted: T^3 p_F(T) <= C at all scales, that is e >= 3p on average. The proof on file uses that each level E_i(b) is a function with positive real part in the half plane Re b > 0 for ONE side b, so b E_i(b) cannot decrease. Three facts I worked out:
 - Changing all three sides together, the domain of analyticity shrinks: the sum of the angles of all complex sides has to stay below pi/2 (this is also the domain of admissible complex metrics of Kontsevich and Segal). So the scaling of all three sides is controlled only in the sector of opening pi/6, and this gives back the power 1/volume, not 1/length. The function E = 1/(volume) satisfies all these conditions.
 - Rotation invariance does not help. With log Z = V T q(sqrt(T^2+a^2)) for a time period with a shift a, all bounds of the type |Tr e^{-zH+wP}| <= Tr e^{-(Re z)H+(Re w)P} hold for q(l) = l^-2, i.e. p_F = 1/T, p = e. It is the equation of state of stiff matter, sound speed = light speed.
 - So the exponent is the exact limit of the method "positivity + exchange + rotation invariance". What would exclude it is a lower bound for the energy density of the type T_00(f) >= -C/l^4 (f = smooth average over a region of size l) with C independent of l: the thermal pressure is minus the energy density of the vacuum on R^2 x circle, and that vacuum looks locally like a state of the theory on R^3. A bound of this kind is on file only for states whose TOTAL energy is at most 1/l ((3084) of log A, (2446) of log B).
 True for photons, so it would be an input and not a gap: it would turn every "all levels" test into a "first level" test at one scale.

**L4.8 A criterion of a new type found by the reader of D01 (from (AP.5), AQ and AA-AC of log D, not put together there).** If every state of energy at most v has local energy density >= -eps v^4 at the origin, for all small v, with one universal small eps, then there is a gap. In a gapless theory negative energy densities of the natural size exist at arbitrarily low energies. In terms of L2: in a type I phase there are low-energy states in which the electric flux AND the magnetic disorder at the origin are both below their vacuum values. (SIGN) forbids exactly this kind of common fluctuation.

### L5. What log D's new sections MD-NL do to the sign inequality [00:20]

**L5.1 The pairwise inequality is false (CITED from log D, (MD.1) 22900-23020 and (MT.1), (MY.1) 23882-24118; I followed the first proof line by line and re-derived its last step, the second one I only read).** SU(2), weight exp(-beta sum (1 - tr U_p/2)).
 - On every fixed periodic lattice with V sites and periods >= 3, for ANY two plaquettes in complementary planes, such as (01) and (23): beta^2 Cov(tr U_p/2, tr U_q/2) -> -1/(12 V^2) as beta -> infinity.
 - In the bulk at separation M along an axis, 1 << M <= beta^(delta/2), delta < 1/44: Cov = -(1/(2 pi^6) + o(1)) beta^-3 log M / M^8, again for complementary planes.
 Why: the leading Gaussian covariance vanishes for complementary planes. On the small torus the next contribution comes from the constant modes, which lie along a random direction t in R^4 (uniform on the unit sphere): the weight of plane (12) is t_1^2+t_2^2, that of (34) is 1 minus the same number. In the bulk it is the anomalous dimension of the traceless part of F^a_{mn}F^a_{rs}, a purely non-abelian effect.
 So there is no Griffiths-type principle for pairs of plaquettes, not even at one common coupling. This also answers the question listed as open in rows 737-738.

**L5.2 The sums survive both tests (PROVED for the first item given (ME.1); ARGUED for the second).** E = p_01+p_02+p_03, B = p_12+p_13+p_23.
 - Constant modes on a small torus. With w_ij = t_i e_j - t_j e_i the zero-mode part of beta^2 V^2 Cov(X_ij, X_kl) is E[(w_ij.w_kl)^2] + Cov(|w_ij|^2, |w_kl|^2). For E against B the first term is E[2 t_0^2 (1-t_0^2)] = 1/4, the second Cov(1+2 t_0^2, 2-2 t_0^2) = -4 Var(t_0^2) = -1/4. **They cancel exactly.** (E t_0^2 = 1/4, E t_0^4 = 1/8 on the unit sphere of R^4.) What is left at leading order is the ordinary Gaussian part, a sum of squares.
 - Bulk. In the sums the traceless part drops out (its trace over the three space directions is zero), only the trace and T_00 remain, so the coefficient is that of the running coupling: beta^2 Cov(E, B) = +(33/(2 pi^6)) beta^-1 log M / M^8 on the axis. This agrees with log D's own decomposition (MT.3: scalar, stress and traceless parts with weights 1/6, -1/2, 1/3 for a complementary pair; the scalar part has the logarithm 2 gamma log M/beta, gamma = 11/(3 pi^2)). The three complementary pairs contribute -3/(2 pi^6), the six pairs with a common direction +36/(2 pi^6).
 So for the sums the sign is exactly the sign of the running of the coupling, and it is not a consequence of a pairwise rule.

**L5.3 A cleaner way to write it.** Since E and B have the same mean and (E+B)^2 - (E-B)^2 = 4EB, (SIGN) says: along the time axis the action density E+B is at least as strongly correlated as the energy density E-B,
   <(E+B)(t) ; (E+B)(0)> >= <(E-B)(t) (E-B)(0)> for all t >= 1.
 Without the subtraction of the mean of E+B this is trivial (|E-B| <= E+B pointwise). The whole content is in the subtraction.


**L5.4 Numerical check of L5.2 on the smallest torus (GUIDE only; my program work/calc/su2pl.c, 6 million heat-bath sweeps per line, SU(2), periodic 3^4).** beta^2 times the covariance of total plaquette sums over whole planes: D = variance of one plane, A = two planes with a common direction, C = two complementary planes. The electric-magnetic covariance of the sums is 3C + 6A.

| beta | D | A | C | 3C+6A |
|---|---|---|---|---|
| 8 | 38.162(8) | 6.437(6) | +0.139(7) | 39.04(5) |
| 32 | 37.305(11) | 6.030(6) | -0.172(8) | 35.67(5) |
| 128 | 37.196(10) | 5.909(6) | -0.222(9) | 34.79(5) |
| 1024 | 37.283(14) | 5.858(6) | -0.192(10) | 34.57(5) |

 The complementary covariance changes sign between beta = 8 and 32 and is negative with more than 20 standard deviations; (MD.1) predicts the limit -1/12 = -0.083 with corrections of order 1/log beta or beta^(-1/2), so the limit is approached from below and is not reached here. The sums stay positive by a factor of about 200 in this comparison.

### L6. Third round of thinking about the missing piece [00:41, 24 Dec]

**L6.1 Where (SIGN) could fail, quantitatively (ARGUED).** At a fixed physical distance and beta -> infinity (SIGN) reduces to <theta theta> >= 0 and is trivially true, because E - B carries an extra 1/beta. It can fail only where <theta(x) theta(0)> is smaller than (gamma/beta)^2 <T_00(x) T_00(0)>, that is at distances |x| = ell(beta) beta^(1/delta), where delta measures how fast the trace dies in a type I phase. These distances exceed the physical scale only by a power of beta. The weaker target written up by another session (record: drafts/weaker-target.md, unchecked) allows an overshoot by a power of the physical length itself. So a proof of (SIGN) for |x| <= ell(beta)^(1+eps) is what the route needs, and nothing at infinitely large distance.

**L6.2 West's old argument is the trivial version (CITED from memory: G. West, Phys. Rev. Lett. 77 (1996) 2622, "Theorem on the lightest glueball state").** It uses |F.F~| <= F.F pointwise to compare correlation functions without subtracting the vacuum. This is the version of L5.3 without the subtraction, so it gives nothing here for the same reason.

**L6.3 A scale-invariant bound on the pressure, T^3 p_F(T) <= C, once more (ARGUED).** It would give: E_2(L) L >= K at ONE size implies a gap, with E_2 the first excitation. I tried to derive it from locality, causality and Lorentz invariance alone by packing boosted copies of one good local state. With N(t) = t^4 p(t): one direction of boost gives N(t') >= N(t) (t'/t)^2 for t' < t, which is the known law T^2 p_1 nonincreasing. Superposing all ~(t/t')^2 boost directions would give the wanted bound. This fails: mutually space-like boosted double cones can be packed only with density 1/(gamma t^3), gamma = t/t', and packets prepared at a distance disperse before they meet. The independence of the directions is a dynamical statement (it is the commutativity of energy detectors at infinity). In holographic models the null energy condition is what forbids the bad case. So the missing input is of ANEC type for multi-particle states, not a consequence of the axioms used so far.

**L6.4 "Trace gap implies gap" (IDEA, not proved; see findings 8.1).** If the trace theta has a spectral gap, phi = (box)^(-1) theta is quasi-local and T' = T - (1/3)(dd - eta box) phi is conserved and has vanishing trace on the vacuum. Together with uniqueness of the conserved stress tensor (findings 4.6, proved for simple groups and false for U(1), where the photons have a stress tensor of their own) this could give a contradiction with the presence of massless states. Such an argument would be false for photons at the step "unique stress tensor", which is what test 1 of the task asks for. Missing: a strictly local field from the exactly flat band.

### L7. New facts for the sign inequality from the last range of log D [01:10, 24 Dec]

(Reader D09, work/notes/D09.md; I re-derived L7.1 myself. E = sum of the three time-like plaquette deficits at a site, B = sum of the three space-like ones.)

**L7.1 (SIGN) for the sums holds on every fixed torus at weak coupling (PROVED, given the joint limit law (ME.1) of log D).** G simple, dimension d, any periodic box with periods >= 3, beta -> infinity:
   beta^2 Cov(E(x), B(y)) -> (d/2) sum over i, j<k of P_{0i,jk}(x-y)^2 >= 0, P = propagator of the lattice curl without its zero mode.
 Proof. In the limit beta D_mn(x) = (1/2) |(d omega)_mn(x) + V^(-1/2) Z_mn|^2 with omega the massless Gaussian without zero mode, independent of the constant modes a_0..a_3, and Z_mn proportional to [a_m,a_n]. Condition on a_1, a_2, a_3. The remaining weight of a_0 is exp(-Q(a_0)) with the quadratic form Q(a_0) = (lambda/2) sum_i |[a_0,a_i]|^2, and Q(a_0) is exactly the zero-mode part of the total electric action. Hence (i) that part has the law Gamma(d/2) whatever a_1, a_2, a_3 are, so it is independent of every function of them, in particular of sum |Z_jk|^2; (ii) Z_0i is linear in a_0, so E[Z_0i | a_1,a_2,a_3] = 0 and the cross terms (d omega).Z do not contribute; (iii) omega gives the squares. The limit exchanges with the covariance because all moments converge (ME.1). For d > 3 the zero-mode integral converges and the same proof applies.
 Photon test: true for U(1) too, as it must be. So this is no step towards a gap; it shows that the only PROVED violations of positivity (single complementary pairs, L5.1) do not touch the combination that the reduction in L2 uses.

**L7.2 In the bulk (ARGUED: tree calculation of the reader and my renormalisation-group calculation agree).** In units g^2 log M/(2 pi^6 M^8): complementary pair -1, pair with a common direction +6, sums 3(-1) + 6(6) = +33. With the running coupling rho = g^2(x)/g^2(a): the sums behave like rho^2 - 1 >= 0; a complementary pair like rho^2/6 + rho^(-14/11)/3 - 1/2, which is negative only while rho < 1.157, that is for x < a exp(0.37 beta).
**L7.3 In small spatial boxes (reader, from (NK.1)):** zero-momentum sums of E against B at time distance u: the limit is int int <A_tot e^(-uL) A_tot> > 0, because (A_tot + B_tot) Omega = E_0 Omega.
**L7.4 What this leaves.** (SIGN) for the sums is now checked in every regime where anybody can calculate: strong coupling, fixed torus, bulk at orders g^0 and g^2, running coupling, small boxes, Monte Carlo up to 8^4. No proof at coupling of order one. A no-go of the reader: for a transfer matrix e^(-bB/2) e^(-kC) e^(-bB/2) with B, C >= 0 the total response has the right sign for 2 x 2 matrices and always in the Hamiltonian limit (concavity of the ground energy), but fails in 0.3 to 0.9 per cent of random 3 x 3 to 6 x 6 examples. So at a finite time step operator structure alone does not give even the zero-momentum version.
