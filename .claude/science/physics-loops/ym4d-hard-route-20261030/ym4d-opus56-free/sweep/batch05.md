> Row 2601. Author: Claude Opus 5.6 (max), subagent notes of a run that the safeguard stopped. NOT CHECKED.

# Batch 05: 84 tools (63 "multiscale", 21 "comparison") against the crux

Files are `_tools/tools/<name>`, in the order of `sweep_notes/batches/batch05.txt`. All 84 were read in full, and the statement sections were read a second time before the codes were fixed. No numerical calculation was made. Derivations marked "mine" were done by hand and nobody has checked them. Overlap with the record was checked by text search only.

Notation: D = box side in lattice units, a = lattice spacing, tau = a fixed physical time. "Photon" stands for weakly coupled U(1).

**Counts:** IRR 26, STR 13, EQ 10, CUT 10, U1 9, SC 9, AUX 5, COST 2, SURV 0. Total 84.

**Result.** No tool of this batch crosses the stretch of order-one coupling. Two items deserve a second look. `capped-spectral-count.md` relaxes the estimate at which the record's own projector route stopped (row 2300), but it still ends in a finite computation that is far too large. `bridge-swaps.md` is the only estimate here with a term that vanishes for U(1), but its input is stronger than a gap, so it is coded EQ.

## 1. Table

