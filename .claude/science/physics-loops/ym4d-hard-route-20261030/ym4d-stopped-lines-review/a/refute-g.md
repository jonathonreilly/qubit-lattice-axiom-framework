Status: FINISHED

# Refutation attempt on recommendation G (missing sections GE to NI of the second run)

Started 2026-12-23. Marks: VERIFIED = derived/computed by me or read at the cited line; INFERRED; UNSURE.
Path shorthand: B = record/ym4d-fresh-attack-b-astra63/build.md, CP = record/ym4d-fresh-attack-b-astra63/CHECKPOINT.md,
A1 = record/ym4d-fresh-attack-astra63/build.md, FIN = record/FINISH.md

## Running notes (raw, in order of finding)

- [VERIFIED, by grep over all of record/] No text of sections GE..NI in record/. Only traces: CP lines 92-172 and the Lean files ImpactEuler, TraceLoss, NullBracket, RadialAdjoint, FlatSign, PlaneLog, MovingBox, MatrixVirial in ym4d-fresh-attack-b-astra63/.
- [VERIFIED, read] IMPORTANT: a DIFFERENT run, row 2456 (`method-transfer-astra63`), has the *written text* of the same endpoint bound:
  record/ym4d-method-transfer-astra63/transfer.md, eq. (2446) at Experiment CCCLXI (line 43616 ff): sup over phases, sup over t of U_t^2 < infinity,
  U_t^2 = t^-2 int (1+m/t)^(-5/2) d rho_2, i.e. rho_2(0,s] <= C s with one constant for all phases. Also (2410) one low pressure => common gap (line ~42930),
  (2460) gap <=> A = A_UV, (2466) every IR limit of the curl 2- and 3-point functions finite, nonzero, free-type. "conditional, unreviewed".
  So "the text is not in the record" is true for GE..NI but false for the *claim* rho_2(0,s] <= C s.
- [VERIFIED, computed] programs in work/refute-g/ test the identities of FH-FN and of the missing sections in free theories. All pass (tables in sections 1.2 and 4A.3 below).
- [VERIFIED, read] line P was already checked (row 2578, FIN line 2686); line H was checked in row 2542.
- [VERIFIED, read] the "conformal" in CP line 94 needs FT-GD (B 14206-15123), which the recommended background FH-FS leaves out.

(The ordered report starts here.)

## 1. The foundation FH to FO (B 13428-13899)

### 1.1 Result
No wrong line found. What follows separates re-derived, only read, not verified.

### 1.2 Programs (work/refute-g/, C or plain Python, no libraries; every line VERIFIED = computed)

| program | what is tested | theory | result | control |
|---|---|---|---|---|
| free_fj1.c | (FJ.1) U_Q f_R = U_R f_Q | massless scalar, Weyl, Maxwell; y=1, four pairs (Q,R) | equal to 2e-16 | flipping the sign of the E_12 term breaks it (0.118 against -0.118) |
| massive_fj1.c | (FJ.1) | free MASSIVE scalar, m = 0, 0.1, 0.3, 0.49 | equal to 1e-15 | - |
| spin_fj1.c | (FJ.1); full matrix form of (FH.2) and the contraction of (FI.1), also at q=0 | free MASSIVE scalar, Dirac and Proca field, m = 0.1, 0.3, 0.35: all helicity transitions present, no scale invariance | (FJ.1) equal to 1e-13; the two sides of (FH.2) differ by a polynomial of degree 2 in r at each fixed q (differences of order 3 to 6 are 1e-12, those of each side alone 0.3 to 14) | flipped sign fails (0.237 against 0.417) |
| fh2.c | same as the last item, orders 3 to 9 | massive scalar m = 0.3 | same | same |
| dh3.c | selection rule (DH.3) with axes (DH.4); (DL.2) | two-body states | all entries with abs(i+j)>2 vanish to 1e-16; remainder of (DL.2) is O(Q^-3) | the unrotated matrix does not vanish |
| fk7_free.py | (FK.7) with the coefficients (FK.6), gamma = 1 | massless scalar, Weyl, Maxwell | equal to 1e-15 (1e-11 for the Maxwell quadrature) | wrong sign of the k=1 term fails |
| fk7_gamma.py | (FK.7) at gamma = 2, 1.5, 1.25, 1, 0.85, 0.75, 0.5, 0.25, 0.05; (FN.4); (FL.2) | free scalar in 4+n flat dimensions read by its 4-dimensional stress, gamma = 1+n/2, closed formulas, continued to -2<n<0 | (FK.7) equal to 1e-15 at every gamma; both sides of (FN.4) equal 1; (FL.2) = -1/4 + 1/4 = 0 | see next paragraph |

(Two more programs, missing_core.c and endpoint_core.c, test the claims of the missing sections; see 4A.3.)

