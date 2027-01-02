> Row 2601. Author: Claude Opus 5.6 (max), subagent notes of a run that the safeguard stopped. NOT CHECKED.

# Batch 02: 86 tools against the crux

Reader: Claude (Opus 5.6), 2026-12-23. All 86 files of batches/batch02.txt were read in full. No calculation was run.
Marks: CHECKED = I followed the argument by hand. ARGUED = reasons, not a proof. GUIDE = remembered numbers, orientation only.

STATUS: complete. Counts: IRR 25, EQ 19, U1 11, STR 11, CUT 9, AUX 6, SC 4, COST 1, SURV 0 (sum 86).

## 1. Table

| file | code | reason |
|---|---|---|
| overlap-selector.md | U1 | Dimension-free sensitivity bound for bounded sums of few-link terms: concentration, not decay, identical for U(1); the Boltzmann factor is not low-degree. |
| paired-gaussian.md | AUX | Gaussian normalizers at block scale l cancel in 16 log Z(D) - log Z(2D) up to q^(D/l). Step: ultraviolet scales drop out of Phi. |
| paired-hopping.md | STR | The saving needs neighbouring terms that cannot be saturated together; Wilson plaquette terms commute and share the maximizer U=1. |
| paired-return.md | EQ | Bounds opposite-slice information by diagonal returns; asking that it be small for whole slices is the purity statement. |
| partner-sign.md | STR | Needs two samples of one Gaussian field with separately normalized tilts; Wilson pins break this, and a checked example violates the bound. |
| passive-inverse.md | U1 | Drops the reactive part only above a positive dissipative floor; an undamped mode defeats it, and the abelian calculation is identical. |
| pfaffian-frame.md | IRR | Maximal weighted minors of real frames; the Wilson transfer operator has no such exterior-power structure. |
| polar-rectangles.md | CUT | Phase contraction for two-state factors; for link signs the gain is exp(-N e^(-6 beta)/12), which vanishes as beta grows. |
| polygon-inf-sup.md | IRR | Exact inf-sup constant of the divergence on a regular polygon. |
| positive-plane-trace.md | STR | Needs an indefinite conserved form with a positive invariant plane; reflection positivity gives a definite metric, so the plane is the whole space. |
| power-vandermonde.md | IRR | Relative discriminant against height in number fields; rests on the product formula. |
| ppt-balancing.md | STR | Needs transfer slabs that stay positive under partial transposition across a cut; reflection positivity does not give this, and the bound is not strict. |
| predictable-fibres.md | IRR | Hypercontractivity for independent fair signs with predicted Fourier support; says nothing about the interacting link law. |
| prefix-hellinger.md | EQ | Splits the opposite-slice deficit into 64 conditional cube pairs needing mean information 1/250000: the seed with worse constants. |
| prefix-predictions.md | IRR | Success bound for adaptive query algorithms from roundwise simulated answers. |
| projected-collisions.md | IRR | Cross-product coercivity for Landau collisions; looks like a colour commutator, but vanishes on collinear (abelian) data. |
| projection-fourier.md | CUT | Fourier weight (11 d^2)^(-size) for degree-d idempotents in independent signs; sector filters of a box have degree growing with D. |
| proof-points.md | U1 | Extra points tighten convexity constraints on log Z; a checked model obeys all of them with defect 15 log 2, and so do free fields. |
| quartic-response.md | SC | Sign of a fourth cumulant with errors that are powers of a small charge; proves non-Gaussianity, not decay. |
| rank-cost.md | EQ | Determinant saving summed over all eigenvalue pairs p_i p_j; controlling every pair is exactly the purity defect. |
| reflected-prefix.md | IRR | Cost of cutting words into palindromes. |
| resolvent-order.md | U1 | Turns the resolvent bound (1-w)^(-1/2) into moments n^(-1/2): polynomial decay, compatible with a gapless spectrum. |
| resolvent-zero.md | EQ | Bounds the slow spectral weight of one vector by its resolvent data; smallness of those data is the wanted decay. |
| restricted-arms.md | STR | Holds at every beta, but needs ferromagnetic cluster colours with fresh coins; lifted SU(2) signs are frustrated, and the bound is polynomial. |
| retuned-filter.md | U1 | Smooths a spectral cutoff with loss m^(-2) from positivity alone; an eigenvalue at the edge defeats it. |
| rms-commutator.md | U1 | Small commutators from mean-square reveals; no coercivity follows, and the one-link estimate is group-blind. |
| root-trace.md | CUT | The derivative norm is about four times the sum of rates, which diverges as more transfer levels are kept. |
| schur-column-pair.md | IRR | Compressed energy of a flat projection for random column pairs; needs constant diagonal and does not bound the largest return. |
| score-cap.md | EQ | Exact label formula for the defect; truncation is cheap, but the remaining signed area 1/(400M) per edge is the seed. |
| score-tensor.md | EQ | Its Poincare constant is at least pi/(2 sqrt(gamma)); the gap gamma of the dynamics is presupposed. |
| selector-dictionary.md | IRR | Removes the bias of a data-dependent choice among seeded extractors; no decay mechanism. |
| separator-moments.md | CUT | The linear estimate needs separators of fixed size k; in a 4D box they grow like D^3. |
| separator-overlap.md | EQ | Opposite-slice information is at most log(1+Tr AB); the 64 cube pairs must average 1/12800, which is the seed. |
| shift-rounding.md | IRR | Exact error probability when modular differences are rounded with a common shift. |
| shifted-cover.md | U1 | Wilson inequality claimed at every coupling (shifted pressure below unshifted), from positivity only; a density bound, blind to a few light states. |
| shuffle-information.md | EQ | Information from swap tests plus a likelihood-variance ceiling; needs swap information 1/400000 per prefix, i.e. near-purity. |
| signed-resolvent.md | EQ | Variational sandwich for a signed guard pairing; needs relative agreement summable over scales, which is the missing decay. |
| slice-mode-smoothing.md | CUT | Smoothing cost b n^(1/2-1/q)/sigma grows with the number n of coordinates, here links. |
| slit-atom.md | EQ | Reads the vacuum weight from moments only if the second level lies below a fixed b<1 times the first. |
| slit-entropy.md | STR | Needs a functional holomorphic and bounded in a strip with a modular crossing relation; axis exchange on the 4-torus supplies none. |
| soft-projections.md | AUX | Inserting d projections costs (1 + log(d)/2) times the root of the survival loss. Step: remove bad slices at all times. |
| sparse-dilation.md | CUT | Needs a response polynomial of degree far below r sqrt(M); partition-function ratios are rational with degree growing with the volume. |
| spectral-envelope.md | COST | Kernel certificates for spectral integrals; need rigorous, cutoff-uniform Wilson correlators at order-one coupling, and still admit a tiny light pole. |
| star-resolvent.md | IRR | Edge budgets for star constraints in a semidefinite relaxation of a quantum optimization problem. |
| star-score.md | EQ | Exact Gaussian splitting with gradient budget 48 beta at every coupling; finishing needs a volume-uniform gap of the auxiliary field. |
| star-sum.md | SC | Keeps a positive variance and cycle term when the edge perturbation has small operator norm. |
| stationary-trades.md | IRR | Entropy increment for disjoint triples in F_2^k; needs exact abelian relations. |
| stopping-charges.md | IRR | Randomized query cost of read-once formulas on disjoint blocks. |
| strip-variation.md | IRR | Edge variation of analytic matrix families whose two-sided norms are exponentially close to one; no such Wilson family. |
| sublevel-ratio.md | CUT | Twisted over untwisted partition function is O_L(beta^(-3/2)) at fixed lattice side L, with constants depending on L. |
| tangent-projector-certificate.md | STR | Needs one fixed positive quadratic cost of unit vectors; plaquettes are quartic in the links, and the loss is extensive. |
| tensor-sum-cost.md | IRR | Tensor-rank functional, monotone under arbitrary rescaling, so it controls no amplitude or trace. |
| terminal-wiring.md | STR | Needs a random-cluster representation with q>=2 and monotonicity; neutral SU(2) observables have none. |
| thermal-cone.md | U1 | Suppresses transitions below the light cone; soft modes through zero remain, as for a photon. |
| thermal-insertions.md | EQ | Insertion increments are bounded by 2 log Tr R, which is extensive at short times; its smallness is the purity. |
| thick-redraw.md | EQ | The slice defect is 1/121 if a redraw kills 5/6 of the thick-window predictor: decay at one scale, again the seed. |
| transported-means.md | AUX | Covariant block Poincare bound without small curvature. Step: coercivity on the kernel of the averaging map in rough backgrounds. |
| tree-obstacle.md | U1 | Gaussian cost of simultaneous one-sided displacements on a tree; prices bad blocks, no decay, no non-abelian input. |
| tuple-degree.md | IRR | Degree-t mass of random permutations from tuple transitions; replica permutations do not see electric sectors. |
| two-column-parseval.md | IRR | Bilinear exponential sums with two scalar residue maps. |
| two-edge-cut.md | SC | Signed graph sums gain rho^((e-4)/4) for small flat matrices; cubic vertices violate the even-degree hypothesis, and graphs are not counted. |
| two-time-cone.md | AUX | Axis plus diagonal positivity gives energy >= momentum. Step: spectrum condition for a limit with lattice symmetry only. A photon passes. |
| two-time-deficit.md | U1 | Compares averaged and pointwise spectral deficits; its checked adaptation holds with energies accumulating at zero. |
| two-way-flips.md | IRR | Second moment of output flips against the size of a Boolean formula. |
| uniform-principal-parts.md | IRR | Laurent coefficients near a hypersurface with flat normal bundle. |
| wick-chord.md | CUT | Local exponential bounds from constant-source pressures; a plaquette source has divergent contact variance in 4D, and volume errors are tolerated. |
| window-leakage.md | IRR | Boundary loss of a sampled kernel in a second-moment argument. |
| wire-hubs.md | IRR | Lower bounds for tensor decompositions; no trace norm and no decay. |
| wire-perimeter.md | IRR | Lower bound on wires in tensor synthesis; near-product pairs can have full rank, so no entropy bound follows. |
| annular-quotient.md | EQ | Excludes gaplessness if local resampling relaxes faster than T^2/(log T)^6 off few modes: decay at large scales as input. |
| averaged-chord.md | SC | Contraction factor below one only for coupling up to 17/25. |
| binary-bridge.md | EQ | Needs every bounded event on a slab to return at rate below c: mixing at the physical scale. |
| block-green-holes.md | AUX | Exponential decay of a block-penalized Laplacian inverse with arbitrary Dirichlet holes. Step: fluctuation propagators around large-field regions. |
| boundary-resistance.md | CUT | The bound 1/(pD) uses the largest two-point oscillation at unit energy, infinite or growing with the number of links. |
| bridge-variance.md | EQ | Gap if midpoint variance exceeds half the endpoint displacement for all observables: stronger than the gap. A photon sits exactly at 1/2. |
| collar-determinants.md | U1 | A Hilbert-Schmidt bound per collar limits the number of slow modes, not their rate; a photon satisfies it. |
| commutator-law.md | STR | Needs independent central increments broad in two colour directions; Wilson steps are narrow and coupled by the magnetic term. |
| commuting-twist-square.md | EQ | Twisted traces control charged sectors only; a slow neutral state is invisible, so a separate purity test remains. |
| compressed-trace.md | AUX | A gap of P T^t P plus rarity of bad slices bounds the whole excited trace. Step: discard atypical slices. |
| conjugate-projection-decay.md | STR | Needs true tensor factors and a uniform angle between conjugate fixed spaces; the angle closes as holonomies approach the centre. |
| coupled-purity.md | EQ | Doubling bootstrap for two axes from two seed purities; the 4D form is already proved, and the seeds are the crux. |
| covariant-step.md | IRR | Lower bound on long correlations of a coloured trial vector; wrong direction for an excited-trace bound. |
| cycle-deficit.md | IRR | Spectral bound for graphs of large girth; hypercubic lattices have four-cycles at every spacing. |
| dyck-reveal.md | IRR | Mixing time of random transpositions on Dyck paths. |
| enclosing-parity.md | STR | Needs planarity, self-duality and criticality; the resulting influence decays only polynomially. |
| exceptional-walk.md | EQ | Signed drift runs only through exceptional rows; ordinary rows must nearly coincide, which is purity on the good slices. |

