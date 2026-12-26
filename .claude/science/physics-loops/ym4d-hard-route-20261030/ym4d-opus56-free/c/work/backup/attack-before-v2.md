# Attack on the 4D Yang-Mills mass gap (folder opus-free-c)

Labels: PROVED (argument written here), CITED (source named), ARGUED (reasoned, not a proof), GUESS, FAILED.
Started 2026-12-22. **No proof of the mass gap is claimed.** Status line is kept at the top and changed as things move.

STATUS: no proof of the mass gap. One theorem written out in full, section 16: a volume-uniform gap for SU(2) lattice gauge theory in d = 4 with five of the six
plaquette planes, and in d = 3 with all three planes, at arbitrarily weak coupling, provided the couplings are very unequal. It is CONDITIONAL on a posted, unrefereed theorem
on the two-dimensional O(4) model, and it does not reach the isotropic theory. Refereeing in progress. Everything else in this file is a log of lines examined;
candidate (A), the flux-branch argument (section 7) and the one-cube recursion (section 14) turned out to be on file already.

## 1. Where the difficulty sits (ARGUED)

The gap problem has two halves that are usually mixed together.

- **Flux half**: the free energy of a centre twist goes to zero in large boxes (area law / confinement).
- **Neutral half**: in the sector with no electric flux, the vacuum is unique and the next level is a fixed distance above it.

The physical mass gap needs only the neutral half. The criterion Phi(D) <= 1/100 asks for both.

## 2. Lines considered and why they stop

All entries are my own reasoning (ARGUED) unless a record row is named.

**F1. Port of the 2D O(N) stiffness proof to 4D. FAILED.** The 2D proofs use a continuous global symmetry: a slowly varying
rotation costs little energy. Pure SU(2) gauge theory has only the centre as a symmetry acting on links (record: Lemmas CEN, CEN+),
so there is no continuous global twist. Substitutes: (a) deforming links in a fixed frame costs about R^2 because of ultraviolet
roughness, and only the variance term cancels this, by gauge invariance; (b) a twist on a 3D boundary has a linearly divergent
self-energy (record: Lemmas PC, PC-c).

**F2. A soft inequality giving a gap at every beta for the Wilson action. FAILED as a strategy.** SU(N>=5) Wilson has a first-order
bulk transition, where Phi tends to about 15 log 2 = 10.4. The SU(2) fundamental-adjoint mixed action has a critical end point with a
massless scalar and finite string tension (recalled literature, not re-read). So area law + reflection positivity + a one-plaquette
action cannot imply the neutral half. The neutral half needs input specific to the continuum trajectory.

**F3. General infrared principles** (a-theorem, anomaly matching, stable dead-end CFTs). They do not exclude a gapless phase.

**F4. Lee-Yang in a Higgs coupling; tube/Hartogs extension in coupling space; pointwise Bakry-Emery curvature; twist-energy monotonicity
from reflection positivity; brute-force certified computation.** Each fails or is out of reach.

**F5. Differential inequality.** dPhi_D/dbeta = 96 D^4 (E_2D - E_D). A bound dPhi_D/dbeta <= C Phi_D log(e/Phi_D), uniform in D and beta,
would give a lattice gap at every beta with xi <= exp(C beta). No proof idea; false for theories with a bulk transition.

## 3. Candidates for a provable step

- **(A) A sharper and weaker finite-size criterion.** Only the neutral sector matters; the thresholds 1/100 and 1/70 look far from sharp.
- **(B) Zero-free strip implies gap.** If Z_D and Z_2D have no zeros in |Im beta'| < delta around [0, beta], the two-constants theorem gives
  log Phi_D(beta) <= (1-w) log(C D^4) - w m_0 D with w about exp(-pi beta/(2 delta)). One D with delta >= (pi/2+o(1)) beta/log D triggers the gap.
  Record: this is "Route Z" (rows 670-685), so it is not new.
- **(C) Gap on R^2 x small twisted T^2 at weak coupling.** Plausible side theorem; does not reach R^4.

## 4. Log

- 2026-12-22: read GOAL.md, cmtev-skeleton-r1.md, assembly-status.md (first 20 kB), gap-obstruction-inventory.md, next-plan-2564 (first 28 kB),
  opus56-attempt.md, opus56-approaches.md, opus56-largen-attack.md, prior/gap-2don-proofs-read-opus.md, prior/gap-o4-pinned-cell-read-opus.md,
  prior/gap-gauge-stiffness-read-opus.md (first 14 kB), gap-crux-restate.md (first 26 kB), opus56-exercise-2537.md and the first part of its check,
  gap-band-mid-fable.md (sections 1-3), FINISH.md rows 2532-2566 in part.

## 5. Novelty check of the candidates (CITED from the record, not re-derived here)

- **(A) is mostly on file.** Sharper thresholds: row 705, Theorem SH (`gap-seed-shape.md`): S(a; b^3) <= 1/1650, 1/100, 1/25, 1/10
  at b/a = 2, 3, 4, 6, tending to 1 as b/a grows. Neutral-only seed: rows 731/732, 1161/1162, 2281 (`cmtej-neutralprop.md`):
  excited neutral thermal sum <= 1/2 at time floor(n/512) on one cube of side n propagates to all larger tori, through the Pfaffian ensemble.
  So neither may be claimed as new. Still open there: the neutral form at aspect two and one size, (EV-STEP).
- **(B) is on file** as Route Z (rows 670, 677, 680-685).
- **The carry in the coupling** is on file as Theorem TR / Corollary TR1 with the open hypothesis (VIR_K) or (LEV_K) (rows 708, 709, 1522).
  Row 1332 (`gap-shrink-box-fable.md`): any theorem with only a finite hypothesis must still contain such a carry.

## 6. New idea under test (ARGUED, not yet a theorem): crossing at shorter periods and on tilted tori

Target: row 1161 S12 (`gap-solve9-astra62.md`), used as input S1c of the skeleton. It turns the neutral seed s(u; n^3) <= 1/2 into a full
flux decision, but only at u <= n/512 and n >= 2^70, because it differentiates at the symmetric torus.

Notation: cube n^3, X_y(v) = sector trace at period v divided by lambda_0^v; f = average of (electric + magnetic + dyonic) over the slice
chi_1 = m_1 = 0; D = average misaligned trace (m x chi != 0; levels come in pairs with momentum +-1/2).

- Exact at v = n (exchange of axis 1 and time on n^4): f(n) + 2 D(n) = 1 + s(n).
- Positivity of crossed misaligned sectors at any v: f(v) - 2 D(v) <= 1 + s(v).
- Difference: sum over levels (x^(v/n) - x) <= s(v) - s(n) + 2D(v) + 2D(n). No derivative, no lower bound 2^70.
  Crude count: u = n/32 and s(u) <= 1/100 should already give S_kappa(n/2; n^3) < 1/1650.
- Tilted torus with periods (2g, g), (-g, 2g) in the (1,4) plane, n = 5g: the 90 degree lattice rotation is still exact, so a second sum rule
  holds on the same cube spectrum at period n/5 with a shift 2n/5: levels enter with cos(4 pi p/5). Misaligned levels (p = +-1/2) then enter
  with the favourable sign.
Finite algebra of the exchange checked exactly in `work/slice_algebra.py` (all entries +-1/4, 16 per row, neutral row as used above).

**Outcome of section 6 (ARGUED).** In the slice chi_1 = m_1 = 0, with sector averages e, a, c (aligned) and D (misaligned):
e + a + c + 2D = 1 + s(n) on n^4, and e + a + c <= 1 + s(v) + 2D(v) at any period v. Hand estimate: n even, u <= n/32, s(u) <= 1/100
gives S_kappa(n/2; n^3) about 5.0e-4 < 1/1650; no lower bound 2^70 is needed. **This is not progress under the brief's test (3):**
"the neutral seed holds at some size" is an equivalent statement for K = 512 and for K = 32, so only a constant improves.
Limit of the method: constraints from one cube cannot exclude intermediate flux weights for K below about 7
(example: weights .5 and .46 with one misaligned level .0097 satisfies every rule), so (EV-STEP) at aspect two does not follow from them.

Numerical guide (`work/lp2.py`, `work/lp2.out`; own plain-Python simplex): largest dyonic weight at n/2 allowed by the rules, for s0 = 0.01:
K=4 .715, 6 .636, 8 .545, 12 .086, 16 .023, 20 .0123, 24 .0095, 32 .0085. **Do not rely on these numbers**: at s0 = 1e-4, K = 32 the
maximum rose when constraints were added, which is impossible, so the solver is wrong at least there. No dual certificates were made.

## 7. Flux branch by connectedness in the coupling: ON FILE, not new

Idea: if the neutral seed holds at some size for every beta in [0, beta*], the couplings split into two disjoint relatively open sets
(electric flux suppressed / magnetic flux suppressed), small beta lies in the first, so connectedness puts all of [0, beta*] in the first.
This is row 1161, equation (22) and the paragraph after it (`gap-solve9-astra62.md` L327-341); the independent check passes both steps
(`gap-solve9-check-opus.md`, S37 and S38). Nothing is claimed for it here.

## 8. Further lines that stop (ARGUED)

- **2D stiffness, second obstruction.** In 2D the one-loop coefficient is a curvature with a definite sign. In 4D it is +4 - 1/3, two
  competing effects, so a convexity or comparison proof would have to beat the diamagnetic part.
- **(VIR_K) / differential inequality** needs the trace anomaly in operator form. No proof idea.
- **R^2 x small twisted T^2** is on file as Route T (rows 678-687, 842, 862); at fixed lattice width it fails the fixed-physical-size test.
- **Seeds from small twisted boxes**: the neutral gap times L is about 2 pi at tree level, but tripling loses e^(3c) with c the twist cost,
  and N=4 SYM has the same small-box gap with no gap on R^4.
- **Frozen planes / (SHEET)** needs a coupling monotonicity not known for SU(2).
- **Separate flux and neutral thresholds**: the vacuum-energy deficit bound is too lossy.
- **Sublinear twist cost**: naive spreading costs order beta b^2; no better bound found.

## 9. More lines checked, and why each stops (ARGUED unless marked; added 2026-12-22 evening)

- **Astra thread** (`_astra-thread`): its 13 obligations are open; its heat bound (power about 0.2151) still allows a massless field. No line there goes further.
- **UV carry (UNIV-K) from the Lean releases**: not available. Row 1545: the limit is taken by compactness, two cutoffs are never compared with a rate.
- **(EV-STEP) at aspect two** (row 731, section 8.5): OPEN. Neon's Theorem 7 shows conditions on one cube at integer periods cannot give it. Rows 1367-1370 already
  hold the sharper neutral constants (integer LP certificates), so section 6 above is on file as well.
- **Two-box idea for (EV-STEP)**: in a doubled box, reflection positivity in a transverse direction gives <A(0)A(t)>^2 <= <AA'>^2 + e^(-delta t)|AA'|^2 for a flux
  operator A and its mirror image A'. Missing: passing from operators localised in the doubled box to flux traces on n^3. Value if completed: a constant.
- **Pressure at one temperature**: t^4 p_1(t) small at a single t cannot suffice from reflection positivity alone (a mode with cutoff 1/t_1 has small p_1 at t << t_1 and
  stays light). Row 2453 Theorem 1731 therefore carries a condition on the past scales.
- **Stress-tensor two-point route** (rows 2524/2533 give m >= m_W/2 from decay in the stress channel): turning one-scale smallness of <TT> into decay needs an
  operator bound on T at the point where the energy surface crosses the segment between the two insertions. Not found.
