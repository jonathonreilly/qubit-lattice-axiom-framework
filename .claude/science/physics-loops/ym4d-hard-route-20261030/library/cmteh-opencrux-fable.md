# Row 2259: the finite-volume entrance, probe by Claude Fable 5.2

Author: Claude Fable 5.2 (laptop subagent), 2026-12-05. Checked by no one.
Record read at ~/ym4d-lead/clone (LANE = .claude/science/physics-loops/ym4d-hard-route-20261030), working tree as found.
Files: this note only. No script and no Lean file was written (section 8).

Plain summary. The entrance is NOT proved. No inequality at a named coupling in the band is proved.
Three elementary statements are proved (Lemmas A and B, Theorem GEN). They remove one failure mode,
the coexistence of the twins, at all but countably many calibration levels. They do not touch the
massless failure mode. By my own fixed criteria (section 2) the mechanism is a filter, not a route.

## 0. Sources read (primary lines)

| Use | File and lines | Status on file |
|---|---|---|
| Entrance, contraction, scope | library/cmte-contraction-opus.md L1-140 | row 2206, a check of row 2080 (1) |
| Stiffness K1, Lemma MIX, FS, TW, hypothesis (c), (FU) | library/cmteg-exit-opus.md L1-238 | row 2241, unchecked |
| Twin 1953: label tilt, (7), (8), seed failure | library/gap-wpar-astra62.md L96-171 | checked by row 1958 |
| Twin 1948: construction (5), kink at J_* | library/gap-select-astra62.md L231-262, L548, L690-800 | checked by row 1952 |
| Consumer | ym4d-term/GapChain/CubicSeed.lean L143-225 | Lean, read only |
| betaAt = (renormalizedBareCoupling)^-2 | lean/gapchain/GapChain/Stage0.lean L150-151 | Lean, read only |
| Least root: g_K least t > 0 with referenceResponse L M K (t^2)^-1 = fixedPhysicalLevel g0 | library/gap-weakend-inventory-luna.md L42-50 (quotes ReferenceRoots.lean 9-23); library/cmteg-couplingwin-astra62.md L82 | CITED from those notes; I did not read the release source |
| "for one l and one g_0" | FINISH.md L1614 | lead's text |
| Convex pressure, DIL identity | library/gap-phys-seed.md L346-354 | rows 697-699 |

Record search before deriving (grep of FINISH.md and library/): Turan log-concavity of I_{2j+1}/I_1 is on
file (row 996 line, FINISH L1081); SU(5) and 5D numerical twins are on file (FINISH L1990); convexity of
the pressure in beta is on file (gap-phys-seed.md L348). I found no use of "all but countably many
calibration levels" or of a Lebesgue-exceptional set of couplings as a mechanism (greps: "almost every
coupling", "a.e. beta", "countably many", "generic g_0", "vary g_0"; the only hits are unrelated). A grep
is not a proof of absence.

## 1. The mechanism (G): a generic calibrated coupling in an exponential family

Facts used.
(h1) The Wilson family is a one-parameter exponential family. The parameter beta is conjugate to
     S = sum_p x_p, x_p = tr U_p / 2. So log Z_Lambda(beta) is convex in beta on every torus, and
     d/dbeta log Z = E S, d^2/dbeta^2 log Z = Var S.
(h2) The calibration sweeps that same parameter. At cutoff K the coupling beta_K is the largest
     positive root of R_K(beta) = rho, where R_K is the release's reference response and
     rho = fixedPhysicalLevel(g0) (CITED, section 0). The parameter beta_K moves when rho moves.
(h3) The chain needs one g0. The consumer su2_fixed_observable_gap_of_cubic (CubicSeed.lean L213-219)
     is an implication at each g0 separately. One g0 with CubicSeedAlong gives a gapped theory.

Idea. A convex function of one variable has at most countably many kinks. A twin fails the entrance at
a kink of its own convex pressure. So a proof may discard a countable (or Lebesgue-null, or small) set of
levels rho. On the remaining levels the Wilson measure cannot fail in the way the twins fail.