## 2. SURV and AUX

**SURV: none.** No tool of this batch comes with an input about SU(2) that is plausible, unproved and weaker than the seed. The closest is bridge-variance.md, coded EQ; see
combination 1. All six AUX tools are group-blind: they would work for U(1) too, so none of them can be the step where SU(2) enters.

### AUX 1. compressed-trace.md (the most useful of the batch)

- *Statement (CHECKED: I re-derived both forms).* A >= 0 trace class, P an orthogonal projection, lambda_2(PAP) <= q ||A||, q < r < 1, delta = 1 - q/r, B = (Tr A)^2 / Tr A^2,
  p = Tr((1-P) A^m) / Tr A^m. If r^(m-1) (B-1) <= eps and p <= delta eps/(1+eps), then Tr A^m / ||A||^m - 1 <= eps.
- *Action.* Take A = T^t, D = mt, P = multiplication by 1_U, with U a set of gauge-invariant slice configurations. Then a gap is needed only between typical slices. Atypical slices cost their probability in the
  periodic D-law and nothing else. Since lambda_2(PAP) <= lambda_2(A), the input is weaker than the same gap for T^t itself. *Step: discard rough or large-field slices without bounding the spectrum on them.*
- *Exact need.* Along the sequence beta -> infinity, with D = D(beta) <= C exp((3 pi^2/11) beta), for each of the four shapes (i = 0,1,2,3 spatial sides doubled, transfer operator T_i): constants m, b, q < r < 1 that do not depend on beta, and sets
  U_i(beta), with lambda_2(1_U T_i^t 1_U) <= q lambda_0(T_i)^t, (Tr T_i^t)^2 / Tr T_i^(2t) <= b, 3000 r^(m-1) (b-1) <= 1, and P_per(slice not in U_i) <= (1-q/r)/3001. This gives Phi(D) <= 1/100.