| file | code | reason |
|---|---|---|
| adaptive-fibers.md | IRR | Builds one witness giving a lower bound on a pairing (mu/2 minus summed split errors); decay of correlations needs an upper bound. |
| angular-transfer.md | IRR | Deletes one lacunary cosine product after averaging over an independent slope; Wilson theory has neither a free dilation parameter nor lacunary frequencies. |
| antichain-expansion.md | IRR | Bookkeeping for nested polynomial substitution on disjoint subtrees; controls degree, not coefficient sums; neighbouring blocks share faces, so the tree hypothesis fails. |
| batched-halving.md | STR | Needs each face to occupy one interval of indices, with bounded rank; polymers reappear after blocking, and the loss is a power of rank. |
| boundary-resummation.md | AUX | Step: vacuum factors on two tori, (ET8) in gap-univk-opus.md. Turns exponentially close interior log terms into equal ones; the closeness is input. |
| branch-buffer.md | U1 | Pigeonhole: one of k filtration steps costs at most 1/k. True for every law, photons included; the stretch offers only about three doublings. |
| buffered-taylor.md | STR | Needs holomorphy on a disc of log-scales and errors exponentially small in depth; asymptotic freedom gives powers of 1/log instead. |
| chain-norm.md | SC | Contractive norm for irrelevant terms through exact minimizer chains; the curvature square is marginal in 4D, so it works only at small coupling. |
| common-links.md | STR | Dichotomy for two deletion-closed families with positive activities; SU(2) has no positive dual gas, and closed surfaces are not deletion-closed. |
| coupled-border-descent.md | IRR | Descent on integer triples with a determinant invariant; needs three synchronized exact orbits, and a blocking flow supplies nothing comparable. |
| crossed-averaging.md | IRR | Near-diagonal estimate for two rotated phase grids; for a translation-invariant winding label V_Q equals Q and the gain vanishes. |
| cube-merger.md | EQ | Propagates information density from one thermal cube if later increments stay below K(s/t)^(3-gamma); small K at one scale is the seed. |
| delayed-branch.md | U1 | Splitting one level later costs on average s^2/L over L depths, for any martingales; no group input, and only about three doublings. |
| descending-precision.md | CUT | Widths stay quasipolynomial in the number of refinements, so they degenerate with log(1/a); feedback through the marginal coupling breaks the hierarchy. |
| descending-widths.md | CUT | Same triangular recursion: log-widths polynomial in the number of rounds, never uniformly bounded; feedback at the same level is forbidden. |
| determinant-tour.md | SC | Tour bound for mixed log determinants needs M >= c and an exponentially decaying inverse: the constrained fluctuation Hessian near flat fields only. |
| double-normal-form.md | IRR | Removes non-equivariant terms of a near-identity rotation; needs nonzero rotation frequency, while the marginal direction of the flow has frequency zero. |
| doubling-clock.md | U1 | Lower bound on each energy doubling time; a coupling that never runs satisfies it. The crux needs an upper bound on that time. |
| dyadic-slack.md | CUT | One-sided cube averages give an error t^(2/3) per site; times D^4 sites this needs t of order D^-6. |
| endpoint-certificate.md | EQ | Needs a cutoff-uniform improvement law x -> x - c x^2 for the defect, that is, a flow without plateau at order-one coupling. |
| endpoint-errors.md | SC | Treats blocking as min-plus convolution with bounded errors; integrating links is a log-integral, close to a minimum only as beta tends to infinity. |
| entropy-price.md | IRR | Optimizes auxiliary product laws (observation masks) so that conditioning pays for its information; the Wilson law cannot be optimized, and no decay results. |
| envelope-gap.md | IRR | Uses the gap between a Hamilton-Jacobi potential and its convex envelope; log Z is convex in beta, so that gap vanishes. |
| excursion-budget.md | EQ | Needs a lower moment contracting by rho < 1 at every step; a conserved sector forces rho = 1, and rho < 1 is decay. |
| favorable-windows.md | EQ | Needs positive upper density of shells with influence ratios bounded away from one, uniformly as a -> 0: decay on a fraction of shells. |
| finite-whitening.md | SC | Finite-range inverse square root needs hopping norm q < 1, a uniformly massive Gaussian; without block constraints q tends to one. |
| fourier-truncation.md | COST | Tensor blocking keeping one Fourier mode; for nonabelian spins it commutes with blocking only approximately, without error bound; 4D tensors are enormous. |
| frobenius-rounding.md | IRR | Contact orders at residue points via Frobenius powers over F_p; a compact continuous group has no counterpart. |
| grid-concentration.md | IRR | Bounds vertex mass by face-scaled local mass times total edge length; counts costly separators, supplies no correlation estimate. |
| guard-loss.md | U1 | Removes directions where I - T*T is at least delta, at cost V/(k delta), for any Markov chain; slow photon modes are what survives. |
| heavy-shell.md | STR | Interchanges heavy-mass and continuum limits for a penalised auxiliary field; pure Wilson theory has none, and the dropped constant may contain Phi. |
| influence-offset.md | STR | Needs nonnegative influence with coupling integral at most C/L (monotone pins); dPhi/dbeta has no known sign; almost-every-coupling statements also fit U(1). |
| localized-correction.md | SC | Tunes finitely many data to cancel unstable modes of one fixed linear map; a uniform splitting is known only near zero coupling. |
| log-corner.md | IRR | Locates a double root of an explicit logarithmic curvature expansion; no such expansion of the defect with controlled remainder exists. |
| log-scale-tortuosity.md | STR | Scale-invariant influence implies exponential decay, through planar disagreement paths and monotonicity (2D random-field Ising); 4D SU(2) has neither planarity nor FKG. |
| log-smoothing.md | SC | Barriers n^p(1 +- (log n)^-delta) absorb errors of a nearly marginal recursion already established; bookkeeping for the weak-coupling end. |
| logdet-sharing.md | CUT | Trace budget q times D, with D the rank of local response spaces; that rank grows with the cutoff, and no mixing follows. |
| mask-core.md | SC | Leaf pruning needs link noise of Haar density at least 1-p with 5p < 1, as at strong coupling; elementary squares still survive. |
| missing-annulus.md | STR | Needs independent Gaussian inputs; Wilson links are dependent, and an empty-annulus projection bound uniform in the exterior would itself be the missing decay. |
| moving-endpoint.md | IRR | Compares two explicit maxima in a singular perturbation expansion through an omitted endpoint integral; no such expansion exists at order-one coupling. |
| moving-norm.md | EQ | Telescopes norms along a product; the contraction e^(-gamma) per step in matched metrics is the gap itself. |
| nested-recovery.md | U1 | Nested recovery optima give a depth-independent constant C1+C2; photons also have a bounded defect, and 1/100 is not reached. |
| overlap-drift.md | EQ | Bounds the loss of affinity (purity) if the discrepancy shrinks by a factor 1-d per reveal; that drift is the missing decay. |
| pair-mass-endpoint.md | IRR | Strong L^p endpoint from L2 and sup shell bounds with opposite powers; no such pair of bounds exists for a seam kernel. |
| parallel-shell.md | IRR | Shell counts by comparison with a norm ball, as in first-passage percolation; a massless direction has no norm to compare with. |
| radius-budget.md | AUX | Step: cutoff-uniform analyticity radius of the small-box action. Charges derivatives to differences of consecutive running couplings, which telescope; ultraviolet only. |
| rare-mixture.md | IRR | Halves the entropy charge when rare block replacements are mixed into a law; improves variational free energies, but the per-block cost stays extensive. |
| resolvent-reveals.md | CUT | Square-sum of visible reveals costs log D, with D the domination constant of the conditional states; log D grows like boundary area. |
| resonant-chains.md | IRR | Shortens small-divisor chains by discarding few frequencies; the Wilson family has no frequency parameter to discard. |
| shared-fibre-energy.md | IRR | Compares near and global norms of particles moved by one blank, at cost N k^(2/d); link fields carry no such labels. |
| shared-variance.md | U1 | Half-block discrepancies on a dyadic tree sum to one variance: a pigeonhole over scales valid for every array, hence for photons. |
| shrinking-atom.md | STR | Certifies all iterations of an exact scalar recursion with independent inputs (hierarchical lattice); Wilson blocking is not of this form. |
| sibling-variance.md | STR | Variance formula when sibling cells split independently given the parent; plaquettes couple different parents, and the result is surface order. |
| signed-doubling.md | U1 | Forbids finite-time escape of an energy; a frozen coupling passes trivially, while the crux needs growth within a factor ten in length. |
| signed-relays.md | CUT | Exact telescoping with matched intermediate laws; gives neither sign nor estimate, and every per-site mismatch is multiplied by D^4. |
| slab-record.md | EQ | Codes a slab in P^3 (log P)^(9+eps) bits with controlled error; decay then needs conditional information loss across a collar at each level. |
| smooth-bands.md | STR | Reconstructs short-distance products from real expansions; needs a mesh-independent holomorphic product domain, never reaches order-one scales. |
| strip-shells.md | IRR | Log-free summation of Fourier extension estimates along a curved strip; needs two mixed norms with opposite shell powers. |
| subtree-measure.md | IRR | One probability measure controls all subtree projections of f; the disjoint square bound it needs comes from independent variables along paths. |
| szlenk-selection.md | IRR | Ordinal-rank selection of low-overlap measures on a tree's path space; gives no finite rate, and the rank has no Wilson counterpart. |
| two-shell-return.md | EQ | Carries a given positive limiting decay rate back to the lattice, for increasing Ising observables; the rate itself is the input. |
| variance-clock.md | U1 | Reveals one link's radial variable with deterministic variances, uniformly in beta; a one-link statement that holds for U(1) too, with another constant (mine). |
| weak-measurement-increment.md | U1 | Turns persistent variance of a block observable into a better trial state; excludes macroscopic order only, and a photon phase has none. |
| adversarial-average.md | IRR | Minimax: mean bounds under every measure give one contraction nearly fixing finitely many vectors; it cannot create a strict gap. |
| affinity-compression.md | EQ | Shows noisy-row affinity tends to one iff a diagonal norm does; both are purity, and a quarter-period trace bound is assumed. |
| allocation-gap.md | IRR | Dual gap of an entropic martingale transport equals a divergence from the optimizer; the optimizer for a blocked Wilson law is unknown. |
| arc-contact.md | IRR | Excludes contact of planar overlap integrals with quasiconcave functions; a radial Gaussian inequality, blind to the interacting gauge field. |
| arcsine-moments.md | COST | Recovery from a patch is only logarithmically stable; its Taylor step truncates boundary modes at degree beta + log N, leaving an exponential matrix. |
| asymptotic-euler.md | CUT | Equality only up to o(s_n); with s_n = D^4 this discards the order-one defect. |
| averaged-perturbation.md | CUT | Mean change bounded by 2(sum sqrt p_i)^2; with about 1/a layers the support probabilities must be of order a^2. |
| barrier-normalization.md | IRR | Removes an opaque-barrier scale between a resonance width and a late-time tail in 1D scattering, where the continuum starts at zero. |
| bernstein-cuts.md | STR | Needs permutation-invariant states with entropy concave in slot number; traces of transfer powers are log-convex in time, the opposite curvature. |
| bilinear-window.md | IRR | Turns a signed explicit formula with conjugate-paired atoms into a finite matrix; the transfer trace already has positive real weights. |
| binary-sphere.md | CUT | Reduces squared density error on S^3 to one binary question; degree n ~ log side costs n^3, and the prediction estimate stays open. |
| blurred-shift.md | IRR | Simulates a shift by two of a binomial sum from one noisy sign; gives no contraction at weak coupling. |
| branch-errors.md | CUT | Adds orthogonal branch errors by the worst path cost; merging histories to obtain Z destroys orthogonality and restores a volume factor. |
| bridge-swaps.md | EQ | Commutator term J vanishes for U(1); but the input 2D_+ + 2D_- + J >= (8+16 eps)B on all slice functions exceeds the gap. |
| burst-linearization.md | SC | Linearises rare independent bursts (a s <= 1/2, factorised null law); at order-one coupling excursions are neither rare nor independent. |
| capped-spectral-count.md | AUX | Step: bound light levels in one box by those of one coarse operator (Theorem FL). Needs uniform capture by smeared variables; coarse count uncomputed. |
| chaos-square.md | SC | Lower-bounds tails of one pure Gaussian chaos; upper tails are needed, mixed degrees fail, and a Gaussian reference means small coupling. |
| child-posterior.md | AUX | Step: signed merger I_2s - 8 I_s. Reflection positivity supplies the mixture hypothesis; bounds it by next-letter prediction errors, themselves unproved. |
| circle-redraw.md | AUX | Step: one-link heat-bath comparison, uniform in beta and exterior. Loses a factor at least 3 and says nothing about physical time. |
| cluster-covariance.md | STR | Covariance comparison for increasing functions of independent percolation clusters (Harris inequality); the Wilson law has no such order. |
| coarse-fourier.md | STR | Character sums on (Z/q)^n for a linear graph; for SU(2), absolute sums over representations grow with boundary area. |