The program fk7_gamma.py is the most telling one for FK-FN. (FK.7) is linear, so it must survive the continuation to n<0, that is to
gamma<1, and it does. What fails there is positivity: norm^2 of beta_2(0.3) is 0.91, 0.95, 0.97, 1.00 at gamma = 2, 1.5, 1.25, 1
and 1.017, 1.030, 1.064, 1.103, 1.140 at gamma = 0.85, 0.75, 0.5, 0.25, 0.05, against the bound (FK.1) norm <= 1.
So the mechanism of FL and FN (scalar equation + contraction => gamma >= 1) is exactly right, and gamma = 1 is the true borderline.

INFERRED (standard theorem): <TTT> of a 4D conformal theory is a linear combination of the three free structures and the
identities are linear in rho*E, so (FJ.1) holds in every 4D conformal theory.

### 1.3 Step by step

RE-DERIVED BY HAND, no error found (VERIFIED unless marked):
- FH.1 kinematics (B 13428-13489): frames, sign of the half-angle, input wave (FH.1) proportional to D^2 R c R, the common factor b,
  P = D R, joint homogeneity 2 of P and F (needed for FH.2 to pass to rescaled limits).
- FI (13490-13583): decomposition (FI.4), power counts (FI.2)-(FI.7), the difference polynomial is o(abs(q)^2) at infinity, and its value and
  first derivative at q=0 vanish, because P_y(r)F_y(r) and (d_i P_y(r))F_y(r) are polynomial in r and k avoids the origin.
  Uses gamma<1 strictly (FI.6 summation at large mass). Correctly stated by the author.
- FJ (13584-13636): the coefficient of exp(2i(theta-phi)) receives only incoming weight 2 and equals
  -4Q^2R^2 [E_22 + (y/Q)E_12 + (y^2/(sqrt6 Q^2))E_02] f_R; the other side is its mirror image.
- FK (13637-13717): (FK.1), (FK.8), the constants c_k, the exponent k-D of the outgoing Mellin variable; checked numerically above.
- FL (13718-13758): expansion at a,b -> 0, (FL.2), equality in Jensen and in the boundary derivative of a contraction, (FL.3) and the
  contradiction at large even arguments.
- FN (13787-13868): v_1(1+gamma)=0 and v_0(2+gamma)=0 are zeros of 1/Gamma; B(-2gamma) b_{2+gamma}(gamma)^2 = 1; the interpolation
  norm(|Z|^gamma u)^2 <= norm(|Z|u)^(2gamma) norm(u)^(2-2gamma) forces |Z|=1 for 0<gamma<1; at a large even m the left side of (FN.5) has a
  double zero and the right side a simple one, since 2 < 2+gamma+D < 4 keeps the other Gamma factor finite. The two tubes overlap as claimed
  and the convex-hull step contains the segment a in [-2gamma,0] of the line D=-gamma. No strip is missing.
- FM and FO.1 (13759-13786, 13869-13899), the compactness and mixture step: the mixture has weights 2^-j and components with left side >2^j, so its inverse
  alpha-moment diverges, its growth is bounded by (1+t)^N uniformly, so its exponent gamma is <= alpha < 1. The mixture is a direct sum of
  systems rescaled separately. All inputs are linear in rho*E (FH.2, DH.3) or hold componentwise ((BE.1), h, first and second moments), and
  FH.2 is only used with position tests that avoid the origin, so the theory-dependent subtraction degree never enters. The normalisation of T drops out,
  because E(0)=1 and only the common wave normalisation changes. This step is sound.

READ ONLY, no error seen, not verified:
- steps 1-5 of FH.1: distribution theory for a singular mass measure, boundary values, the transfer to a fixed null cut (13449-13462);
- the modular foundation: BE (4890-5034), BF, BG-BH (5161-5447), BI.2 (wedge and cut geometry, "substantial external mathematical inputs"),
  BI.3, BJ (5556-5617), BK (5618-5737). They import Bisognano-Wichmann, Araki-Zsido, Borchers and a preprint of September 2026
  (cited as dl/scale/text.txt, which is NOT in record/, so its lines cannot be checked here);
- DN (9669), the joint realisation used by FK; DP (9795) was read and its use in FI-FO checked.
In free theories the statements behind BE and BJ are elementary and true: h = x(1-x) r^2 (r = transverse separation), H_g = integral of g against the energy flux,
and (BE.1) is finite propagation speed (Paley-Wiener); VERIFIED by hand for the massive scalar.

