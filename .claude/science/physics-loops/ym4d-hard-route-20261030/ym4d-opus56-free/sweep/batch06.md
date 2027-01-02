> Row 2601. Author: Claude Opus 5.6 (max), subagent notes of a run that the safeguard stopped. NOT CHECKED.

# Batch 06 notes (85 comparison tools)

Reader: Claude (Opus 5.6), subagent. Date 2026-12-23. All 85 files were read in full. No calculation was run; the few numbers below are hand estimates.
Marks: PROVED (complete short argument here or in the tool file), CITED, ARGUED. My own derivations have not been refereed.

What was not done: one response of mine was stopped by a safety classifier during the second pass, and I did not redo it. The codes rest on the tool files
and on the follow-up notes in _tools/coverage and _tools/work. A planned second look at the record's own scan notes on the closest tools was dropped.

**Outcome: no survivor.** 0 SURV, 4 AUX. No tool of this batch has a hypothesis that holds for SU(2) and fails for U(1).

## 1. Table (batch order)

file | code | reason
---|---|---
collision-denominator.md | EQ | Needs shifted Hankel minors decaying like theta^(ns) uniformly in the cutoff; for positive correlations that already says all but s-1 levels lie below theta.
common-gaussian.md | STR | Right direction (joint integral at least product), but needs centered log-concave factors and ordered covariances; Wilson weight is neither; best output is the free-field defect.
common-isometry.md | EQ | Needs the conditional holonomy channel near Haar: true but group-blind for thin lines (perimeter effect); for thick loops it is the wanted mixing.
common-riccati.md | IRR | Decides one multiplier for finitely many scalar Riccati inequalities on an interval; no such differential inequality along scale is known for Wilson tori.
common-slack.md | IRR | Triangle inequality for summed nonnegative local deficits of arithmetic heights; says nothing on how large a Wilson deficit is; fails for marginal prices (XOR).
cone-comparison.md | STR | Needs a CAT(0) cone, nonnegative tests and a balanced barycenter; SU(2) links form a positively curved S^3 and replica tests are signed.
cone-linearization.md | IRR | Turns a lower-bounded L_p embedding into a positive map at half exponent; blocking maps have kernels, so the embedding hypothesis fails from the start.
cover-thresholds.md | STR | Binary pair-agreement rules descend from cover to base without loss; this favours Z(D)^16 over Z(2D), the known direction, and destroys the joint law.
crest-subtraction.md | IRR | One-dimensional semiclassical barrier scattering with an energy shift; the analogue (subtract the infinite-volume insertion) still needs an unknown group-dependent tail bound.
disorder-exchange.md | STR | Needs random Gaussian couplings and a measure-preserving exchange of configurations acting orthogonally on plaquettes; the natural map UU'V^-1 works only for abelian groups.
double-cover-zero.md | STR | Ising only. Subcover expansion gives Z_cover <= Z_base^2, the direction already known, and moves zeros closer; no lower zero-free radius.
entropy-clock.md | IRR | Topological entropy of a flow with variable speed; it is not a transfer trace and has no relation to weights of excited states.
entropy-probes.md | COST | Approximates total variation by K noisy-label informations with weights up to 2^(11K+3); a diagnostic for one pairing label, hopeless error amplification, no bound.
entropy-spares.md | IRR | Needs spare registers with tiny conditional entropies S(v_i given v_j); independent replicas pay the full entropy, and reflected slabs supply no such copies.
first-cluster.md | STR | Needs the FK-Ising positive cluster measure and free-domain monotonicity; SU(2) has no positive cluster representation and crossing plaquettes keep interacting.
first-false.md | IRR | Switching-lemma argument for bounded-width clauses on independent fair bits; Wilson plaquette violations are continuous and have no unique falsifying assignment.
folded-pressure.md | U1 | Passes reflection positivity to a limit state from pressure bounds with o(volume) error; available already, group-blind, and far from an order-one difference.
forest-odds.md | STR | Connection odds <= effective conductance holds at every coupling, but needs a positive forest measure; and in 4D conductance between distant points does not decay.
frequency-transfer.md | IRR | Transfers bias between frequencies of Z_p on rectangles in F_p^N; the centre of SU(2) has one nontrivial frequency and no dilation.
frozen-likelihood.md | CUT | Surface information L^(d-1) must stay below the accumulated gain A L^(d/2), possible only for d<=2; in 4D D^3 swamps D^2.
gentle-cell.md | AUX | Smooth localization in block averages at a controlled square-root energy cost. Step: splitting slow (toron) from fast variables of the transfer operator in small boxes.
gradient-location.md | STR | Upper-bounds a pairing when fine and coarse gradients live on disjoint events; proves slowness, the wrong direction, and no such location is known for Wilson.
harmonic-collar.md | U1 | Needs Gaussian domination; smallness comes from a regulator mass. For massless 4D fields the collar cost tau is of order one at every scale.
imaginary-shear.md | AUX | Continuing a link translation to imaginary angle bounds high spins in the full trace at logarithmic volume cost. Step: finite spin cutoff of order beta.
jacobi-bridge.md | STR | Needs all angular modes driven by one Casimir clock given radial variables; noncommuting staples give orientation-dependent transport; yields only monotonicity, no rate.
joined-costs.md | EQ | Needs the cumulative sign and separated decay rates of bulk-subtracted pressure derivatives at every scale, that is, the flow through the stretch itself.
label-recovery.md | AUX | Two-sided: purity defect equals label coincidence plus within-label loss up to constants. Step: separate cutoff-dependent details from one coarse finite-label statement.
lens-packing.md | IRR | Volume product of polars of strip intersections via holomorphic Jacobians; plaquette constraints are nonlinear and linearized strips do not see the group.
marked-injection.md | IRR | Compares injections with independent insertions at cost 3^m for m marked values; a full seam permutation has no spare values and violates the hypothesis.
marker-mixture.md | SC | Writes 1/(a+k) as a positive average of test products; tidies normalizers in large-field expansions, which themselves need a small parameter.
matching-moments.md | IRR | Row and column moments on trees select one matching (Banach space embedding); Wilson plaquettes do not separate on a finite ancestor set.
matching-vacancy.md | IRR | Influence of one forbidden vertex in sparse coloured matchings (density below 1/128); spin networks have signed recouplings, so no positive matching law.
moment-separation.md | COST | Dual polynomial decides whether interval moments separate two spectra; needs certified moments, and certified loop bounds are about 10^3 too wide.
moving-atom.md | IRR | Certifies a two-atom minimizer of the Parisi functional; no exact convex variational formula for flux laws, and per-site errors swamp volume differences.
nested-filters.md | EQ | Optimality conditions for nested filters; the area-law proof they serve assumes a global gap, and shell costs become too large beyond two dimensions.
neutral-dipoles.md | U1 | Hypothesis is a form bound vanishing at low momentum, satisfied by massless fields; the conclusion tests only two wavelength-four modes.
normal-curvature.md | STR | Log-concavity of killed heat kernels inside a hemisphere of S^3; the one-link law has Hessian of the wrong sign on the back hemisphere.
odds-transport.md | STR | Needs conditional odds of the exceptional event below one uniformly in the exterior; at a symmetric centre sign the odds equal one.
one-run-lift.md | IRR | Replaces a quantum participant by a mixture of deterministic tables in a classical-message experiment; nothing about decay or the trace ratio.
opponent.md | IRR | Compares waiting times of words in independent Bernoulli streams through border weights; Wilson transfer histories have no independent renewal clocks.
orbit-comparison.md | IRR | Equality of orbit sums from equality on base classes in K-theory; twist sectors have different energies, so nothing follows for a single sector.
orbit-entropy.md | EQ | Exact chain-rule bounds for minus log Z; the forward upper bound must subtract seam entropy of order D^3 to accuracy 1/100, the seed restated.
padded-spectral-point.md | IRR | Spectral points of tensors are rank-type quantities; transfer purity depends on the sizes of eigenvalues, which rank ignores.
paired-log-tails.md | SC | Compares log determinants with interlaced small spectra; Yang-Mills has determinants only at one loop, that is, in small weakly coupled boxes.
pairing-projection.md | EQ | Exact identity 1-B <= V_0 <= 1-B^2 for the swap predictor; larger windows only raise V_j. A restatement of purity.
parity-flow.md | STR | Needs positive dual weights with decreasing tails; SU(2) recouplings are signed, and a fixed overhead per flip accumulates over a D^2 sheet.
patch-frame.md | SC | Aligns frames of overlapping patches with average error from summed plaquette chords; useful only if blocked plaquettes are small; silent at order-one coupling.
permutation-decoupling.md | IRR | Convex moments of permutation sums dominated by independent choices; conditioning on two slices leaves no uniform permutation of blocks.
phase-average.md | IRR | Averages phases of flat-modulus Fourier-type matrices; transfer kernels are not flat, and the pressure needs all multiplicities, not one scalar overlap.
phase-lift.md | IRR | Rank and rigidity transfer for functions of inner products over finite fields; no additive shift law for noncommuting holonomies.
plancherel-tail-overlap.md | IRR | Affinity of Plancherel diagrams of sizes r and r+b after deleting row one; SU(2) restricts shapes and adds action weights, so the cancellation is lost.
posterior-sandwich.md | CUT | Bounds entropic self-coupling, 2D(h)<=T(h)<=D(2h); fits the temporal kernel exp(beta x.y), but the slack grows with the number of links; group-blind.
prefix-coupling.md | EQ | Decay along a tandem needs fresh identical channels and a loss at each hop, i.e. mixing per shell; a hidden shared bit defeats shell records.
punctured-cube-scattering.md | IRR | Pair correlations can vanish while a global parity stays fixed; a warning against pairwise arguments for flux sectors, not a bound.
query-elimination.md | IRR | Adaptive linear queries are no better than polynomials on a Banach ball; no quantity of lattice gauge theory enters.
recovery-interpolation.md | EQ | Interpolates between recovery fidelity and conditional mutual information; usable only if the conditional information of separated slabs is already small.
reflection-minimum.md | EQ | Exact identity for nested least squares with reflections; for a transfer contraction its gain g(T) is a function of the spectrum, so restates the gap.
reflection-modes.md | U1 | Structure factor monotone in momentum from reflection positivity at every coupling; massless spectra with rates down to zero pass, so no gap follows.
replica-switch.md | STR | Needs a measure-preserving local exchange of two replicas (signed Ising); SU(2) centre switches change crossing plaquettes, and general switches are not symmetries.
resolvent-angles.md | CUT | Subadditivity of resolvent defects if summed overlaps stay below r^2<1; the trace test multiplies with the number of independent sectors.
resolvent-rank-loss.md | EQ | Changes resolvent damping at a cost proportional to the number of levels near E; near the vacuum that count is the unknown.
restricted-redraw.md | AUX | Replacing the law by a restricted one costs (16m+13) eps after m redraws. Step: discarding rare rough clusters in conditional experiments at fixed m.
reversed-tori.md | U1 | Two one-sided flow bounds related by an involution force equality; proves regulator independence (also in QED); D and 2D tori are not exchanged.
rough-colors.md | IRR | Interpolates in the number of colours to cancel unwanted prime-factor counts; colouring surfaces works equally for abelian weights and gives no size bound.
row-deletion.md | IRR | Moments of column overlaps of orthogonal sign arrays via exchangeable rows; Wilson slices interact with neighbours and are not exchangeable.
saturated-switch.md | STR | Switches clusters at exact coincidences in a finite group; for continuous SU(2) holonomies coincidences have probability zero and seam weights vary.
schur-descent.md | IRR | Vertex reduction for concave log det over a polyhedron with one reverse constraint (sphere packing); no polyhedral family on the gauge side.
screened-square.md | U1 | Completes a collective square for Gaussian modes; uses only the abelian quadratic action, and its bulk error swamps an order-one torus difference.
self-adjoint-pairing.md | U1 | Bad-set cost becomes linear, but needs equal coarse Gram kernels for the two laws; abelian theories pair equally well.
separated-evaluations.md | IRR | Decides inequalities between maxima of semiring characters (tensor rank); a normalized trace is a sum over levels, not a maximum.
separator-pressure.md | EQ | Right direction: bounds the four-slab cross-ratio by a coupling of separator laws with cost of order beta per link; small cost means mixing.
sequential-forcing.md | STR | Second moment of forced plus events under an attractive law; SU(2) has no FKG, and the output is long-range connection, the wrong direction.
sign-smoothing.md | U1 | Replaces sums of independent bounded vectors by any law with equal first two moments; a Gaussian photon passes, and plaquette sums are dependent.
signed-derivative.md | CUT | Cancels low orders of a one-site perturbation at cost 2H^2/M; per-site errors 1/M add up over the volume, high insertions project onto low observables.
slice-thickening.md | CUT | Transport cost from entropy on a slice of small codimension; gauge constraints are extensive, and a quadratic cost does not control the trace ratio.
sparse-exact.md | CUT | Replaces all but h exact local refreshes with norm error (lambda/(1-lambda))^(h+1), independent of their number; for traces the residual grows with dimension.
spectral-minorant.md | IRR | Zorn-type multiplicative minorant of a cover cost on tensors; raw lattice amplitudes violate the required monotonicity already under scalar rescaling.
split-lock.md | STR | Needs Ginibre monotonicity and planar height duality of the XY model; neither exists for SU(2) plaquettes in four dimensions.
stationary-corrector.md | IRR | Subtracts regular terms of a one-dimensional random recursion with stationary law; no stationary scalar recursion represents the torus pressure.
tensor-damping.md | CUT | Compares Wilson link convolution with a jump kernel in operator norm, uniformly in links; the jump kernel is noncompact, so traces fail.
tensor-score-descent.md | IRR | Extracts a one-copy predictor from a multi-copy correlation; it can exhibit a slow observable, so it can refute but never bound purity.
three-period.md | U1 | Exact filter removing bulk and m^-4 terms from three periods; a scale-invariant plateau gives zero signal, so it cannot exclude massless phases.
tilted-absolute-law.md | SC | Controls averages and spoiled blocks for signed expansions with small extensive loss delta; needs a convergent expansion, absent at order-one coupling.
tilted-bath.md | CUT | Free-energy difference bounded by mean local costs after removing a common bath; for seam changes these costs are of order D^3.
twisted-determinant.md | U1 | Exact finite-size limit of a 2D massless determinant; shows how a free field keeps a nonzero twist-dependent constant; a control only.