- **Carry in the coupling**: upward it needs the sharp asymptotic-freedom rate (rows 708, 709, 1522); downward from weak coupling it is on file as
  (T-down)/(VIR-down)/(HOT) (rows 1610, 1613), open in the band.
- **Threshold ceiling**: no criterion that uses only reflection positivity and torus algebra can accept values that gapless theories take
  (free Maxwell neutral trace about 0.022 at aspect one, about 0.5 at time n/2; small-volume SU(2) has Phi >= 8 log 8 = 16.6).
- **Soft inequality "more positive couplings give larger Phi"** (would carry the gap of the weakly coupled Higgs phase to pure Yang-Mills): FALSE, since it would
  also give a gap to compact U(1) at weak coupling (U(1) + Higgs has a massive Higgs phase).
- **Any infrared classification** (a-theorem, anomalies, theta periodicity): leaves gapless conformal phases possible.

## 10. Idea: continuation in the vacuum angle (GUESS; conditional; nothing proved)

Write S = S_+ + S_-, S_+ - S_- proportional to the charge Q. Imaginary theta keeps the weight positive. If (a) at one fixed imaginary angle the finite-size
defect Phi_D decays like C e^(-m_0 D) at physical sizes, uniformly in the cutoff, and (b) the partition functions Z_D(theta) have no zeros with |Re theta| < pi,
then the two-constants theorem carries the decay to theta = 0 with a loss factor in the exponent that depends only on Im theta, not on volume or cutoff.
Point (b) is exact for 2D U(1) (Jacobi theta function). For compact U(1) in 4D (a) fails (no strongly disordered end in the continuum); with massless quarks
(a) fails because nothing depends on theta. The record has the endpoint theta = 2 pi^2 beta i (row 1032, B10) and Lemma TWIST/NOCS (the Wilson measure has no charge
sectors), not this mechanism. **Status: both (a) and (b) are open.** At large Im theta the relevant ensemble is a gas of one-sign instantons at density one in its own
units: the coupling is small there, but clustering of that ensemble has no small parameter that I can see. So the line gives a new conditional statement, not a step.

## 11. More lines examined, with outcome (ARGUED by hand unless marked; added in the next session)

- **Infrared limit is conformal (a-theorem / ANEC idea): ON FILE.** `ym4d-fresh-attack-astra63/build.md`, sections 1006-1049, Theorems 1712 and 1725, Corollary 1732:
  if the pressure Pi(t) = t^4 p_1(t) stays bounded, every gapless supported phase has nonzero stress theories along subsequences. Open there: the upper bound on Pi.
- **Dropping the past test in Theorem 1731**: its author says that proof cannot drop it. Finite-volume thresholds need no past test, so little would be gained.
- **Bounded pressure (BDD-Delta) from lattice positivity: impossible.** A product of critical 2D Ising models on all coordinate planes is reflection positive and
  hypercubic, with Pi growing like t^2. Any proof needs O(4) invariance and the stress tensor. It would close one of the two open halves of Theorem CR, not both.
- **Monotone plaquette energy in the box size (E_2D >= E_D at fixed beta)** would give (BDD-Delta), but it is not soft: by a hand estimate compact U(1) approaches the free
  value from above and SU(2) from below at large time extent.
- **A criterion with only the first level, E_1(b) b >= C_0: FALSE in general** (large-q Potts at b = 1; many-species first-order coexistence at larger b).
- **Log-concavity of log Phi_D(beta) in beta on [b_0, infinity)** plus the record's S13, S14 would give the seed. Stronger than what is needed, so not progress under test 3.
  Recalled string-tension data agree for beta >= 2.2 and violate it on about 1.2-2.1.
- **(CMP_delta): Phi_2(2D; beta) <= Phi_2(D; beta - delta)** for a fixed delta > 0 would give a gap at every beta. No proof idea.
- **Tomboulis comparison at b = 2**: its scale 2^(4 beta) = e^(2.77 beta) is consistent at leading order with the true e^(2.69 beta); it reaches only the flux half.
  `work/mk_rate.py` confirms the record's drop of about 1/4 in beta per Migdal-Kadanoff doubling (0.2508-0.2518 at beta = 12, 16, 20, order "move, then tile").
- **Corner transfer matrices / cones**: same obstruction as (BDD-Delta).
- **A cutoff-free crux from the November release**: not available. `WilsonFamily.beta` depends on the cutoff and on the period, and no statement on partition functions or on two
  tori at one coupling is given.
- **Gap on R^2 x small twisted T^2 at fixed small physical size**: reduces to one finite twisted torus, but needs one-loop accurate control of partition functions on
  non-cubic twisted tori at a common coupling, which no release gives.
- **Sharper cube threshold** (1/100 up to about 0.1-0.3): weaker at a given D, constant only. Fallback.
- **Theta route**: hypothesis (a) of section 10 is out of reach; the location of zeros on Re theta = pi for Gaussian charge distributions is known (arXiv:2202.05605, abstract only).
- **2D O(N) papers** (arXiv:2611.04908 and OpenAI's): on file (`library/prior/gap-2don-proofs-read-opus.md`). Mechanism: a third loop-soup copy of intensity N-2 blocks crossings of
  the other two. It uses planar crossings, FKG and a global continuous symmetry; none of the three has a 4D gauge counterpart that I can name.
- **Pointwise lattice gaps** (a gap at every beta with no rate) do not give a uniform physical gap. Any soft argument would also apply to Banks-Zaks type theories, so an input
  special to pure Yang-Mills at order-one coupling is needed.

## 12. Findings of the following session (ARGUED by hand unless marked)

- **Power-law slack in the seed size: ON FILE** as Theorem T (row 1332, `gap-shrink-box-fable.md` 4.4). If consecutive cutoffs can be compared on two tori of sides
  T_l and T_(Ll) with error <= C l^4 q^K, q < 1 (this is (A1) = (UNIV-K)), then seeds at sizes a power of the cutoff larger than the physical size are enough.
  I had rediscovered the mechanism (two local densities that differ by delta change log Z by at most C delta n^4, however strongly coupled the large scale is). (A1) is OPEN: in the
  Sussman-Alpoge account it is "Technical statement E3", an assumption (CITED, row 1391).
- **Possible new angle on (A1).** The November release proves uniqueness of the course by a contraction with ratio 1/3 per step (`YM/Extension/UV/Tail.lean`), with no rate stated.
  If the step maps at two cutoffs N, N' differ by <= C rho^(N-i), an elementary lemma gives a geometric rate for the courses. Not known: whether the release proves such rates.
- **Soft version**: full-mesh convergence alone gives a non-explicit omega(K) -> infinity such that seeds at size <= omega(K) suffice.
- **Monotonicity in beta of the finite-size defect cannot be soft.** 2D Ising on the D x D torus at low temperature: F_D is about log 2 + D(D-1)e^(-4 beta D), decreasing to log 2.
- **(BDD-Delta)**: reflection positivity plus O(4) on partition functions gives only energy >= pressure (Theorem 794) and looks consistent with a number of species growing like n^(4-a),
  2 <= a < 4. Excluding this needs input of a-theorem type.
- **Convexity trick for a better UV error**: fails, needs an a priori susceptibility bound that is false at first-order transitions.
- **Operator form bound W - <W> >= -C(H - E_0)**: false (the vacuum would have to be the ground state of W + C H).
- **Twisted boxes**: the neutral excess in a fully twisted box is small at weak coupling, but doubling destroys the twist, and N=4 SYM behaves the same with no gap.
- **Reformulations without gain**: 5D slab (D-theory); induced QCD as a matrix spin model; Dirichlet-walled slabs with global SU(2)xSU(2); convexity in the number of adjoint fermions;
  trace anomaly counting. Expanding Re tr U_p in charged components leaves signs that cannot be removed, so no Ginibre-type inequality.
- **Neutral-only criterion at aspect two** (EV-STEP): would lower the needed box from about 1.4 fm to about 1.05 fm (rough guide). Constant only.
- **The record's latest rows 2558-2568**: targets (I), (J), (S) all OPEN; its checkers note that no step so far uses the non-abelian structure or the position on the trajectory.


## 13. Findings of the session after that (ARGUED by hand unless marked; nothing here is a new theorem)

- **(A1) cannot be read off the November release.** The contraction with a rate (`YM/Extension/UV/Holo.lean`, Lipschitz 1/3 per step, step maps independent of the number of levels)
  is an abstract statement; its own header says the maps are "only criteria until the same maps are constructed and checked on the Wilson family". The record's own (A1) work stops at
  lemma (11) of `gap-uvrate-astra62.md` (row 2065) and the (A1) slot was stopped (rows 1586/1596). Closing it means a full RG construction with rates.
- **Soft-to-rate remark.** If the RG steps are the same maps at every cutoff and the output converges uniformly on a complex ball of perturbations, the Schwarz lemma gives
  e(K1+K2) <= C e(K1) e(K2), hence a geometric rate. The missing input is the uniform complex ball for the Wilson family. Not checked against the record.
- **Infrared normalisation.** Phi(N;0) = 0, Phi(N;.) is continuous, Phi >= 1 at beta >= exp(C N^2) (CITED, row 2424), so for each N there is beta(N) with Phi(N;beta(N)) = 1/100, and the
  doubling theorem gives a gap >= c/N there. So the lattice theories always have a uniform gap in units of N. What is missing is only the matching N(beta) <= C N_Lambda(beta).
  Nearly on file as Theorem CRIT / (NOCRIT) (`gap-mid-max.md`, row 708).
- **Universal criteria cannot be met at weak coupling**: N=4 SYM and conformal-window theories satisfy the same general properties (RP, torus duality, twist sectors), so a proof needs
  either an exact positivity special to pure YM or a quantitative estimate at coupling of order one.
- **Lee-Yang in the adjoint (gluino) mass**: gives a zero-free region at most, no gap by itself; U(1) with neutral fermions has the same property and no gap.
- **Large imaginary theta**: in 2D O(3) the one-sign instanton sector is a free massive Dirac fermion (recalled); the 4D analogue has no small parameter or known solution.
- **Surface expansion of SU(2) = S^3 links**: signs (-1)^chi and the frustrated W hopping from the spin term block a loop-soup type proof.
- **Twist free energy**: on a symmetric torus with one twist, F(L) ~ 2 log(1/g^2(L)) + c for SU(2) against ~ 1/g^2 for U(1). A real non-abelian feature, but every threshold criterion on it
  is capped by scale-invariant theories.
- **Golden-Thompson / Araki-Lieb-Thirring refinement inequality** is the Migdal-Kadanoff upper bound: one-sided only. A Phi version would be false for U(1).


## 14. One-cube recursion: ON FILE, not new

With l(abcd) = log Z(aD,bD,cD,dD) and A(D) = 2 l(1222) - l(2222), the purity map G(a) (about a^2/2) and the symmetry of Z under exchange of axes give
A(2D) <= G(8 A + 4 a1 + 2 a2 + a3), with a1 <= G(A), a2 <= G(2A + a1), a3 <= G(4A + 2 a1 + a2). My hand estimate of the fixed point is A about 0.023, that is an
excited trace of about 1/85 for the cube (2D)^3 at time D. The record has this argument as Theorem OF (row 2431, kernel-checked there): A <= 1/100, trace <= 1/200.
The difference is a factor of about 2.3 in a constant. Hand estimate only, not checked by anyone; nothing is claimed for it.


## 15. LINE CHOSEN: a mass gap at weak coupling next to the two-dimensional anchor (PLAN; nothing proved yet)

Model: SU(2) Wilson action on Z^4 with three couplings: beta_L on the (0,1) plaquettes, beta_M on the four mixed planes, beta_T on the (2,3) plaquettes.
At beta_L = infinity, beta_T = 0 it is a product of two-dimensional O(4) models ("sheets"), record rows 1053, 1066, 1077, 1091. A gap for the sheets at every beta_M
is a posted 2026 theorem (CITED there). The record leaves OPEN any positive, volume-uniform neighbourhood of this anchor ("the seed (S) in R", "(MIX), then convergence").

Target (Theorem A): for every beta_M there are a finite beta_L and an epsilon > 0 such that for 0 <= beta_T < epsilon the 4D theory has a gap uniform in the volume.
beta_L and beta_M may be as large as one likes, so five of the six plaquette planes are weakly coupled. For U(1) the sheets are XY models, which have no gap at large beta_M.

Why this may be provable without the pinned mixing estimates the record asks for:
1. The doubling recursion needs no symmetry between the axes. With d_i(n) = 2 log Z(n) - log Z(n, side i doubled) and q_i(n) = d_i(side i = n_i, the other sides doubled),
   d_i(2n) and all mixed terms are bounded by the q's alone. So one box n of any shape with all q_i(n) small gives a gap at the same couplings, for any (beta_L, beta_M, beta_T).
2. On a fixed box Z is continuous in the couplings. So it is enough to treat beta_T = 0 and one finite beta_L.
3. Take n = (a, a, M, M), M fixed, beta_L = a^2 / C'. Winding electric flux costs exp(-1.5 C') and is small for large C'. The electric energy of the longitudinal field
   is a small perturbation of the sheet transfer matrix IN TOTAL (not only per site): it is of order C'/a, against a sheet gap that does not depend on a.