## 2. SURV and AUX

### SURV: none

Every tool that looks close fails for one of three reasons. It needs a decay or a contraction at order-one coupling as input (code EQ). Or it holds word for word for photons (code U1). Or it needs monotonicity, planarity or independent inputs (code STR).

### AUX, most useful first

**AUX-1. `capped-spectral-count.md`. Step: bound the light levels in one box by those of one explicit coarse operator, for Theorem FL (`drafts/run-e.md`, 4.3).**

- *Statement.* Let H >= 0, let S be the span of its eigenvectors with eigenvalue at most lambda, and let J be linear on S with ||Jf||^2 >= A0 ||f||^2, A0 > 0. Suppose every f in S has approximants g_i with sum_i <g_i, A_i g_i> <= b ||f||^2 and sum_i M_i ||Jf - g_i||^2 <= c ||f||^2. Then N_H(lambda) <= N_{sum_i min(A_i, M_i)}((sqrt b + sqrt c)^2 / A0), counted with multiplicity. (The file states it for finite-dimensional spaces.)
- *Action.* Take H = -(1/a) log(T/||T||) on a box of fixed physical side rho, and J = conditional expectation, in the vacuum measure of a time slice, on flowed coarse holonomies on a grid of fixed physical spacing l. The count for every cutoff is then bounded by the count for one coarse operator. Theorem FL accepts any fixed number m of light levels.
- *What the record already has.* `record/library/cmtek-slow-levels.md` (row 2300, Theorem A, confirmed in `cmtek-checkslowlevels-astra62.md`) bounds the number of levels with energy at most E/rho by e^E (exp[Phi/8] - 1). With the anchor S14 of `cmtev-skeleton-r1.md` the count is therefore bounded at fixed physical size. The same note tries a projector on coarse variables and stops at its estimate (E1): every fluctuation with zero conditional mean given the coarse variables must lose all but a fraction 1/(2e) of its squared norm across half the box.
- *What the tool adds.* Its capture bound is the same kind of estimate with a relaxed constant: any A0 > 0, and only on the low spectral subspace. (Mine: if (E1) holds with constant a_1 for the norm, then A0 >= 1 - a_1^2/u^2 on the states that keep a fraction u > a_1 of their norm across half the box.) The electric and the magnetic energy may use different approximants.
- *Exact input.* There are rho, l < rho, lambda and constants A0 > 0, b, c such that, for all sufficiently small a and for EVERY gauge-invariant f in the spectral subspace of H below lambda, superpositions included, the bounds above hold, with a coarse electric term that carries the running coupling at scale l and not the bare one. In addition the coarse operator has at most m levels below (sqrt b + sqrt c)^2 / A0, and lambda rho is so large that the levels above lambda give e_{m+1}(w) <= eta_m. (This tail follows from the half-time sums in row 2300. Their bound is large, so lambda rho must be large too.)
- *SU(2) property.* None in the comparison itself. Everything specific sits in the coarse count at order-one coupling. For photons the count condition fails at every size (run-e, 4.3).
- *Quickest kill.* The least eigenvalue of the Gram matrix <J f_i, J f_j> of the projected low states. If it tends to 0 with a, the tool is dead for that J. Already rejected: straight unsmeared lines (library file and row 2300), contractible loops alone, which miss the charged sectors (proved in row 2300), and abelian data (argued there). Flowed non-abelian holonomies that include the winding lines are untested.
- *Verdict.* The crossing itself is COST. With rho/l >= 10 the coarse operator has at least 3*10^3 link variables, and the constants proved in the record start at far weaker coupling, hence at a far finer grid. More levels do not shrink the box (run-e, 6.19).