- *Where SU(2) enters.* Only in the compressed gap. The tool gives no reason for it. For weak U(1) the torons and the long photons live on typical slices, so the compressed gap fails there.
- *Quickest kill.* The budget. Once t is shorter than the inverse deconfinement temperature, log b grows like (side/t)^3, so only m = 2 or 3 is realistic, on boxes a little larger than the minimal ones (GUIDE).
  The "contact" variant in the file is dead for this purpose: by its own packing test it needs at least 14,345 slabs when b = 2, and still more than 300 when b = 1.01.
- *Limit of its value.* If one is willing to cut every slice, an identity does the same job: Tr((1_U T^s 1_U)^n) = Z(ns) P_per(no bad slice at the n times). So the tool is a convenience and not a necessity.
- *Record check.* The removal of rare slices is already on file: record row 1149, library/gap-solve4-astra62.md (34), is this identity for two slices, and row 1683, library/gap-purity-afield-astra62.md (16)-(18), bounds the discarded slices at weak coupling for lattice-scale events.
  What the tool adds is only the weaker spectral input: a gap of the compressed operator is enough.

### AUX 2. paired-gaussian.md

- *Statement (CHECKED).* Let A_D and A_2D be periodizations of one D-periodic kernel of range r (in blocks), with p coordinates per block and spectra in [a,b], a > 0. Put h = ceil(D/r), k = sqrt(b/a), q = (k-1)/(k+1).
  Then |16 log Z_D - log Z_2D| <= 32 p D^4 q^h / (h (1-q)). Reason: traces of polynomials of degree below h see no winding path, so they cancel exactly.