Why it is selective against the twins. Each twin is tuned to a kink (T1 below). The tuned twin curve
y -> w_{y, t_*(y)} of row 1953 is not a sweep of a natural parameter with a fixed statistic. Wilson's
calibration is such a sweep. That is the step a twin cannot copy.

What it does not do. It has no step that fails for a massless phase (T2, T3, T5).

## 2. GUIDE: criteria fixed before any test

No numerical run was made. Every test below is exact or a citation. The criteria were:
(g1) Each twin of M1 fails (G) at a named step, with a proof or a checked citation.
(g2) Four-dimensional compact U(1) at weak coupling fails (G) at a named step.
(g3) The proved inequality bounds its quantity from above, in every finite volume, with explicit constants.
Rule: (G) counts as a route only if (g1), (g2), (g3) all hold. Outcome: (g1) holds, (g3) holds, (g2) FAILS.
So (G) is not a route to the entrance. It is a filter for the M1 failure mode only.
Direction of each estimator: Lemma A bounds 1 - u from above. Lemma B bounds a Lebesgue measure from
above. Theorem GEN (ii) bounds two tail probabilities from above. Nothing here bounds Phi_2.

## 3. Proved statements

Notation. Lambda is a periodic 4D torus with integer sides >= 3, V sites, 4V links, n = 6V plaquettes.
Haar probability on links. f_Lambda(beta) = log of the integral of exp(-beta sum_p (1 - x_p)).
u_Lambda(beta) = E_{Lambda,beta}[S]/n is the mean plaquette. chi_Lambda(beta) = Var_{Lambda,beta}(S)/n.
Then f' = -n(1 - u), f'' = n chi, f(0) = 0, f is convex. Normalization constants cancel in Phi_2.

**Lemma A (energy bound; PROVED).** For every such torus and every beta >= 1/2,

    1 - u_Lambda(beta) <= B(beta) := ( log(4 beta) + (2/3) log 6 + 2 ) / beta.

Proof. Let B_e be the set of U in SU(2) with rotation half-angle theta in [0, e], where
U = cos theta + i sin theta (n . sigma). Haar(B_e) = (1/pi)(e - (1/2) sin 2e). For 0 < e <= 1,
sin 2e <= 2e - (2e)^3/6 + (2e)^5/120, so e - (1/2) sin 2e >= (2/3) e^3 (1 - e^2/5) >= (8/15) e^3, and
Haar(B_e) >= 8 e^3/(15 pi) >= e^3/6. The half-angle is the bi-invariant distance to the identity and it
is subadditive under products. If all links lie in B_e and 4e <= pi, each plaquette holonomy has
half-angle at most 4e, so 1 - x_p <= 1 - cos 4e <= 8 e^2. Restrict the integral to B_e on every link:

    f(beta) >= 4V log(e^3/6) - 48 V beta e^2.

Take e^2 = 1/(4 beta). For beta >= 1/2 this gives e <= 1/sqrt 2 < pi/4. Then
f(beta) >= -V [ 6 log(4 beta) + 4 log 6 + 12 ]. Convexity and f(0) = 0 give beta f'(beta) >= f(beta).
So n (1 - u) = -f'(beta) <= V [ 6 log(4 beta) + 4 log 6 + 12 ] / beta. Divide by n = 6V. QED

Remark. The true value is 3/(4 beta) to leading order (CITED, standard). The logarithm is a loss of the
method. The bound is uniform in the torus.

**Lemma B (CHI-W, the window inequality; PROVED).** For every torus as above and 1/2 <= b1 < b2,

    integral over [b1, b2] of chi_Lambda(beta) dbeta = u_Lambda(b2) - u_Lambda(b1) <= B(b1).