Counts: SURV 0, AUX 4, EQ 11, STR 16, U1 10, CUT 8, SC 4, COST 2, IRR 30 (sum 85).

## 2. Survivors and best AUX

No SURV. The four AUX lemmas are all group-blind: none of them can supply the reason for a gap.

### 2.1 label-recovery.md (the best of the four)

- *Statement.* X, Y are slices half a period apart in a periodic box, p_x is the law of Y given X = x, and i(X) is any finite label with masses w_i. With P = Tr T^(2N) / (Tr T^N)^2 (N = period),
  -log P <= log H - 2 log(1 - d) <= log H + 2J. Here H = sum_i q(i,i)/w_i, with q the joint law of the labels of two slices at distance N in the box of period 2N; d = 1 - E[Aff(p_X, mean law of the label)^2];
  J = I(X;Y given the label). Without a label, (4/3)(-log a) <= -log P <= 4(-log a), with a the affinity between the joint law of (X,Y) and the product of its marginals. No small parameter. PROVED in the file; I re-derived the first bound.
- *How it acts.* It splits the seed into a part that sees the cutoff (d or J: do fine details of one slice matter at the other, once the coarse data are known?) and a part that lives on finitely many labels (H). The lower bound is a cheap rejection test.
- *Exact statement needed.* On each of the four shapes, for a finite label made of slice observables smeared over a fixed physical length and including the spatial winding loops: log H - 2 log(1 - d) <= 1/1500, for beta along a sequence to infinity, at one physical size.
- *Where SU(2) enters.* Only in H. The bound on d is plausible for every weakly coupled theory (ARGUED). For a photon H stays away from 1; for SU(2) it is confinement in the box that should bring H to 1. The tool does not supply this.
- *Quickest kill.* Compute d at one loop in a small weakly coupled box. If it grows with log(1/a), the split does not remove the cutoff.
- *That test at lowest order (ARGUED, by hand, not refereed).* It is passed. Take the label to be all slice modes with momentum below 1/l. Two unresolved modes p, k-p on the first slice push a low mode k through the cubic vertex. The Dirichlet Green function
  vanishes like t' at that slice, so the push is about g x_p x_(k-p)/p times exp(-k u), and its variance is of order g^2 int_(1/l) dp/p^2 = g^2 l. The mode itself has variance 1/(2k). The sum over scales is dominated by the coarsest unresolved modes: no log(1/a).
  With the SU(2) vertex on the shape of 3.1 I get J_fine = 0.008 g(l)^2 / n_max, if the label holds all modes with |n| <= n_max. At g^2 = 3 and n_max = 10 this is 2J = 0.005. Such a label has about 25000 real components.
  Not covered: higher orders, rough boundary data beyond Gaussian statistics, large fields.