- *Action.* In a Balaban-type representation the Gaussian normalizers of all steps with block size l_j far below D drop out of Phi, with a summable error. *Step: uniformity in the cutoff of the ultraviolet part of Phi.*
- *Exact need.* For every renormalization step j the constrained fluctuation Hessian at the flat background, on the D-torus and on the 2D-torus, comes from one finite-range kernel on the cover, with spectrum in [a,b] uniformly in j and beta, and the
  coarea factors are extensive.
- *Where SU(2) enters.* Nowhere. It is bookkeeping.
- *Quickest kill.* A nonlocal gauge-fixing projection. Two limits: with the note's constants D must be at least about 625 blocks, so the last four or five steps (L = 5) are not covered; and the two tori are paired only at a repeated background,
  while the coarse fields on them are integrated independently.

### AUX 3. transported-means.md

- *Statement (CHECKED: all four inequalities).* On a cube of side l in d dimensions with arbitrary isometric transports, covariant gradient energy E and C_l = 2 d (l-1) floor(l^2/4) / l: sum |u_x|^2 - sum |mu_z|^2 <= C_l E, where mu_z is the
  mean of u transported to z. For a prescribed averaging row r let gamma be the mean over roots z of s_min(B_z)^2. Then sum |u_x|^2 <= 4 C_l E / gamma on ker r.