4. What must come from two dimensions: gap and small excited trace of one sheet on the torus (a, 2a), for every SO(4) twist, as a grows.
Does not reach the isotropic theory: record row 1066 (Proposition REN) shows the way from this region to the isotropic theory contains the target.

### 15.1 Log (same day): what was checked before writing the proof

- CITED input, read in the source (OpenAI, "Sharp mass bounds for the two-dimensional O(4) model", 23 Sept 2026, posted, not refereed; text in work/src-o4/o4.txt):
  Prop. 2.2 (box criterion) and Theorem 3.1, (3.3): for every beta and every even n >= C Xi(beta), 0 <= Delta_beta(n) = 4 log Z(n,n) - log Z(2n,2n) <= C (1+beta)^p n^p exp(-c n/Xi(beta)).
  This is the only two-dimensional input the argument uses.
- Overlap: Shen, arXiv:2611.39042v1 (record row 2106) has a volume-uniform decay bound in 4D with two PAIRED planes at any coupling and the other four small, and in 3D with one plane at any coupling.
  The present plan has five planes of six at arbitrarily weak coupling in 4D and all three in 3D. Not covered there. A preprint "Lattice Yang-Mills at Weak Coupling" (preprints.org, Nov 2026) claims
  a gap for large temporal and small spatial coupling; the site refused automated reading, so I have only a search summary of it. Physics antecedent: P. Orland, hep-th/0607013 (sheets as principal chiral models).
- The record's open item "a positive, size-uniform interval of beta_T on the face beta_L = infinity" (rows 1077, 1091, 1096, 1099) follows from the doubling lemma plus continuity on one fixed box (Theorem 2 below).

## 16. THE ANCHOR THEOREM: full statement and proof

Label: PROVED BY HAND, conditional on the cited two-dimensional theorem [OA] (posted, unrefereed). Not yet refereed by a fresh reader.
Standalone copy: work/anchor-gap.md. Section numbers inside this part (0 to 9) are those of the standalone file.

### A volume-uniform gap for SU(2) lattice gauge theory with all planes but one weakly coupled

#### 16-0. Statements

**Setting.** G = SU(2) with normalized Haar measure. For b >= 0 put w_b(U) = exp(-b(1 - ½ tr U)). A box is n = (n_0,...,n_{d-1}), d = 3 or 4, n_μ >= 1,
with the periodic lattice Λ_n = Π Z/n_μ. Link variables U_μ(x) ∈ G, plaquettes U_{μν}(x) = U_μ(x) U_ν(x+e_μ) U_μ(x+e_ν)^{-1} U_ν(x)^{-1}. (For a side 1 or 2 the
lattice is the formal torus: links are labelled by (x,μ).) Couplings depend on the plane only:

- β_L on the plane (0,1) ("longitudinal"),
- β_M on the planes (0,i), (1,i), i >= 2 ("mixed": four planes for d = 4, two for d = 3),
- β_T on the plane (2,3) (d = 4 only).

Z(n) = ∫ Π_{x, μ<ν} w_{β_{μν}}(U_{μν}(x)) dU. The isotropic Wilson theory is β_L = β_M = β_T. Large β is weak coupling.

**Gap.** For a direction i let T_i be the transfer operator (Section 1) on the periodic slice with sides (n_j)_{j≠i}, restricted to gauge invariant functions, with eigenvalues λ_0 > λ_1 >= ....
"The theory has a volume-uniform gap with rates (m_i) from the box n" means: for every k >= 1 and every i, on the slice with sides (2^k n_j)_{j≠i}, λ_1/λ_0 <= e^{-m_i}.
(Then every limit of the torus states on the boxes 2^k n has, in each direction i, a transfer gap of at least m_i on all local gauge invariant observables; standard, see 1.4.)

**The two-dimensional input.** For β > 0 let W_β(L,n) = ∫ Π_{bonds <xy> of Z_L × Z_n} w_β(U_x U_y^{-1}) Π dU_x. This is the two-dimensional O(4) model (= SU(2) principal chiral model) on a torus.
Let Δ_β(n) = 4 log W_β(n,n) - log W_β(2n,2n).

> **[OA]** For every β > 0 there is an even r >= 4 with Δ_β(r) <= 2^{-10}. The least such r, called r(β), satisfies log r(β) <= C(1+β).

