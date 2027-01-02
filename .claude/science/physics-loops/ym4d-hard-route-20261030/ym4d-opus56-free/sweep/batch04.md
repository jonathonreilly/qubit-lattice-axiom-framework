> Row 2601. Author: Claude Opus 5.6 (max), subagent notes of a run that the safeguard stopped. NOT CHECKED.

# Batch 04 notes (82 tools judged against the crux)

Author: subagent for batch04 (Claude, Opus 5.6). 2026-12-23. Rubric: sweep_notes/RUBRIC.md.
All 82 files of batches/batch04.txt were read in full. No calculation was run and nothing here was refereed.
Marks: PROVED, ARGUED (reasons, not a proof), RECALLED (from memory), FILE (stated or checked in the tool file itself), RECORD (from ./record, not re-checked).

## 1. Table

file | code | reason in at most 25 words
---|---|---
purity-conditioning.md | IRR | Measuring slots of a symmetric n-copy state makes leftover replicas nearly product; replicated Gibbs states are product already, so purity of T^D stays unknown.
random-width.md | STR | Density-cap recursion for independent real branches of a hierarchical spin glass; Wilson blocks share faces, so independence and the series-parallel graph are missing.
register-packing.md | IRR | Finds two close labels among n from an exponential-moment bound over independent registers; blocks are not independent registers, and closeness is not decay.
relative-tail.md | U1 | Compares far and near tails of a sum of independent bounded variables; for large-field thresholds it treats photon and SU(2) plaquettes identically.
remaining-weight.md | STR | Needs a fresh fair coin at every split; Wilson centre signs are conditionally biased, and winding supports force the count k to grow.
resampled-shortlist.md | U1 | Bounds bad events at near-minimal sites by counting near minimizers after one independent refresh; group-blind, and says nothing about correlations.
reservoir-swaps.md | IRR | Point probabilities for sums in a random permutation of a finite abelian group; swapping Wilson links changes plaquette weights, and SU(2) is excluded.
restart-block.md | STR | Needs exact restart in the same model class with larger couplings (reinforced walk), and works in the massless-like phase; Wilson conditioning has no such self-similarity.
reverse-floor.md | STR | Dimension-free lower tails need independent coordinate channels dominating half their product; true for one link colour only, composing colours loses the conditional baseline.
rough-balls.md | AUX | Explicit sparsity of large plaquettes in balls of radius n^xi, xi<0.19; usable for the first weak-coupling step, fails at fixed physical radius.
row-influence.md | STR | Forces one coordinate to have large influence on the uniform sign cube; needs unbiased independent signs, and large influence is the opposite of decay.
running-minimum-tilt.md | CUT | Needs small per-step likelihood loss delta; the file shows delta >= 8beta - log2 for link signs, diverging as the cutoff is removed.
safe-deletion.md | IRR | Deletes independent weighted Bernoulli summands while tracking a lower-tail probability; no part of Phi is such a sum, and links are correlated.
sensitivity-witnesses.md | U1 | Moments of the number of pivotal refreshes from a uniform outgoing-boundary bound D; bound is unproved, group-blind, and has no link to the trace.
shared-environment.md | U1 | Turns m-fold success with one reused boundary into a tail bound; needs an unproved partial-revelation estimate, and nothing separates SU(2) from a photon.
shift-holder.md | STR | Needs a Gaussian law and monotone observables whose adverse shifts are cheaply repaired; a common low mode costs Lambda of volume size.
sparse-window.md | U1 | Concentrates sparse random tests on one conditionally independent link class at any beta; the file notes it holds for U(1), exterior fluctuations remain uncontrolled.
subtuple.md | IRR | Near-incidence probabilities for affine spans of independent random points in a convex body; dependent plaquettes (cube constraint) have no counterpart.
support-escape.md | STR | Needs independent fair signs and a bad event that is the exact nonzero set of a low-degree polynomial; Wilson signs are dependent.
survival-weights.md | IRR | Keeps weights balanced while disjoint annuli are chosen adaptively; purely a selection device, giving no estimate on the field inside any annulus.
tent-shift.md | STR | Needs a law exactly invariant under a deterministic shear with quadratic cost; twisting Wilson links is no symmetry, it costs action directly.
three-line-moment.md | EQ | Bound r<=(1+2d)/(2-2d) needs three separators nearly uncorrelated given one end; for time slices that is decay itself, and otherwise group-blind.
tile-variance.md | STR | Forced loss per octave needs iid exposures and rim cost equal to square root of volume: two dimensions; here m^3 beats m^2.
tilted-sign-tail.md | STR | Lower tail for sums of iid sign blocks by Fourier tilt; needs independence across blocks, and the file found no bridge to transfer modes.
torus-dither.md | IRR | Box probabilities of integer matrices modulo q by Haar smoothing on an abelian torus; linearized curl has zero modes, nothing non-abelian enters.
variance-tilt.md | STR | Stopped-tilt version of tile-variance: same planar recursion, iid disorder and surface fluctuation bound; missing in four dimensions and in a law without disorder.
agreement-determinant.md | STR | Edge-boundary inequality on the bit cube under an antipodal cheap-flip condition; two-replica cubes exist only within one independent link colour.
antipodal-stress.md | IRR | Face-count bound for symmetric 5-polytopes from stresses vanishing on small intersections; block boundaries carry their own loops, so nothing vanishes.
association-lift.md | STR | Needs positive association of separated coordinate lists; the file exhibits two increasing functions of one SU(2) trace with negative covariance.
attachment-shift.md | IRR | Exact homology shift over F_2 for graph-property complexes; toggles ignore weights, so weighted partition sums are not preserved.
boundary-convolution.md | STR | Face weights convolve to Haar along a planar dual tree; in four dimensions one link couples six staples, so planarity is missing.
boundary-rank.md | IRR | Termination rank for Boolean combinations of almost-invariant cuts in a finitely generated group; needs a fixed finite coset list, no measure involved.
capacity-gaps.md | IRR | Attractor criterion for compact flows whose confined pasts carry a constant parameter with forbidden intervals; the coupling flow has no such constant.
central-defect.md | IRR | Glues Hamiltonian transition maps order by order in a formal parameter; no size control, and fundamental loops see the centre.
charge-plateau.md | STR | Needs a finite alphabet with local excess zero or at least delta; Wilson plaquette excess is continuous down to zero (atom missing).
closure-prepayment.md | IRR | Dimension budget for closures of subspaces; transfer and conditioning enlarge a character span without bound, and exact dimension ignores a slow vector's weight.
common-convex-tails.md | IRR | Common convex averages converging almost surely; a limit device that can mix phases, so it yields existence of limits, never clustering.
common-section.md | IRR | Bounds exceptional fibre degrees by a global Segre degree sum; needs an integer algebraic defect function, unrelated to Gibbs weights.
commuting-plurality.md | STR | Upgrades small average error to exact agreement, but predictors must be commuting translations on a finite abelian group; link conditional expectations do not commute.
controlling-views.md | IRR | Structure of set systems avoiding five submatrices; link supports contain arbitrarily many disjoint large sets, so the hypothesis fails at once.
core-columns.md | IRR | Metric dimension of graphs with pendant trees computed on the 2-core; periodic lattices have no trees, and no measure appears.
cover-restriction.md | IRR | Variable count in irredundant covers of a cube; needs bad events covering every configuration, far stronger than small total probability.
cut-products.md | IRR | Field-degree divisibility from labels covering source-target cuts; overlapping surface supports have no single multiplicative cost, and no bound on weights results.
entrance-shell.md | STR | Percolation with independent bonds; closing one shell costs probability exponential in its lattice area, needing more layers than a physical box contains.
entropy-removal.md | EQ | Premise alpha+beta<1 already bounds endpoint correlation by s/(2-s): a gap if uniform in slab width, and true for photons at fixed shape.
face-square.md | SC | Needs every single-plaquette heat-bath gap above 5/6 for every exterior; the file's zero-field mode already fails at t=8/5.
far-zero.md | IRR | Locates a distant zero of a sum of point-charge fields; an isolated-root estimate, no statement about many states or correlations.
first-contact.md | STR | Percolation gluing for independent edges; the file shows positive association alone is not enough, and SU(2) has no independent-switch representation.
increment-lift.md | IRR | Linear lifting of boundary traces through a Banach quotient; needs summable compact increments, which may grow with refinement for high-frequency boundary waves.
lap-defects.md | IRR | Finite test that a deterministic flip process keeps its laps despite leftover marks; a Gibbs sum has no itinerary.
layer-cones.md | IRR | Splits chain complexes over F_2 with interchangeable vertices into mapping cones; no real weights, and lattice positions are not interchangeable.
leaf-dimension.md | IRR | Tangent-rank test for where a variety meets foliation leaves in high dimension; complex geometry only, no estimate on Gibbs weight.
li-yau-volume.md | CUT | Needs a Li-Yau bound with fixed A and Lambda; on link space both grow with the number of links, so constants explode.
majority-congruence.md | IRR | Compresses spans of field elements by majority colours; majority agreement discards exactly the small components that a trace counts.
nest-cut.md | IRR | Corrects a rank-one operator to preserve nested subspaces at square-root leakage cost; does not isolate or bound the excited part of T^D.
network-rerouting.md | IRR | Algebraic identities between tensor networks from a spectral graph inequality; signed sums with uncontrolled norms, so no bound on a partition function.
open-port-sampling.md | EQ | Assumes overlap at least p with an n-fold product of the ideal state; a known large vacuum overlap is purity already.
overlap-entropy.md | CUT | Needs a density-ratio bound uniform over all pins; thin pinned slabs order for beta>1.01 (CA-FAIL); at best polynomial relaxation. Fat slabs: see C2.
overlap-triples.md | STR | Curvature for random transpositions from exact six-element orbits under uniform measure; links have no exchange symmetry, and gauge moves act trivially on invariants.
pair-descent.md | IRR | Depth-linear reduction of Boolean formulas to two-bit parities; needs an extension rule across boundaries and gives no control of branch weights.
paired-domination.md | IRR | Domination numbers of product graphs from a signal law; no map from dominating sets to a signed partition defect.
pinned-information.md | U1 | Premise (far information tends to zero, no rate) holds for a photon too; conclusion allows small error per site, order volume in total.
polynomial-multipliers.md | IRR | Reed-Solomon agreement test with random polynomial multipliers; exact finite-field agreement does not control real partition functions.
resolvent-insertion.md | U1 | If two low-energy positive states have vanishing overlap, so do local insertions; qualitative, valid for any reflection-positive model including photons, and gives no rate.
reverse-fibers.md | IRR | Additive identity for sets of density above 1/4 on the circle via dilations; squaring in SU(2) is no homomorphism, and existence gives no weights.
sensitive-blocks.md | IRR | Leaf certificate for one fixed Boolean tree; lattice blocks overlap, so one defect can feed two parents and the count breaks.
single-cap.md | IRR | Rational homotopy: kills one connecting map by lifting through odd spheres; no metric or spectral content.
singular-arc.md | IRR | Newton correction along an arc where the Jacobian degenerates; could track coupling curves, but gives existence of solutions, not decay.
slab-interlacing.md | IRR | Moves a non-Gaussian fourth cumulant to separated times; not a decay statement, and its L2 norm bound fails for dimension-four gauge-invariant densities.
spectral-lift.md | IRR | Holder lift of a spectrum through noncrossing slope-controlled branches; concerns level spacing and fractal dimension, not number or weight of levels.
sphere-contraction.md | STR | Needs contractions preserving a zero-free tube for sphere spins; plaquettes break it: zeros shown in the file and in the record (Lemma LYP).
stable-diameter.md | IRR | Glues metric communication certificates across a two-vertex separator; a lattice slice has a growing number of interface variables.
star-parity.md | IRR | Graph-drawing parity switch on one vertex star; planarity criterion, and flux tests on adjacent faces would detect the removed star.
subgroup-repair.md | IRR | Extends characteristic-p tables for finite p-group constraints; discards positive real weights, and SU(2) is not a p-group.
support-powers.md | IRR | Tensor powers kill equivariant K-theory classes with exponents depending on support; algebraic vanishing, no scale uniform over a dense family.
three-self-duals.md | IRR | Rank lower bound on errors of three line-constant functions over a finite field; rank ignores the positive Gibbs weights.
tile-trace.md | IRR | Boundary traces of finite p-energy functions from a planar flux tiling; planar, deterministic potential theory, no use in four dimensions.
translate-cover.md | IRR | Few group translates span all but a 16 epsilon fraction of dimensions; one missed direction may carry the whole slow tail.
two-face-replacement.md | IRR | BV replacement matching averages on two faces of a thin box; geometric measure theory, needs derivatives nearly aligned in one direction.
uniform-environment-test.md | IRR | One measurement good for all inputs, for conditional information; file's counterexample: a recorded shared bit has zero conditional information, perfect correlation.
witness-multiplicity.md | IRR | Counts small restrictions that detect failure of polynomial interpolation; exact rank over a field, while dependence on the coupling is not polynomial.
adaptive-collar.md | AUX | Exact positive splitting that keeps boundary data small around held large-field regions; for weak-coupling steps, needs a separate joint energy bound.