Hence for every M > 0,  Leb{ beta in [b1, infinity) : chi_Lambda(beta) > M } <= B(b1)/M.
Hence for every q, d > 0 the set of beta >= b1 at which the plaquette mean S/n is two-sided spread,
that is Pr(S/n >= a + d) >= q and Pr(S/n <= a - d) >= q for some real a, has Lebesgue measure at most

    B(b1) / (n q d^2).                                                             (BIM)

Proof. chi = u' and u <= 1; then Lemma A. Markov's inequality gives the second line, with b2 -> infinity.
If the two tails have mass q at distance d on both sides of a, then Var(S/n) >= q d^2, whatever the
mean is, so chi = n Var(S/n) >= n q d^2. Apply the second line with M = n q d^2. QED

Meaning. Row 1953's twin has property (7) at its coexistence weight: Pr(m >= 3/4) >= 7/16 and
Pr(m <= 1/4) >= 7/16 on all large even tori (gap-wpar-astra62.md L128-134), where m is its label
fraction, the reading conjugate to its convex parameter t. (BIM) is the Wilson counterpart for the
reading conjugate to beta: on the torus of side D the plaquette mean can have a two-sided spread only
on a set of couplings of measure at most B(b1)/(6 D^4 q d^2). The sum of these bounds over the sides D = r L^K, K >= 1, is finite.

**Theorem GEN (no kink at a generic calibration; PROVED from the cited definition of beta_K).**
Let p(beta) = lim V^-1 log Z_Lambda(beta) along cubes. It exists and is convex (CITED, gap-phys-seed.md
L348; rows 697-699). Let E be the set of beta > 0 where p is not differentiable. E is countable. Let
N be the set of levels rho such that beta_K(rho) lies in E for at least one cutoff K at which the
least root is defined. Then N is countable. For every level rho outside N and every such K, with
beta = beta_K(rho) and u* = p'(beta)/6:
 (i) u_Lambda(beta) -> u* along cubes with V -> infinity;
 (ii) for every d > 0 there are c > 0 and V0 with
      Pr_{Lambda,beta}( |S/n - u*| >= d ) <= 2 exp(-c V) for every cube with V >= V0.
So at these couplings the Wilson plaquette mean has no two-sided spread on large cubes.

Proof. A convex function on an interval has countably many kinks. By definition R_K(beta_K(rho)) = rho.
If beta_K(rho) is in E then rho is in R_K(E). So N lies in the union over K of R_K(E), a countable union
of countable sets. No regularity of R_K is used. For (ii), let s > 0. Markov's inequality gives
Pr(S >= n(u* + d)) <= exp( F(beta + s) - F(beta) - s n (u* + d) ), F = log Z_Lambda. Divide the exponent
by V. It tends to p(beta + s) - p(beta) - 6 s u* - 6 s d. Differentiability gives s > 0 with
p(beta + s) - p(beta) - 6 s u* <= 3 s d. So the exponent is at most -2 s d V for large V. The lower tail
is the same with s < 0. (i) follows from (ii). QED

Limits of Theorem GEN, stated plainly.
- c and V0 depend on K. The theorem is a statement about large cubes at the fixed coupling beta_K.
  It says nothing uniform at the side r L^K itself. (BIM) is the uniform statement, but it lives in
  beta, not in rho. Moving (BIM) to rho needs a bound on |dR_K/dbeta| on the window. I have none.
- If fixedPhysicalLevel is injective in g0, "countably many levels" is "countably many g0". I did not
  check injectivity in the release source.
- It controls the energy reading x only. A coexistence of two phases with equal plaquette means is
  not excluded. No such twin is on file. No argument here excludes one.

## 4. Role in the chain

- The entrance implies a per-site variance bound for bounded plaquette readings on the doubling cubes
  (CITED: cmteg-exit-opus.md L186-190). Lemma B gives that bound for the action reading, in every
  volume, with an explicit exceptional set. It is a necessary consequence of the entrance, obtained
  without the entrance. It is the neutral half of row 2241's hypothesis (c) for the one reading f = x.