Source: OpenAI, "Sharp mass bounds for the two-dimensional O(4) model", 23 September 2026, Theorem 3.1, eq. (3.3): 0 <= Δ_β(n) <= C(1+β)^p n^p exp(-c n/Ξ(β)) for all even n >= CΞ(β), with
Ξ(β) = exp(πβ + C sqrt((1+β) log(2+β))). (Their weight exp(β σ·σ') differs from w_β by a constant factor per bond, which cancels in Δ.) **This is a posted, unrefereed paper. Theorems 2 and 3 below
are conditional on it and on nothing else that is not proved here or classical.** By its Theorem 9.2 the same number 2^{-10} is reached at a size M_0 L^N of fixed physical length along their continuum trajectory, so
r(β) is of the order of the correlation length β^{-1/2} e^{πβ} there.

**Theorem 1 (box criterion).** Let ε(n) = max_i [2 log Z(n_i; 2n_j) - log Z(2n_i; 2n_j)], where (n_i; 2n_j) is the box with side n_i in direction i and 2n_j in the other directions j.
If ε(n) <= 1/100, then ε(2n) <= 50 ε(n)², and the theory has a volume-uniform gap from the box n with m_i = (1/n_i) log(1/(50 ε(n))). No symmetry between the directions is needed: any box shape, any couplings β_{μν} >= 0.

**Theorem 2 (the face β_L = ∞), d = 4. Conditional on [OA].** At β_L = ∞ the links U_0, U_1 are set to 1 and the model consists of SU(2) spins U_i(x,y), i = 2, 3, x ∈ Z², y ∈ Z², with weight
Π w_{β_M}(U_i(x+e_μ,y) U_i(x,y)^{-1}) Π w_{β_T}(U_{23}(x,y)). For every β_M > 0 and 0 <= β_T <= 3·10^{-5} r(β_M)^{-2} it has a volume-uniform gap, >= 0.8/r(β_M) in the directions 0, 1 and >= 1.6 in the directions 2, 3.

**Theorem 3 (finite β_L). Conditional on [OA].**
(a) For every β_M > 0 there is B(β_M) < ∞ such that for all β_L >= B(β_M) and all 0 <= β_T <= 10^{-7}/β_L the four-dimensional theory has a volume-uniform gap, >= 0.37 β_L^{-1/2} in the directions 0, 1 and >= 1.4 in the directions 2, 3.
(b) There is an absolute constant K such that for β_M >= 1 one can take B(β_M) = K β_M^8 r(β_M)².
(c) For d = 3 (no β_T) the same holds: for every β_M > 0 and all β_L >= B(β_M).

So in d = 4 five of the six plaquette planes, and in d = 3 all three, may be coupled as weakly as one likes. For compact U(1) the sheets are XY models; at large β_M they have no gap (Fröhlich-Spencer), [OA] has no analogue, and the
theorem is false at β_L = ∞, β_T = 0. Section 8 says exactly where the group enters.

**What this is not.** The plane (2,3) is strongly coupled, β_T <= 10^{-7}/β_L. The isotropic theory at weak coupling is not covered and no route to it is claimed.

#### 16-1. Transfer operators and the box criterion

**1.1 Transfer operators.** Fix a direction μ. Let 𝓗 = L²(G^{links of the slice orthogonal to μ}), V(U) = Σ_{plaquettes p in the slice} β_p (1 - ½ tr U_p), and let K be the operator with kernel Π_{ν≠μ, x} w_{β_{μν}}(U_ν(x) U'_ν(x)^{-1}).
Let R(g) be the gauge rotation of functions on the slice and P = ∫ R(g) dg. The links in direction μ between two slices act as a gauge rotation of one of them, so
Z(n) = Tr T_μ^{n_μ} with T_μ = P e^{-V/2} K e^{-V/2}, and P commutes with V and K.

w_b is a class function with w_b(U) = w_b(U^{-1}); exp((b/2) tr U) is a power series in the character tr U with non-negative coefficients, so convolution with w_b is a non-negative operator (eigenvalue ∫ w_b χ_j/(2j+1) >= 0 on spin j). Hence K >= 0 and
T_μ >= 0. T_μ has a continuous, strictly positive kernel on a compact space, so it is trace class and its top eigenvalue is simple. T_μ does not depend on n_μ.

**1.2 Lemma.** Let Z(n) = Tr T^{m} with T >= 0 trace class, m = n_i. Put d_i(n) = 2 log Z(n) - log Z(E_i n), where E_i doubles side i, and S_i(n) = Tr (T/λ_0)^m - 1.
(a) d_i(n) >= 0. (b) If d_i(n) <= 1/10, then S_i(n) <= 0.54 d_i(n). (c) If d_i(n) <= 1/10, then d_i(E_i n) <= 0.6 d_i(n)².

*Proof.* Let S = S_i(n), S' = S_i(E_i n). With x_k = (λ_k/λ_0)^m ∈ [0,1], S = Σ_{k>=1} x_k, S' = Σ_{k>=1} x_k² <= min(S, S²), and e^{d_i(n)} = (1+S)²/(1+S'). This gives (a). If S >= 1, then e^{d} >= (1+S)²/(1+S) >= 2, which contradicts d <= 1/10. So S < 1 and
e^d >= (1+S)²/(1+S²) = 1 + 2S/(1+S²) >= 1 + S, so S <= e^{0.1} - 1 < 0.106; then 2S <= (1+0.0113)(e^d - 1) <= 1.0113·1.0518 d, i.e. S <= 0.54 d. For (c), d_i(E_i n) = log[(1+S')²/(1+S'')] <= 2 log(1+S') <= 2S' <= 2S² <= 0.6 d². ∎

**1.3 Lemma.** For i ≠ j: d_i(E_j n) = 2 d_i(n) - 2 d_j(n) + d_j(E_i n) <= 2 d_i(n) + d_j(E_i n).

*Proof.* Both d_i(E_j n) - 2 d_i(n) and d_j(E_i n) - 2 d_j(n) equal -[4L(n) - 2L(E_i n) - 2L(E_j n) + L(E_iE_j n)] with L = log Z. Use d_j(n) >= 0. ∎

**Proof of Theorem 1 (d = 4; for d = 3 there is one step less).** Let ε = ε(n) <= 1/100, so d_i(n_i; 2n_j,2n_k,2n_l) <= ε for each i. Let {i,j,k,l} be all four directions.
1. d_i(2n) <= 0.6 ε² for every i (1.2 (c)).
2. By 1.3 with the box (n_i; 2n_j,2n_k,2n_l): d_i(n_i; 4n_j,2n_k,2n_l) <= 2ε + d_j(2n) <= 2ε + 0.6ε² <= 2.006 ε. This holds for every ordered pair (i,j).
3. d_i(n_i; 4n_j,4n_k,2n_l) <= 2(2.006ε) + d_k(2n_i,4n_j,2n_k,2n_l). The last term is, by 1.2 (c) in direction k and step 2, <= 0.6 (2.006ε)² <= 2.42 ε². Total <= 4.04 ε.
4. d_i(n_i; 4n_j,4n_k,4n_l) <= 2(4.04ε) + d_l(2n_i,4n_j,4n_k,2n_l) <= 8.08ε + 0.6(4.04ε)² <= 8.2 ε <= 1/10.
5. d_i(2n_i; 4n_j,4n_k,4n_l) <= 0.6 (8.2ε)² <= 50 ε².
So ε(2n) <= 50ε² <= ε/2, and by induction 50 ε(2^k n) <= (50ε)^{2^k}. By 1.2 (b) on the box (2^k n_i; 2^{k+1} n_j): (λ_1/λ_0)^{2^k n_i} <= S_i <= 0.54 ε(2^k n) <= (50ε)^{2^k}, for the slice with sides 2^{k+1} n_j, k >= 0. Take the root. ∎

**1.4 Infinite volume.** Let F, G be bounded gauge invariant observables supported in slabs of thickness t_F, t_G orthogonal to direction i, with ℓ steps of T = T_i between them. On the torus 2^k n let m = 2^k n_i. The slab with F inserted is an operator A_F whose kernel is bounded in modulus by ‖F‖_∞ times
the kernel of T^{t_F}, so ‖A_F‖ <= ‖F‖_∞ λ_0^{t_F}; the same for G. Then <FG> = Tr(A_F T^ℓ A_G T^{m'})/Tr T^m with m' = m - ℓ - t_F - t_G. Write (T/λ_0)^{m'} = p + R', p the vacuum projection. For large k, m' >= m/2, so the trace norm of R' is at most
Σ_{j>=1}(λ_j/λ_0)^{m/2} = S_i(2^{k-1}n_i; 2^k n_j) -> 0 (k → ∞), and Tr T^m/λ_0^m -> 1. Hence <FG> = λ_0^{-t_F-t_G-ℓ}<Ω,A_F T^ℓ A_GΩ> + o(1), the same with F or G replaced by 1, and by the bound on λ_1/λ_0
|<FG> - <F><G>| <= ‖F‖_∞‖G‖_∞ e^{-m_iℓ} + o(1).
So every limit state clusters exponentially at rate m_i in direction i, for all local gauge invariant F, G. By reflection positivity (G the reflection of F) the reconstructed transfer operator has no spectrum in (e^{-m_i},1) on the space generated by local gauge invariant observables. ∎

**1.5 Remark.** Theorem 1 uses only this: Z(n) = Tr T_i^{n_i} for each direction i, with T_i >= 0 trace class and independent of n_i.

#### 16-2. The face β_L = ∞ (Theorem 2)

**2.1 Positivity in all four directions.** Let Z_f(n) be the partition function of the model in Theorem 2 on the periodic box n = (n_0,n_1,n_2,n_3). In the directions 0 and 1 it is a nearest neighbour spin model, and Z_f(n) = Tr(e^{-V/2}Ke^{-V/2})^{n_0} as in 1.1 without P.
Direction 2: the slice carries the spins Φ = (U_3(x,y_3)). The spins U_2(x,y_3) =: g(x,y_3) between two slices enter through
𝔴(g) = Π_{x,μ,y_3} w_{β_M}(g(x+e_μ,y_3) g(x,y_3)^{-1}) and Π w_{β_T}(g(x,y_3) U_3'(x,y_3) g(x,y_3+1)^{-1} U_3(x,y_3)^{-1}).
So Z_f(n) = Tr T_2^{n_2}, T_2 = e^{-V_3/2} 𝒲 K_T e^{-V_3/2}, where V_3 is the β_M-energy of Φ in the slice, K_T is convolution with w_{β_T} in every U_3, and 𝒲 = ∫ 𝔴(g) R(g) dg with R(g) the rotation U_3(x,y_3) → g(x,y_3)U_3(x,y_3)g(x,y_3+1)^{-1}.
- The function (g_1,g_2) ↦ ½ tr(g_1 g_2^{-1}) on G×G equals <v,(g_1 ⊗ ḡ_2)v> with v = 2^{-1/2} Σ_a e_a⊗e_a. So it is positive definite. Products, sums with positive coefficients and exponentials of positive definite functions are positive definite, so 𝔴 is a positive definite function on the group Π_{x,y_3} G.
- For a positive definite continuous φ on a compact group and a unitary representation R, ∫ φ(g) <ψ,R(g)ψ> dg >= 0, because φ(g)<ψ,R(g)ψ> is positive definite and the integral of a positive definite function is the squared norm of an invariant component. So 𝒲 >= 0.
- K_T >= 0 commutes with every R(g), hence with 𝒲. So 𝒲K_T >= 0 and T_2 >= 0. Its kernel is continuous and strictly positive.
Direction 3 is the same. By 1.5, Theorem 1 holds for Z_f.

**2.2 The base box.** At β_T = 0 the 2 n_2 n_3 sheets (one for each transverse link) decouple: Z_f(n) = W(n_0,n_1)^{2 n_2 n_3}, W = W_{β_M}. Let r = r(β_M) and ζ_0 := 2 log W(r,2r) - log W(2r,2r). Since W(r,2r) <= W(r,r)², ζ_0 <= Δ(r) <= 2^{-10}. Applying 1.2, 1.3 to W:
2 log W(r,4r) - log W(2r,4r) <= 2ζ_0 + 0.6ζ_0², hence ζ_1 := 2 log W(2r,4r) - log W(4r,4r) <= 0.6(2.001ζ_0)² <= 2.5 ζ_0² <= 2.5·2^{-20}.
Take n = (2r,2r,1,1). At β_T = 0: in the directions 0, 1 the bracket in ε(n) is 2·2·2·ζ_1 = 8ζ_1 <= 2·10^{-5}. In the directions 2, 3 it is 0, because log Z_f is linear in n_2 and in n_3.

**2.3 Positive β_T.** Each factor w_{β_T} lies in [e^{-2β_T},1]. So log Z_f(n;0) - 2β_T|Λ_n| <= log Z_f(n;β_T) <= log Z_f(n;0), and each bracket in ε(n) grows by at most 2β_T |Λ_{2n}| = 2β_T (4r)²·4 = 128 β_T r².
For β_T r² <= 3·10^{-5}: ε(n) <= 2·10^{-5} + 3.84·10^{-3} < 1/100 and 50ε(n) < 1/5. Theorem 1 gives the rates log 5/(2r) > 0.8/r and log 5 > 1.6. ∎

#### 16-3. One sheet with a twist

Fix β = β_M > 0, r = r(β), a_k = 2^k r, and write W = W_β. C denotes absolute constants, which may change from line to line. All statements are for k >= 1.

**3.1 The untwisted sheet.** On the circle Z_n let K be convolution with w_β at each of the n sites, V(U) = β Σ_{t∈Z_n} (1 - ½ tr U(t+1)U(t)^{-1}) and t_n = K^{1/2} e^{-V} K^{1/2} on L²(G^n). Then W(L,n) = W(n,L) = Tr t_n^L.
Let λ(n) be the top eigenvalue of t_n and S(L;n) = Tr (t_n/λ(n))^L - 1. S(L;n) decreases in L. Let s_k be the largest S(L;n) with L, n ∈ {a_k, a_{k+1}, a_{k+2}}.

**Lemma 3.1.** s_k <= 2^{-8·2^k} for k >= 1.

*Proof.* Let ζ_k = 2 log W(a_k,2a_k) - log W(2a_k,2a_k). As in 2.2, ζ_0 <= 2^{-10} and ζ_{k+1} <= 2.5 ζ_k², so 2.5 ζ_k <= (2.5·2^{-10})^{2^k} <= 2^{-8·2^k}. It is enough to bound S(a_k;n) for the three n. For n = 2a_k: S <= 0.54 ζ_k. For n = 4a_k:
by 1.3, 2 log W(a_k,4a_k) - log W(2a_k,4a_k) <= 2ζ_k + 0.6ζ_k², so S <= 1.1 ζ_k. For n = a_k: S(a_k;a_k) = S(2a_{k-1};2a_{k-1}) <= S(a_{k-1};2a_{k-1})² <= 0.3 ζ_{k-1}². All three are <= 2^{-8·2^k}. ∎

**3.2 Twists.** For h = (g,g') ∈ G² let V_h be V with the bond between t = 0 and t = 1 replaced by β(1 - ½ tr(g U(1) g'^{-1} U(0)^{-1})), and t_{n,h} = K^{1/2} e^{-V_h} K^{1/2}. If a sheet lives on a circle with background link variables A(t), B(t) acting from the left and from the right,
β(1 - ½ tr(A(t)U(t+1)B(t)^{-1}U(t)^{-1})), then a site dependent rotation U(t) → c(t)U(t)c'(t)^{-1}, which commutes with K, brings it to V_h, where g is conjugate to Π A(t) and g' to Π B(t). Let λ_0(h;n) > λ_1(h;n) >= ... be the eigenvalues of t_{n,h}.
On L²(G^L) let (R(h)ψ)(U) = ψ(g^{-1}Ug') (rotation of all sites). It commutes with K, V and t_L. The operator e^{-V/2}Ke^{-V/2} has a strictly positive kernel, so its top eigenvector ω > 0 is unique and R(h)ω, again a positive top eigenvector, equals ω; the top eigenvector of t_L is a multiple of K^{1/2}e^{-V/2}ω, so R(h) fixes it too.

Summing over the L×n torus in the other direction gives Tr t_{n,h}^L = Tr(t_L^n R(h)). Since |Tr(ρR(h))| <= Tr ρ for ρ >= 0 and R(h) fixes the top eigenvector of t_L,

(3.1) |Tr t_{n,h}^L - λ(L)^n| <= λ(L)^n S(n;L), and Tr t_{n,h}^L <= W(L,n).

**Lemma 3.2.** Let n, L ∈ {a_k, a_{k+1}}, h ∈ G², s = s_k. Then λ_0(h;n) <= λ(n), λ_0(h;n)^L >= (1-3s) λ(n)^L, Σ_{i>=1} λ_i(h;n)^L <= 4s λ(n)^L, and λ_1(h;n) <= ρ λ(n) with ρ := 2^{-6/r}.

*Proof.* The second part of (3.1) for L → ∞ gives λ_0(h;n) <= λ(n). Next, λ_0(h;n)^L >= Tr t_{n,h}^{2L}/Tr t_{n,h}^L. By (3.1) the numerator is at least λ(2L)^n (1-s), and λ(2L)^n = W(2L,n)/(1+S(n;2L)) >= λ(n)^{2L}/(1+s). The denominator is at most
W(L,n) = λ(n)^L(1+S(L;n)) <= λ(n)^L(1+s). So λ_0(h;n)^L >= λ(n)^L (1-s)(1+s)^{-2} >= (1-3s)λ(n)^L. The rest of the trace is at most λ(n)^L[(1+s) - (1-3s)]. Finally, with L = a_k, λ_1(h;n)/λ(n) <= (4s)^{1/a_k} <= (2^{2-8·2^k})^{1/(2^k r)} <= 2^{-6/r}. ∎

Note 1 - ρ >= 2/r (r >= 4), and |N log λ(n) - n log λ(N)| <= s_k for n,N ∈ {a_k,a_{k+1}}, because λ(n)^N(1+S(N;n)) = W(N,n) = W(n,N) = λ(N)^n(1+S(n;N)).

**3.3 Notation.** τ_h := t_{n,h}/λ(n), so 0 <= τ_h <= 1. Ω_h = Ω_h^{(n)} is the normalized top eigenvector of τ_h, p_h its projection, ℓ_h ∈ [1-3s_k,1] its eigenvalue (indeed ℓ_h^{a_k} >= 1-3s_k), and ‖τ_h(1-p_h)‖ <= ρ.
Let ω_h > 0 be the normalized top eigenvector of e^{-V_h/2}Ke^{-V_h/2} (positive kernel). We fix the sign and phase of Ω_h by
Ω_h = (λ(n)/λ_0(h;n))^{1/2} J_h ω_h, J_h := λ(n)^{-1/2} K^{1/2} e^{-V_h/2}, J_hJ_h* = τ_h, ‖J_h‖ <= 1.
Then Ω_h is a real function, <Ω_h,Ω_{h'}> = (λ_0(h)λ_0(h'))^{-1/2} <ω_h, e^{-V_h/2} K e^{-V_{h'}/2} ω_{h'}> > 0, and K^{1/2}Ω_h > 0. The last property fixes the sign. Rotations commute with K^{1/2} and preserve positivity, so Ω is covariant:
Ω_{(cgc^{-1},c'g'c'^{-1})}(U) = Ω_{(g,g')}(c^{-1}Uc'), and for a sheet with background fields A, B we let Ω_{A,B} be the top eigenvector with K^{1/2}Ω_{A,B} > 0; it is the rotation of an Ω_h, and all overlaps <Ω_{A,B},Ω_{A',B'}> are positive by the same formula.
For ξ ∈ R³ put e(ξ) = exp(iξ·σ/2) ∈ G. For X = (ξ,ξ') ∈ R⁶ let D_X be the derivative of a function of h along ϑ ↦ (e(ϑξ)g, e(ϑξ')g') at ϑ = 0. (At a later point ϑ of the path the derivative is again D_X, at h(ϑ).)

**Lemma 3.3 (crude smoothness).** Let 2^k >= C(1 + log r). For n ∈ {a_k,a_{k+1}}, all h ∈ G², unit X and 1 <= j <= 5: ‖D_X^j Ω_h‖ <= C (r(1+β))^j.

*Proof.* The size of k ensures 3s_k <= (1-ρ)/4. Only one bond of V_h depends on h, and its derivatives along the path are bounded by β. So ∂^j e^{-V_h/2} = q_j e^{-V_h/2} with multiplication operators |q_j| <= C(1+β)^j. Hence τ̂_h := λ(n)^{-1} e^{-V_h/2}Ke^{-V_h/2}, which has norm <= 1 and the spectrum of τ_h, and J_h
have j-th derivatives bounded by C(1+β)^j in norm. The top eigenvalue of τ̂_h lies in [1-(1-ρ)/4, 1], the rest in [0,ρ], so on the circle |z-1| = (1-ρ)/2 the resolvent of τ̂_h is bounded by 4/(1-ρ) <= 2r. The projection P_h = |ω_h><ω_h| = (2πi)^{-1}∮(z-τ̂_h)^{-1}dz therefore has
‖∂^jP_h‖ <= C(r(1+β))^j. Since <ω_h,ω_{h_0}> > 0, ω_h = P_hω_{h_0}/‖P_hω_{h_0}‖; differentiate at h = h_0. The same bound holds for ω_h, for λ_0(h;n)/λ(n) = <ω_h,τ̂_hω_h> >= 1/2, and so for Ω_h. ∎

**Lemma 3.4 (sharper smoothness).** Let β >= 1 and 2^k >= Cβ. For n ∈ {a_k,a_{k+1}}, all h, unit X and 1 <= j <= 4: ‖D_X^jΩ_h‖ <= C (β log a_k)^{j/2}.

*Proof.* Write a = a_k, X = (ξ,ξ'), h(z) = (e(zξ)g, e(zξ')g') for z ∈ C, and τ(z) = λ(n)^{-1}K^{1/2}e^{-V_{h(z)}}K^{1/2}, an entire operator valued function with τ(z)* = τ(z̄), and ‖τ(z)‖ <= 1 for real z. Let χ(z) = τ(z)^aΩ_h.

*Step 1: ‖χ(z)‖ <= 2 for |Re z| <= 1, |Im z| <= r_0 := c(β log a)^{-1/2}.* Since τ_hΩ_h = ℓ_hΩ_h, ‖χ(z)‖² = ℓ_h^{-2a}Φ(z̄,z) with
Φ(z_1,z_2) = <Ω_h, τ_h^a τ(z_1)^a τ(z_2)^a τ_h^a Ω_h>.
This is λ(n)^{-4a} times an integral over spins U(t,x), t = 1,...,n (t = n is the site t = 0), x = 1,...,4a: each column x carries e^{-V} with its own twist on the bond between t = n and t = 1, namely h(z_1) for x ∈ I_1 = {a+1,...,2a}, h(z_2) for x ∈ I_2 = {2a+1,...,3a}, and h for the other x;
neighbouring columns are joined by the kernel of K; and there is a factor K^{1/2}Ω_h > 0 at x = 1 and at x = 4a. Let f_1, f_2 be real functions on {1,...,n}×{1,...,4a} that vanish for t = 1, for x = 1 and for x = 4a, and F̃ = z_1f_1 + z_2f_2. Substitute
U(t,x) → e(-F̃(t,x)ξ) U(t,x) e(F̃(t,x)ξ').
For real z_1,z_2 this preserves Haar measure, so the integral does not change. The integrand is an entire function of (z_1,z_2) before and after, so the two integrals agree for all complex z_1,z_2. After the substitution every bond energy has the form β(1 - ½ tr(e(δξ)Y e(-δξ')Y')), Y,Y' ∈ G, with δ = z_1δ_1 + z_2δ_2 and real δ_j:
δ_j = ∓(f_j(q)-f_j(p)) on a bond <pq> that is not twisted, and δ_j = 1_{I_j}(x) + f_j(n,x) on the twisted bond of column x (here f_j(1,x) = 0 was used).
Let δ = u + iv, |v| <= 1. Put H = ξ̂·σ, H' = ξ̂'·σ, C_1 = cosh(v|ξ|/2), S_1 = sinh(v|ξ|/2), and C_2, S_2 the same with ξ'. Then e(ivξ) = C_1 - S_1H, e(-ivξ') = C_2 + S_2H', and with W_1 = Ye(-uξ'), W_2 = Y'e(uξ) ∈ G,
½ tr(e(δξ)Ye(-δξ')Y') = ½ tr((C_1-S_1H)W_1(C_2+S_2H')W_2) = C_1C_2·½tr(W_1W_2) - S_1C_2·½tr(HW_1W_2) + C_1S_2·½tr(H'W_2W_1) - S_1S_2·½tr(HW_1H'W_2).
The two middle traces are purely imaginary (½tr(Hg) = i ĝ·ξ̂ for g = g_0 + iĝ·σ ∈ G). The last trace is real and in [-1,1], because iH, iH' ∈ G. So the real part is at most ½tr(W_1W_2) + (C_1C_2-1) + |S_1S_2| = ½tr(W_1W_2) + cosh(v(|ξ|+|ξ'|)/2) - 1 <= ½tr(W_1W_2) + v² (|ξ|+|ξ'| <= √2, |v| <= 1). Hence the modulus of the transformed integrand is at most exp(βΣ_{bonds}v²) times the transformed integrand at (Re z_1,Re z_2), which is positive. So
|Φ(z_1,z_2)| <= exp(2β[(Im z_1)²𝓔(f_1) + (Im z_2)²𝓔(f_2)]) Φ(Re z_1,Re z_2), 𝓔(f_j) = Σ_{bonds}δ_j², and Φ(Re z_1,Re z_2) <= 1.
*Choice of f_j with 𝓔(f_j) <= C log a.* Let x_∓ = min I_j - ½, max I_j + ½. For y > 0 let Θ(x,y) ∈ (0,1) be 1/π times the angle under which the segment [x_-,x_+]×{0} is seen from (x,y), let η(x,y) = max(0, 1 - (2/a) dist((x,y),[x_-,x_+]×{0})), F = Θη, and f_j(t,x) = -F(x, n-t+½).
At t = 1 the height is n-½ >= a/2, and the columns x = 1, 4a are at distance >= a-½ >= a/2 from the segment, so f_j vanishes there. |∇Θ| <= (1/π)(1/R_+ + 1/R_-), R_± the distances to (x_±,0), which are >= ½ at all points used, and |∇η| <= 2/a on a region of area <= Ca². So the untwisted bonds contribute
<= C Σ_{½<=R<=Ca} R^{-2} + C <= C log a. On the twisted bonds, 0 <= 1 - Θ(x,½) <= (1/2π)(1/(x-x_-) + 1/(x_+-x)) for x ∈ I_j, η(x,½) >= 1-1/a there, and Θ(x,½) <= 1/(2π dist(x,{x_-,x_+})) for x ∉ I_j; the squares sum to <= C.
So ‖χ(z)‖² <= (1-3s_k)^{-2} exp(4Cβ log a (Im z)²) <= 4 if c is small.

*Step 2.* By Cauchy's formula ‖χ^{(j)}(0)‖ <= 2·j! r_0^{-j}.

*Step 3: from χ to Ω.* For real z, χ(z) = χ̃(z) + E(z), χ̃(z) = ℓ_{h(z)}^a <Ω_{h(z)},Ω_h> Ω_{h(z)}, E(z) = τ_{h(z)}^a(1-p_{h(z)})Ω_h. By Lemma 3.2 ‖E(z)‖ <= 4s_k. By Lemma 3.3 and its proof (τ_h = J_hJ_h*, p_h = |Ω_h><Ω_h|) the fifth derivative of E on |z| <= 1 is at most C((a+r)(1+β))^5 <= Ca^{10} (1+β <= 2^k <= a). The interpolation inequality
‖E^{(j)}(0)‖ <= C(M_0^{1-j/5}M_5^{j/5} + M_0) on an interval (M_i a bound for the i-th derivative) gives ‖E^{(j)}(0)‖ <= C s_k^{1/5}a^{10} <= C·2^{-1.6·2^k + 10(k + log_2 r)} <= C for j <= 4, since log r <= C(1+β) and 2^k >= Cβ. So ‖χ̃^{(j)}(0)‖ <= C r_0^{-j}, while ‖χ̃(0)‖ >= 1-3s_k >= ½.
Since Ω_{h(z)} = χ̃(z)/‖χ̃(z)‖, its derivatives at z = 0 are bounded by C r_0^{-j}. ∎

**Convention.** From now on 𝖣 >= 1 is a number with ‖D_X^jΩ_h‖ <= 𝖣^j for unit X, j = 1,2,3,4, h ∈ G², n ∈ {a_k,a_{k+1}}. By Lemma 3.3 one can take 𝖣 = C r(1+β) for k >= k_0(β); by Lemma 3.4, for β >= 1 and 2^k >= Cβ, 𝖣 = C(β log a_k)^{1/2}.

**Lemma 3.5 (overlaps do not see the twist).** For n ∈ {a_k,a_{k+1}}, h = (g,g') ∈ G² and v ∈ G let γ_h^{(n)}(v) = <Ω_h^{(n)}, Ω^{(n)}_{(vg,g')}>. There is a function 𝒢_k(v), independent of h and of n, with |γ_h^{(n)}(v)² - 𝒢_k(v)| <= 17 s_k for all h, v, n. The same holds, with the same 𝒢_k, for v acting on g'.

*Proof.* Let a = a_k, vh = (vg,g'), 𝒳 = Tr(τ_h^aτ_{vh}^a). By Lemma 3.2, τ_h^a = ℓ_h^ap_h + (trace norm <= 4s_k), and the same for vh. So |𝒳 - ℓ_h^aℓ_{vh}^aγ_h(v)²| <= 8s_k, and |𝒳 - γ_h(v)²| <= 14s_k.
On the other hand λ(n)^{2a}𝒳 is the partition function of the torus with 2a columns of length n, with twist h on a consecutive columns and vh on the other a. Reading it in the other direction, slice by slice in t, gives Tr(t_{2a}^n R_I(v)R(h)), where R_I(v) rotates the spins at the a consecutive sites of an interval I ⊂ Z_{2a} from the left by v (all rotations commute with K).
The rank one part of t_{2a}^n contributes λ(2a)^n<Ω_*,R_I(v)R(h)Ω_*> = λ(2a)^n 𝒢_k(v), 𝒢_k(v) := <Ω_*,R_I(v)Ω_*>, with Ω_* the top eigenvector of the untwisted t_{2a}, because R(h)Ω_* = Ω_*. The rest is at most λ(2a)^nS(n;2a). Finally λ(2a)^n/λ(n)^{2a} = (1+S(2a;n))/(1+S(n;2a)).
So |𝒳 - 𝒢_k(v)| <= 3s_k. For the right action use U → U^{-1}. ∎

**Corollary 3.6.** Let a_h(ξ) = ‖D_{(ξ,0)}Ω_h^{(n)}‖², a quadratic form in ξ ∈ R³, and a_h^R(ξ') = ‖D_{(0,ξ')}Ω_h^{(n)}‖². There is a number α_k ∈ [0,𝖣²] such that for all h ∈ G², n ∈ {a_k,a_{k+1}} and ξ: |a_h(ξ) - α_k|ξ|²| <= ω_k|ξ|² and |a_h^R(ξ) - α_k|ξ|²| <= ω_k|ξ|², with ω_k = 72 𝖣² s_k^{1/3}. Moreover, for all X = (ξ,ξ') with |ξ|,|ξ'| <= 2π and h' = (e(ξ)g,e(ξ')g'),

(3.2) |1 - <Ω_h,Ω_{h'}> - ½‖D_XΩ_h‖² - 𝔠_h(X)| <= 𝖣⁴|X|⁴ with 𝔠_h(X) = -(1/6)<Ω_h,D_X³Ω_h>, an odd function of X; and 0 <= 1 - <Ω_h,Ω_{h'}> <= ½𝖣²|X|².

*Proof.* Let φ(ϑ) = 1 - <Ω_h,Ω_{h(ϑ)}>, h(ϑ) = (e(ϑξ)g,e(ϑξ')g'). Since the vectors are real and normalized, φ = ½‖Ω_h - Ω_{h(ϑ)}‖² <= ½𝖣²|X|²ϑ², φ(0) = 0, φ'(0) = -<Ω,DΩ> = 0, φ''(0) = -<Ω,D²Ω> = ‖D_XΩ_h‖², φ'''(0) = 6𝔠_h(X), |φ'''(0)| <= 𝖣³|X|³ and |φ''''| <= 𝖣⁴|X|⁴ along the whole path. This is (3.2). For ξ' = 0 and |ξ| = 1,
1 - γ_h(e(ϑξ))² = 2φ - φ² = a_h(ξ)ϑ² + (error of modulus <= 𝖣³ϑ³/3 + 𝖣⁴ϑ⁴/12 + 𝖣⁴ϑ⁴/4). Take ϑ = s_k^{1/3}/𝖣 and compare two choices of (h,n,ξ) with Lemma 3.5: 𝒢_k(e(ϑξ)) depends only on |ϑξ|, since 𝒢_k(cvc^{-1}) = 𝒢_k(v) by R((c,c))Ω_* = Ω_*. So any two values a_h(ξ), a_{h_1}(ξ_1) with |ξ| = |ξ_1| = 1 differ by at most (34s_k + 2s_k)/ϑ² = 36𝖣²s_k^{1/3} <= ω_k. Let α_k be one of them. ∎

#### 16-4. The longitudinal plaquette weight

Let p = w_{β_L}/∫w_{β_L}, a probability density on G and a class function with p(v) = p(v^{-1}). Let |v| ∈ [0,2π] be the rotation angle: v = e(ξ), |ξ| = |v|. Let r_j be the eigenvalue of convolution with p on spin j, r_j = ∫pχ_j/(2j+1) = I_{2j+1}(β_L)/I_1(β_L),
τ = ∫|v|²p dv, and p^{(n)} the n-fold convolution power, with eigenvalues r_j^n.

**Lemma 4.1.** Let n >= 1 be an integer and β_L >= β_0, where β_0 and C are absolute.
(a) ∫|v|^{2i}p <= Cβ_L^{-i}, i = 1, 2, 3; in particular τ <= C/β_L. (b) 1 - r_j <= j(j+1)τ/6.
(c) 0 < r_j <= r_{1/2}^{2j}, and r_{1/2} <= exp(-1.4/β_L).
(d) ∫|v|²p^{(n)} >= nτ - Cn²/β_L², ∫|v|²p^{(n)} <= Cn/β_L, ∫|v|⁴p^{(n)} <= Cn²/β_L².

*Proof.* (a) With θ = |v|: ½tr v = cos(θ/2), and θ²/(2π²) <= 1 - cos(θ/2) <= θ²/8 on [0,2π]. Haar measure is π^{-1} sin²(θ/2)dθ. Laplace's method.
(b) χ_j(v)/(2j+1) is the mean of cos(mθ) over m = -j,...,j, and the mean of m² is j(j+1)/3. So 1 - χ_j/(2j+1) <= j(j+1)θ²/6.
(c) Neumann's formula I_μI_ν(x) = (2/π)∫_0^{π/2} I_{μ+ν}(2x cos φ)cos((μ-ν)φ)dφ for integers μ,ν >= 0 gives I_ν² - I_{ν-1}I_{ν+1} = (2/π)∫ I_{2ν}(2x cos φ)(1 - cos 2φ)dφ >= 0. So I_{ν+1}/I_ν decreases in ν, and r_j = Π_{ν=1}^{2j} I_{ν+1}/I_ν <= (I_2/I_1)^{2j}.
By the asymptotic expansion of I_ν, 1 - r_{1/2} = 1 - I_2/I_1 = 3/(2β_L) + O(β_L^{-2}) >= 1.4/β_L for β_L >= β_0. (Numerically β_L >= 5 is enough.) Use r <= e^{-(1-r)}.
(d) Put φ = 1 - ½tr v. θ² >= 8φ, so ∫|v|²p^{(n)} >= 8(1 - r_{1/2}^n) >= 8nx - 4n²x² with x = 1 - r_{1/2}, and 8x = ∫8(1 - cos(θ/2))p >= τ - ∫θ⁴p/48. Next, φ² = 1 - χ_{1/2} + ¼(1+χ_1), so with y = 1 - r_1 <= τ/3 and z = ∫φ²p = 2x - ¾y <= C/β_L²:
∫φ²p^{(n)} = 5/4 - 2(1-x)^n + ¾(1-y)^n <= 5/4 - 2(1-nx) + ¾(1 - ny + ½n²y²) = nz + ⅜n²y² <= Cn²/β_L². Since θ⁴ <= 4π⁴φ², the fourth moment follows, and the second by Cauchy-Schwarz. ∎

#### 16-5. The theory at β_T = 0 and a lower bound

**5.1 Set-up.** β_T = 0. Let 𝖽 = d - 2 ∈ {1,2}, Y = Π_{i>=2} Z/M_i with all M_i >= 2 the transverse torus, and consider the box (n,N,(M_i)): side n in direction 0 and N in direction 1. A sheet is s = (y,i), y ∈ Y, i >= 2; it joins y to y+e_i ≠ y. There are 𝖽|Y| sheets,
and each y belongs to exactly 2𝖽 different sheets, 𝖽 times as the left end and 𝖽 times as the right end.
In direction 0 the slice variables are A_y(x) = U_1(x,y) and U_s(x) = U_i(x,y), x ∈ Z_N. Since β_T = 0,
Z = κ^{nN|Y|} 𝖹, κ = ∫w_{β_L}, 𝖹 = Tr_phys(𝐏 𝐊 e^{-V})^n,
where 𝐏 is convolution with p in every A_y(x), 𝐊 is convolution with w_{β_M} in every U_s(x), V = Σ_s Σ_x β_M(1 - ½tr(A_y(x)U_s(x+1)A_{y'}(x)^{-1}U_s(x)^{-1})) for s joining y to y', and Tr_phys is the trace over gauge invariant functions. 𝐏 and 𝐊 commute (different variables) and commute with gauge rotations.
Put 𝐓 = 𝐊^{1/2}e^{-V}𝐊^{1/2}. It acts fibrewise over A: 𝐓(A) = ⊗_s t_N(A_y,A_{y'}), and t_N(A_y,A_{y'}) is a sheet transfer operator on the circle N with background fields, unitarily equivalent to t_{N,h_s(A)} by 3.2. By cyclicity 𝖹 = Tr_phys(𝐏^{1/2}𝐓𝐏^{1/2})^n.

**5.2 The regime.** Let a = a_k, n, N ∈ {a, 2a}, all M_i ∈ {2, 4}, and 16 <= a²/β_L < 64. So |Y| <= 16, nN/β_L <= 256, n/β_L <= 128/a, τ <= C/a². The sheet facts of Section 3 hold with r = r(β_M), α_k, ω_k, 𝖣. We write o(1) for any quantity bounded by

(5.1) C [ 𝖣⁴ 2^{-k} + exp(C𝖣² - c 2^k) ], with absolute C, c > 0.

(k >= 2.) Since s_{k-1}^{1/3} <= 2^{-(4/3)2^k} <= 2^{-k}, also C𝖣²s_{k-1}^{1/3} and Cω_k are o(1). If o(1) is small then k is large, hence β_L >= a²/64 >= 4^k/4 is large and Lemma 4.1 applies. For fixed β_M and 𝖣 = Cr(1+β_M) this tends to 0 as k → ∞. For β_M >= 1 and 𝖣² = Cβ_M log a_k it is as small as we like if 2^k >= K'β_M⁴ with K' large: log a_k <= C(β_M + k), so 𝖣⁴2^{-k} <= Cβ_M²(β_M² + k²)2^{-k} <= C/K' + Cβ_M²2^{-k/2} <= C K'^{-1/2}, and 𝖣² <= C(β_M² + kβ_M) <= C K'^{-1/4} 2^k.

**Proposition 5.1 (lower bound).** log 𝖹 >= 𝖽|Y| ( n log λ(N) - nNτα_k ) - o(1).

*Proof.* 𝖹 >= ‖𝐓^{1/2}𝐏𝐓^{1/2}|_phys‖^n. Take the trial vector Ψ(A,U) = Π_sΩ_{A_y,A_{y'}}(U_s), where Ω_{A,B} is the top eigenvector of t_N(A,B), fixed in 3.3. It is gauge invariant because Ω is covariant, and ‖Ψ‖ = 1 since ∫dA = 1.
𝐓^{1/2}Ψ = ℓ̃(A)Ψ with ℓ̃(A) = Π_sλ_0(h_s(A);N)^{1/2}. All overlaps <Ω_{A_s},Ω_{A'_s}> are positive (3.3) and the kernel of 𝐏 is positive, so
<Ψ,𝐓^{1/2}𝐏𝐓^{1/2}Ψ> = ∫∫ dA dA' 𝐏(A,A')ℓ̃(A)ℓ̃(A')Π_s<Ω_{A_s},Ω_{A'_s}> >= (min_hλ_0(h;N))^{𝖽|Y|} <Ψ,𝐏Ψ>.
By Lemma 3.2, min_hλ_0(h;N)^n >= (1-3s_k)λ(N)^n. 𝐏 is a product of commuting operators 𝐏_{x,y} ∈ [0,1], so <Ψ,𝐏Ψ> >= 1 - Σ_{x,y}<Ψ,(1-𝐏_{x,y})Ψ>, and, with v acting on the one link A_y(x) from the left,
<Ψ,(1-𝐏_{x,y})Ψ> = ∫dA∫p(v)dv [1 - Π_{s∋y}<Ω_{A_s},Ω_{(vA)_s}>] <= ∫dA∫p(v)dv Σ_{s∋y}[1 - <Ω_{A_s},Ω_{(vA)_s}>].
After the rotation in 3.2 that moves all of A_y into the link x, v acts on the twist of s: on g if y is the left end of s, on g' if it is the right end (v is replaced by a conjugate, and p is a class function). It never acts on both, because s joins two different points. By Corollary 3.6 each of the 2𝖽 terms is at most
½(α_k+ω_k)∫|v|²p + 𝖣⁴∫|v|⁴p (the odd term 𝔠_h integrates to 0, since p(v) = p(v^{-1})). So 1 - <Ψ,𝐏Ψ> <= u := N|Y|·2𝖽·[½(α_k+ω_k)τ + C𝖣⁴β_L^{-2}] <= C𝖣²/a + C𝖣⁴/a³ <= C𝖣⁴/a. For u <= ½, (1-u)^n >= exp(-nu - nu²), and
nu = 𝖽nN|Y|τα_k + O(ω_k) + O(𝖣⁴/a²), nu² <= C𝖣⁴/a + C𝖣⁸/a². All errors are o(1). ∎

#### 16-6. An upper bound

**Proposition 6.1.** In the regime 5.2, log 𝖹 <= 𝖽|Y| ( n log λ(N) - nNτα_k ) + 5·10^{-7}|Y| + o(1).

**6.1 One row.** Lieb and Thirring's inequality: Tr(X^{1/2}ZX^{1/2})^n <= Tr X^{n/2}Z^nX^{n/2} for X, Z >= 0 and integers n >= 1. For matrices this is Lieb-Thirring 1976 (Araki 1990 for operators). We use it for bounded X, Z where X has an orthonormal basis of eigenvectors; both sides may be +∞ a priori.
(Reduction to matrices: let E_m ↑ 1 be finite rank projections spanned by eigenvectors of X, X_m = E_mX, and Z_l = Z^{1/2}F_lZ^{1/2} with finite rank projections F_l ↑ 1. The matrix inequality holds for X_m, Z_l, which act on a common finite dimensional space. Let l → ∞ with m fixed: X_m has finite rank and Z_l^n → Z^n strongly, so both sides converge.
Then Tr X_m^{n/2}Z^nX_m^{n/2} = Tr Z^{n/2}X_m^nZ^{n/2} <= Tr Z^{n/2}X^nZ^{n/2}, and Tr(X_m^{1/2}ZX_m^{1/2})^n = Tr(Z^{1/2}X_mZ^{1/2})^n increases to Tr(Z^{1/2}XZ^{1/2})^n if Z^{1/2}XZ^{1/2} is compact, because every eigenvalue increases to its limit.)
Take X = 𝐏 and Z = 𝐓 on the space of gauge invariant functions; 𝐏^{1/2}𝐓𝐏^{1/2} = (𝐏𝐊)^{1/2}e^{-V}(𝐏𝐊)^{1/2} is trace class because 𝐏𝐊 is, and 𝐓^{1/2}𝐏𝐓^{1/2} has the same non-zero spectrum. So
𝖹 <= Tr_phys(𝐏^{n/2}𝐓^n𝐏^{n/2}) =: Tr_phys(𝐏^n𝐓^n).
Write out the right side (n is even, so p^{(n/2)} is a continuous function and the trace is the integral of the kernel over the diagonal). 𝐓^n is fibrewise over A, so A is constant in time; 𝐏^n is convolution with p^{(n)} in every A_y(x); the trace over gauge invariant functions inserts one rotation g = (g_y(x)) at one time bond. So Tr_phys(𝐏^n𝐓^n) is an integral over A_y(x), g_y(x) and sheet spins U_s(t,x), t ∈ Z_n, x ∈ Z_N, with weights
Π_{x,y} p^{(n)}(g_y(x)A_y(x)g_y(x+1)^{-1}A_y(x)^{-1}), bonds in direction 1: w_{β_M}(A_y(x)U_s(t,x+1)A_{y'}(x)^{-1}U_s(t,x)^{-1}), bonds in direction 0: w_{β_M}(U_s(t+1,x)U_s(t,x)^{-1}), except one time bond, w_{β_M}(g_y(x)U_s(1,x)g_{y'}(x)^{-1}U_s(0,x)^{-1}).
Read it in direction 1. The variables of a column x are g(x) = (g_y(x))_y ∈ G^Y and the U_s(·,x) ∈ G^n; the matrices A_y(x) act between the columns x and x+1 as a simultaneous rotation g_y → A_yg_yA_y^{-1}, U_s → A_yU_sA_{y'}^{-1}. Hence, on 𝓗' = L²(G^Y) ⊗ ⨂_sL²(G^n) and its subspace 𝓗'_inv of functions invariant under these rotations,

(6.1) 𝖹 <= Tr_inv(𝐏'^{1/2}𝐓'𝐏'^{1/2})^N = λ(n)^{𝖽|Y|N} Tr_inv B^N, B := D^{1/2}𝐏'D^{1/2}, D := λ(n)^{-𝖽|Y|}𝐓',

where 𝐏' is convolution with p^{(n)} in every g_y and 𝐓' = 𝐊'^{1/2}e^{-V'}𝐊'^{1/2} acts fibrewise over g: D(g) = ⊗_sτ_{h_s(g)} on the circle n, h_s(g) = (g_y,g_{y'}) for s joining y to y'. The bonds of 𝐊' and V' are at β_M; 𝐏' commutes with 𝐊' and with the rotations. B has the same non-zero spectrum as λ(n)^{-𝖽|Y|}(𝐏'𝐊')^{1/2}e^{-V'}(𝐏'𝐊')^{1/2}, which is trace class because 𝐏'𝐊' is.

**6.2 Vacuum of the sheets.** Let Ψ'_g = ⊗_sΩ^{(n)}_{h_s(g)}, P_0(g) = |Ψ'_g><Ψ'_g|, Q = 1 - P_0. They are covariant, so P_0 maps 𝓗'_inv to itself, and P_0𝓗'_inv = {ψ(g)Ψ'_g : ψ ∈ L²(G^Y) a class function in each g_y}. By Lemma 3.2, D = Λ(g)P_0 + DQ with 0 < Λ <= 1, and 0 <= DQ <= ρ. Let ρ' = (1+ρ)/2 >= ½, θ_0 = ρ' - ρ = (1-ρ)/2 >= 1/r.

**Lemma 6.2.** Let B >= 0 be compact on 𝓗_0 ⊕ 𝓗_1 with blocks B_{ab} and B_{11} <= ρ. For every e > ρ' the number of eigenvalues of B above e is at most the number of eigenvalues above e of B_{00} + θ_0^{-1}B_{01}B_{10}.
*Proof.* Let 𝓜 be the spectral subspace of B for (e,∞). For 0 ≠ u = (u_0,u_1) ∈ 𝓜,
e(‖u_0‖²+‖u_1‖²) < <u_0,B_{00}u_0> + 2Re<u_0,B_{01}u_1> + ρ‖u_1‖² <= <u_0,B_{00}u_0> + θ_0^{-1}‖B_{10}u_0‖² + (θ_0+ρ)‖u_1‖². Since θ_0+ρ = ρ' < e, this gives <u_0,(B_{00}+θ_0^{-1}B_{01}B_{10})u_0> > e‖u_0‖², and in particular u_0 ≠ 0. So u ↦ u_0 is injective on 𝓜, and the min-max principle applies. ∎

Apply it with 𝓗_0 = P_0𝓗'_inv. Here B_{00} = Λ^{1/2}P_0𝐏'P_0Λ^{1/2} and ‖B_{10}u‖² = ‖(DQ)^{1/2}𝐏'Λ^{1/2}u‖² <= ‖Q𝐏'Λ^{1/2}u‖². So the relevant form at u = ψΨ' is at most 𝓠(Λ^{1/2}ψ), 𝓠(ψ) := <ψΨ',𝐏'ψΨ'> + θ_0^{-1}‖Q𝐏'ψΨ'‖².

**6.3 The form 𝓠.** Let 𝐩(dV) be the law of V = (V_y) with independent components of density p^{(n)}, V_y = e(ξ_y), X = (ξ_y)_y. 𝐩 is invariant under X → -X. Let 𝐏_0 be convolution with 𝐩 on L²(G^Y). Put Γ(g,V) = <Ψ'_g,Ψ'_{Vg}> = Π_s<Ω_{h_s(g)},Ω_{h_s(Vg)}> ∈ (0,1], and v(g) = ∫𝐩(dV)(1 - Γ(g,V)).
Since Γ(g,V) = Γ(Vg,V^{-1}) and 𝐩 is symmetric, polarization gives
<ψΨ',𝐏'ψΨ'> = ∫dg∫𝐩(dV)Γ(g,V) Re ψ̄(g)ψ(Vg) = ∫|ψ|²(1-v)dg - ½∫dg∫𝐩(dV)Γ(g,V)|ψ(Vg)-ψ(g)|².
Let ϱ = 1/(36𝖣), let ε_ϱ = sup{1-Γ(g,V) : all |V_y| <= ϱ} and p_ϱ = 𝐩(some |V_y| > ϱ). Since ½∫∫𝐩|ψ(Vg)-ψ(g)|² = <ψ,(1-𝐏_0)ψ> and the part with some |V_y| > ϱ is at most 2p_ϱ‖ψ‖²,
<ψΨ',𝐏'ψΨ'> <= (1 - v_min + 2p_ϱ)‖ψ‖² - (1-ε_ϱ)<ψ,(1-𝐏_0)ψ>.
Next, at the point g, Q𝐏'ψΨ' = ψ(g) Q_g∫𝐩(dV)Ψ'_{Vg} + ∫𝐩(dV)(ψ(Vg)-ψ(g))Q_gΨ'_{Vg}, and ‖Q_gΨ'_{Vg}‖² = 1 - Γ² <= 2(1-Γ). With w = sup_g‖Q_g∫𝐩(dV)Ψ'_{Vg}‖ and the Cauchy-Schwarz inequality,
‖Q𝐏'ψΨ'‖² <= 2w²‖ψ‖² + 8v_max<ψ,(1-𝐏_0)ψ>.
Therefore

(6.2) 𝓠(ψ) <= <ψ,Fψ>, F = 1 - η - γ(1-𝐏_0), η = v_min - 2p_ϱ - 2θ_0^{-1}w², γ = 1 - ε_ϱ - 8θ_0^{-1}v_max.

If 𝓠(Λ^{1/2}ψ) > e‖ψ‖² on a subspace, then <ψ_1,Fψ_1> > e‖ψ_1‖² for ψ_1 = Λ^{1/2}ψ, because Λ <= 1, and ψ ↦ Λ^{1/2}ψ is injective. So, by Lemma 6.2, the eigenvalues of B above ρ', in decreasing order, are bounded one by one by those of F on class functions. These are
f_j = 1 - η - γ(1-κ_j), κ_j = Π_yr_{j_y}^n, one for each j = (j_y) ∈ {0,½,1,...}^Y.

**6.4 Sizes.** All constants are absolute (|Y| <= 16), and a = a_k. By (3.2), with X_s = (ξ_y,ξ_{y'}) for s joining y to y':
- 1-Γ <= Σ_s½𝖣²|X_s|². So ε_ϱ <= 32·½𝖣²·2ϱ² <= 1/40, and v_max <= C𝖣²n/β_L <= C𝖣²/a by Lemma 4.1 (d).
- p_ϱ <= |Y|ϱ^{-4}∫|v|⁴p^{(n)} <= C𝖣⁴/a².
- The first order term D_XΨ'_g is linear in X and integrates to 0, and Q_gΨ'_g = 0. So w <= C𝖣²∫|X|²d𝐩 <= C𝖣²/a.
- For numbers in [0,1], 1 - Π_sγ_s >= Σ_s(1-γ_s) - Σ_{s<s'}(1-γ_s)(1-γ_{s'}). In ∫𝐩½‖D_{X_s}Ω_{h_s}‖², D_{X_s} = D_{(ξ_y,0)} + D_{(0,ξ_{y'})}, and the cross term integrates to 0 because ξ_y and ξ_{y'} are independent (y ≠ y') and symmetric. The odd terms 𝔠 integrate to 0. By Corollary 3.6 each s contributes
  at least ½·2(α_k-ω_k)∫|v|²p^{(n)} - C𝖣⁴∫|v|⁴p^{(n)}. By Lemma 4.1 (d), summing over the 𝖽|Y| sheets, v_min >= 𝖽|Y|nτα_k - C(ω_k/a + 𝖣⁴/a²).
Hence γ >= 1 - 1/40 - C𝖣²r/a >= 0.95 when o(1) is small, and Nη >= 𝖽|Y|nNτα_k - C(ω_k + 𝖣⁴/a + 𝖣⁴r/a) = 𝖽|Y|nNτα_k - o(1), since r/a = 2^{-k}. Also Nη <= Nv_max <= C𝖣², and |η| <= C𝖣⁴2^{-k}.

**6.5 Summing the eigenvalues.** If f_j > ρ' >= ½, then γ(1-κ_j) < ½ + |η|, so κ_j >= 0.45. On [0.45,1], 1-κ >= 0.688(-log κ) (the quotient decreases in -log κ). So f_j^N <= exp(-Nη - Nγ(1-κ_j)) <= e^{-Nη}κ_j^{0.65N} <= e^{-Nη}Π_y q^{2j_y}, q := r_{1/2}^{0.65nN} <= exp(-0.65·1.4·16) < 4.8·10^{-7} (Lemma 4.1 (c), nN >= a² >= 16β_L). Summing over all j,
Σ_{λ_i(B) > ρ'}λ_i(B)^N <= e^{-Nη}(1-q)^{-|Y|}.
The other eigenvalues contribute at most ρ'^{N/2}Tr_inv B^{N/2}. By Lieb-Thirring again and |Tr(τ_h^{N/2}R)| <= Tr τ_h^{N/2} <= 1 + S(N/2;n) for rotations R (3.1),
Tr_inv B^{N/2} = Tr_inv(𝐏'^{1/2}D𝐏'^{1/2})^{N/2} <= Tr_inv(𝐏'^{N/2}D^{N/2}) <= (1+s_{k-1})^{𝖽|Y|}(∫∫p^{(nN/2)}(cgc^{-1}g^{-1})dcdg)^{|Y|} = (1+s_{k-1})^{𝖽|Y|}(Σ_jr_j^{nN/2})^{|Y|} <= C,
because ∫∫χ_j(cgc^{-1}g^{-1})dcdg = 1/(2j+1) and r_j <= r_{1/2}^{2j}. And ρ'^{N/2} <= (1-1/r)^{a/2} <= exp(-2^{k-1}). So
Tr_inv B^N <= e^{-Nη}[(1-q)^{-|Y|} + C exp(C𝖣² - 2^{k-1})].
With (6.1), log 𝖹 <= 𝖽|Y|N log λ(n) - 𝖽|Y|nNτα_k + |Y|·4.9·10^{-7} + o(1), and |N log λ(n) - n log λ(N)| <= s_k. ∎

#### 16-7. Proof of Theorem 3

**7.1 β_T = 0.** Let β_L be given, r = r(β_M). Choose k with a = a_k = 2^kr satisfying 16 <= a²/β_L < 64; this is possible because a_k² grows by the factor 4. Take the base box n = (a,a,2,...,2). By Propositions 5.1 and 6.1, for n, N ∈ {a,2a} and M_i ∈ {2,4},
log Z = |Y|·m(n,N) + err, m(n,N) = nN log κ + 𝖽(n log λ(N) - nNτα_k), -o(1) <= err <= 5·10^{-7}|Y| + o(1).
- Direction 0: m(a,2a) and m(2a,2a) satisfy 2m(a,2a) = m(2a,2a). So 2 log Z(a,2a,4,..) - log Z(2a,2a,4,..) <= 2·5·10^{-7}·16 + o(1). Direction 1: Z is symmetric under exchange of the directions 0 and 1.
- Direction i >= 2: 2 log Z(2a,2a,2,4) - log Z(2a,2a,4,4) has |Y| = 8 twice and 16 once, so the main terms cancel, and it is <= 2·5·10^{-7}·8 + o(1). For d = 3 the same with |Y| = 2, 4.
So ε(n) <= 2·10^{-5} + o(1). If o(1) <= 10^{-5}, then ε(n) <= 3·10^{-5}.

**7.2 β_T > 0 (d = 4).** As in 2.3 each bracket in ε(n) grows by at most 2β_T|Λ_{2n}| = 2β_T·(2a)²·16 = 128β_Ta² <= 8192 β_Tβ_L <= 8.2·10^{-4} if β_Tβ_L <= 10^{-7}. So ε(n) <= 10^{-3} and 50ε(n) <= 1/20. Theorem 1 gives the rates (log 20)/a >= 2.99/(8β_L^{1/2}) > 0.37β_L^{-1/2} in the directions 0, 1 and ½ log 20 > 1.4 in the others.

**7.3 The size of β_L.** (a) For fixed β_M, o(1) → 0 as k → ∞ with 𝖣 = Cr(1+β_M) (Lemma 3.3); so it is <= 10^{-5} for k >= k_*(β_M), and k >= k_* if β_L >= B(β_M) := 4^{k_*}r²/16. (b) For β_M >= 1 take 𝖣² = Cβ_M log a_k (Lemma 3.4). By 5.2, o(1) <= 10^{-5} if 2^k >= K'β_M⁴ with an absolute K'.
Since 4^kr² = a² >= 16β_L, this holds if β_L >= Kβ_M^8r² with K = K'²/16. (c) is the case 𝖽 = 1. ∎

#### 16-8. Where the group enters; the abelian case

Sections 1, 2.1, 2.3 and 3 to 7 use nothing about SU(2) beyond compactness, the character facts in Lemma 4.1 and one number: some r with Δ_β(r) <= 2^{-10}. For G = U(1) the sheets are XY models and the same proof works, with the obvious changes in Lemma 4.1, as long as such an r exists, i.e. where the XY model has a gap.
At large β it does not exist: by Theorem 1 (two-dimensional form, 3.1) it would give exponential decay of all correlations, while Fröhlich and Spencer (1981) prove a power law lower bound. So the step that fails for U(1) is [OA], and only [OA].
At β_L = ∞, β_T = 0 and large β_M the U(1) model is a product of massless XY sheets, so the conclusion itself is false there.

#### 16-9. Limits of the result

- It is conditional on [OA], a posted and unrefereed theorem whose proof I have not checked.
- The plane (2,3) must be strongly coupled (β_T <= 10^{-7}/β_L in Theorem 3, β_T <= 3·10^{-5}/r(β_M)² in Theorem 2). The transverse correlation length is less than one lattice unit. So no limit inside the region is a rotation invariant four-dimensional theory: at most the two longitudinal cutoffs can be removed.
- In Theorem 2 the seed box has side 2r(β_M) in the longitudinal directions, a fixed physical length as the longitudinal cutoff is removed, with absolute constants. In Theorem 3 (b) the seed box has side 2^k r(β_M) with 2^k of order β_M⁴, a power of the logarithm of the cutoff.
- The gap bound c β_L^{-1/2} in Theorem 3 is the scale at which winding electric flux is suppressed in a periodic box. The true gap should be of order 1/r(β_M). The factor β_M^8 in (b) comes from crude second order estimates and is not expected to be needed.


## 17. Further findings about the isotropic crux (ARGUED by hand unless marked; nothing here is a theorem)

- **State of the record's newest targets.** After rows 2567 and 2568 target (S) of plan 2564 is still OPEN. Row 2569 itself notes that eight plans in a row left the crux unmoved. (CITED)
- **Obstruction inventory** (`gap-obstruction-inventory.md`, 64 items): I read all of it looking for ideas that were dismissed wrongly. I found none that reopens a path.
- **An explicit example behind "bounded pressure is not soft".** Z(n) = product over the six planes (i,j) of [critical 2D Ising on n_i x n_j]^(product of the other two sides).
  It is symmetric in the axes, reflection positive with a simple top eigenvalue in every direction, and t^2 p_1(t) = 3 * pi/12 = pi/4 for all large t. So t^4 p_1(t) grows like t^2, and no argument
  that uses only reflection positivity, hypercubic symmetry and a unique vacuum can bound it. I did not check whether `build.md` near Theorems 794-801 already has this example.
- **Euclidean invariance plus convexity** gives only that s/T does not decrease. That allows t^4 p_1 to grow like t^2, the same exponent as in the example.
- **How large a seed box may be if two cutoffs can be compared.** Suppose (A1) holds with an ultraviolet error of order p in the lattice spacing. Then a seed in a box of side e^(c beta) is enough if c < 2.69 (1 + p/4);
  2.69 is the asymptotic-freedom rate. For p = 2 this is c < 4.03, so a coupling drop of 0.173 per doubling of the box would do. The true drop is 0.2575 and the Migdal-Kadanoff drop is 0.2508
  (`work/mk_rate.py`). So Phi(2D; beta) <= C Phi(D; beta - 0.173), plus (A1), would be enough. I have no proof idea for either.
- **Small remarks without gain.** Earle-Hamilton in place of the Schwarz lemma; a twist that permutes replicas; semi-decidability of the seed at each fixed beta; boxes with 't Hooft twists (N = 4 SYM passes every such
  test and has no gap); a crude flux recursion r -> 256 r^4, which needs r > 0.157 to start; the trace-anomaly sum rule, which does not exclude an infrared fixed point.
- **Overall.** The soft criteria (reflection positivity, torus algebra, convexity, comparison of traces) look exhausted. What is missing is a dynamical estimate at coupling of order one on the continuum trajectory.
  I have found none, and section 16 does not supply one.