Counts: SURV 0, AUX 2, EQ 3, U1 7, SC 1, CUT 3, STR 20, COST 0, IRR 46. Total 82.

## 2. SURV and best AUX

**No SURV.** Every tool here is blind to the group, or needs independence, planarity, commuting or finite structure, or takes the decay as input.

### AUX 1. adaptive-collar.md. Step: one weak-coupling RG step with a held large-field region

- **Statement (FILE, proved there).** Finite graph of blocks, held set V. A block at the edge of V has weights 0 <= s_B <= W_B <= 1, with s_B = W_B up to size C_3 p and s_B supported within
  C_0 p = 2 C_3 p. Split W_B = s_B + (W_B - s_B). In the second branch add the closed two-neighbourhood of B to V, and repeat. The sum over histories is finite, positive and exact, and every surviving
  edge fluctuation is <= C_0 p. Cost condition: if every failed block has a trigger, a trigger serves at most b failures, and the joint energy is >= E times the number of distinct triggers, then f failures cost >= fE/b.
- **Action on the crux.** None in the stretch. It helps to carry rigorous control up to the largest box in which the effective coupling is still small.
- **Exact statement needed.** Constants K_1, C_0, E, b, g_0, beta_0, independent of beta, of the step k, of the volume and of V, such that for all beta >= beta_0, all k with g_k <= g_0 and all V:
  (i) the constrained SU(2) minimiser outside V responds to the edge data by at most K_1 times their size, with decay in the distance; (ii) every failed block has a gauge-invariant witness within O(log) blocks,
  each serving at most b failures; (iii) P(t given distinct witnesses) <= exp(-E t), with E/b above the log of the number of choices per block.