- *Weak point.* The slices are sharp in time. Thin loops in a slice become Haar-random as the cutoff is removed, so the label must be smeared inside the slice; I do not know a proof that its law converges. With thick windows instead of
  slices the inequality still holds, but H is then no longer a coincidence probability in the doubled box.

### 2.2 imaginary-shear.md (as worked out in _tools/work/2026-12-22/b00/slice-cutoff.md)

- *Statement.* Let Q project each of the N links of a slice onto representations of dimension at most J. For every s > 0, 1 - Tr(Q T^d)/Z_d <= 4N exp(6 beta (cosh(s/2) - 1) - Js/2). Hence for J >= 6 beta (cosh 1 - 1) + log(25600 D * 3(2D)^3),
  -1/1600 <= Phi - Phi^Q <= 1/200. I re-derived the 6: four spatial plaquettes with half weight at each of two ends, plus two temporal ones.
- *How it acts.* It replaces the Wilson box by a finite-dimensional problem with a certified error in the full defect. On the scaling trajectory J is about 14 beta.
- *Exact statement needed.* Phi^Q <= 1/200 for the truncated transfer operators at one physical size, for a sequence of beta going to infinity.
- *Where SU(2) enters.* Nowhere. The same proof works for U(1).
- *Quickest kill.* None for the lemma. Its use dies if no certified method can handle the remaining space, whose dimension is exponential in the slice volume.