- It is not a step toward the entrance. Row 2241's (FU) stays: a variance bound does not bound the
  neutral thermal sum.
- Scope of M1 (ARGUED). M1 refutes any mechanism that proves the entrance at a prescribed coupling from
  finite local tests. It does not refute a mechanism that proves the entrance off a countable set of
  levels. For the twin families the natural-parameter line through the coexistence weight leaves the
  kink at once (proved in t for row 1953 by its (8), in J for row 1948 by its kink at J_*; in the
  Wilson direction x only if the two phases have different plaquette means, which I did not prove).

## 5. Tests T1-T5

T1. Twins. PASS, at the named step "the calibrated parameter is not a kink of the convex pressure".
 - Row 1953: P_{b_*}(t) has right slope >= 9/2 and left slope <= 3/2 at t_* (gap-wpar-astra62.md (8),
   L146-158; checked by row 1958). The label fugacity t is a convex parameter of the gauge marginal.
 - Row 1948: the pressure has a kink at J_* in the natural parameter J of exp(bx + J V_p)
   (gap-select-astra62.md L341-390, L548; checked by row 1952).
 Both are CITED. Theorem GEN is the Wilson side.
T2. Four-dimensional compact U(1), weak coupling. FAIL. (h1), (h2)-type sweeps and positivity all hold
 for U(1). Its pressure is expected to be differentiable in the Coulomb phase (GUESSED; not read). No
 step of (G) fails. U(1) on an interval of couplings is a model that meets every hypothesis of (G) and
 fails the entrance (CITED and conditional, as in cmteg-exit-opus.md L139-146: Phi_2 > 1/100 given the
 photon spectrum). So "(G) implies the entrance" is false as a class statement. This is a K1 for (G)
 as a sufficient mechanism. Its inputs are cited, not proved here.
T3. Five-dimensional SU(2), weak coupling (heuristic). Same as T2. No step of (G) reads the dimension.
T4. Strong coupling. Consistent. On the KP range the pressure is analytic (ARGUED from the convergent
 expansion on file; not re-derived), so E has no point there. (G) adds nothing in that range.
T5. Neutral spectator product. The product family is an exponential family with a convex pressure.
 Generic parameters do not remove a massless spectator. (G) does not exclude it. Only the class does.

## 6. What a beta-step would need (obstruction sketch, short)