- **SU(2) property.** None beyond asymptotic freedom. Group-blind, and it claims no gap.
- **Quickest kill.** The file's own first test, a long flat connection. Example (ARGUED): V contains a closed surface of blocks and the holonomy around it is -1. Outside V the field is flat, so there is no
  Wilson energy and no witness, but the link field is not small in one common gauge. In the source (3D abelian Higgs) the Higgs field pays for this; pure SU(2) has nothing that does.
  The file's second stop test ("the response grows with refinement") looks harmless at the classical level: the lemma in C2 bounds the response independently of the refinement (bounded, not small).

### AUX 2. rough-balls.md. Step: explicit start of the weak-coupling analysis

- **Statement (FILE, conditional).** 4D SU(2) torus of side n; a face is rough if 1 - tr U_p/2 > delta. If any r distinct faces sharing a direction are jointly rough with probability <= (H e^{-delta beta})^r,
  H = 3 pi^3 e^{1/2} (1+beta)^{3/2}/8, then P(some sup ball of radius R has 2r rough faces) <= 4 n^4 [6 (2R+1)^4 H e^{-delta beta}]^r. If beta/log n > gamma, R = n^xi is allowed for xi < gamma delta/4.
  On the running trajectory gamma = 11/(3 pi^2), so xi < 0.186.