### 1.4 Hidden assumptions looked for
- Helicities: none. FH-FO allow all transitions (the Proca test contains all of them). VERIFIED.
- Scale invariance of the theory: none. It appears only in the limit built by DP. VERIFIED (massive tests).
- Finiteness: (FO.1) says something only if its right side is finite, i.e. for N above the growth order; the author says so for FM (13767). VERIFIED.
- Mixture normalisation: harmless, see FM/FO above. VERIFIED.
- What is really assumed is BI.1 (5448-5456): one Wightman vacuum, positive energy, a local conserved stress with polynomial energy corners at a point (J.1), compact boost Ward action,
  and (BH.3). The phrase "assuming only that the two- and three-point functions approach free Maxwell theory" in the recommendation leaves this out.
  Nobody has confirmed BI.1 with these exact bounds for the November family inside the record. UNSURE.
- gamma = 1 is NOT covered: "At gamma=1 ... the Jensen step has no rigidity" (13866). The endpoint bound rho_2(0,s] <= C s is therefore entirely in the missing part
  as far as this run is concerned. But FH-FS contain the ingredients from which it can be rebuilt, see 4A.

Verdict on point 1: the foundation stands. I could not find a wrong line, a wrong sign or a hidden assumption that empties it.

Additions to section 1:
- (BH.3) (B 5292-5320) says that the total spectral weight of the stress below mass^2 L is at most C(1+L). It is an ultraviolet bound with a
  constant that belongs to the given theory, and it is part of BI.1. For a fixed theory it already gives rho_2(0,s] <= C s for s >= 1.
  The new content of the endpoint claim is therefore (i) s -> 0 and (ii) one constant for all vacuum phases. VERIFIED (read, elementary).
- A second derivation of the key identity exists in the record: transfer.md (2457) (row 2456, lines 43616-43830) is the same identity as (FN.4)
  with the same constant, A_d = 2^d Gamma(1+d) = b_{2+gamma}(gamma) for d = gamma. That run did not see build.md of row 2467 (FIN 2564, 2575) and
  row 2467 did not see it. So two runs of the same model reached the same exclusion of gamma < 1 by different routes. VERIFIED (read; constant by hand).
- What FR says about the borderline (beta_2 constant, norm of |Z|u equal to 1 at gamma = 1) is true in the free scalar theory. VERIFIED (computed).

## 2. Counterexamples

### 2.1 Result
None found. I computed or bounded rho_2 for every class named in the task (program point2.py; closed densities checked against spin_fj1.c).
VERIFIED for the free, mixed and Kaluza-Klein cases; INFERRED for the statements about interacting conformal theories, which rest on published theorems.

### 2.2 Free massive fields and mixtures
Closed two-particle densities d rho_2/ds relative to their massless value, with z = 4m^2/s (VERIFIED by the independent light-front program):
scalar (1-z)^{5/2}; Dirac (1-z)^{3/2}(6+4z)/6; massive vector (1-z)^{1/2}(13+14z+3z^2)/13.

| theory | largest value of (FO.1) left side / right side | largest value of rho_2(0,s]/(c_uv s) |
|---|---|---|
| massless, alpha, N | (N-1)/(1-alpha) exactly | 1 |
| massive scalar | below the massless value | 1.000 (approached at large s) |
| massive Dirac | below | 1.000 |
| massive vector | below | 1.011 (at s = 200 m^2); the density itself reaches 1.137 at z = 0.414 |
| Maxwell + 10^6 heavy scalars; 10^4 light scalars + one vector; scalar + 10^4 vectors | below (alpha=.5, N=2: at most 2.000 of 2; alpha=.9, N=2: 9.13 of 10; alpha=.99: 21.8 of 100) | between 1.000 and 1.011 |

(FO.1) can fail for a mixture only if it fails for a component, because both sides are linear in rho_2 and positive. VERIFIED (elementary).
So decoupled sums with very different scales or very different numbers of fields cannot produce a counterexample.

### 2.3 Large N, narrow spin-two states
- Hard-wall model of a confining large-N theory (stress spectrum = narrow states at m^2 = 14.68, 49.22, 103.5, ... with weights from Bessel functions):
  rho_2(0,s]/(c_uv s) is largest at the first state, 1.68; (FO.1) ratio at N = 4 at most 14.5. Both finite, both independent of N_colour,
  because rho_2 and c_uv both scale like N_colour^2. VERIFIED (computed in the model). The model is not a proof about QCD.
- A single light, narrow spin-two state with NOTHING above it up to a factor G in mass would violate (FO.1): the ratio grows like 7.7, 21.9, 37.5
  for G = 10, 100, 1000. So (FO.1) forbids a parametrically large hole above such a state. This is a quantitative form of the Weinberg-Witten theorem.
  I know no consistent theory with a local stress tensor that has such a hole. INFERRED (not a proof that none exists).