Put G_M(beta) = Phi_2(M; beta) >= 0. Then G_M' = 96 M^4 (u_M - u_{2M}) and
G_M'' = 16 Var_M(S) - Var_{2M}(S) <= 96 M^4 chi_M (PROVED, direct differentiation; the first identity is
on file, gap-select-astra62.md L771-774).
- Soft step (PROVED). If G >= 0 and G'' <= C on [beta - h, beta'] with h = sqrt(2 G(beta)/C), then
  G'(beta)^2 <= 2 C G(beta) and sqrt(G(beta')) <= sqrt(G(beta)) + (beta' - beta) sqrt(C/2).
  (Proof: 0 <= G(beta - t) <= G(beta) - t G'(beta) + C t^2/2 for t in [0, h]. If G'(beta)/C <= h take
  t = G'(beta)/C. If not, t = h gives G' <= 2G/h = sqrt(2CG), a contradiction. Then Taylor upward.
  It needs G >= 0 on [beta - h, beta], so beta >= h, or even sides where Z is even in beta.)
  With C = 96 M^4 chi the entrance persists only for a coupling step of order M^-2 chi^-1/2. This is
  the reason the good set {beta : Phi_2(D; beta) <= 1/100 for some D} is open, and no more.
- Sharp step (ARGUED). A step of order one needs G_M'' <= Gamma^2 G_M with Gamma of order M/xi. If
  G_M ~ exp(-M m(beta)), this is |m'| <= kappa m. The entrance at a fixed physical side needs
  kappa = 1/g1 with no loss: with G(beta') <= G(beta) exp(integral of Gamma) the calibrated step
  g1 log 2 and one doubling return exactly the starting defect. There is no slack. A differential
  inequality with a worse constant gives a gap at every beta with a correlation length bound
  exp(kappa' beta), not the entrance. Near a critical point |m'|/m is unbounded, as it must be.
I spent no further time on this.

## 7. First unproved step

Under (G) the first unproved step is: for one level rho outside N and one r, Phi_2(r L^{K_j}) <= 1/100
at beta_{K_j}(rho) for infinitely many j. This IS the entrance. (G) removes one way for it to fail and
gives no way for it to hold. I have no first unproved step that is weaker than the entrance. I do not
present section 6 as one: it is stronger than the entrance.

Ideas tried and dropped without result (so they are not repeated): log-concavity of the weight in x
(Wilson is the affine boundary between the log-convex mixtures and the log-concave weights; I found no
implication from it); the multi-affine link structure (single-link von Mises-Fisher law; shared by U(1));
the two-replica swap form of the purity, P = (Tr_S - Tr_A)/(Tr_S + Tr_A) on T (x) T (a restatement);
the coupling-independent density ratio r(s) with P(beta) = E_beta[r(S + S')] (a restatement).

## 8. Lean and numerics

No Lean file. No proof step uses a finite computation: Lemma A's constants are kept symbolic, and its
only numeric comparisons are 15 pi/8 < 6 and 1/sqrt 2 < pi/4, used as analytic facts. No job was run
on the Mac mini. No Python was run. No number in this note comes from floating point, except the
remark that B(2.3) is about 2.35, which is not used.

## 9. Labels

- PROVED here (by hand, unchecked): Lemma A; Lemma B with (BIM); Theorem GEN given the cited least-root
  definition and the cited convex pressure; the soft step in section 6.
- CITED: twin kinks (rows 1953/1958, 1948/1952); necessity of a variance bound (row 2241); the
  consumer's quantifiers; the least-root definition of beta_K; U(1) weak-coupling facts.
- ARGUED: the scope of M1; analyticity on the KP range; the sharp-step count in section 6.
- GUESSED: differentiability of the U(1) pressure in the Coulomb phase; injectivity of the level in g0.

Yardstick (FINISH rule 13 (f)): no band endpoint moves; no lemma at a named coupling in the band is
proved. Rule 13 (a): the only proved inequality is Lemma B, an integrated bound over a coupling window,
valid for every beta >= 1/2 and every torus. It holds at no named coupling. The lead decides whether
that meets the minimum deliverable; I do not claim it does.

RESULT: The entrance is not proved, and no inequality at a named band coupling is proved. PROVED by hand (unchecked, no Lean needed): Lemma A, 1 - u_Lambda(beta) <= (log(4 beta) + (2/3) log 6 + 2)/beta on every torus for beta >= 1/2; Lemma B, the integral of the action variance per plaquette over any coupling window [b1, b2] is at most B(b1), so the couplings at which the plaquette mean on the side-D torus is two-sided spread with mass q at distance d form a set of measure at most B(b1)/(6 D^4 q d^2); Theorem GEN, for all but countably many calibration levels the pressure is differentiable at every calibrated coupling beta_K and the plaquette mean concentrates exponentially on large cubes there, so the Wilson plaquette mean has no two-phase spread there, which is the way both twins fail in their own convex parameter (T1 passes at the step "the calibrated parameter is not a kink"). FAILED: the mechanism has no step that fails for 4D U(1), 5D SU(2) or a neutral spectator (T2, T3, T5), so by the criteria fixed in section 2 it is a filter for the M1 coexistence mode and not a route; U(1) at weak coupling is a K1 for it as a sufficient mechanism, with cited and conditional inputs. Theorem GEN is not uniform at the side r L^K, and moving Lemma B from couplings to levels needs an unproved bound on dR_K/dbeta. First unproved step: the entrance itself at a non-kink calibrated coupling; I found no weaker one, and a coupling-step inequality would need the sharp constant 1/g1 with no slack (argued).