- **Action on the crux.** None in the stretch. Large plaquettes come in finite groups inside mesoscopic balls, with explicit constants.
- **Exact statement needed.** The joint tail above at the actual couplings, for all beta >= an explicit beta_0 and all n, in the normalisation of the brief.
- **SU(2) property.** Only the constant in H. The same holds for U(1).
- **Quickest kill.** For use at fixed physical radius it is already dead (FILE): the ball holds about exp(10.8 beta) faces, each rough with conditional probability >= m_0 exp(-9 beta), so the number of rough faces diverges.

## 3. Combinations

### C1 (AUX). adaptive-collar.md + rough-balls.md: a first RG step with explicit constants

- **Statement.** The first tool has no small weight of its own; the second supplies one at the first step. Among t distinct rough faces at least t/2 share a direction, so f failures cost at most
  (H e^{-delta beta})^{f/(2b)} times the entropy of the history.
- **Action.** An explicit first step at an explicit beta. The weak-coupling floor on record is existential (y_F > 2^2800). No help in the stretch.
- **Exact statement needed.** The joint tail also for thresholds delta = p^2/beta with p^2 >= kappa log beta, kappa > 3/2, uniformly in the volume.
- **SU(2) property.** None.
- **Quickest kill (ARGUED).** The second step. A block of side L^k has typical action about 4.5 L^{4k} (9/2 per site), which swamps p^2, so this tail says nothing about block fields.