### 2.4 Extra compact dimension
A five-dimensional free scalar on a circle, read by its four-dimensional stress, has rho_2(0,s]/s = 1.0, 1.15, 3.28, 10.3, 32.7 at s = 1, 10, 10^2, 10^3, 10^4
(like 0.327 sqrt(s)). The endpoint bound fails, but only because the ultraviolet hypothesis fails: the theory is not free Maxwell at short distance and
violates (BH.3). (FO.1) holds there as soon as N makes the right side finite. VERIFIED. This shows that the ultraviolet hypothesis is really needed
for the endpoint statement; it is not decoration.

### 2.5 Flows between conformal theories
At a conformal fixed point rho_2(0,s] = const * c * s. Hofman-Maldacena: 1/3 <= a/c <= 31/18. a-theorem: a_IR <= a_UV. Together
c_IR <= 3 a_IR <= 3 a_UV <= (31/6) c_UV. So c can grow along a flow (the c-theorem is false), but not by more than 31/6 = 5.17. Example that would use
some of this room: SU(2) with ten flavours, if its chiral symmetry were broken: c_UV = 156, c_IR = 189 in units of a scalar (whether it is broken is not known).
Conclusion: the endpoint bound is consistent with all known flows, but only with a constant proportional to c_uv and larger than c_uv. INFERRED from published theorems;
arithmetic VERIFIED.

### 2.6 Which claims need a constant that depends on the theory
- (FO.1): the constant C(N, alpha) is universal. No theory dependence needed. VERIFIED in the cases above.
- rho_2(0,s] <= C s: the constant must be proportional to c_uv, hence to the number of gluons. For the SU(2) family c_uv is fixed, so "one constant for all phases"
  is meaningful there. The checkpoint itself says "C c_uv s" (CP 97); the recommendation drops the factor. The rate at which a phase approaches its
  ultraviolet limit cannot enter, because the bound is scale invariant.

## 3. The benefits

### 3.1 Line P: correct as far as it goes
- plan-2569-P-astra63.md:393 says it literally: "if y is bounded on a late tail, M is bounded there and (7.1) gives the requested uniform implication". The check
  (plan-2569-P-carbon-check.md:78 and 225) confirms it. Same family (publishedRun, defining SU(2)), same selected phase. VERIFIED (read).
- One phase is enough: GE-GI alone would do; the uniformity of GT is not needed. VERIFIED (read).
- What is missing in the recommendation: P is one of two conditions. The other one, E (liminf y(t) = 0), stays open, and with y bounded E becomes equivalent
  to the gap (check, lines 17 and 78; FIN 2686). Free Maxwell has bounded y and satisfies P (check, line 17). So "finished" means "no longer a separate obstacle",
  not "progress on the gap".

### 3.2 Line H: needs one more input
- plan-2533-H-astra63.md:36: H holds iff d(t) = f(t) - f(2t) is bounded or the mass is positive. In a gapless phase an upper bound on y alone does not bound d:
  y could still have dips. One also needs a lower bound on y at late times. VERIFIED (read; elementary: d(2t) = 10 log 2 + 2 log(y(t)/y(2t)) in the normalisation y(t) = t^5 sqrt(c(2t))).