**AUX-2. `boundary-resummation.md`. Step: the vacuum factors on two fixed tori, hypothesis (ET8)/(VAC-ID) in `gap-univk-opus.md`, Step 5b.**

- *Statement.* Let the local terms T_{j,X} at box size j obey ||T_{j,X}|| <= B e^{-k' n_X}, with n_X the size of X. For labels away from the seam let ||T_{j,X} - T_{h,X}|| <= A e^{-lambda t_j(X) - k' n_X}, with t_j(X) the distance to the seam and lambda >= k' >= k + log 2. Each such label must also have an enlargement Z that reaches the seam, with at most 2^{n_Z} labels sent to the same Z. Then there are local replacements, literally identical in all boxes away from the seam, with exactly the same sum in each box and size at most (B + A e^{k'} + 2B e^{k' t0}) e^{-k n_Z}.
- *Action.* (ET8) asks that rooted vacuum terms on the tori T_l and T_{Ll} be equal wherever they do not wrap. The tool weakens "equal" to "equal up to an error exponentially small in the distance to the seam". What remains in L^4 log Z(T_l) - log Z(T_{Ll}) are wrapping terms, about N_j^4 e^{-c N_j} at step j with N_j blocks per period.
- *Exact input.* There are g0, B, A and lambda > k' > 0 such that for every cutoff index K, every step j with running coupling at most g0, both tori, the same coarse input and the unnormalised measure: the logarithm of the one-step integral is a sum of local terms with the two bounds above.
- *SU(2) property.* None beyond asymptotic freedom, so Banks-Zaks and U(1) pass. It acts only in the ultraviolet.
- *Quickest kill.* Take a flat holonomy as coarse input. If a deep interior coefficient depends on the holonomy or on the period through an inverse power, the exponential comparison is false.
- *Limit.* For a single comparison of two numbers the triangle inequality does the same job. The tool is needed only because the next step takes literal equality as its hypothesis. In the record this part enters the gap only through Theorem T (S1d of `cmtev-skeleton-r1.md`), together with that theorem's infrared hypothesis (A2), which is the crux.

**AUX-3. `radius-budget.md`. Step: an analyticity radius of the small-box effective action that does not shrink with the number of steps (it would feed hypothesis (A1) of Theorem T, the ultraviolet rate).**

- *Statement.* If z(r) = sum z_k r^k with z_k >= 0, then z(r) + C a_j z'(r) <= z(r + C a_j). A step that costs one derivative with coefficient a_j therefore costs only the radius C a_j, and the total loss is C sum_j a_j.
- *Action.* It iterates a one-step bound for the remainder of the blocked action through all steps from the cutoff to the small physical box.
- *Exact input.* For every cutoff K and every step with g_j <= g0, after extraction of the vacuum energy and tr F^2: R_j(r) <= (1 + C a_j) R_{j+1}(r) + C a_j R'_{j+1}(r) + e_j, where a_j is the DIFFERENCE of consecutive g^2, sum e_j is finite, and C does not depend on K. With a_j proportional to g_j^2 ~ 1/j the sum diverges and every fixed radius is used up.
- *SU(2) property.* None. For weakly coupled U(1) the differences are negligible, and for Banks-Zaks they telescope.
- *Quickest kill.* The one-loop coefficient of the derivative term after the change of norm. If it is proportional to g_j^2, the tool is dead.

**AUX-4. `child-posterior.md`. Step: the signed merger E_s = I_{2s} - 8 I_s, where I_s is the mutual information of two time slices restricted to a cube of side s.**

- *Statement.* Let (X,Y) have common marginal mu and split into children whose pair laws are mixtures of p x p. Then I(X;Y) - sum_i I(X_i;Y_i) = E_y D(P_{X|y} || R_y) - E_mu log Z with E_mu log Z >= 0, where R_y is the prior times the product of the children's evidence. The positive part is at most a sum of squared next-letter prediction errors.
- *Action.* Reflection positivity supplies the mixture hypothesis exactly. The tool then replaces a difference of three boundary entropies by a sum of nonnegative local errors.
- *Exact input.* For a physical time t, constants K and gamma > 0, uniformly in a: the prediction errors for the eight children of a cube of side s sum to at most K (s/t)^{3-gamma} for all dyadic s >= t up to about t^4 (t in lattice units).
- *SU(2) property.* None. With K = O(1) radiation is expected to pass by scale invariance (`openai-dec-methods-astra63-check.md`), and the same argument covers Banks-Zaks (mine).
- *Quickest kill.* The pair density 1 + c prod_i x_i y_i over eight fair signs hides all dependence until the last letter, where it costs c^2. If the Wilson slices contain such parity-type dependence at every merger, the bound fails.

**AUX-5. `circle-redraw.md`. Step: comparison of two one-link updates, uniformly in beta, for the heat-bath form in the window-energy criterion (run-e, 2.1 and 2.2).**

- *Statement (status in the library: "claimed").* On S^3 with density proportional to e^{t x_0}, Var f <= 13116 E_a ||(I - P_a) f||^2 for all t >= 0, where P_a redraws x on the great circle in a random direction a. The converse holds with constant 1. No constant below 3 is possible.
- *Action.* It replaces the full heat bath of a link by a one-parameter redraw, for every beta, volume and exterior.
- *Exact input.* None for the comparison. To be useful, the window-energy inequality would have to be proved for circle updates with the lost constant to spare.
- *SU(2) property.* It uses S^3, but it does not separate SU(2) from Banks-Zaks.
- *Limit.* A slow mode of frequency w has heat-bath constant about 2/w^2 (run-e, 2.1), so a lost factor C costs about sqrt C in the side of the box: 1.7 for C = 3, about 115 for C = 13116 (mine). The library file adds the veto that such a comparison is unchanged when the physical transition is made arbitrarily slow.

### Two near misses, not SURV

**`bridge-swaps.md` (EQ). The only estimate of the batch with a term that vanishes for U(1).**

- *Statement.* Let Y be the middle state between X and Z at equal times tau. For any subprobability law on triples (y_0, y_+, y_-) whose three marginals are dominated by the law of Y given X, Z: 16 E Var(f(Y)|X,Z) >= 2D_+ + 2D_- + J. For a central random walk on a compact group this gives A >= B/2 + J/16, where A = E Var(f(Y)|X,Z), B = (1/2) E|f(X)-f(Z)|^2, and J compares f(Xb) with f(Xaba^{-1}). The two arguments differ by a commutator, so J = 0 for abelian groups.
- *Action.* With `bridge-variance.md` (another batch), A >= (1/2 + eps) B for all f at one time tau gives a gap of about 2 eps/tau.
- *Exact input.* At one physical tau there is eps > 0 such that 2D_+ + 2D_- + J >= (8 + 16 eps) B for all gauge-invariant slice functions, all sufficiently small a and all volumes.
- *Why it is not SURV.* First, the input implies the gap and is stronger than it. Second, a swap of the full slice y -> x y^{-1} z changes the magnetic weight. Already for free modes with omega tau >= 1 the swapped point has a shifted mean, so the common mass decays like exp(-c (L/a)^3) (mine). Only swaps of slow, smeared modes could work, and then D_+ and D_- no longer control all of B. Third, Banks-Zaks also has J > 0, with J/B -> 0 at long wavelength, so non-commutativity alone does not decide. If the input is asked in one finite box only, a mode of frequency omega has eps about omega tau/2 (mine), so a photon and a massive theory differ only in the constant.
- *Quickest kill.* Take f = the box average of smeared tr F^2 in a small box and compare, at leading order in the coupling, the gain J/B with the loss from the changed magnetic weight. If the loss is at least as large, the mechanism has the wrong sign where it can be computed.

**`log-scale-tortuosity.md` (STR). The only argument of the batch that excludes a scale-invariant regime at every coupling.** It treats the 2D random-field Ising model: if the influence of the boundary is of scale-invariant size on a logarithmic average, it already decays exponentially. The first half has an analogue here (mine): dPhi/dbeta = 96 D^4 (e_{2D} - e_D), with e = mean of 1 - (1/2) tr U_p, so the energy difference integrated over beta is exactly Phi. The second half uses planar disagreement paths and a monotone coupling, which give every contribution the same sign. SU(2) has no substitute for that.

## 3. Combinations

**C1. `capped-spectral-count.md` + Theorem FL (known fact about torus partition functions).**

- *Statement.* A cutoff-uniform capture estimate plus one coarse count N(lambda') <= m, at lambda' = (sqrt b + sqrt c)^2 / A0, with a small enough tail gives e_{m+1}(w) <= eta_m in one physical box for all small a, hence a gap (Corollary C of run-e, 4.3).
- *What it adds.* Alone, the count says nothing about a gap, and Theorem FL needs its test at every cutoff. Together they leave one finite certificate and a one-sided ultraviolet estimate with constants. The analogous scheme in the record (Theorem T) needs an ultraviolet rate q^K, an infrared hypothesis and a finite certificate.
- *Exact input, SU(2) property.* As in AUX-1.
- *Quickest kill.* The Gram-matrix test of AUX-1, on a smeared board, for the states of one near-degenerate band.
- *Verdict.* COST at the crossing. It needs a rigorous lower bound on the (m+1)-st level of an operator in thousands of SU(2) variables. I know of no method, and the record has none within budget for its analogous certificate (KER).

**C2. `chain-norm.md` + `boundary-resummation.md` (with `radius-budget.md` for the radii).**

- *Statement.* Chain-norm transports irrelevant remainders through exact constrained minimizers with constant one, and a dependence at network distance L costs e^{-gamma L}. That is the exponentially small discrepancy which resummation needs. Resummation then restores literal equality away from the seam, so the induction can go on to the next step.
- *Action.* It aims at the rate form (A1) of Theorem T: an ultraviolet error at most C l^4 q^K, uniformly in the cutoff.
- *Exact input.* For all K and all steps with g_j <= g0: exact composition of two consecutive constrained minimizers in compatible local gauges, complex radii bounded below through all earlier steps, and extraction of the vacuum energy and of tr F^2 with the same counterterms on both tori.
- *SU(2) property.* Asymptotic freedom only. It does not enter the stretch.
- *Quickest kill.* Flat holonomies in the paired one-step integral, or a radius that shrinks by a fixed factor per step.

**C3. `cube-merger.md` + `child-posterior.md` (diagnostic only).**

- *Statement.* If I_{s0} <= K at s0 = t and the signed mergers obey (E_s)_+ <= K (s/t)^{3-gamma}, the information density of two slices is at most (K + K/[8(1 - 2^{-gamma})]) t^{-3}. Child-posterior would supply the mergers.
- *What it adds.* It reduces a statement in infinite volume to one thermal cube plus a spatial estimate that does not ask for a gap.
- *Exact input.* K small at one physical t, uniformly in a, and the merger bound of AUX-4. The step from information density to pressure (run-e, 3.7, row 20) is taken from `record/library/prior/openai-dec-methods-astra63.md`, section 11. I did not verify it. There the scheme is used only to keep the density bounded, not small.
- *SU(2) property.* Only in the smallness of K. With K = O(1) radiation is expected to pass, as in AUX-4. So the hard part is the seed in another form (EQ).
- *Quickest kill.* The first merger at s = t, on the same infinite cylinder, not on a periodic box.

*Tested and dropped:* `influence-offset.md` with the identity for dPhi/dbeta above. It gives bounds for almost every beta only, needs a sign of dPhi/dbeta that is not known, and is compatible with the phase transition of U(1).

## 4. What was missing

The flow tools of this batch either bound the speed of change from above (`doubling-clock`, `signed-doubling`) or find a quiet scale by pigeonhole (`branch-buffer`, `delayed-branch`, `shared-variance`). A conformal plateau has quiet scales too. The crux needs the opposite: an upper bound on how long the flow can stand still. The one argument that excludes a scale-invariant regime (`log-scale-tortuosity`) rests on order and planarity, and nothing in the batch replaces them for a non-abelian gauge theory. Also missing was a comparison between two different models, such as 4D gauge theory with the 2D chiral model, or SU(2) with a subgroup. The "comparison" tools here compare two laws on one space, or (`capped-spectral-count`) a theory with a coarse version of itself.