### C2 (AUX, the one to look at). overlap-entropy.md + a known fact, pi_1(SU(2)) = 0: a mechanism for bounds uniform in the cutoff and in ALL boundary data

This is the only place in the batch where a property enters that is true for SU(2) and false for U(1). It does NOT cross the stretch. The lemma is mine, by hand, and unchecked.

- **Tool (FILE).** If exp(-K) <= dP_UW/d(P_U P_W) <= exp(K), then Ent f <= exp(2K) (E Ent(f|U) + E Ent(f|W)). For a photon K blows up with the cutoff.
- **Lemma (classical; ARGUED).** G compact and simply connected. There is a constant C(G) such that an absolute Yang-Mills minimiser on a 4-ball has energy <= C(G) in the half ball, WHATEVER its boundary data.
  1. *Extension.* A connection on S^3 with M = int |F|^2 >= 1 extends to the 4-ball with energy <= C M^{3/4}. Take local radii l_i with l_i int_{B_i} |F|^2 = eps (Uhlenbeck gauge in each ball).
     Then sum 1/l_i <= C M and sum l_i^3 <= C, so by Hoelder the number of balls is <= C M^{3/4}. Because pi_0 = pi_1 = pi_2 = 0, a global section can be built cell by cell with derivative <= C/l_i.
     In that section switch the connection off over a depth l_i. This costs O(1) per ball.
  2. *Growth.* For a minimiser, E(rho) <= C (1 + rho E'(rho))^{3/4}. Since 3/4 < 1, integrating gives E(1/2) <= C(G) however large E(1) is.
  3. *Slab form.* Cut the least-action fields of two pairs of pins at a middle slice and swap the halves; gluing costs O(1) per cell of size tau. So |S(x,y) + S(x',y') - S(x,y') - S(x',y)| <= C(G, r/tau) for ALL pins x, x', y, y' (spatial side r, duration tau).
  For U(1) all three fail: a large flux cannot unwind, and the interior energy is proportional to the boundary energy.
  Explicit case: pins A_i^a = phi delta_i^a. Within this family the action is int (phi'^2 + phi^4) and the least-action path (free far end) obeys phi' = -phi^2, so phi(t) <= 1/t for every starting value.
  The start phi = pi/a is the pin with U_i = i sigma_i, all of whose spatial plaquettes are -1. Analogue in the literature: minimising harmonic maps into simply connected targets (Hardt, Kinderlehrer, Lin; RECALLED).
- **What it touches in the record.**
  - Row 2328 (`record/library/cmteo-complete-cuts.md`, 3b) leaves UNDECIDED whether the SU(2) cross ratio CR grows with r/a. The lemma says no, at the classical level.
  - `record/library/cmteq-owner-decisions-neon.md`, Q3, reopens the complete-cut line only for "a genuinely new non-abelian ultracontractivity mechanism" that survives rough or non-commuting pins. This is a candidate;
    the explicit case above is one of the pins named there.
  - `record/library/gap-purity-mp-strategy-fable.md` (P17 and 4.2) calls "coming down from infinity" void because Yang-Mills has no damping term. In the time direction that looks too quick.
  - I found no such interior bound in the record by text search (interior bound, ultracontractive, coming down, Kinderlehrer, simply connected).
- **Action on the crux.** It would give a transfer-operator gap, uniform in the cutoff, on a torus of ANY fixed physical side r (item B11 of the lane, open). What is left of the crux would then be mainly infrared.
  It gives no smallness: log CR is of order C/g^2(r), and the complete-cut criterion needs log(65/64).
- **Exact statement needed (K-unif).** For every physical r and tau there are K(r,tau) < infinity and beta_0 such that, for all beta >= beta_0, on the spatial torus of side r/a(beta), with t = tau/a(beta):
  T^t(x,y) T^t(x',y') <= e^K T^t(x,y') T^t(x',y) for ALL spatial configurations x, x', y, y'.
  Elementary reduction (by hand): it is enough to have a set G of slices, independent of the pins, such that (i) for all pins, the slices at tau/3 and 2 tau/3 are both in G with probability >= 1/2, and
  (ii) the inequality holds with e^kappa for pins in G and time tau/3. Then K = kappa + log 4. For small tau both concern weak coupling only, so the input is not circular. It needs an RG with arbitrary boundary data.
- **SU(2) property.** Finite pi_1: large flux unwinds at a cost O(1) per cell at every scale. Banks-Zaks and weak 5D SU(2) share it. So no infinite-volume gap can follow from it, and this is why it is AUX and not SURV.
- **Consistency with proved statements on file.** K must grow with the physical volume (row 1246, (22)); the statement allows that. Row 1246 (16) is an extensive lower bound on the comparison constant, but for times below beta^{1/4}
  lattice steps, so it does not touch fixed physical tau. The massive free field violates K-unif (row 2328, Lemma G), so K-unif is not a consequence of a gap.
- **Scope.** Fat slabs only. Pinned thin slabs still order (CA-FAIL). With pins on all sides, the region next to the pins is not covered. Relaxation from a constant K is only polynomial in r/a.
- **Quickest kill.** (1) A second reader checks step 1; the weak point is a section with derivative <= C/l_i from Uhlenbeck gauges. (2) One loop: do the fluctuation terms near a rough pin cancel in CR?
  In the explicit case they should: around phi = 1/t the far end enters as delta phi ~ t^3/r^4, so the one-loop difference converges at the pin (power counting, ARGUED). If another pin leaves a term growing with r/a, K-unif is dead.

### Looked at and rejected. three-line-moment.md + hypercubic symmetry

The file's lemma extends to n separators, r <= (1+2d)/(n-1-2d) (by hand). The four pairs of planes x_mu = +-D/4 all separate the cube |x_mu| < D/4 from its antipodal translate. The result is only a constant bound on a
cube-to-cube correlation. A photon satisfies such a bound at every scale (U1).

## 4. What was missing

Almost all concentration tools here consume independent inputs, and almost all local-to-global tools are exact algebra that ignores the weight. Conspicuously missing is a tool that forbids a plateau for dependent (Gibbs) fields.
tile-variance.md and variance-tilt.md show the architecture: a bounded sum of discrepancies over octaves, and a tilt that forces a definite discrepancy in each octave. For the crux even a tiny decrement per octave would do,
if it did not depend on the cutoff, because Phi starts from a finite value (record S14, S1e). But their proof needs iid inputs and a rim cost of order square root of volume (true in two dimensions), and the photon shows that the forcing step
must read non-commutativity. Also missing: a comparison inequality with a definite sign, and any tool that reads the Wilson weight itself, which Theorem TWIN (record, row 1915) says an all-coupling argument must do.

Closest misses, not proposals. restart-block.md is the only tool that turns a qualitative fact into a uniform bound, but it runs on exact self-similarity after conditioning. sphere-contraction.md is closed by the zero shown in its own file and by
Lemma LYP. entropy-removal.md and three-line-moment.md are true and clean, but their premises are the decay.

Status: complete. Nothing here is refereed; C2's lemma is the only new mathematics and has been read by nobody else.