### 2.3 gentle-cell.md (with an extension that removes the objection in its own file)

- *Statement in the file.* On a weighted graph, measuring commuting block averages with a smooth window of width eta raises the square root of the Dirichlet energy by at most sqrt(D) r delta |g'|/eta, if one hop changes at most r averages by at most delta.
  The file objects that a Wilson step moves the whole slice, so hops cannot be counted.
- *Extension (PROVED here, mine, not refereed).* Let pi be a symmetric probability on pairs (x,x'), K(f) = (1/2) E|f(x) - f(x')|^2, A_1..A_n real functions, M_s(x) = prod_i eta^(-1/2) g((s_i - A_i(x))/eta) with int g^2 = 1. Then
  (int K(M_s f) ds)^(1/2) <= K(f)^(1/2) + |g'|_2 / (sqrt(2) eta) * ( E[ f(x')^2 sum_i (A_i(x) - A_i(x'))^2 ] )^(1/2).
  *Proof.* Write M_s(x)f(x) - M_s(x')f(x') = M_s(x)(f(x) - f(x')) + (M_s(x) - M_s(x'))f(x') and use Minkowski in (s,x,x'). The first term gives K(f)^(1/2) since int M_s(x)^2 ds = 1. For the second, int |M_s(x) - M_s(x')|^2 ds = 2(1 - prod c_i)
  with c_i the overlap of two shifted windows, |c_i| <= 1. By induction 1 - prod c_i <= sum (1 - c_i), and 2(1 - c_i) <= (A_i(x) - A_i(x'))^2 |g'|^2 / eta^2. QED. So hop counts are replaced by the mean square change of the block averages in one step.
- *How it acts.* It cuts low transfer eigenfunctions into cells of a few slow variables (the torons) at a cost per unit of physical time that does not see the cutoff. That is a step for small boxes, not for the stretch.
- *Exact statement needed.* For smeared gauge-invariant block variables in a box of fixed physical side, the mean square change in one lattice time step is at most C a (a = lattice spacing), weighted with f^2 for the low states f, C independent of the cutoff.
- *Where SU(2) enters.* Nowhere in the lemma.
- *Quickest kill.* Compare the cost for cells that resolve the toron valley with the level spacing there. If the cost is larger, the cut gives nothing.

### 2.4 restricted-redraw.md

- *Statement.* If two laws of (U,V,X,Y) are at total variation eps, the averaged binary return after m alternating conditional redraws changes by at most (16m+13) eps. Conditioning on a set of mass 1 - delta costs eps = delta.
- *How it acts.* It allows configurations with dense clusters of rough plaquettes to be dropped before a conditional experiment with a fixed number of rounds.
- *Exact statement needed.* The dropped set has probability far below 1/(16m+13), uniformly in the cutoff, at the physical size. All rough plaquettes cannot be dropped: by rough-balls.md their density is at least of order exp(-9 beta),
  against a box volume of order exp(10.8 beta). Only dense clusters in small balls can.
- *Where SU(2) enters.* Nowhere.
- *Quickest kill.* The argument that uses it needs m to grow with the cutoff. Decay in m is not provided and would be circular.

## 3. Combinations

### 3.1 label-recovery.md + the one-shape reduction (Lemma P in drafts/run-e.md, 2.2) + weak coupling at short distance

- *Statement.* Lemma P as sharpened in run-e (CITED, not rechecked by me): one shape is enough, time 2u on the slice (3u)^3, with target -log P <= 1/59. Together with 2.1: it is enough that log H - 2 log(1 - d) <= 1/59 for one label on that one shape.
- *What it gains over either alone.* The seed for all cutoffs becomes (UV) a bound on d that needs only short-distance control, plus (COARSE) one inequality for the law of a finite label. No matching of the extensive counterterms of two partition functions is needed,
  because only probability laws enter (ARGUED).
- *Hand estimate for the size of the label (ARGUED, free field).* For three colours of free photons on this shape a real mode with momentum 2 pi n/(3u) carries an information of about 2 exp(-4 pi |n|/3). Without a label J is about 1.6. If the label captures all modes
  with |n|^2 <= 6, about 0.0033 is left, so 2J is about 0.007, below 1/59 = 0.017. Five or six blocks per direction would do in the free theory. In SU(2) blocks of that size already have order-one coupling, so a provable (UV) needs finer blocks; the lowest-order count in 2.1 points to |n| up to about 10.
- *Exact statement needed.* (UV) For every eps there are such a label and a beta_0 with d <= eps for all beta >= beta_0 at the given physical size. (COARSE) limsup log H < 1/59 for that label, with room for (UV).
- *Where SU(2) enters.* Only in (COARSE), which is false for U(1): one free photon on this shape has -log P about 0.53 by the same count, thirty times the target. (COARSE) is the crux again, without the cutoff.
  A certified evaluation is far out of reach, since it is an integral over thousands of variables.
- *Design rule from punctured-cube-scattering.md.* Local labels can all look independent while a global parity is fixed. The label must therefore contain the winding data, or d hides a flux sector.
- *Quickest kill.* As in 2.1.

I looked for a second combination and found none that does more than its parts. Three that fail (ARGUED):
common-gaussian + harmonic-collar gives at best the free-field constant, never a small number; posterior-sandwich + the temporal Wilson kernel exp(beta x.y) gives two-sided bounds on the bulk energy with a slack that grows with the slice;
frozen-likelihood + averaging over beta (allowed, since only a sequence of beta is needed) loses in four dimensions because D^3 exceeds D^2.

## 4. What was missing in this batch

Every comparison here rests on one of three things: convexity of a Gaussian kind, ferromagnetic positivity (clusters, Ginibre, monotone coupling, exact Z_2 switches), or an information identity that holds for any group.
Where a hypothesis does tell groups apart, it is the wrong way round: it holds for abelian groups and fails for SU(2) (disorder-exchange, split-lock, parity-flow). Missing is a lower bound on Z(2D) by Z(D)^16 for compact non-abelian variables
with a loss of order one that must shrink with the scale because of a commutator. In other words: a tool that excludes a plateau, with a rate, and that breaks down for a photon and at a Banks-Zaks fixed point.

## 5. Extra: directions of the close comparison tools

The seed asks for a lower bound on the large box, Z(2D) >= exp(-1/100) Z(D)^16. The reverse, Phi >= 0, is known.

tool | what it bounds | direction | why it stops
---|---|---|---
common-gaussian | joint integral >= product of integrals | right | even for convex models the result is Phi <= Phi of the Gaussian reference
separator-pressure | cross-ratio of the four gluings <= coupling cost | right | a small cost is mixing
replica-switch | 1 - affinity^2 <= failure of the switch | right | no switch for SU(2)
odds-transport | weight on exceptional events <= D^2/(1-r) | right | r = 1 at a symmetric centre sign
forest-odds | connection odds <= conductance of a solved network | right | no forest measure; no decay in 4D
label-recovery, pairing-projection, orbit-entropy | purity itself | both | restatements, up to constants
posterior-sandwich | bulk energy per step | both | slack grows with the number of links
tilted-bath | free-energy difference | both | slack of order D^3 at a seam
harmonic-collar | effect of a boundary change | both | of order one for massless fields
double-cover-zero, cover-thresholds | large box or cover <= small one | wrong | gives Phi >= 0 at best
gradient-location, sequential-forcing | slowness, long-range connection | wrong | proves the opposite of decay
