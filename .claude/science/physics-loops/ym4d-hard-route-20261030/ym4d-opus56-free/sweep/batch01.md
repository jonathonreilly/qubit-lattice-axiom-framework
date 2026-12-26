> Row 2601. Author: Claude Opus 5.6 (max), subagent notes of a run that the safeguard stopped. NOT CHECKED.

# Batch 01: 94 tools (adjacent-entropy ... overlap-cut) against the crux

Reader: Claude (Opus 5.6), subagent. Date 2026-12-23. All 94 files were read in full. No calculation was run. The few small numbers below were done by hand.
Marks: PROVED = short proof given here or in the file named. ARGUED = argument without full proof. GUIDE = rests on remembered physics or lattice facts. ON FILE = already in ./record.

**Result: SURV 0, AUX 8, EQ 11, U1 11, STR 15, SC 5, CUT 3, COST 0, IRR 41 (sum 94).**
No tool of this batch crosses the stretch. Three combinations are written out in section 3 and none of them survives the kill tests.
C2 is the only item here that tells pure SU(2) from both U(1) and Banks-Zaks. It needs a sign at order-one coupling, I have no proof idea for that sign,
and its useful form is ON FILE already (route CX).

## 1. Table (batch order)

| file | code | reason |
|---|---|---|
| adjacent-entropy.md | STR | Needs a uniform permutation law with free adjacent swaps; Wilson patches are not exchangeable (swaps change boundary plaquettes), and weights i(n-i) grow like n^2. |
| affinity-rank.md | EQ | For the law of two opposite slices the affinity a^2 is exactly the vacuum weight; nearness to a product is the seed itself (on file). |
| agreement-resampling.md | IRR | Bounds agreement of two functions by answer entropy; balanced binary probes (agreement 1/2, entropy log 2) saturate it, so it sees no mixing. |
| annular-mode-separation.md | IRR | Monotone Hankel ratios invert radial Fourier pairs of one Helmholtz field; constants depend on the radii; no interacting transfer operator appears. |
| band-rank.md | IRR | Rank-loss probability of random band matrices over F_2 through triangular pivots; closed Wilson surfaces give no fresh independent pivot per column. |
| binomial-trace-levels.md | STR | Needs one operator family over sizes with common nonnegative binomial level coefficients and T_0=1; changing the transverse box changes the Wilson transfer operator. |
| blaschke-tail.md | IRR | Sharp cost of one-sided Fourier truncation for a degree-one circle phase near a Blaschke factor; scalar harmonic analysis, nothing non-abelian. |
| boundary-normalization.md | IRR | Three-lines argument gives an exponentially small lower bound on separating analytic signals; purity needs an upper bound, and zeros of Z block it. |
| branch-remainder.md | STR | Mixed remainder EX^2 EY^2/4 holds for independent centred branches; separators of a Wilson cylinder are dependent and no product reference is available. |
| budgeted-product.md | CUT | Loss binom(K+m,m)(4C+2)^m grows exponentially with the number m of blocks, and exact agreement of low-cost marginals with a product is assumed. |
| capped-curvature.md | IRR | Optimal cost of forcing y''>=a^2 y under a height cap; a transfer trace is decreasing and convex, without the returning slopes used. |
| capped-majorant.md | IRR | Caps a positive majorant at cost 2/H+2(H+1)/sqrt(r); it regularizes a witness but supplies no small starting objective. |
| centered-correction.md | EQ | Capturing a fraction e^{-eps} of V by centred corrections is the same statement as V<=1-e^{-eps}, the swap form of purity. |
| charlier-centering.md | IRR | Extremal bound for set systems with capped intersections through positive Gram kernels; the only link, positivity of characters, U(1) shares. |
| clipped-oscillation.md | U1 | Uniform Riemann-Lebesgue decay for any absolutely continuous spectral measure, including one reaching zero energy: a massless photon satisfies it. |
| clopen-depth.md | IRR | Needs infinitely many disjoint clopen sets in K; the configuration space SU(2)^links is connected, so depth is zero. |
| closed-flux-domination.md | U1 | Gaussian domination of a closed abelian Villain flux at every coupling; it holds in the photon phase, and SU(2) Bianchi breaks ED=0. |
| color-merger.md | STR | Sharp swap-entropy constant on uniform words with fixed colour counts; needs exchangeable positions, which spatial patches of one Wilson history are not. |
| column-gain.md | IRR | Controls the transverse defect of one chosen vector; diag(1/2,1/2) has zero defect and purity 1/2, so it cannot certify purity. |
| common-trim.md | SC | Needs conditional densities within eps (about N^-3) of a product reference in sup norm; no such smallness exists at order-one coupling. |
| complex-mixture.md | SC | Extends coefficient bounds from positive to complex mixtures at cost (2+sqrt3)^j; needs uniform real bounds on all orders, i.e. a convergent expansion. |
| corner-windows.md | IRR | Factors unwanted translates through small fixed spaces when all shifts move uphill; Wilson moves include both directions, and rank ignores eigenvalue size. |
| coset-boxes.md | STR | Needs the law invariant under independent shifts of every coordinate; a centre flip of one link changes its plaquettes. |
| coset-rank.md | IRR | Rank lower bound from dyadic integrality of minors; Wilson kernels are continuous, so there is no arithmetic floor. |
| curl-trace.md | STR | Monotone resolvent trace by a square needs commuting derivatives and dilations for one-body operators; covariant differences do not commute, lattice versions fail. |
| cutoff-moments.md | IRR | Cancels first moments of a cut local kernel by two coordinate interpolations; treats short-distance cutoff errors, not correlation at physical distance. |
| damped-differences.md | STR | Needs every step block diagonal on one orthogonal decomposition; plaquette multiplication mixes the representation sectors. |
| deferred-rotation.md | IRR | Rounding-error bound for two-row elimination with high and low words; only numerical linear algebra, and no certificate of a limit. |
| derivative-strip.md | IRR | Zero strip 1/(2k-1) for E+E'/(2k) with separated imaginary zeros; no such polynomial represents the Wilson transfer determinant. |
| difference-entropy.md | IRR | Couples two random F_q-linear maps that agree on a subspace; Wilson responses are nonlinear and have no such entropy deficit. |
| digit-interpolation.md | IRR | Correlation of low-degree F_2 polynomials with digit phases, amplified by XOR of disjoint copies; one interacting box has no such copies. |
| dilation-amplification.md | U1 | Amplifies an averaged trace moment by translates with small overlap; with lattice translations it gives power decay that a photon also has. |
| dirichlet-commutator.md | IRR | Weighted summability of Bessel-mode matrix elements for multipliers vanishing doubly at a disk boundary; no such multiplier on the torus. |
| dyadic-crossing.md | IRR | Lower bound on the length of integer tensor networks for crossing equality tensors; truncated transfer kernels have no integral digits. |
| edge-divisibility.md | IRR | Newton-polygon divisibility of leading degrees under a Poisson-bracket bound; character expansions carry no such two-variable degree filtration. |
| endpoint-lobatto.md | AUX | Sharp bound U_j on spectral mass at one from 2j+1 moments. Step: certify the swap defect V<=U_j from finitely many redraw moments. |
| entropy-before-squaring.md | IRR | Redistributes interchangeable prime factors after truncating to typical counts; no interchangeable factors of equal signed amplitude in a character expansion. |
| erased-prediction.md | EQ | Block deficit from single-site predictions costs p^{1-k}; the predictions given a remote row must already be nearly useless, i.e. decay. |
| event-factorization.md | AUX | Passes from event covariances to vector covariances (K_G) and to L2 densities on S^3. Step: upgrading event-wise mixing of few holonomies. |
| exceptional-resolvent.md | IRR | Large resolvent diagonals are charged to uncovered sites; one hidden eigenvector keeps density control and destroys any gap conclusion. |
| face-flux.md | AUX | Flat coercivity from curl, projected divergence and line averages, uniform in spacing. Step: Balaban-type block Hessian at the weak-coupling end. |
| feedback-loss.md | IRR | Drift bound from energy conservation under unitary real-time evolution with commuting probes; Euclidean contractions have neither property. |
| floor-majorant.md | IRR | Periodic floor sums bound weighted prime counts through log factorials; there is no divisor expansion on the Wilson side. |
| fold-division.md | IRR | Divides odd one-variable functions by sin(theta) without loss of strip, as SU(2) characters need; says nothing about the coupled integral. |
| folded-flow.md | STR | Lower bound on the stiffness of hopping bosons with a global phase; links carry no continuous global symmetry, and the direction is opposite. |
| free-face-cut.md | SC | Min-cut lower bound on area with free holes, from the 3D U(1) area law; needs rare holes and gives area law, not gap. |
| frustration-parity.md | STR | Needs commuting flips and a uniform conditional parity ratio; on a flat plaquette it is e^{-2beta}, environment-uniform versions are false (check 870). |
| gauge-floor.md | STR | Needs quenched independent bond signs with a gauge-orbit law; Haar gauge changes fix every plaquette and supply no such disorder. |
| green-surplus.md | CUT | Strict surplus g(D) from the Green function of a closed hyperbolic surface decays with diameter; configuration space dimension grows with the cutoff. |
| grounded-field.md | U1 | Green-energy inequality for massless simple random walk, fed by abelian Gaussian domination; holds equally for free photons and gives no mass. |
| guard-trial.md | EQ | Crossing bound needs fitted residuals O(k^-eps) at every geometric level, i.e. decaying forecasts across guards at the physical scale. |
| halfline-cost.md | SC | Exact variance loss for a standard Gaussian conditioned on a half-line; applies only to one-sided cuts of Gaussian (weak-coupling) fluctuations. |
| heat-trace-weight.md | IRR | Normalizes any spectral embedding by its heat trace; an extra zero mode attains the bound, so gaps are invisible. |
| height-descent.md | IRR | Diophantine height bound from discriminants and prime supports of algebraic numbers; Wilson weights provide no such arithmetic data. |
| hilbert-score.md | IRR | Total revelation change at most 2d for nonvanishing of degree-d polynomials on fair bits; winding events have degree growing with D. |
| hub-doubling.md | IRR | Exponential dimension of linear relations representing Boolean reachability; transfer kernels give no inclusion-reversing homomorphism. |
| inertia-budget-b01.md | IRR | Lower-bounds the rank of a positive part from traces; purity needs an upper bound, so it can at most refute a low-rank ansatz. |
| inertia-budget.md | IRR | Same rank bound with two costs; one added eigenvalue 1-eps changes normalized moments by O(1/d), so a slow mode escapes. |
| integral-barrier.md | STR | Needs a closed recursion on a cone 0<=k<=l with l'=2l-k; no Wilson flow in finitely many variables is known. |
| intersection-wedge.md | IRR | Integral wedges give lower bounds for linear forms at rational points; the Wilson integral has no discrete height floor. |
| invariant-walk.md | U1 | Edge-leverage bound for smoothed functions on transitive graphs; the lowest Fourier mode of a massless lattice field is untouched. |
| inverse-slope.md | U1 | Convexity of psi^{-1/2} from a chord inequality; constant (photon) and exponentially growing responses satisfy it, so no smallness follows. See C2. |
| inverse-swaps.md | EQ | Bound on a one-pair marginal by Schmidt colours; the note shows that using it on half transfers requires the purity sought. |
| krawtchouk-envelope.md | STR | Needs signs sampled uniformly without replacement; plaquette or centre signs are not exchangeable given their number. |
| label-minors.md | AUX | Minors of one finite two-label table bound the swap deficit from below. Step: veto a candidate seed box; it cannot certify one. |
| label-purity.md | EQ | Identity P H_A = 1-eta_A; purity needs the within-label variation eta_A small, and refinement gives lower tests only. |
| lag-energy.md | STR | Needs nonpositive pairings at long lags; reflection positivity makes time translates pair positively, and reflection-odd densities give only a group-blind Bessel bound. |
| latin-reveal.md | U1 | Average total correlation of a random sparse sample is small for any law, photon included; a collective winding mode stays unseen. |
| lcm-rank.md | IRR | Cauchy determinants with integer entries force multiplicative rank; transfer entries are real numbers without an integrality floor. |
| local-action-reserve.md | CUT | lambda=1/(4cN^4) falls with the lattice size N of the twisted two-torus (arXiv 2612.00849: beta to infinity at fixed N). |
| local-imbalance.md | EQ | Needs the score split into local residuals with bounded square function; the source gets this from strict non-reconstruction, i.e. decay of influence. |
| local-twist-volume.md | IRR | Product formula for Gram volumes with a different witness at each prime; Haar integrals carry no arithmetic lattice. |
| log-freeze.md | IRR | Linearizes r log^p r below an envelope R at additive cost R log^{p-1}R; a parabolic-control estimate with no bearing on correlations. |
| log-root-budget.md | U1 | Lower bound on the degree of rational sign filters; limits the tools, works equally for abelian spectra, gives no upper bound. |
| mask-resolvent.md | EQ | Cost of projecting out sectors is their spectral weight at resolution eta; one near-resonant mode costs 1/eta, so a gap is presupposed. |
| matrix-transport.md | STR | Dimension-free Poincare constant 161 requires a log-concave law; the bulk Wilson measure is not, gauge fixed or not (record, A8). |
| measured-heat.md | U1 | t^2 l''+t l'-l>=0 for nonnegative endpoint profiles holds for every positivity-preserving semigroup, the U(1) transfer included; it yields no gap. |
| mixed-face-charge.md | IRR | Subadditive sensitivity moments for monotone Boolean gates; Wilson signs have no increasing order and neighbouring weights differ exponentially in beta. |
| mixed-redraw.md | AUX | Exact covariance lower bound from single and double redraws, any coupling. Step: lower-bound the redraw loss in the pair-swap purity test. |
| modular-defect.md | EQ | Needs small conditional mutual information across a buffer, which is decay; a shared classical label gives zero defect without any mixing. |
| moment-compression.md | IRR | Schatten moments of matrices with independent linear entries; Wilson entries are dependent, and a common sign already defeats the estimate. |
| moment-correction.md | U1 | Signed inverse of a gapless convolution with O(1/L) periodization error; the note states that it works for the free field. |
| moment-filter.md | AUX | Best endpoint-normalized polynomial with explicit error propagation. Step: turn enclosed correlators of one vector into a certified bound near eigenvalue one. |
| moving-carry.md | IRR | Carry runs bound coalescence lengths of Collatz-type maps by divisibility; real contractions have no such obstruction. |
| near-norm-average.md | IRR | Averages finite-rank approximants to lower their norm, with ranks growing like towers; it bounds neither a trace nor the number of levels. |
| null-average.md | EQ | Optimized compact null averages read the mass edge as T to infinity; a gap still needs that variance to be small. |
| odd-minors.md | U1 | Bessel bound for pairwise anticommuting involutions; applied to linked Wilson and 't Hooft loops it holds for U(1) as well. |
| one-pin-variance.md | EQ | Total information cost is an integral of one-report prediction variances; smallness summed over all links is the seed again. |
| opposite-effects.md | AUX | h>=log[q/(p p')] from one event pair on two circles. Step: quick veto of a proposed seed box; it never proves purity. |
| orbit-deletion.md | SC | Translation-invariant mass of sparse marked configurations, O(t^3/N); marks must stay far below N^{1/3}, i.e. a dilute expansion. |
| orbit-error.md | IRR | Corrects a calibration current near a compact orbit, for Yamabe-type bounds; small errors at k faces already add up to order one. |
| ordered-density.md | IRR | Matrix comparison with constant two from opposite frequency supports; both multiplier identities are unverified for Wilson, and two gives no decay. |
| ordered-harmonics.md | AUX | Covariance lower bound by first harmonics of conditionally independent links, exact at any beta. Step: lower-bound redraw losses in the swap test. |
| overlap-cut.md | STR | Needs a planar cut and a replica sign exchange; for SU(2) the exchange mismatches plaquettes (checked there), and cost grows with area. |

## 2. SURV and best AUX

SURV: none.

Setting for A1 to A4. T is the transfer operator of a box, lam_1 its top eigenvalue. The target box has time side 2d and spatial sides 3d. By Proposition G of drafts/run-e.md (section 4.4) one such box of fixed
physical size with excited sum S(2d;(3d)^3) = Tr T^{2d}/lam_1^{2d} - 1 <= 0.0086 is enough. Write B = Tr T^{4d}/(Tr T^{2d})^2. The vacuum weight p_0 = lam_1^{2d}/Tr T^{2d} is at least B, so B >= 0.9915 suffices.

### A1. endpoint-lobatto.md with moment-filter.md (one box, finitely many redraw moments)

- *Statement (PROVED, one line).* Let mu be a probability on [0,1] with moments m_i. For real z_0..z_j with sum 1, mu({1}) <= sum_{a,b} z_a z_b m_{a+b+1}, because the right side is the integral of x p(x)^2 with p(1)=1.
  U_j is the minimum over z, and it is sharp given m_0..m_{2j+1}. If each m_i is known up to delta_i (all at once), the error costs at most sum_i |a_i| delta_i, a_i the coefficients of x p^2. This is the bookkeeping of moment-filter.
- *Action on the crux.* pairing-projection.md (not in this batch) gives an explicit bounded f of two independent copies with E f = E f^2 = V and 1-B <= V. For every self-adjoint redraw 0 <= M <= 1 with M1 = 1, the weight of f at eigenvalue 1
  is at least (E f)^2/E f^2 = V. So V <= U_j with m_i = <f,M^i f>/<f,f>. Uniform mixing is replaced by 2j+1 numbers about one function.
- *Exact input needed.* For a sequence beta_k -> infinity: integers d_k with d_k <= C exp((3 pi^2/11) beta_k) and j_k < d_k/2, such that U_{j_k} <= 0.0085 for the exact Wilson pair law on the box 2d_k x (3d_k)^3.
  (For j < d/2 the windows around the two slices stay disjoint, so the iterates remain local.) A local redraw moves information by one lattice unit, so j_k must grow in proportion to d_k.
- *SU(2) property.* None in the tool. For a photon V is of order one at every scale, so the input fails there, but only because the seed fails there.
- *Quickest kill.* The binary ring of short-span.md, by hand: with j = (time side)/8 the estimate there gives about V <= sech^2(m/8), m = mass x time side. It needs m of about 24, and the ratio B itself needs only about 5.4.
  So the tool pays only if the moments are far easier to bound than Tr T^{4d}, and I see no reason why they should be.

### A2. ordered-harmonics.md with mixed-redraw.md (lower bounds on redraw losses at every beta)

- *Statement (PROVED in the files).* If the links x_l are independent given the exterior eta, then Cov(u | eta) >= sum_l B_l S_l^+ B_l^T, with B_l = Cov(u,x_l | eta) and S_l = Cov(x_l | eta). Also Cov(u | eta) >= sum_l A_l (A_l + B'_l)^+ A_l,
  with A_l and B'_l the second moments of single and mixed double differences.
- *Action on the crux.* Links of one direction and one parity class share no plaquette. So they are conditionally independent at every beta, and S_l is the explicit Hessian of log(I_1(r)/r) at r = beta |staple sum|. The loss matrix [c_{a+b} - c_{a+b+1}]
  of the iterates M^a f in A1 is an average of E Cov(M^a f, M^b f | eta) over such classes. The two bounds make this loss accessible link by link.
- *Exact input needed.* On the boxes of A1, with j = d/4: average over classes of sum_l E[B_l S_l^{-1} B_l^T] >= gamma [c_{a+b}]_{a,b<=j} with gamma of about 40/d^2, uniformly along beta_k -> infinity. Then 2j artanh(sqrt gamma) >= 3.1 and V <= 0.0085.
- *SU(2) property.* None that I can name. d^{-2} is also the relaxation rate of the lowest photon mode, so only the constant separates a massive from a massless theory.
- *Quickest kill.* Evaluate both sides for a Gaussian free field on the same box. Also the product of two fair signs in the file: the linear bound is zero and the variance is one, so linear harmonics alone can miss everything.

### A3. opposite-effects.md with label-minors.md (a veto, never a certificate)

- *Statement (PROVED, one line).* rho = T^t/Tr T^t, and E, F are events on a slice. X = sqrt(rho) E sqrt(rho) and Y = sqrt(rho) F sqrt(rho) are positive, so Tr XY <= Tr X Tr Y. Hence -log Tr rho^2 >= log[q/(p p')], with p, p' the
  probabilities on the circle of time t, and q the joint probability at opposite slices of the circle of time 2t. label-minors: two balanced signs on opposite slices with correlation r force a swap deficit 1-B >= r^2/2.
- *Action on the crux.* One observable can show that a proposed box is too small, before work is spent on it: q/(p p') > 1.0086 or |r| > 0.131 excludes B >= 0.9915.
- *Exact input needed.* None is proved about SU(2). One needs the two probabilities, bounded or measured, at the proposed size.
- *SU(2) property.* None needed. For a photon the veto fires at every scale, as it should.
- *Quickest kill.* GUIDE, by hand: a perfect label of the centre-odd flux has r of about 2 exp(-m/2). With energy sigma L - pi/(3L), L = 3d and time 2d, this falls below 0.13 at L of about 3.0/sqrt(sigma). That is just under the expected seed size, so the veto adds little.

### A4. event-factorization.md (from events to colour vectors and densities)

- *Statement (PROVED in the file).* If |P(E and F) - P(E)P(F)| <= alpha for all events E, F of two fields, then the centred E<U,V> is at most 4 K_G alpha |U|_inf |V|_inf for Hilbert-valued U, V, in every dimension.
  For densities on S^3 with zero row means and H^s norm <= M (s > 2), an event-wise bound d gives E|u|_2^2 <= (2 K_G C M^{2/s} d)^{2s/(s+2)}.
- *Action on the crux.* It is the last step of a decay argument: it turns event-wise mixing into covariances of representation-valued functions, or into L2 closeness of the law of one blocked holonomy.
- *Exact input needed.* sup over all events on two slices at one fixed physical distance of |P(E and F) - P(E)P(F)| <= alpha_0, uniformly in beta. This is decay itself, though in a weaker form than purity.
- *SU(2) property.* None. The input is false for a photon and the tool does not say why it should be true for SU(2).
- *Quickest kill.* Purity needs the total variation of the full two-slice law. The tool controls rectangles E x F, or a bounded number of holonomies; its constants grow with the number of links.

### A5. face-flux.md (coercivity at the weak-coupling end)

- *Statement (PROVED in the file).* On a periodic 3D cube of integer side with spacing 1/l: sum_nu |D_nu A|^2 + |A|^2 <= C( |dA|^2 + |R d*A|^2 + |QA|^2 ), with C independent of spacing and side. Q averages along straight lines, which gives Qd = d_1 P.
  The file shows that plain block averages fail.
- *Action on the crux.* An explicit constant for the block Hessian in one step of a Balaban-type renormalization group, i.e. for the small-box end where control exists already.
- *Exact input needed.* The same inequality in 4D for su(2)-valued A with covariant differences in a background of small curvature, constants uniform in the number of steps. It stops where the coupling is of order one.
- *SU(2) property.* None; the flat estimate is abelian. The low modes sit in |QA|^2 and are not controlled.
- *Quickest kill.* Transport errors of the covariant version that grow with the number of fine links in a block. The record has its own version (library/fp1.md, library/ym4-assembly.md), so the priority is low.

## 3. Combinations

### C1. affinity-rank.md read backwards, Proposition G, and the information tools (one-pin-variance, latin-reveal, erased-prediction). Verdict: EQ, ON FILE

- *Statement (PROVED).* X_0 and X_d are the configurations on two opposite slices of the box 2d x (3d)^3, Q their joint density, q the marginal, K the kernel of T^d. Then Q = K^2/Tr T^{2d} pointwise, so sqrt(Q) is the kernel of an operator of norm sqrt(p_0).
  Testing it on sqrt(q) gives p_0 >= (integral of sqrt(Q q q))^2. Hence p_0 >= (1 - TV(Q, q x q))^2 and p_0 >= exp(-I(X_0;X_d)), I the mutual information (the Renyi divergence of order 1/2 is at most the one of order 1).
- *Action on the crux.* I(X_0;X_d) <= log 1.0086 = 0.0085 on one box of fixed physical size gives the gap, whatever the coupling is there. Mutual information has a chain rule and data processing, and the three tools work with exactly these.
- *Exact input needed.* beta_k -> infinity, d_k <= C exp((3 pi^2/11) beta_k), I(X_0;X_{d_k}) <= 0.0085.
- *SU(2) property.* None named. A photon has I of order one at every scale. The input is the seed in other words.
- *Quickest kill (done).* latin-reveal bounds an average over sparse random samples. one-pin-variance needs a density floor and a variance summed over order d^3 links. erased-prediction costs p^{1-k} per block. None bounds the total information of two full slices.
- *On file:* library/check-2459-b1-fable.md, (109) and (111); library/cmtei-neutralslice-opus.md, V = 1 - exp(-I_{1/2}); library/gap-compress-opus.md.

### C2. inverse-slope.md turned round, with the signs of the two-loop beta function. Verdict: separates the theories, but no supplier (kill test 3); useful form ON FILE

- *Statement (PROVED, elementary).* Let x(D) > 0 be a coupling-like quantity at fixed beta, and look at the sizes D = 2^n D_0.
  (LC), three sizes: x(D) x(4D) >= x(2D)^2 as long as x(4D) <= x_*. Then x(2D)/x(D) does not decrease. So if x(2D_0) >= (1+eps) x(D_0), x passes x_* after at most log(x_*/x(D_0))/log(1+eps) + 2 doublings.
  (ACC), four sizes: with x_n = x(2^n D_0) increasing, (x_{n+3} - x_n)(x_{n+2} - x_{n+1}) <= 3 (x_{n+1} - x_n)(x_{n+3} - x_{n+2}) as long as x_{n+3} <= x_*. Put rho_n = (x_{n+2} - x_{n+1})/(x_{n+1} - x_n).
  If rho_0 > 1, x passes x_* after at most 2/(rho_0 - 1) + 3 doublings. Proof: dividing by (x_{n+1} - x_n)(x_{n+2} - x_{n+1}) gives rho_{n+1}(3 - rho_n) >= 1 + rho_n. So rho_n < 3 and
  1/(rho_{n+1} - 1) <= 1/(rho_n - 1) - 1/2, and rho_n < 3 means 1/(rho_n - 1) > 1/2. This can happen fewer than 2/(rho_0 - 1) times. QED
- *Meaning.* With s = log D, (LC) says that log x is convex in s. (ACC) says that (x')^{-1/2} is concave in s, i.e. the Schwarzian derivative S(x) is nonnegative. This is the equivalence of inverse-slope.md with the opposite sign.
  Equality in (ACC) holds exactly when x_n is a Moebius function of n, as in the one-loop flow x = 1/(c - bn).
- *Action on the crux.* A lower bound on the speed of the flow from its shape alone, with no small number. The start is made in a fixed small physical box, so the number of doublings does not depend on the cutoff.
- *Exact input needed.* With x = 1/Phi: Phi(D) Phi(4D) <= Phi(2D)^2 for all beta >= beta_0 and all D = 2^n D_0(beta) up to the seed size, D_0(beta) a fixed small physical size. And the start Phi(2D_0) <= Phi(D_0)/(1+eps), eps independent of beta.
  The start is a weak-coupling statement; I did not find it on file. The three-size inequality is needed at order-one coupling.
- *SU(2) property.* For x = g^2 with x' = 2 b_0 x^2 + 2 b_1 x^3: (log x)'' = (2 b_0 + 4 b_1 x) x' and S = 8 b_0 b_1 x^3 + O(x^4). Both are positive for pure SU(2), because b_0, b_1 > 0. In a Banks-Zaks theory (b_1 < 0) S is negative at once,
  and (LC) fails from half the fixed-point coupling on. For weak U(1) the start fails, because x(2D)/x(D) tends to 1.
- *Why it does not survive.* No supplier for the sign at order-one coupling. Reflection positivity makes log Z convex in each side separately, but Phi is a difference of such terms, so no sign follows. (LC) is also false when a heavy sector
  decouples and leaves a light one. So a proof must already exclude a light sector, and that is the crux.
- *Quickest kill (done in part; GUIDE, by hand).* For the force coupling x = r^2 F(r) with V = sigma r - pi/(12 r) one has x = sigma r^2 + pi/12: (LC) holds and S = -2, so (ACC) fails as soon as the string form holds (from about 0.5 to 0.9/sqrt(sigma)).
  For x = e^{mD}, (LC) holds and S = -(1 + m^2 D^2)/2. So (ACC) cannot reach the seed size and (LC) can. From memory (to be verified), the published SU(2) Schroedinger-functional couplings at four successive doublings are 2.38, 2.84, 3.55, 4.77:
  (LC) holds with room, and (ACC) is an equality within errors.
- *On file.* library/gap-crux-exercise2-max.md, section 8.1b: Lemma CX1 and (CVX), with the verdict "wounded", no blind proof. Also library/gap-direction-1201-fable.md, A5. New here are only (ACC), which is the worse of the two forms, and the two-loop signs.

### C3. ordered-harmonics / mixed-redraw into endpoint-lobatto / moment-filter, with pairing-projection and Proposition G. Verdict: AUX only

- *Statement.* The chain A2 -> A1: local conditional covariances bound the losses of the iterates of f, the losses bound V, V bounds 1-B, and B >= 0.9915 on one box gives the gap in all larger boxes. Every link of the chain is exact at every beta.
  This is the plan already sketched in the "Tried on" lines of these files; new here are only the target box of Proposition G and the numbers.
- *Action on the crux.* A one-box test that uses only one-link conditional laws and nested conditional expectations. No expansion and no uniform mixing time is used.
- *Exact input needed.* The matrix inequality of A2 on the boxes 2d_k x (3d_k)^3 with j_k of order d_k, uniformly along beta_k -> infinity.
- *SU(2) property.* None named; see A2.
- *Quickest kill.* The loss of a factor of about 4 to 5 in mass x time in the binary ring (A1). A box several times larger than the seed box is then needed, and the number of nested expectations still grows with the cutoff.

### Looked at and dropped

- frustration-parity as a bound per disjoint thick vortex tube (Mack-Petkova): it reaches only the centre-odd sectors. The conditional parity ratio is not uniform in the environment (check 870). U(1) with a Z_2 twist has the scale-independent ratio e^{-c beta}.
- matrix-transport (constant 161) with log-concavity of the Faddeev-Popov determinant inside the Gribov region: on file (gap-skeleton-max-b.md A8, gap-afield-b-max.md B8), and U(1) shares the convexity. ARGUED in addition, at one loop
  for a low mode: gauge invariance gives zero mass, seagull + ghost - bubble = 0. The typical Hessian after eliminating the fast modes is seagull + ghost - 2 bubble = -bubble < 0. So the law is not log-concave in that direction.
- lag-energy with reflection-odd densities, e.g. the topological charge per slab: the sum over j of |<Q_0 Q_j>| is at most a fixed multiple of <Q_0^2> at every coupling. The electric field of a photon obeys the same bound.
- binomial-trace-levels: even with the positivity it assumes, purity follows only for elongated boxes, and a photon has that too.
- curl-trace as a route to a monotone trace anomaly: its own note shows that exact monotonicity fails on a flat periodic lattice.
- measured-heat: t(-log m(t)) is concave in t^2. This bounds decay rates from above and is group-blind.
- closed-flux-domination at random couplings, with the Wilson weight written as a mixture of heat kernels (Hartman-Watson): the mixture is on file (gap-sepinput-max.md B8, "no consumer found") and group-blind; the nonlinear Bianchi identity stops the tool anyway.

## 4. What was conspicuously missing

There was no tool with a strict non-abelian gain: an inequality whose equality case is the free or abelian theory, whose deficit is bounded below by the size of commutators at a given scale, and which survives integration over the other scales.
There was also no lower bound on the speed of a flow, no comparison between two interacting models in the right direction, and nothing that uses the exact loop equations. The tools here that hold at every coupling (closed-flux-domination,
measured-heat, folded-flow, overlap-cut, opposite-effects, ordered-harmonics, mixed-redraw) are abelian, group-blind, or able only to refute. A large part of the batch is arithmetic, finite-field or Boolean, where the gain comes from integrality
or from exact independence. The Wilson measure has neither.