- *Action.* No smallness of the curvature is used. *Step: coercivity of the covariant Laplacian on the kernel of the averaging map, for rough backgrounds.*
- *Exact need.* gamma >= gamma_0 > 0 for the hierarchical row actually used, on every block that carries no large-field label, uniformly in the scale and in beta.
- *Where SU(2) enters.* Nowhere: the bound holds for charged fields in U(1) too. It also covers only -D_A^2. The spin term 2[F, . ] of the gluon Hessian can still be negative, and it is of order one on the stretch.
- *Quickest kill.* A block with one concentrated curvature sheet on which gamma tends to 0.

### AUX 4. block-green-holes.md

- *Statement (CHECKED by hand from the tool file: coercivity, exponential weight, zero set. I did not open the Lean source; the file says its statements were inspected but the project was not built).* For H = M^2(-Laplacian) + nu + aP, with P the projection
  on block constants, nu >= 0 and 1/2 <= a <= 2: if Hw = F wherever w is not 0 and F lives in one block y', then M ||grad w||_y + ||w||_y <= (13L/c) exp(delta d) exp(-delta s) ||F||_y' at block distance s, with c = min(1/d,1/2) and delta = c/(32d).
  The zero set of w is arbitrary. My hand version gives 2/c in place of 13L/c, so the constant depends on d only.
- *Action.* *Step: fluctuation propagators next to large-field regions of any shape.* It pairs well with AUX 3, which would supply the covariant version.
- *Exact need.* The same bound for the gluon Hessian at a background with M^2 |F| <= kappa_0 outside the hole, with kappa_0 and all constants uniform in M, in the hole and in beta.
- *Where SU(2) enters.* Nowhere. At order-one coupling typical blocks violate M^2 |F| <= kappa_0, so this does not enter the stretch.
- *Quickest kill.* A nonflat block with a negative direction that is orthogonal to the block means.

### AUX 5. soft-projections.md

- *Statement (CHECKED).* For contractions V_j, projections P_j and a unit vector u let F(z) = V_d (1-P_d+zP_d) ... V_1 (1-P_1+zP_1) V_0 u. Then |F(1)-F(0)| <= (1 + log(d)/2) max_t (1-|F(t)|^2)^(1/2).
- *Action.* With V_j = (T/lambda_0)^s and u the vacuum, 1-|F(t)|^2 is at most the vacuum probability of a bad slice among the 2d reflected ones. *Step: insert good-set projections at all times, at a cost of about log d times the root of the
  total bad probability, in place of d times the root of the one-slice probability.*