- The lower bound is available, but it is a separate statement: FS.1 of the second run (B 14106-14150: in a gapless phase inf c(u) > 0; this text IS in the record), or CP 94 (GJ-GK, "finite nonzero
  conformal curl limits"), or, for the November family and given the upper bound, Theorem 1712 of the first run (build.md 54603, (3587) at 54609: d rho -> c_inf d sigma with 0 < c_inf < infinity) with the all-scales
  clause of Lemma 1675 (53658). Upper and lower bound together bound d, so H holds; with the conformal limit d(t) -> 10 log 2 = 6.93. VERIFIED (read; the step from both bounds to d is elementary: the upper bound
  excludes that the weight sits at much smaller masses, the kernel decay excludes much larger ones), conditional on those theorems, which nobody has checked completely.
- H was already checked with the result "OPEN; no progress as a reduction" (FIN 2650), and Entry, M and H together are equivalent to the gap (FIN 2644).

### 3.3 The pressure criterion: correct, with one missing link
The step from rho_2 to the quantity in Theorem 1731 is not immediate. The complete chain, all in ym4d-fresh-attack-astra63/build.md, VERIFIED by reading:
1. rho_2((0,b^2]) <= B_* b^2 for all b, same B_* in all phases [this is GT, CP 97; GE-GI gives it only phase by phase];
2. Lemma 1675 (53658-53690, second line of (3533) at every scale): the block norm Z_chi(a) <= C a^6;
3. hence U_i <= C for all i ((3498), 53106), so W_n <= u for all n and all phases with one u (53110);
4. Corollary 1730 (55104, (3614) at 55111): one time with Pi(beta_u 2^n) < c'_u excludes a mass below 2^{-n}/4 in EVERY supported simple-vacuum phase.
So the past condition of Theorem 1731 (55128), which is used only to get W_n < u, does disappear. The author himself says after Corollary 1732 (55155 ff) that his own proof cannot drop it.
- Without the uniform constant one gets only: if the pressure tends to zero along a sequence of times, each phase is gapped, with no common lower bound. INFERRED.
- The thresholds beta_u, c'_u are existence constants without numerical value. VERIFIED (read).
- The checked status of these theorems is FIN 2588 (row 2480): 1658, 1662, 1729, 1731, 1663, 1730, 1732 confirmed. Lemma 1675 is not on that list. VERIFIED (read).
- The same reduction to one low pressure is already written for the October family: transfer.md (2410), line 42925. VERIFIED (read).

### 3.4 None of the three benefits uses the statement "gap iff I = 31 c_uv/18" (CP 96, 97, 103) or the finite tests of GU-GW.

### 3.5 Ultraviolet hypotheses for the November family
That the two- and three-point functions of the stress approach free Maxwell theory at short distance is cited, not proved, in the record: N/ScalingLimits:94-114 (quoted in
plan-2533-H-astra63.md:34), first run (1964), (1965) at 30626-30654, second run at 4064 and 5316. The release files are not in record/. UNSURE.

## 4. The factual claims

- "Text of GE to NI is absent from the whole of record/": TRUE. Searched by section label and by content (scalar reciprocity, two profile cancellations, UV average, strict Jensen,
  31/18 with I, plateau cost, projected defect, replication norm q*). The only traces are the checkpoint lines and eight Lean files in ym4d-fresh-attack-b-astra63/
  (ImpactEuler, TraceLoss, NullBracket, RadialAdjoint, FlatSign, PlaneLog, MovingBox, MatrixVirial), which check algebra only. VERIFIED.
- "Checkpoint lines 92 to 172 claim proofs of GE to NI": almost. Line 92 is a plan ("ARGUED new route GE onward, proofs being written"). The claims start at line 93. The last claimed proofs are NH-NI;
  then "NEXT NJ". VERIFIED.
- The file in the record is older than the checkpoint. CP 131 says "PROVED KC-KG in build", so the author's own build.md contained at least the sections up to KG. The copy in the record
  ends at GD. So the text very probably existed on the other machine at the stop. VERIFIED (read) / INFERRED.
- Reason of the stop: RIGHT. FIN 2575: stopped 2026-12-16 18:02-18:41Z because the account hit its usage limit. But the same row says "Its outputs up to the stop are relayed",
  which is not true for build.md. This sentence of the log should be corrected. VERIFIED.
- Did anybody use, check, repeat or refute the claims? Not used, not checked, not refuted. committee-Y/carbon/report.md:11 lists only the tail of the checkpoint as read. VERIFIED (search).
  REPEATED: yes, independently and before (see 5.1).
- The claim "rho_2(0,s] <= C s is not in the record" would be FALSE (the recommendation does not say it, but the reader will understand it so).

## 4A. The missing argument rebuilt, and tested without its text

I tried to break the central missing claim, rho_2(0,s] <= C c_uv s. Instead I could rebuild its argument from the key words in CP 92-97 and from the sections that are in the record.
Every exact identity in it passed a numerical test in three theories that are free but not conformal (MASSIVE scalar, Dirac and Proca field). The argument below is a sketch by me, not a checked proof.

### 4A.1 Notation
S = mass squared; u = the constant function 1 of helicity two on the one-stress space (the vector T_2(0)Omega / S at P^+ = 1, transverse momentum 0). E(dy) = distribution of the energy in the transverse plane,
measured from its centre (positive, total one). h = int |y|^2 E(dy) = lambda^2. m(z) = z K_1(z), g(z) = 2 J_1(z)/z.
P(t) = energy-weighted part of u at abs(y) > t; N(t) = part of u at lambda > t; e(t) = int g(t sqrt s)^2 d rho_2 - N(t).
J(t) = < u, [ min(h,t^2) - int min(abs(y)^2,t^2) E(dy) ] u >.  Omega(z) = int_0^z 2x (g^2-m) dx = 2 z^2 K_2(z) - 4 J_0(z)^2 - 4 J_1(z)^2.
Units: massless scalar c = 1. Then (c, a) = (1, 1/3), (6, 11/3), (12, 62/3) for scalar, Dirac, Maxwell, so a/c = 1/3, 11/18, 31/18.

### 4A.2 Steps
1. Pair (FJ.1) with the constant output function. The E_12 and E_02 terms drop out, because sqrt(S) times 1 in helicity one and S times 1 in helicity zero are the local vectors T_{+i}(0)Omega, T_zz(0)Omega,
   on which E(Q) acts only at y = 0. What is left is, in convergent form, <(1-f_R)u, (1-E(Q))u> = <(1-f_Q)u, (1-E(R))u>, with f_R = S/(S+R^2): "scalar reciprocity" (CP 93).
   (The record proves (FJ.1) for the homogeneous limit. For the actual theory it must be taken from (FH.2) by a mixed difference, as CP 92 says. In the massive theories I tested it directly, section 1.2.)
2. Let R go to infinity. For positions y different from zero this gives the exact law P(t) = int m(t sqrt s) d rho_2(s), t > 0: "measured punctured-plane tail of the constant is exactly int m(st) d rho" (CP 94).
3. Finite propagation ((BE.1), B 4890 ff) gives u = g(tM) u on lambda > t. Hence e(t) >= 0: it is the squared norm of g(tM)u on lambda <= t ("squared projection errors of g(tS)u", CP 94).
4. J(t) >= 0 by Jensen, because abs(y)^2 has mean lambda^2 in each configuration.
5. Put 4A(t) = J(t) - int Omega(t sqrt s) d rho_2/s. Then d(4A)/dt = -2t e(t) <= 0. One line: dJ/dt = 2t(N-P), and the derivative of the second term is 2t int (g^2-m) d rho_2.
6. A(t) -> a_uv = 31 c_uv/18 as t -> 0, if the two- and three-stress functions approach free Maxwell. So for every t > 0, in every phase, whatever the rate of approach,
        J(t) <= 4 a_uv + int Omega(t sqrt s) d rho_2(s)/s .
7. Both the zeroth and the logarithmic moment of 2z(g^2-m) vanish (CP 92: "exploit cancellation of zeroth and logarithmic moments"), so int_0^inf Omega dz/z = 0 and the last term averages to zero on long windows where
   rho_2 is proportional to s. If the intensity c(u) of FS (B 14106 ff) were unbounded, over scales or over phases, FO.1 and FS give windows of growing logarithmic length on which the normalised data converge to a
   homogeneous experiment. (By FO.1 the intensity on the ultraviolet side of a scale with large intensity is smaller by at most a subpower factor, so the windows can be chosen with large intensity.) There J tends to 4 E[b log b] per unit intensity, b = abs(y)^2/lambda^2, E b = 1, while 4 a_uv divided by the intensity tends to zero. So b = 1 almost surely.
8. b = 1 is impossible in a homogeneous experiment. With b = 1 the symmetric function of FQ becomes, at fixed l = a+b, a quadratic polynomial in a with leading coefficient 1 divided by Gamma(3-a/2)Gamma(2+a/2).
   Its zeros are 6, 8, 10, ... and -4, -6, -8, ... and at most two more. They would have to be symmetric under a -> l-a. For l = -1 they are not. This holds for finite and for infinite intensity.
   Hence the intensity is bounded by a universal constant times c_uv. This is the claim of CP 93 and the first claim of CP 97.
9. In a gapped theory A(t) -> 0, so (1/2) int_0^inf t e(t) dt = a_uv = 31 c_uv/18. This is the number I of CP 97. It is the known sum rule behind the a-theorem.

10. Because of step 7 and A(t) >= -const * (intensity), the total loss int t e(t) dt is finite. So towards long distances the inequality of step 3 is saturated on longer and longer windows. With the lower bound FS.1
   this should force rho_2 -> c ds with 0 < c < infinity on every infrared sequence ("inverting saturated disk tests", CP 94). INFERRED, I did not work this step out.

### 4A.3 Numerical tests (missing_core.c, endpoint_core.c, moments.py; logs in the same folder). VERIFIED = computed, mass 1

| statement | scalar | Dirac | Proca | expected |
|---|---|---|---|---|
| step 1, the two dropped terms (absolute value) | < 2e-10 | < 1e-9 | < 2e-9 | 0 |
| step 1, reciprocity at (Q,R) = (0.7,1.9) | equal to 1e-15 | 1e-14 | 1e-13 | equal |
| step 2, P(t) against int m d rho_2 at t = 0.05, 0.3, 1, 2.5 | 6e-9 | 2e-9 | 3e-10 (relative) | equal |
| step 3, smallest value of t^2 e(t) found | -6e-8 (rounding) | 9e-7 | 4e-5 | >= 0 |
| step 5, A(t) from the local formula against a_uv minus the loss, 7 values of t from 0.003 to 5 | 6e-6 | 1.5e-5 | 3e-5 | equal |
| step 6, A(t) at t = 0.003 | 0.333333 | 3.666599 | 20.99834 | 1/3, 11/3, 21 |
| step 9, (1/2) int t e dt | 0.333342 | 3.666682 | 21.000009 | 1/3, 11/3, 21 |
| <u,(h-4/S)u> = 4(c-a)_uv | 2.66665 | 9.33332 | -31.9996 | 8/3, 28/3, -32 |
| JA (CP 116): [h u_2 + sqrt(3/2) D_+ u_0] in helicity 2 = 4/s, three masses | 1e-8 | 1e-8 | 1e-8 | equal |
| IS (CP 113): norm^2 of sqrt(S)(h-4/S)u, divided by 4 | 1.33335 | 14.66649 | 83.9989 | 4 a_uv = 4/3, 44/3, 84 |

The ultraviolet limit of the Proca field is Maxwell plus one scalar, so its row tests the Maxwell number 62/3 = 12 * 31/18 as well.
The ratio A(t)/(local intensity) never falls below 1/3 in the three theories.
The three free angular laws give E[b log b] = 1/3, 11/18, 31/18 (moments.py). For a conformal theory c <= 3a is the lower Hofman-Maldacena bound, so asymptotically the intensity is at most 3 a_uv = (31/6) c_uv.
That this is the author's own argument is confirmed by a Lean file that did reach the record: ImpactEuler.lean works with the numbers 1, 2/3, 23/45 (written as 45, 30, 23 over 45) and ends with the fractions
1/3, 11/18, 31/18. These three numbers are int_0^1 xi^{m+1} log((1+xi)/(1-xi)) d xi for m = 0, 2, 4, that is, the integrals needed for E[b log b] with the law (FY.1). VERIFIED (computed).
What the identities cannot see: they are linear in rho_2 E, so they also hold for "theories" with negative multiplicities. The bound comes only from e(t) >= 0, that is from positivity plus finite propagation.

### 4A.4 Status
- The identities of steps 1-6 and 9 in the three massive theories: VERIFIED (computed).
- Steps 5, 7 (moments), 8 (zeros): VERIFIED (by hand), given FQ and FY.4 as they stand in the record.
- The argument as a whole, for an interacting theory satisfying BI.1: INFERRED. Open details for a checker: (FJ.1) for the actual theory and uniform approximation of the constant output function in step 1 (the author's "mixed difference" and "UV average"),
  commutation of h with E(dy) in step 4 (the author's joint realisation DN), lower semicontinuity of J and convergence of the Omega term in step 7, and the ultraviolet limit in step 6.
- NOT rebuilt: the converse "no gap implies a strictly smaller I" and the word "nonzero" in CP 94. Both need the lower bound inf c(u) > 0 in gapless phases, which is in the record at FS.1 (B 14106-14150, from AT.2 and AP.5); read only.

## 5. Is it worth it?

### 5.1 The same bound is already written out in the record
transfer.md (row 2456, stopped 2026-12-16 11:33Z, FIN 2564), Experiments CCCLXI-CCCLXIII, line 43616 ff, equation (2446): the supremum over all phases and all scales of
U_t^2 = t^{-2} int (1+m/t)^{-5/2} d rho_2 is finite. This is rho_2(0,s] <= C s with one constant for all phases. Same file: (2410) line 42925 one low pressure gives a common gap;
(2460) line 43843 gap iff A = A_UV = 31 dim g/(12960 pi^5); (2466) line 43985 every long-distance limit of the curl two- and three-point functions is finite, nonzero and of free type.
So this file contains, with full text, the counterparts of CP 93, 94, 96 and 97. It is marked "by hand, conditional, unreviewed", and it is written for the OCTOBER construction, not for the
November family. The two runs did not see each other. VERIFIED (read).

### 5.2 For the November family the consequences are already written too
First run, build.md: given B_* = sup_b b^{-2} rho_2((0,b^2]) < infinity, Theorem 1674 (53587), Lemma 1675 (53658), Proposition 1676 (53691), Theorem 1712 (54603, scale invariance, 0 < c_inf < infinity)
and Theorem 1725 (54932, full stress tensor with special conformal Ward identities). So CP 94 (GJ-GK) and B's own FT-GD duplicate them once the bound is known. That run's own attempt at the bound
(sections 1055-1078) is unfinished. VERIFIED (read). What the November family lacks is ONE statement: the bound.

### 5.3 Selectivity
The bound is true in theories without a gap: free Maxwell, and conformal phases of Banks-Zaks type. Row 2480 says so: "even completing B_* < infinity ... cannot by itself exclude m_chi = 0".
The recommendation admits this. VERIFIED (read).
The live plan (rows 2583-2590) does not use the bound. VERIFIED (read). Lines P, E and H were ended by a rule that row 2588 has replaced, and row 2590 has them under review again (FIN 2696, 2698).
If P is reopened, the bound would leave E alone as the condition for a gap. This is a simplification, not a step towards smallness.

### 5.4 What I would do with one checker's time
1. Copy the text from the other machine now. This costs minutes and prevents a loss. (The account there was reset on 2026-12-18, FIN 2602, and later rows ran on it, so the machine is reachable.)
2. Give the checker ONE statement: the uniform bound. The recovered GE-GI and the first claim of GT if the copy works. If it does not, section 4A above is a complete list of steps to check; the missing text is not
   indispensable for the bound. In both cases FH-FS is the right background, and it must be checked with its inputs BE-BK and DH-DP.
3. Do not spend the time on GJ-GK or GU-GW: the first is replaced by Theorems 1712 and 1725 of the first run, the second is needed by none of the three benefits.
4. Then connect the bound to the first run through Lemma 1675 (53658) and Corollary 1730 (55104). That is where it earns something: one low pressure at one time gives a common gap.

## 6. Verdict on the recommendation as a whole

It SURVIVES, with corrections. I found no wrong line in the foundation, no counterexample, and no benefit that is false. My attempt to break the central missing claim ended in a reconstruction of it (section 4A);
I now think that rho_2(0,s] <= C c_uv s is true under the stated hypotheses (INFERRED, not a checked proof).
But the value of the recommendation is smaller than it says, for three reasons:
1. the bound already has a full written (unreviewed) proof in the record for the October construction (5.1), and its argument for the November family can be rebuilt in a page from FH-FS (4A);
2. for the November family everything that would follow from the bound is already written in the first run (5.2), so only the bound itself is missing;
3. the bound holds in gapless theories too and does not move the gap (5.3).
The range proposed for the checker fits the bound (GE-GI, first claim of GT, background FH-FS). It is too wide for the three benefits (GJ-GK and GU-GW are not needed for them) and too narrow for the words
"conformal" (needs FT-GD, 14206-15123) and "gap iff" (needs GL-GS or HJ-HN).

## 7. Wording changes I would insist on

(a) "lines 92 to 172 claim proofs of GE to NI": line 92 is a plan ("proofs being written"). The claims that matter are lines 93, 94 and 97.
(b) "assuming only that the two- and three-point functions approach free Maxwell theory": replace by "under the stress-space hypotheses BI.1 (build.md 5448, including the
    ultraviolet bound (BH.3)) and the cited modular theorems, and assuming in addition that ...". Lines 95-96 (GL-GS) assume free Maxwell behaviour of ALL
    stress words, line 97 also names a scalar ultraviolet upper bound for GV, and line 97 does not say which of its claims use which of these. Line 103 (HJ-HN) claims to remove the all-word assumption for the equality.
(c) "one constant for all vacuum phases": add "at fixed c_uv; the constant is proportional to c_uv".
(d) "line P is finished": replace by "(P) holds for the SU(2) published run; condition E stays open and is then equivalent to the gap".
(e) "line H is settled": replace by "H holds if the lower bound in gapless phases is added (FS.1 of build.md, line 14106, or Theorem 1712 of the first run, line 54603)".
(f) pressure criterion: add "through Lemma 1675 of the first run (line 53658) and Corollary 1730 (line 55104), with the constant uniform over phases; the thresholds have no numerical value".
(g) add: "The same bound is written out, unreviewed, for the October construction in ym4d-method-transfer-astra63/transfer.md, (2446), line 43616; the consequences for the November family,
    given the bound, are Theorems 1712 and 1725 of the first run."
(h) background for the checker: BE-BK (4890-5737) and DH-DP (9282-9850), which FH-FS use throughout; FT-GD only if the word "conformal" is to be checked; GL-GS or HJ-HN only if "gap iff" is to be checked.
(i) log row 2467 (FIN 2575): "Its outputs up to the stop are relayed" is not true for build.md (the checkpoint, line 131, speaks of KC-KG "in build").

## 8. What I did not check

- The modular foundation BE-BK (4890-5737) beyond reading it, and the theorems it imports. One cited source (a September 2026 preprint, dl/scale/text.txt) is not in record/.
- Steps 1-5 of the proof of FH.1 (13449-13462): read, not verified; confirmed only through free massive scalar, Dirac and vector fields.
- DN (9669), FP-FS (13900-14205) and FY (14642-14711): read, not verified. FT-FX and FZ-GD: headings and selected passages only.
- My own reconstruction 4A for interacting theories: a sketch. It has been tested only in free massive theories, and nobody else has read it.
- The proof of the bound in transfer.md beyond reading CCCLI-CCCLIII and CCCLXI-CCCLXIII, and whether its hypotheses hold for the November family.
- Whether the November statements really give BI.1 and uniform two- and three-point ultraviolet limits. The release files are not in record/.
- Whether the missing text still exists on the other machine.
- First run, sections 1006-1049 (Theorems 1674-1725): read at the cited lines only.