- *Exact need.* The vacuum probability that any of the 2d slices is bad is at most eta/(1+log d)^2, uniformly in beta.
- *Where SU(2) enters.* Nowhere. It controls the vacuum vector only and says nothing about excited states; for traces use AUX 1.
- *Quickest kill.* Bad events defined at lattice scale: their total probability tends to one.

### AUX 6. two-time-cone.md

- *Statement (CHECKED).* If a reflected correlation has a positive spectral representation in axis time and a finite complex one in diagonal time, its measure is supported on E >= |p_x|.
- *Action.* *Step: the spectrum condition for a continuum limit of which only lattice symmetry is known.* The Wilson action is reflection positive in diagonal planes as well: a plaquette cut along its diagonal is Re tr(W theta(W)^*) (ARGUED, two lines).
- *Exact need.* Both positivities pass to the limit, for a dense family of localized gauge-invariant observables. One gets E >= |p_i| for each axis, not E >= |p|.
- *Where SU(2) enters.* Nowhere; a photon satisfies it. The November construction already contains the cone, so this matters only for other limits.
- *Quickest kill.* No dense family of slab observables with the diagonal representation.
- *Record check.* Already on file in a sharper lattice form: diagonal reflection positivity and |sin(p/2)| <= sinh(E/2) at every beta (MA53 (2), re-checked in library/check-astra-thread-r63-opus.md, table item 4). So this tool adds nothing beyond a continuum wording.

*Record check for the other four AUX tools and for bridge-variance.md.* Fixed-phrase search of record/FINISH.md and record/library only. I found no earlier statement of paired-gaussian, transported-means, block-green-holes, soft-projections or the bridge-variance criterion; related work exists on charts
over good regions with holes (row 842) and on the law of the middle slice given the opposite slice (library/gap-wmix-solve-neon-check-opus.md). A phrase search can miss things, so this is not a novelty claim.

## 3. Combinations

### Combination 1. bridge-variance.md + commutator-law.md (link: bridge-swaps.md, not in my batch). Verdict: EQ, but the sharpest form of the non-abelian idea here

- *Statement.* X, Y, Z are three consecutive states of a reversible chain K, 0 <= K <= 1. If E Var(f(Y)|X,Z) >= c (1/2) E|f(X)-f(Z)|^2 for all f, with c > 1/2, then ||K||^2 <= (1-c)/c off the constants. For a walk with independent central increments, swapping
  two increments gives c >= 1/2 for free, and the commutator gives the excess.
- *Why it is attractive (CHECKED).* No trace, no multiplicity, no volume factor. For a free field of mass m the best constant is exactly c = 1/(1+exp(-2 m tau)), so nothing is lost, and a free photon sits exactly at 1/2 at every time step tau. Every gapless theory,
  Banks-Zaks included, has c <= 1/2.
- *Exact need.* There are tau, eps > 0 in physical units such that along a sequence beta -> infinity, for all spatial tori above a fixed physical size and all gauge-invariant f in L^2 of the ground-state slice measure, the inequality holds with c = 1/2 + eps for
  slices at times 0, tau, 2 tau.
- *SU(2) mechanism.* Colour rotations of consecutive slabs do not commute, and at g(tau) of order one the commutator is of order one.
- *Why it stops.* (i) The need is stronger than the gap: the library has a fast positive chain that violates it, and for tau -> 0 it becomes the integrated Gamma_2 criterion, which is the gap (ARGUED). (ii) The free 1/2 rests on independent central increments, which
  the magnetic term destroys. (iii) Broad increments alone prove nothing: a strongly coupled conformal theory has them and is gapless. What is missing is their independence, and that is decay of correlations.
- *Quickest kill for any future swap argument (ARGUED).* At weak coupling the commutator gain is of order g(tau)^2, but in infinite volume the true excess is at most about m tau, of order exp(-1/(2 b_0 g(tau)^2)). So a proof that gives a power of g(tau) for all f proves
  too much and is wrong. A slow mode with wavelength far above tau does not feel the swap.

### Combination 2. compressed-trace.md + the chessboard estimate (known: reflection positivity). Verdict: AUX, more than either alone, but partly on file

- *Statement (ARGUED, not a full proof).* Fix physical lengths l < D. Let E_p be the event "the smoothed gauge-invariant energy of an l-block of the slice exceeds p" and U_p the set of slices without such a block. Chessboard and repeated doubling give
  P_per(slice not in U_p) <= (D/l)^3 [e^C P_2l(E_p in all reflected blocks)]^(1/16), if Z(D) >= (e^(-C) Z(2l))^((D/2l)^4). This is for the cube, with D/2l a power of two; shape i has 2^i times as many blocks in the slice, hence a factor 2^i, and needs the same
  lower bound per volume for Z_i.
- *Action.* C and the tail in the small box 2l are weak-coupling data, or follow from the existing continuum limit on tori. So the rarity hypothesis of compressed-trace can be met with one threshold p for all large beta, also when the coupling at scale D is of order one. The large-field
  problem is then not part of the crux; a gap between typical slices, each with a fixed number (D/l)^3 of blocks, is.
- *Exact need.* (a) P_2l(E_p in all reflected blocks) -> 0 as p -> infinity, uniformly in beta; (b) the lower bound on Z(D) with C independent of beta; (c) lambda_2(1_U T^t 1_U) <= q lambda_0^t uniformly in beta. Here (a) and (b) look provable, and (c) is the crux on typical slices.
- *Where SU(2) enters.* Only in (c), and no mechanism is offered.
- *Quickest kill.* (a) fails if the slice observable is not tight at sharp time when the cutoff is removed. First test: the free field with three-dimensional smoothing, where it is tight.
- *Record check.* The conclusion "rare slices are not the obstruction, typical ones are" is NOT new. Row 1149 (34) and row 1683 (16)-(18) have it at weak coupling, and library/gap-kernel-solve-fable.md, Proposition 3.1, writes the seed exactly as a mean over two independent typical slices.
  At most two things are added here: one threshold at a fixed physical size l that also works when the coupling at scale D is of order one, and the compressed gap as the only remaining input. The hand-made chessboard constants for single plaquettes at beta = 2.5 fail
  (library/gap-crux-skeleton-max.md, stage 2); the version above avoids them by normalizing with the box 2l, at the price of the unproved inputs (a) and (b).

I found no third combination. Two that I tried on paper and dropped: commuting-twist-square.md with translations as the group is trivial (for an abelian group it says m <= m^2 for multiplicities), and feeding it with shifted-cover.md needs shifts below L/6 and brings in boxes with a side
of L/12 or less, where the free energy is large.

## 4. What was conspicuously missing

Nothing in this batch makes non-commutativity act on **neutral** observables. The tools that use it (commutator-law, commuting-twist-square, conjugate-projection-decay) damp coloured or charged objects, and colour also decoheres in a gapless Banks-Zaks theory. Also absent: an inverse theorem
for a positivity inequality ("if the defect hardly drops from D to 2D, or if c stays near 1/2, then the theory is close to a free abelian one at that scale, with an explicit constant"), which is the kind of statement that turns a plateau into something SU(2) data could contradict; any comparison
inequality between two non-abelian models; and a certificate for an integral over 10^4 to 10^5 group variables at less than exponential cost. About a fifth of the batch restates purity in information or spectral language, usually with worse constants (score-cap, separator-overlap, prefix-hellinger,
shuffle-information, thermal-insertions), and more than a quarter comes from number theory, cryptography or combinatorics and needs exact algebra or independent coordinates.
