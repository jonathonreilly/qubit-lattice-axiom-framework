# Which low energies survive the continuum limit?

**Expert prompt · David Brydges (my proposed prompt, not a quotation).**

> Build a scale-by-scale conditional variance estimate for the physical
> transfer operator on local field states. A catalogue of failures rules
> out particular estimates, a one-box trace charges multiplicity, and
> endpoint expansions leave the middle open. Keep the signed response on
> one field, test it against visible massless light, and prove exactly
> how the estimate reaches every physical state. Exhibit the first bound
> on Wilson weights and the precise point where it stops.

**ARGUED · Question.** Keep the Jaffe–Witten target for every compact simple
group. The inference from failure of particular sufficient conditions to
necessity for *all* proofs is invalid. Ask instead which estimates are
actually excluded, and how little of a uniform estimate on lattice states
one can get away with when testing for a gap on the reconstructed space.
No purchase, account or posting needed.

## Current summary

**FAILED · The mass gap remains open.** I found no reason to change the Clay
problem. I would change the intermediate question to how well one can
predict a difference of two translates of a local word from a receding
complete time slice and a fixed remote slice. Use the original Wilson
measure. No common boundary between two wirings is needed.

**PROVED subject to the cited November construction · What would suffice.**
Keep the physical period \(2h\) fixed while removing the mesh, then take
volume, then long time. For each ordered word \(W\) in a dense family put
\(F=W-\tau_1W\), and
\(p_i=E[F\mid X_{-id},X_h]\) with all spatial links retained on each cut.
The first test I would try is (18). An equivalent upper-bound test is
\[
 \sup_k\limsup_h\limsup_a
       \sum_{i<k}R^{2i}E|p_i-p_{i+1}|^2<\infty .
\]
The bound can depend arbitrarily on the word. A single \(R>1\) at a fixed
physical integer step \(d\) gives a gap at least \(\log R/d\) in **every**
reconstructed character. Conversely a common gap supplies such an \(R\).
This is stronger in phase coverage than requiring one selected sector.
It makes no demand on all states at nonzero mesh. Sections 3 and 5 prove
coverage, including a complex moment argument and a way of obtaining
bounded duals for whole words from the published single-letter estimates.
The latter uses two link planes to reach the site reflection, (21).

**PROVED · First Wilson steps.** (10)–(15) localize the loss to a specified
range of noise on the actual SU(2) wall. (22)–(23) give a volume-independent
bound at \(18\tanh\beta<1\). The proof by worst single-link influence
fails at large beta. (25)–(31) give a variational test at **all** couplings.
At fixed wall velocity the best adjustment of the other links subtracts
exactly a conditional variance of the Wilson force. Even one adjacent
layer can save at least \(c\beta^2(1+6\beta)^{-2}E\|u\|^2\). A perturbation
confined to a layer of vanishing physical thickness cannot extract a fixed
fraction on a positive density of starting cuts. The missing estimate is
the response relative to the **remaining** cost over macroscopic distances.
None of the proved bounds gives that estimate through coupling of order one.

**ARGUED · What to stop.** The seam comparisons share a loss of covariance.
Current positivity, the loss of a flux record and a demand on invisible
states are different problems. A cheap twist by itself bounds normalized
odd probability. The step to odd energies needs a thermal count (§2C).
Stop the band-end estimates as a requirement. The whole-exchange identity
in the newly available 2704 removes the count of pieces. Retain one such
calculation as insurance. Prioritize the compensated response (32), with
the distant tail (33) as an alternative. See §7 for two-session decisions.

**Checkpoint · 29 December, 04:20 UTC.** [Source fingerprints](work/sources.sha256)
include the index through 43, the supplied job snapshots, the November
manifest and the proof files. The old 41 entries are addressed in §§1–2,
the two additions in §7. The 70 Lean results cover finite algebra and
counts. The analytic arguments are written proofs. I did not rebuild the
release or verify its physical identification independently. The next
decision is whether a trial gives a nonzero, cutoff-uniform fraction of
the word norm at a preassigned physical width.

## 1. What has to be kept

**CITED · Target.** [Jaffe and Witten, §§3–5, especially p. 6](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6) require the identification of the theory, axioms and a *finite*, strictly positive spectral threshold. A uniform gap on all approximants and confinement are different claims. I see no defect in that problem. There is a quantifier error in treating failures of certain lattice comparisons as a specification of the only possible proof.

**CITED · Evidence convention.** Numbers in parentheses below are entries of [the original 41-item list](drafts/push/README.md), grouped by the inference at risk. I use it as a register of reported results with the qualifications there. Locations following the numbers give the underlying arguments for the recent obstructions. These citations do not upgrade an author's claim to a checked theorem. The checks in §2 and the new argument below are self-contained at their stated scope. In particular I take no theorem of confinement or uniform mixing from this register.

**ARGUED · Requirements, in order of logical strength.**

1. **Hit the right spectrum, with one physical threshold.** Keep the normalized vacuum, all physical local words or an actual completeness theorem, the order of mesh, volume and phase limits, and units. Exclude weight arbitrarily close to zero from *above*. Additional zero modes in an unselected limit and light states invisible to the local algebra have different meanings. A gap for each test with no common lower bound fails. A bound only for photons, for one helicity, for a charged sector or on a different manifold needs a bridge to neutral states, composites and gapless continuous spectra. This is the real coverage issue in (5, 7–12, 16–18, 20–22, 26, 28–29, 31–32, 34, 38, 41). For the last three boxes see [2694, Theorems K, I, O](drafts/push/2694.md), [2698 §§14–16](drafts/push/2698.md#L223) and [2692 §4a](drafts/push/2692.md#L383). A mirror trace can miss a light field. An inexpensive twist can leave neutral excitations. An undetectable sign in a restricted record can be readable on the full wall.
2. **Distinguish a massless limit quantitatively where the proof uses dynamics.** No implication from just the shared hypotheses of a countermodel. In particular, local Gaussian limits, symmetry, a finite fixed-size cross ratio, strict contraction at fixed mesh, a change of price also paid by the vacuum, and the leading running coupling over an initial range need not decide the issue (3–12, 16, 18–19, 22–24, 26–30, 34–36). The model tests are disjunctive. It is sufficient to use *some* premise that fails in each relevant model. There is no deduction that the centre, a special plaquette function, a sharp number at one size or two separate directions must appear in all proofs. A different regularization would owe its own identification theorem.
3. **If continuing in coupling, control the interior itself.** Low endpoints do not give an upper bound between them. [2697 §§1–2, 4](drafts/push/2697.md#L40) distinguishes the weak end of the neutral twisted doubling \(D_{\rm tw}\), the overshoot for the smaller \(D\) with an untwisted denominator at fixed size and growing rank, and the other six-plane example. None proves an overshoot of neutral \(D_{\rm tw}\) in SU(2). Do not transfer the SU(5) claim to the signed single-time trace \(P\). A proof along the actual cutoff sequence need not interpolate in the bare coupling at all (15, 18, 23–24, 30–31, 36).
4. **If expanding into currents, prove positivity at exactly the resolution used, or keep the signs.** The Möbius attachment in [2696 §§4, 7–9](drafts/2696-now.md#L131) survives some sums over representations and over copies. In the Taylor version occupancy distinguishes zero from positive even order, with an extra parity query. A positive density in link variables is perfectly consistent with a negative coefficient at a given support. The obstruction is algebraic (4, 25, 31 and the continuation of 2696). It does not prohibit a regrouping that destroys those support events.
5. **If compressing the fields, control both the discarded response and any induced nonlocal law.** In [2696 §§17, 21](drafts/2696-now.md#L715) the single-cut electric parity law can be positive, yet local screening of one tube from the other given the intervening parities would erase a flux bit. The obstruction depends on a lower bound on the twist ratio. A global flux factor or a shared hidden field escapes it, at the price of estimating that factor or field. Straight windings in [2698 §14](drafts/push/2698.md#L243) lose a different bit through a circle left over at **each** line. The first problem is the law assigned to a record. The second is the information *missing* from it. The same caution applies to raw ultraviolet readings, isolated colour wires and nearly all the links of a modified theory (3–6, 11, 16, 26, 28–29, 33–34, 41).
6. **If comparing two closures, allow cancellation across the records that distinguish them.** Comparison label by label [2695 §§7, 22–23](drafts/2695-now.md#L170), carrying a common boundary after a shift [2690 §§176–189](drafts/push/2690-end.md#L84), and separate projection of seam likelihoods [2695 §§136–137](drafts/push/2695.md#L306) share the same statistical cause. A local test repeated over a large area identifies the gluing. Its cost appears as small common mass in one proof and enormous second moment in another. Discarding the covariance after projection can discard essentially the entire cancellation. The records, rates and cut geometries differ. The unsigned-current failure in 4 need not involve any distinguishability at all. The price of touching regions (2, 19) is another reason to keep separated cuts. It does not imply singularity of every pair of separated laws (31, 37, 40).
7. **If using a sufficient criterion, check what it buys beyond the gap.** A trace counts multiplicity. A pinwise estimate charges rare pins. Normalizing the surviving part of a very weak signal can turn irrelevant memory into the entire bill. [2705 §§3–4, 6–8](drafts/push/2705.md#L104) gives examples with altered actions, and a small matched diagonal even for pure Wilson. The latter alone refutes neither (I) nor (O). The two sign-sensitive products in (40)–(42) are a repair. With signs they telescope to the old target. Absolute values add a demand. The same distinction applies to thermal, entropy, recurrence, dyadic and one-wall reformulations (1–3, 8, 13–17, 19–21, 23, 25, 27, 29–33, 35, 37–40). Better entrance constants do not force entry.

**ARGUED · What escapes most of this.** Use one ordinary periodic field, no change of action, no current labels, no twist and no cold-box inference. Keep the two ordinary complementary time intervals of this *one* field. Move an insertion inside a half-period. Charge only the losses of a difference of two translates of an actual renormalized word. This removes the hypotheses behind 3–6 and the multiplicity and normalization problems in 7. Requirements 1 and 2 survive intact. I found related midpoint and shell methods, so claim no priority. The part I would try afresh is the **difference of the two end losses with a common extended interval** below.


## 2. Three checks and their limits

### A. A bit that kills separate averaging

**PROVED · Direct Wilson check of the mechanism of (37, 40).** I use a different record from the very sparse spatial plaquette record in [2695 (222)](drafts/push/2695.md#L306). This proves a version on the physical sequence from scratch. I check the implication of (222) separately below, without certifying its local Gaussian approximation. No comparison source is needed for the following bit.

Use the four assignments of [2695 §122](drafts/push/2695.md#L71) **before** column integration. Take \(N=2s\), \(s\) even, \(\beta\asymp\log N\). Each sheet has spatial side \(N\) and time \(s\). At two well separated time steps choose whether the links land on the other sheet. Keep the three electric sign stacks on the first step on both sheets. Use \(q=\operatorname{Re}\) on unit quaternions and normalized Haar. Denote the four densities by \(Q_{ij}\). Changing the names on one arm toggles both choices. An odd wiring gives a single long circle and its two centre insertions cancel by changing variables on one half. Thus
\[
 Z_{00}=Z_{11}=H^2,\quad Z_{01}=Z_{10}=B,\quad
 P=\log(H^2/B),\quad H=\operatorname{Tr} CT^s,\quad B=\operatorname{Tr}T^{2s}.
\]
Here \(C\) is the product of the three plane flips. All weights are positive. The ordinary time operator \(T\) is the spatial half weight, the tensor product of electric convolutions times site gauge averaging, then the half weight again. The scalar kernel \(e^{\beta x\cdot y}\) is positive semidefinite by its tensor-power series. The averaging is an orthogonal projection commuting with the convolution by simultaneous left and right invariance. \(C\) is a commuting unitary, so \(0<H\le Z_s=\operatorname{Tr}T^s\). The operators at powers at least two are trace class by square integrability of the kernel.

**A crude pressure bound that suffices.** For fixed space, \(2\log Z_s-\log Z_{2s}\) decreases with \(s\ge 2\) by convexity of the log power sum (or apply monotonicity of its derivative above 2 and continuity at 2). It suffices to take time 4. For time \(u=4,8\), \(V=uN^3\), use deficit weights \(e^{-\beta(1-q)}\). Gauge fixing a spanning tree leaves \(3V+1\) Haar links. Restrict them to distance \(\beta^{-1/2}\) from 1. Each costs at most \((3/2)\log\beta+O(1)\) in minus log volume, and each face has bounded action by the chord triangle inequality. This gives a lower bound on \(\log Z_u\) of
\(-\frac32(3V+1)\log\beta-O(V)\).

For the upper bound open the four directions at the wraps. Start from one site. Add sites in increasing sum of coordinates. At a site with \(j\) incoming edges from earlier sites, use one as parent, and for each of the other \(j-1\) edges retain its square with the parent. Each new square introduces its own new edge. The two other edges end at earlier sites. Drop all other weights and integrate the new edges in reverse order. Each integral is at most \(C\beta^{-3/2}\), by the density proportional to \(\sin^2\theta\) and \(1-\cos\theta\ge 2\theta^2/\pi^2\). **Keep periodic time** to avoid losing \(N^3\) powers at fixed \(u\). At every spatial site other than the spatial root add the square spanning the wrap-time edge there and its spatial parent edge, in spatial parent order. Its other time edge wraps at the parent. These additional \(N^3-1\) edges recover the missing time powers. The open count was \(4V-3uN^2-N^3-(V-1)\), so there are \(3V-3uN^2\) retained squares. Consequently
\[
       P\le 2\log Z_4-\log Z_8\le C(N^3+N^2\log\beta).
       \tag{1}
\]
A lower bound \(P\ge-C\beta N^2\) follows by undoing the signs and using \(Z_s^2\ge Z_{2s}\).

**Decoder.** At each step in question take \(K\) disjoint spatial edges of the same direction avoiding the sign stacks, with \(K\) of order \(N^3/\sqrt{\log\beta}\). This fits in a matching. Using the actual departing time links, score *each candidate* by the count of transported upper links within \(\beta^{-1/4}\) of the corresponding bottom link on the two sheets combined. Pick the higher count. Record only whether the two winning wirings agree. Handle a tie by a fixed value for the final bit. The bit is invariant under the arm exchange. It uses time links, and I do not claim separate gauge invariance of the candidate scores.

For the correct wiring even one sheet has fewer than \(K/2\) hits with probability at most \(e^{-cK\sqrt\beta}\). Here are details also covering dependence. On an ordinary even torus mark a four-cell if one of its faces has chord from 1 at least \(\beta^{-1/4}\). If all cells are marked, at least \(V/4\) faces have deficit at least \(1/(2\sqrt\beta)\), so the probability is at most \(e^{-cV\sqrt\beta}\) by the small-ball denominator just used. For any prescribed set of cells the corresponding bound is \(e^{-c\sqrt\beta\,\#\mathrm{cells}}\). Indeed maximize the probability times \(e^{c\sqrt\beta\,\#\mathrm{cells}}\) over the sets required to be marked. Bisection at opposite site planes and Cauchy–Schwarz on their tangential links bound the square of the score by the product of the two reflected scores. Faces lying in the planes split equally, and a cell belongs to just one half. Both reflections of a maximizer are therefore maximizers. If the maximum exceeds one, spread a marked requirement along each axis by reflecting a consecutive run at its end, retaining a filled half once it reaches half the period. Doing this on entire rectangular runs fills the torus, a contradiction. This proves the asserted bound. Assign each failed face the cell at its base, then sum over subsets. For separate signed circles the density comparison to ordinary costs at most \(e^{C\beta N^2}\) including normalization. For a long circle one can also undo both stacks at this price. This is absorbed. The same calculation with any fixed positive failure fraction gives the claimed estimate on both sheets together.

For the wrong candidate on one departing sheet, independently regauge the *other* upper sheet at the matched vertices. These changes are symmetries of the true law. They leave the departing links of the tested sheet unchanged. The proposed upper links become independent Haar links conditional on the original configuration and averaged over these gauges. The probability of a hit is at most \(C\beta^{-3/4}\). A subset bound and a union over the two departing sheets suffice. Thus each total-wiring decision errs with probability
\[
                         \epsilon\le e^{-cK\log\beta}
\]
in each ensemble. Only the gauge changes are independent in the wrong-candidate proof.

Let \(L=Q_{10}/Q_{00}, R=Q_{01}/Q_{00}\), and divide each by its \(00\)-mean, using tildes. The two seams change disjoint factors, so \(LR=Q_{11}/Q_{00}\). On the bit, the two conditional means of the tilded variables coincide with the odd-to-even probability density \(D\), by arm exchange. On the decision for odd, Cauchy–Schwarz gives
\[
 E_{00} D^2\ge (1-\epsilon)^2/\epsilon,\qquad
 E_{00}\widetilde L\widetilde R=e^{2P}.
 \tag{2}
\]
By (1) the joint answer divided by the separately projected answer is at most \(e^{-c'K\log\beta}\). Consequently the discarded average conditional covariance divided by the latter answer lies between \(-1\) and \(-1+e^{-c'K\log\beta}\). This is on the ordinary four assignments with no typical-set truncation. If only a fraction of a source is to be matched while preserving the bit, a fixed positive source fraction still puts that fraction minus \(\epsilon\) on its own decision, against at most \(\epsilon\) of the other law. The bounds on \(P\) do not pay for that cost.

**PROVED · Scope of the common argument.** Given the spatial decoder of (222), (2)'s first inequality holds for its whole record by the same event test. With the pressure and sparse regime (225)–(227) of that source the exponent there dominates \(2P\). After integrating columns, equality for the product requires the extra conditional comparison (195), or one must use the actual \(Q_{11}/Q_{00}\). For [2690 §180](drafts/push/2690-end.md#L641) the premises are instead \(P_1(E)\le a,\ \rho P_2(E^c)\le a,\ 0<\rho\le1\). Splitting the affinity of \(P_1,\rho P_2\) at \(E\) and applying Cauchy–Schwarz on each piece gives at most \(2\sqrt a\). Squaring gives \(4a\). This is the common-law loss. I did not rederive the transported plaquette estimate after the deleted strips. A bound on a signed sum *across* the two decisions is untouched.

### B. All based straight windings

**PROVED · Wilson check of [2698 (38)–(40)](drafts/push/2698.md#L227), with a mean-square improvement.** On the spatial torus of side \(L\) use opposite cuts \(X,Y\) at time distance \(t\). Draw the two electric twists \(b,b'\) independently uniform before weighting by \(T^t(X,C_bY)T^t(X,C_{b'}Y)\). For a character \(\sigma=(-1)^{q\cdot b}\), the posterior given the cuts is \(K_q/K_0\) with \(K_q\) the kernel of \(T^tP_q\), where \(P_q\) is the character projector. Indeed the two sums separate at the cuts. The unconditional cut density is proportional to \(K_0^2\), so the squared posterior norm is \(\operatorname{Tr}(P_qT^{2t})/\operatorname{Tr}(P_0T^{2t})\). Choose direction \(u\) with \(q_u=1\). Flipping \(Y\) on the \(u\)-plane and toggling both bits in that direction preserves the law and reverses \(\sigma\).

On each \(u\)-line hide \(h\) links including the crossing, expose every other link of \(Y\), all of \(X\), and return all based straight products. In the unreduced path integral fix the twists and all links except the hidden ones on one line. No face uses two of those links. Each hidden factor is \(e^{v\cdot U}\) on unit quaternions with \(|v|\le6\beta\). The two half spatial weights add and the electric staples can have signs. Successive based products satisfy \(B_i=U_i B_{i+1}U_i^{-1}\). With probability one their common angle is strictly between 0 and \(\pi\). Frames taking a selected imaginary unit to their axes leave a single rotation \(\phi_i\) on each edge. The sum is the common angle modulo \(2\pi\). Under Haar the free angles are uniform with that sum. To see this, replace the last hidden matrix by the first based product starting just after it. This is a Haar variable independent of the other free edges. Going round the line, a free edge transports the current axis uniformly to the next and leaves independent Haar on the stabilizer circle. The last matrix enforces the product.

Negating all products leaves the axes as *lines* and the transporter constraints unchanged. In the old frames the required sum shifts by \(\pi\). The reference record law is invariant by negating one hidden link. Thus the two densities differ only by the evaluation of a circle convolution of normalized \(e^{a\cos(\phi-c)}\), \(a\le6\beta\). Shift the Fourier contour by \(s=1/[2(1+6\beta)]\) in the decaying direction. For \(l\ne0\) the coefficient is bounded by \(e^{a(\cosh s-1)-|l|s}\le e^{-|l|s/2}\) since \(\cosh s-1\le s^2\) on this interval by the series. After \(h\) factors sum both tails. The convolution lies in \(1\pm d\) with \(d=2/(\exp(hs/2)-1)\). For \(d<1\) the density ratio per line is bounded by \((1+d)/(1-d)\) in either direction, even after integrating away the conditioning. Composing the \(L^2\) line flips gives the sup bound \(\tanh(L^2\operatorname{arctanh} d)\) on the posterior from the record.

Here is an alternative to paying for all flips in sup norm. Let \(p\) be the conditional record density for \(\sigma=+\), relative to the average of its translates by arbitrary subsets of the line flips. The density for minus is \(p\circ J\), \(J\) their product. For each individual flip \(J_i\), \(|p-p\circ J_i|\le d(p+p\circ J_i)\), also after mixing over twists compatible with plus. In the invariant reference space
\[
 \|\sqrt p-\sqrt{p\circ J}\|^2
 \le\sum_i\|\sqrt p-\sqrt{p\circ J_i}\|^2\le 2L^2d^2 .
\]
Indeed decompose by the commuting even and odd projections. An odd total component is counted at least once. The upper estimate uses \((\sqrt a-\sqrt b)^2\le (a-b)^2/(a+b)\) with zero convention. Since \((a-b)^2/[2(a+b)]\le(\sqrt a-\sqrt b)^2\), the **squared** record posterior is at most \(2L^2d^2\) in expectation. It is enough that \(Ld\to0\). The missing squared norm is at least the trace ratio above minus this error by orthogonal projection. The lower bound on the trace ratio at the weak physical anchor uses [2698 §§15–16](drafts/push/2698.md#L289) and remains conditional here. No conclusion about a whole wall at a later size follows from the line calculation.

### C. What the cheap-twist premise actually says

**PROVED · Check of [2697 §4.3, Lemma 2](drafts/push/2697.md#L186) and correction to its use.** On an equal SU(2) cube take the three magnetic signs, average the temporal ones to project onto electric neutrality, write \(F=\log(Z_0/Z_{\rm tw})\). Each temporal term inserts a commuting unitary in a positive transfer trace, so dropping the projection bounds \(Z_{\rm tw}\) from above. Read a spatial axis as time. Remove the two signs containing it by the same unitary bound, with the remaining spatial sign in the half weights. The last sign can be read as a single electric flip on the ordinary cube by permutation of axes. Thus
\[
 e^{-F}\le 1-2q_i,\qquad q_i\le (1-e^{-F})/2\le F/2 ,
\]
where \(q_i\) is the **total normalized thermal probability** of odd flux in direction \(i\). This proves the lemma. For an odd level of excitation energy \(E\) at time \(N\), this yields \(e^{-NE}\le F\,\mathcal Z/2\), with \(\mathcal Z=Z_0/\lambda_0^N\). Dropping \(\mathcal Z\) is invalid.

**PROVED · Control.** Give \(k\) neutral states weight one each and a single odd state weight one. Then \(q_i=1/(k+1)\). To make the vacuum simple, keep its weight one and give the other \(k\) states equal weight \(k/(k+1)\). Now \(q_i=k/(k^2+k+1)\) and the odd excitation has \(NE=\log(1+1/k)\to0\). Even strict positivity of a kernel is easy here. On \(k+1\) points take the uniform projector plus \( (k/(k+1))^{1/N}\) times its complement, and flip two points. This is a test of the inference from the probability bound, not a Wilson gauge example. A premise about all odd energies being large is not what the lemma proved. Conversely even a lower bound on the first even energy need not bound a trace with unbounded multiplicity. For row 2707 keep the **sum** of even weights or a normalized purity and prove any state-count input separately.


## 3. Two ordinary intervals on one Wilson torus

**ARGUED · Choice of method.** Three useful suggestions from the methods library were [lagged midpoint](_tools/tools/lagged-midpoint.md), [window energy](_tools/tools/window-energy.md) and [two choices of time](_tools/tools/two-time-cone.md). I use the idea of testing only propagated probes, nested conditional projections, and the caution about the spectral cone. A stationary ground-state path is not among the given periodic limits. A Poincaré estimate for the replica window can count invisible states. The relativistic cone alone permits light. No result of the source papers behind the cards is used. The argument here is on the periodic measure and derives its own limit passage. The boundary calculation of [2675, step 3](drafts/push/2675.md#L246) is useful precedent for going from all word tests to the spectrum. The obstruction to moving conditional samples by a linkwise exchange of increments in [new-tools §§5–8, 10](drafts/new-tools.md#L280) is one reason to work with conditional *expectations*.

### The first inequality

**GUESS for Wilson.** Take an integer \(d>0\) in **physical units**, the same for all words for the chosen group. Below I specify a near loss \(A\) and a far loss \(B\) for one insertion, both nonnegative, with \(N\) the squared size of its input. Test
\[
               A\ \ge\ \tfrac34 N-o(1),\qquad
               B\ \le\ \tfrac14 N+o(1).                      \tag{3}
\]
Take the mesh limit, then the volume limit on a single refinement. Errors may depend on each fixed probe. All positions may be fixed in physical units before either limit. The numbers are deliberately loose. It suffices to have a fixed positive difference between the fractions. The first term asks for a large loss of predictive information on extending the *near* end by \(d\). The second protects against explaining that loss by changing an equally informative distant boundary. Neither test requires a rate for an unnormalized partition function. I will prove a version with a smaller range of observations to examine.

**CITED · Interface.** Write \(J\) for the directory [_releases/OpenAI-YM-20261104/lean/YangMills](_releases/OpenAI-YM-20261104/lean/YangMills/). I use the *asserted data* in [Existence.lean](_releases/OpenAI-YM-20261104/lean/YangMills/Existence.lean), Realizes and ContinuumLimit. In particular use these fields.

* WilsonLattice.lean, WilsonFamily and finiteMoment, CutoffTrajectory.lean, periodFour, and LatticeFields.lean, translate, reflection and AdjointOn. Use the actual coefficients at each period. Mesh is the reciprocal of an integer. Periods are divisible by four. Token supports have fixed finite stencils.
* FiniteVolume.lean, FixedPointReturns.fixedPeriod, then ContinuumLimit.pointwise on the selected increasing refinement. These give point limits on separated configurations, even for rounded sites. CorrelationHierarchy.lean, Reconstructed gives continuous character dependence there, a probability mixture with full support, and coverage of labels.
* VacuumReconstruction.lean, Phases and PhaseSource give the ordered tubes, slice bounds, common adjoint, translation action on labels and joint tempered boundary in each sector. Wightman.lean, W0–W2 give positive energy, translation covariance and cyclicity. The nonzero short-distance test in CorrelationHierarchy.lean, TraceTest concerns the selected sector.

I have not replayed either comparator or established its assumptions from independent construction estimates. Theorems below are implications with that interface. They do not require the older one-coupling transfer or equality of two proposed running clocks.

**PROVED · Definitions and identity.** Write the physical period as \(2h\), and the physical mesh as \(a\). Only use times on the mesh. Write \(T_u=T^{u/a}\). In the time direction put a finite ordered word \(W\) of tokens strictly in positive time, initially in a fixed bounded interval. Use a fixed spatial location per letter and arbitrary strictly increasing positive times. Round before translating. Put
\[
 F=(1-\tau_1)W,\qquad F_j=\tau_{jd} F,\qquad j\ge0 .
\]
Here \(\tau\) translates the *whole measurement*. No within-word collisions are allowed. For any fixed \(j\) the two placements below fit with room to spare eventually. First keep the same physical random variable \(F_j\) in all conditional expectations. Write \(X_t\) for **all spatial links** at time \(t\), \(P_{lr}\) for expectation given \(X_l,X_r\), using the interval from \(l\) to \(r\) containing \(F_j\). Define
\[
 f=P_{0,h}F_j,\quad b=P_{-d,h-d}F_j,\quad g=P_{-d,h}F_j,\qquad
 N_j=E|f|^2,\quad A_j=E|f-g|^2,\quad B_j=E|b-g|^2 .           \tag{4}
\]
Use \(N=N_j,A=A_j,B=B_j\) in (3). The notation \(b\) here denotes a prediction, unrelated to the purity of the earlier plans. These are integrals against just the original Wilson law. No added boundary fields survive.

To prove the identities, each conditional expectation is also the prediction given the **entire exterior** of its open interval, keeping tangential boundary links. Every face belongs to one side, with boundary faces assignable to either. Given the two walls the arm containing the word is therefore independent of the rest. The larger interval has less exterior. Projecting either \(f\) or \(b\) on its exterior gives the *same* \(g\). Translating the second interval by \(d\) shows \(E|b|^2=N_{j+1}\). Orthogonality gives
\[
 A_j=N_j-E|g|^2,\qquad B_j=N_{j+1}-E|g|^2,\qquad
              N_j-N_{j+1}=A_j-B_j.                            \tag{5}
\]
Equivalently the two losses are average conditional variances of \(f,b\) given \(D=(X_{-d},X_h)\). In the first the only unknown argument of \(f\) is \(X_0\), in the second that of \(b\) is \(X_{h-d}\). Their conditional laws are plain bridges. For example the first has density \(T_d(x_{-d},x)T_h(x,x_h)/T_{h+d}(x_{-d},x_h)\). The signed difference in (5) is an identity, and alone makes no dynamical progress.

The two halves at \(0,h\) are independent mirror images given their ends. With \(\Theta\) reflection about time zero including complex conjugation,
\[
        N_j= E[(\Theta F_j)F_j].                               \tag{6}
\]
This is the essential protection against ultraviolet norms. Products in (6) are at distinct points in each term of the expansion. An estimate using \(E|F_j|^2\) could instead involve a divergent contact term. There is no uniform boundedness assumption on the raw insertions in (3)–(6).

Here is a useful finite strength of this test. With all intervals repositioned at \([0,h]\), write \(f_i=P_{0,h}F_i\). Reflection and translation give \(E[\bar f_i f_{i+2}]=N_{i+1}\) exactly. Hence \(N_{i+1}^2\le N_iN_{i+2}\). A successful relative ratio \(N_{j+1}\le qN_j\) at any one allowed late position propagates backwards wherever \(N_j>0\). If \(N_j=0\) the inequalities force \(N_1=0\) for \(j\ge1\). They do not by themselves force \(N_{j+1}=0\). A vanishing **absolute** error at a moving lag need not work. For example \(x^j\to0\) for every \(0<x<1\), regardless of proximity to one. I prefer (3) for unboundedly many *fixed* \(j\) per word, including the option of different subsequences of those lags for different words. Both losses must be tested together.

### Why this covers the physical spectrum

**PROVED · Conditional theorem.** At a matched refinement suppose that for each such word and arbitrarily large fixed \(j\),
\[
                 \lim N_{j+1}\le q\lim N_j,\qquad 0<q<1,        \tag{7}
\]
where \(q,d\) are common, and the limits are mesh first, then volume. It is enough for the corresponding inequalities of (3) with \(q=1/2\) to hold on a further joint subsequence converging to the same fixed readings. Then **every sector** has no spectrum in \( (0,-\log(q)/(2d))\). Conversely a gap \(m>0\) common to these sectors implies (3) for all fixed words and lags once \(e^{-2dm}\le1/4\). This converse is about a common gap. Existence of one gapped sector alone need not control an unselected periodic ensemble.

Here are details of the spectral and completeness steps. For a character \(\chi\) let \(C_\chi(r)\) be the separated reading with the reversed reflected adjoint of \(W\) on the left and \(W\) shifted by \(r\ge0\) on the right. Then
\[
                  C_\chi(r)=\int_{[0,\infty)} e^{-rE}\,d\mu_{\chi,W}(E) .
                  \tag{8}
\]
The measure is finite and positive. I give the argument since neither density of a named set of glueball fields nor uniform convergence of all thermal eigenvectors is supplied.

At fixed ordered imaginary heights the tube is a tempered distribution of all the real coordinates by sliceGrowth. In Fourier variables dual to the real times, going from the joint boundary to heights \(y_i\) multiplies it by \(\exp(-\sum_i y_i\omega_i)\), **tested with compact frequency support**, using the convention \(e^{it\omega}\) for waves. Indeed on the ray \(s y\) the Cauchy–Riemann equations give the first-order equation with multiplier \(-\sum y_i\omega_i\). Cancel it on the test side and use the boundary at \(s\downarrow0\). Differentiation at positive \(s\) is justified by Cauchy estimates on smaller ordered tubes using sliceGrowth. Passing to the limiting test uses local equicontinuity of the convergent tempered distributions (uniform boundedness on Schwartz space). This proves the formula without a growth assertion for an exponentially weighted distribution at infinity.

At the real parts of the slots equal to zero and the indicated spatial points, approximate evaluation by product Schwartz approximate identities with compact Fourier support, conjugate and reverse the left tests. For the reflected heights the multipliers on the two halves make the left tests precisely the reversed adjoints of the weighted right tests, because conjugation reverses frequency. For a real common translation \(u\) on the right, the resulting boundary pairing is \(\langle v,U(u)v\rangle\) by W0–W2, with \(v\) a smeared word. The extra imaginary translation \(r\) multiplies by \(e^{-rE}\) on its positive energy measure. This follows by Fourier transforming the real common translation, whose frequency is the sum on the right slots. Compact frequency cutoffs make that operation legitimate. Thus the approximations are positive Laplace transforms. Their masses converge by evaluation at \(r=0\), by tube continuity and its uniform real-coordinate bound. Pass to a weak subsequence on the compactified half-line. No mass escapes to infinity since the limit function is continuous at zero and monotone convergence gives its right limit there. This proves (8). If the sector has a gap, the same closed support restriction survives.

Translation invariance of the tube follows from that of its boundary by the same Fourier argument. For the mixture (6) now gives
\[
        \lim N_j=\int d\mathrm{phase}(\chi)
              \int e^{-2jdE}(1-e^{-E})^2\,d\mu_{\chi,W}(E).
             \tag{9}
\]
All these integrals are well defined. On \(x=e^{-E}\in[0,1]\), the polynomial moments are continuous in \(\chi\) by Reconstructed.characterContinuity, including the total mass. Compactness and polynomial approximation give weak continuity. In particular **full support matters**. A continuous nonnegative bump in any forbidden open energy interval with positive integral at the selected character would have positive mixture integral even if the character were an atom of measure zero.

The moments in (9) are log convex by Cauchy–Schwarz. Equivalently their successive ratios increase to the upper support edge of \(x^{2d}\) on the weighted measure when it is nonzero. For the latter statement a ratio bounded by \(q\) along an unbounded subsequence bounds all earlier ratios, and any positive mass above \(q+\epsilon\) contradicts the resulting geometric upper bound. The zero case is immediate. Thus (7) removes \(0<E<-\log(q)/(2d)\) from (8) in every character. The factor \( (1-e^{-E})^2\) has removed only \(E=0\). In the converse direction \(A_j\ge N_j-N_{j+1}\), \(B_j\le N_{j+1}\) by (5), proving the assertion including words of limiting norm zero.

For completeness, the conclusion for individual Euclidean words rules out this interval for the Hamiltonian. In the approximation proving (8), pair two *different* words. Mixed matrix elements with a smooth frequency test supported inside the interval vanish in the limit by Cauchy–Schwarz on their spectral measures and convergence of both diagonal measures. The same argument with real common translations and a Schwartz function \(g\) whose \(\widehat g(E)=\int g(u)e^{iuE}du\) is supported compactly there gives zero for the tube pairing integrated against \(g\). Convergence under the integral follows from sliceGrowth at fixed positive gaps. This gives zero at arbitrary strictly ordered imaginary times by splitting between the two groups, translating the split to zero and using arbitrary left adjoints (the token involution and coverage suffice). The integral is holomorphic throughout the ordered tube by the uniform bounds on smaller tubes. Successive identity theorems from the pure imaginary points and connectedness extend the zero throughout it.

Finally smear with arbitrary product Schwartz tests and take the joint tempered boundary. One may move the common translation onto the tests first. All Schwartz seminorms of the translated product grow at most polynomially, so the \(g\)-average is a single Schwartz test and commutes with the continuous boundary functional. With adjoint tests on the left, the resulting boundary identity is \(\int\widehat g(E)d\nu_v(E)=0\) for the actual spectral measure of **every** smeared word vector \(v\). Smooth compactly supported functions inside the interval suffice by regularity. Its spectral projection kills the word span and hence the Hilbert space by cyclicity. The cone and unique invariant vacuum identify the zero-energy subspace in a phase. The selected trace test and centering rule out a one-dimensional selected theory, since otherwise its centered two-point function would vanish by the same boundary uniqueness. The spectral theorem then gives a nonempty positive spectrum with finite infimum.

**PROVED · Massless test and quantifiers.** A nonempty open band of arbitrarily small positive energies visible to the local field algebra contradicts a common (7), however small its residue. No photon pole, centre charge, particle interpretation or power-law lower bound is needed. Conversely tensoring a finite transfer with arbitrarily many spectator states on which the chosen word acts as the identity cancels from (6). If the limiting local algebra also contains a massless spectator, its words **must** be included. A direct sum of phases poses no normalization problem in (9). This is why the first physical question is (3) in the actual word family. A proof merely obtaining (5) has restated the missing decay.


## 4. An estimate in the unmodified Wilson measure

**PROVED · End ranges.** For SU(2) the following removes two ranges from (3), including an estimate at high precision with a square-root dependence on the wall volume. It works with both outer walls present and no independence assumption for spatial columns. The weak bound holds at every coupling. The sharper statement for raw fields has an explicit fixed-volume input in §4.3.

### 4.1 A common observation and an exact loss formula

Fix one of the two losses. Denote its half-period prediction by \(u=u(X,Y)\) where \(X\) is the argument to be resampled and \(Y\) the retained end. For \(A\) these are \(X_0,X_h\). For \(B\) they are \(X_{h-d},X_{-d}\), in reverse order. Write \(V\) for the number of spatial links on \(X\), and write \(D=(X_{-d},X_h)\) as before. The marginal distribution of \(X\) given \(D\) is that of an interior section of an unmodified bridge. It is invariant under independent gauge transformations at **all its vertices**, as is the function \(u\). This does not require invariance under changing \(D\).

Let \(X(t)\) be independent Brownian blurring of each link of \(X\) on the unit three-sphere, with generator the sum \(\Delta_X\) of the Laplacians, starting from the actual \(X\). Only the measurement is blurred. Set
\[
 m_t=E[u\mid D,X(t)],\qquad V_u(t)=E|u-m_t|^2.
\]
Then \(V_u(0)=0\), \(V_u(\infty)=E|u-g|^2=:L_u\), and for \(0<t_0<t_1\),
\[
   I_u(t_0,t_1):= V_u(t_1)-V_u(t_0)
      =2\int_{t_0}^{t_1} E\|\nabla_{X(t)}m_t\|^2\,dt.          \tag{10}
\]
Indeed condition on \(D\), denote the prior Haar density on the cut by \(p\), and put \(p_t=e^{t\Delta_X}p\), \(b_t=e^{t\Delta_X}(pu)\). Then \(m_t=b_t/p_t\). Differentiate \(\int |b_t|^2/p_t\). Integrating the two Laplacians by parts leaves exactly \(-2\int p_t|\nabla m_t|^2\). Compactness, strict positivity and smooth heat kernels justify the calculation at positive times. The endpoints follow by approximation of the identity and convergence to Haar, or the spherical harmonic expansion below. This argument also gives (10) componentwise for complex \(u\).

### 4.2 The two estimates

**PROVED · High precision, \(t\) small.** Suppose the word can be replaced for its half-interval prediction by an interior random variable \(U\) bounded by \(M\), supported away from the two end slices. It can always be the word itself with a cutoff-dependent bound. I obtain
\[
                         V_u(t)\le C M^2(1+\beta)\sqrt V\,t .   \tag{11}
\]
The estimate does not require regularity of \(U\). It does not use a Poincaré inequality for the four-dimensional measure.

First drop the conditioning on the extra end in \(D\) to upper-bound the loss, retaining \(Y\). Call the two mirror readings \(U_1,U_2\), with the reflection on configurations taken **without** conjugating values here. Their common conditional mean at \(X,Y\) is \(u\). Put \(v(x,y)=E[u\mid X(t)=x,Y=y]\). Given \(X,Y,X(t)\) the two readings are independent. Consequently
\[
 E[(U_1-v(X(t),Y))\overline{(U_2-v(X(t),Y))}]
                = E|u-v(X(t),Y)|^2 .
\]
For the upper bound use instead the test function \(u(x,y)\) itself at the blurred argument, which is allowed by least squares. For this **fixed** test the corresponding product has expectation zero with the unblurred argument. The two interior readings do not use the blurred links. Thus the required loss is at most
\[
         4M^2\|e^{t\Delta_X}w-w\|_1
                 \le 4M^2t\|\Delta_X w\|_1,
\]
where \(w\) is the **full normalized Wilson density**, with all other links retained as arguments. The inequality follows by integrating the heat equation and \(L^1\) contraction. This is an estimate on the joint law. Applying a separate absolute error at each link would lose a power of the side.

For a wall link \(e\), write \(R_e=\Delta_e w/w\). Haar integration gives \(E[R_e\mid\text{all other links}]=0\). On the actual conditional sphere the density is proportional to \(e^{a x_1}\) after rotation, \(0\le a\le6\beta\), by the six Wilson staples. Thus
\[
                  R_e=a^2(1-x_1^2)-3ax_1 .
\]
Its conditional second moment is at most \(C(1+\beta)^2\). For \(a\le1\) use the formula. For \(a>1\), \(z=a(1-x_1)\) has density proportional to \(e^{-z}z^{1/2}(2-z/a)^{1/2}\) on \([0,2a]\), by the sphere area element. The normalizer has a uniform lower bound from \([0,1]\), giving a bounded second moment of \(z\), and \(a^2(1-x_1^2)\le2az\). If \(e\ne e'\) share no plaquette, \(R_{e'}\) is a function of the links other than \(e\), hence \(E R_eR_{e'}=0\). Each row has at most 19 possibly nonzero terms including itself. Cauchy–Schwarz now gives
\[
        \|\Delta_X w\|_1^2\le E\left|\sum_{e\in X} R_e\right|^2
                                   \le C(1+\beta)^2 V .
\]
This proves (11). The same calculation for a changed action must justify the conditional moment and locality again. A globally coupled hidden variable integrated out of the action generally invalidates the zero cross terms.

**PROVED · Low precision, \(t\) large.** There is an absolute \(C\) such that for all large \(t\), with spatial periods at least four,
\[
                 L_u-V_u(t)\le
       \min\{1,\sqrt{\exp(C V e^{-24t})-1}\}\ L_u .            \tag{12}
\]
No sup norm of an insertion enters. The first four-link cycle is what gives 24 with this heat convention.

To see this, average the observation kernel at input \(x\) over its gauge orbit, obtaining a Haar density \(k_x\) on the reports. This leaves the experiment for the invariant signal unchanged. Its squared \(L^2\) norm is the integral over independent vertex gauges \(g\) of
\(\prod_{e=ij} K_{2t}(x_e,g_i x_e g_j^{-1})\), by the heat semigroup and invariance. The nonconstant part of one factor has sup norm \(\le C e^{-6t}\) for \(t\ge1\). Indeed restrictions of degree \(l\) homogeneous harmonic polynomials in four variables have eigenvalue \(-l(l+2)\) by the polar Laplacian, and dimension \((l+1)^2\) by subtracting degree \(l-2\) polynomials. Harmonic decomposition follows by applying the Laplacian successively to multiples of radial powers (on \(r^{2i}\) times a degree \(l\) harmonic the coefficient is \(4i(l+i+1)\)); polynomials are dense on the sphere. Each projection has constant diagonal equal to its dimension by rotations, bounding every entry by Cauchy–Schwarz. Summing the nonconstant heat series proves the bound.

Expand by subsets of edges. A vertex of degree one kills the term by Haar integration. Every remaining nonempty connected component has at least four edges by the girth of the graph. The number of connected sets of \(l\) edges is at most \(V C_0^l\) since doubling the edges allows a walk of length \(2l\) from a vertex, with at most six choices per step. Summing over unordered collections of components, allowing extra overlaps in the upper bound, gives
\[
               \sup_x\int (k_x-1)^2\le e^{C V e^{-24t}}-1 .
\]
In particular the total variation diameter of the report channel is bounded by the factor in (12), by Cauchy–Schwarz with the common Haar reference.

For clarity on rare inputs, compose this channel with resampling the input conditional on the report, at fixed \(D\). The return is positive self-adjoint in the prior \(L^2\) since its form is the squared prediction norm. Its rows have TV diameter at most that of the first channel. If this is \(\delta\), oscillation of a bounded function contracts by \(\delta\) at every return, by subtracting its minimum and integrating against the difference of rows. For centered bounded real inputs the \(n\)-th spectral moment is therefore at most \(\|u\|_1\operatorname{osc}(u)\delta^n\). There is no spectral support above \(\delta\), first for these inputs, then for all centered inputs by density. Apply to \(u-E(u\mid D)\), separately on real and imaginary parts, and integrate in \(D\). This proves (12).

### 4.3 Applying these bounds to the right readings

**PROVED · Finite and conditional cutoff versions.** One may always choose \(t_0\) with \(M^2(1+\beta)\sqrt V\,t_0\to0\) and \(t_1=(\log V+\omega)/24\) with any \(\omega\to\infty\). For (11) with no raw sup cost, here is a more useful variant. Assume just at each fixed sufficiently large physical period \(2h\), for the particular coefficient and spacing, the log cross ratio of the ordinary kernel at the fixed positive buffers used below is bounded independently of mesh. This is the form of [2615 S3](record/ym4d-opus56-free/snapshots/unwind-20261224.md#L725) one would need. That result is conditional on its own construction inputs. I do not identify its \(a_0(\beta)\) with the comparator's denominator from the leading logarithm. This variant needs the stated bound on the actual sequence.

Normalize the transfer by its top eigenvalue per step. Its positive unit eigenfunction \(\Omega\) exists by compactness, taking a modulus and using the strictly positive kernel. Integrating the cross-ratio bound against \(\Omega\) at the two spare endpoints gives
\[
 c_h\Omega(x)\Omega(y)\le T_v(x,y)\le C_h\Omega(x)\Omega(y)
\]
at the required buffers \(v\) and for any longer interval by convolution. In particular the normalized trace at \(2h\) is bounded. Constants may depend on the fixed placements. Take inside the half an interval of length \(h/2\) containing the word strictly inside, with additional positive margins on both sides before reaching the ends of the half. This is possible for fixed \(j\) and sufficiently large \(h\), separately for the two placements. If the starting point needs rounding on an odd denominator, keep all buffers bounded away from zero. The length itself is exact by periodFour. Let \(J_F\) be the kernel inserting \(F_j\) on this shorter interval. Then
\[
 \|J_F\|_{\rm op}^4\le\operatorname{Tr}[(J_F^*J_F)^2]\le C_{h,W,j}.
\]
The trace divided by the partition function is a sum of separated four-word correlations on the **original** torus, obtained by alternate reflection and ordinary concatenation. Each term has a fixed-period limit. No square of a field at one site was inserted. Use two positive buffers to extend this interval to one still strictly inside the half. Its numerator \(T_v J_F T_w\) is bounded pointwise in modulus by \(C_{h,W,j}\Omega(x)\Omega(y)\) by the row and column \(L^2\) bounds. Divide by the ordinary denominator for the same length. The resulting bounded conditional expectation can serve as \(U\) in (11) by nesting. This proves that the short-noise cutoff
\[
                t_0=\frac{1}{(1+\beta)\sqrt V\log(2+V)}
                  \tag{13}
\]
works on that hypothesis, without any physical-volume uniformity. Without the extra hypothesis use for example (13) divided by \(1+\|F_j\|_\infty^2\), finite by continuity and compactness.

**PROVED · What remains.** In (3) one may replace \(A,B\) by **just** \(I_f(t_0,t_1), I_b(t_0,t_1)\). The high-precision error vanishes at fixed period. The other error is relative to a loss bounded by \(N_j\) or \(N_{j+1}\), finite in the ordered limit. Thus the new integrals require control only in the indicated interval. These estimates concern the actual signals and both retained walls. They do not give any positive lower bound on the fraction erased there. In particular local score cancellation and gauge invariance also occur for massless controls. What such a control with visible light **cannot** have is the common positive margin between the two integrated responses, by (5)–(9). One cannot reverse either end estimate to get that margin.


## 5. A cheaper test on a whole run of ordinary walls

**ARGUED · Direction I would fund with the remaining time.** The two changing ends in (3) can make the comparison unnecessarily hard. Keep \(X_h\) fixed throughout a run. The surviving prediction is now monotone in squared norm. The cost of the simplification is a density issue for the **dual** measurements. Here is the precise cost and a way to avoid asking for any approximation rate.

### 5.1 One nested sequence

**PROVED.** For the same \(F\), now unshifted, put
\[
 p_i=P_{-id,h}F,\qquad v_i=E|p_i|^2,\qquad
 \ell_i=E|p_i-p_{i+1}|^2 .
\]
In everything that follows fix any finite run before taking limits. By exterior conditioning,
\[
 v_0=N_0,\quad v_i\le N_i,\quad
 v_i-v_{i+1}=\ell_i
 = E\operatorname{Var}(p_i\mid X_{-(i+1)d},X_h).              \tag{14}
\]
The comparison uses inclusion of \([-id,h-id]\) in \([-id,h]\). In particular there is **no** change of sign in (14). The single retained wall does not give a positive floor in the ordered limit. Indeed for any \(R(X_h)\) of unit ordinary \(L^2\) norm, reflection positivity about \(-jd,h-jd\) gives
\[
                   |E\bar R F|^2\le N_j .
\]
For fixed \(j>0\) and large \(h\), the two variables are in opposite halves, and the reflected norm of \(R\) is at most one by ordinary Cauchy–Schwarz. Take the supremum, both limits and then \(j\to\infty\) in (9). This uses no gap.

Equation (10) and bound (12) apply to every \(\ell_i\), using \(u=p_i\), \(D=(X_{-(i+1)d},X_h)\). For (11) on unequal intervals there is a short replacement for the mirror argument. Take any interior \(U\) bounded by \(M\) with prediction \(p_i\). Among predictors \(z\) from the old end links the score \(E(2\operatorname{Re}\bar U z-|z|^2)\) is maximized by \(p_i\). Use that same function at the blurred end. Its score decreases by at most \(3M^2t\|\Delta_Xw\|_1\), by the same joint-density calculation. This decrease equals \(E|p_i-p_i(X(t),X_h)|^2\) by conditioning on the old ends and the independent noise. Extra information \(D\) only improves prediction of \(p_i\). This proves the variant of (11), and the bounded surrogate inside the original half in §4.3 still works by nesting. Write \(I_i\) for this middle integral. In particular
\[
        0\le I_i\le\ell_i,\qquad \ell_i-I_i=o(1)              \tag{15}
\]
at every fixed index, with exactly the cutoff options of §4.3. No estimate on the time needed to mix a pinned chain entered this proof.

### 5.2 How to use a small surviving norm without squaring a raw field

**ARGUED · Input D, discharged for the needed grid in §5.4.** For each \(F\) under test ask for readings \(U_m\) supported strictly inside a bounded positive-time interval fixed for each \(m\), allowed to depend on the mesh and period, such that
\[
 \limsup_h\limsup_a\|U_m\|_2\le M_m<\infty,\qquad
 \limsup_h\limsup_a\|P_{0,h}(F-U_m)\|_2\le\epsilon_m\longrightarrow0.   \tag{16}
\]
Here and below the shorthand limits are along the chosen refinements. There is no constraint on the growth of \(M_m\). A bounded approximation in reflection norm suffices. [One coupling, step 7](drafts/one-coupling.md#L1639) reports such estimates for letters in a construction with its own grids and auxiliaries. [The check of 2558-I, imports](record/library/plan-2558-I-astra63-check.md#L40) explicitly imports a related premise. I do not infer (16) from those reports or from the abstract comparator alone. It is unnecessary for §3.

**PROVED · Reduction.** Subject to (16), the common sector gap is equivalent to existence of fixed \(d>0,\rho<1\), \(0<\rho\), such that for each \(F\) there is \(C_F<\infty\) with
\[
           \limsup_h\limsup_a v_i \le C_F\rho^{2i}
                   \quad\text{for all fixed } i\ge0 .         \tag{17}
\]
It suffices for the upper bounds to hold at simultaneous limit points for all indices of a word, on any diagonal retaining the separated readings and (16). The gap obtained is at least \(-(\log\rho)/d\). Necessity follows from (9) and (14) with \(\rho=e^{-dm}\) for common gap \(m\).

For sufficiency let \(\nu\) be the positive measure of (9) including the difference multiplier, pushed to \(x=e^{-dE}\). Reflection and translation give the limiting Gram matrix \(\int x^{i+j}d\nu\) of the \(P_{0,h}F_i\), including unequal indices. For each \(m\) extract simultaneous limits
\[
 c_l=\lim E[(\Theta U_m)\tau_{ld}F]
     =\lim E[(\Theta\tau_{ld}U_m)F] ,\qquad l=0,1,\ldots .
\]
A countable diagonal is sufficient since all mixed pairings are bounded by reflection Cauchy–Schwarz. The last left insertion lies in the exterior of \([-ld,h]\) once \(h\) is large, so by **ordinary** Cauchy–Schwarz
\[
                       |c_l|\le M_m\sqrt{C_F}\rho^l .
\]
By **reflection** Cauchy–Schwarz for the difference \(U_m-F\), for every polynomial \(P(x)=\sum a_l x^l\),
\[
             \left|\sum a_l c_l-\int P\,d\nu\right|
                        \le\epsilon_m\|P\|_{L^2(\nu)} .
\]
Hence \(c_l=\int x^l g_m\,d\nu\) with \(\|g_m-1\|_2\le\epsilon_m\), by density of polynomials and Hilbert space duality.

There can be cancellations in this **complex** measure. To handle them, its Cauchy transform \(\int (z-x)^{-1}g_m(x)d\nu(x)\) equals \(\sum_{l\ge0} c_l/z^{l+1}\) initially outside the unit disk. That series is analytic for \(|z|>\rho\). By continuation from above and below it gives the same values through the real interval \((\rho,\infty)\). Subtract the values at \(t-i\eta,t+i\eta\), divide by \(2\pi i\), and integrate against a smooth test compactly supported in that interval. The limit is zero by continuation and is also the integral of the test against \(g_m\,d\nu\), by the Poisson approximate identity \(\eta/(\pi(s^2+\eta^2))\). Thus \(g_m=0\) there \(\nu\)-almost everywhere. Consequently \(\nu((\rho,1])\le\epsilon_m^2\). Let \(m\to\infty\), and apply the coverage proof of §3. This argument never sends \(m\) to infinity at a rate chosen as a function of lag. An estimate on a sparse set of signed moments would not justify the continuation.

**PROVED · Smaller input if needed.** It even suffices that the limiting functions \(g\) from exterior \(L^2\)-bounded duals separate the high-\(x\) interval in the sense that they have no common zero set there of positive \(\nu\)-measure, using a countable family on one diagonal. Each vanishes there by the same argument. This weaker hypothesis must still be earned. Merely bounding the reflection norm of a dual does not bound its ordinary cost.


### 5.3 A single variance inequality with room in the constants

**GUESS for Wilson · Main test.** Fix \(d\) and choose \(r>1,\ C\ge1\) such that \(C(1-1/r)^2\le1\). For \(k\ge1\) set \(w_0=1,\ w_i=r^i-r^{i-1}\) for \(i\ge1\), and set
\[
 H_k=\sum_{i=0}^{k-1}w_i p_i.
\]
On the original torus ask for
\[
 \boxed{\displaystyle
       E|H_k|^2\ \le\ C\sum_{i<k} w_i^2 I_i+o(1).}           \tag{18}
\]
Only one combination per word and length is tested. The same \(C,r,d\) must work throughout. The additive error tends to zero for each fixed word and \(k\). The readings have mean zero by translation. One can use \(\ell_i\) in place of \(I_i\) by (15). In particular *any finite constant* uniform for \(r\) sufficiently close to one would do. This is a demand for control of the sum by the separate losses, in a **single** ensemble. There is no product of mean likelihoods.

**PROVED · Exact price and converse.** The differences \(p_i-p_{i+1}\) are orthogonal to one another and to \(p_k\). The coefficient of the \(i\)-th difference in \(H_k\) is \(r^i\). Consequently, with \(\alpha=(1-1/r)^2\),
\[
 \begin{aligned}
 E|H_k|^2 &= \ell_0+\sum_{1\le i<k}r^{2i}\ell_i+r^{2(k-1)}v_k,\\
 \sum_{i<k}w_i^2\ell_i&=\ell_0+\alpha\sum_{1\le i<k}r^{2i}\ell_i .
 \end{aligned}
\]
Thus (18) implies
\[
 r^{2(k-1)} v_k+(1-C\alpha)\sum_{1\le i<k}r^{2i}\ell_i
                    \le (C-1)\ell_0+o(1).                    \tag{19}
\]
In particular (17) holds with \(\rho=1/r\) and a constant depending only on \(C,r,\lim N_0\). With (16) this gives the threshold \(\log r/d\).

Conversely a common gap \(m\) allows \(d\) so large that \(\lambda=e^{-dm}\le1/4\). Use \(r=2,C=3\). By (14) and (9), \(\limsup\sqrt{v_i}\le\lambda^i\sqrt{\lim N_0}\); the triangle inequality gives
\[
 \limsup\|H_k\|_2\le
       \left(1+\frac{\lambda}{1-2\lambda}\right)\sqrt{\lim N_0}
                 \le \tfrac32\sqrt{\lim N_0}.
\]
Yet \(\liminf I_0\ge(1-\lambda^2)\lim N_0\), and \(9/4\le3(15/16)\). Also \(C\alpha=3/4\). This direction needs no (16). The constants show precisely how little of the local prediction loss one needs to pay for. Uniform exponential control conditional on every pin, or of all modes of a replica generator, is absent from both directions.

**PROVED · A sufficient local implementation, with a warning.** Let \(\mathcal D_i(H)\) be the mean conditional variance on redrawing the *open* interval \((-(i+1)d,-(i-1)d)\) from its actual Wilson bridge, keeping everything else. Only the \(i\)-th argument in the sum changes. As \(p_{i+1}\) is fixed outside,
\[
       \mathcal D_i(H_k)=w_i^2\mathcal D_i(p_i)\le w_i^2\ell_i .
                                                                  \tag{20}
\]
So one can try a restricted Poincaré estimate \(E|H_k|^2\le C\sum_{i<k}\mathcal D_i(H_k)+o(1)\). It implies (18). The converse proof for (18) does **not** give this version. Pinning the opposite neighbor can remove variance. A useful falsification is to bound \(\sum\mathcal D_i(H_k)\) from above by \(o(E|H_k|^2)\) at some fixed \(k\) of positive limiting norm. Failure there would only kill this implementation. At \(k=1\), (18) itself is the falsifiable criterion \(I_0\ge N_0/C-o(1)\), a loss on moving the near wall. It does not ask for mixing of an entire annulus.

**PROVED · Why finite length alone fails.** For a stationary reversible two-state chain with fair signs and \(E[S_{i+1}\mid S_i]=xS_i,\ 0<x<1\), take a one-sided prediction \(p_i=x^i S_{-i}\), with any nonzero common scalar from a time difference suppressed. Here \(v_i=x^{2i},\ \ell_i=(1-x^2)x^{2i}\). Given both neighboring signs, a mismatch gives conditional mean zero at the middle and agreement gives absolute mean \(2x/(1+x^2)\), by multiplying the two transition probabilities. Agreement has probability \((1+x^2)/2\). Thus \(\mathcal D_i(p_i)=\ell_i/(1+x^2)\). This example checks the direction of (20) and shows how any proposed \(k=1\) constant must blow up as \(x\uparrow1\). A decreasing sequence \(v_i\) itself is very weak. A bound for one nonzero time difference can be uniform in volume while entirely missing another arbitrarily slow signal.


### 5.4 Resolving the approximation issue on the published lattice

**CITED · Stronger input found inside the November construction.** One can discharge (16) for a sufficient dense family, using **more** than the public interface in §3. The pointer was [§§67, 95 and (599) of the earlier build](record/ym4d-fresh-attack-astra63/build.md#L9848). That author uses a reflected pair for a single shear. Here is the source chain I used and the extension to ordered products. Paths below are relative to [November lean](_releases/OpenAI-YM-20261104/lean/). These are citations to the declarations, without a kernel replay of their dependencies.

* [YangMills/WilsonProof/Construction.lean, matchedRun](_releases/OpenAI-YM-20261104/lean/YangMills/WilsonProof/Construction.lean#L95) and [PublishedLattice.lean, lines 11–26](_releases/OpenAI-YM-20261104/lean/YangMills/WilsonProof/PublishedLattice.lean#L11) use the very family of \(E.\mathrm{paths}\), with family equality by reflexivity. [NativeLattice.lean, wilsonFamily](_releases/OpenAI-YM-20261104/lean/YangMills/PerturbativeMatching/NativeLattice.lean#L12) takes its actual beta and the tokens and insertions of that family. The insertion is seen in YM/Extraction/LatticeFamily.lean, lines 20–26.
* [YM/Integration/WilsonGraphPaperCorrelations.lean, ConstructionFor and construction](_releases/OpenAI-YM-20261104/lean/YM/Integration/WilsonGraphPaperCorrelations.lean#L57) and YM/SignedWilsonExpansion/Public/World.lean, Construction give a Legato Run. Take Makes and the **first** projection of Run.again in [YM/FullVolume/Cross.lean, lines 30–75](_releases/OpenAI-YM-20261104/lean/YM/FullVolume/Cross.lean#L30). Thus tabs and scrim apply to this very family without making a new selection.
* Use [YM/MergeProof/South/FinalG.lean, inTime](_releases/OpenAI-YM-20261104/lean/YM/MergeProof/South/FinalG.lean#L47) with each basis coefficient at grade \(b\), \(J\ge\mathrm{ref}(b)\), the auxiliary level chosen by Stock.Tabs.chosen at \(1,J\) as in grilled, and full order. The basis is real for star by swatch_plain and spans by seen_combination in YM/Push/GRID_APPROXIMATION/Palette.lean, lines 19–26 and 84–90. [Origin, YM/Next/UV_STRESS/Atom.lean](_releases/OpenAI-YM-20261104/lean/YM/Next/UV_STRESS/Atom.lean#L30) supplies a gauge invariant interior substitute \(B\), bounded uniformly at fixed grade, coefficient, cell level and accuracy, with rootTest of the difference at most that accuracy. Extraction/Orders.lean, late and late_refine put this on ordered tails as needed.
* Use [YM/Cells/Certificate.lean, Seam and laws](_releases/OpenAI-YM-20261104/lean/YM/Cells/Certificate.lean#L14), [Packing.lean, center and seamless](_releases/OpenAI-YM-20261104/lean/YM/Cells/Packing.lean#L28), and [Tiling.lean, copy_formula, copy and rootTest](_releases/OpenAI-YM-20261104/lean/YM/Cells/Tiling.lean#L65). For interior \(Z\) at the origin let \(R(Z)=|E\prod_c\mathrm{copy}_c Z|^{1/\#\mathrm{cells}}\). A product of prescribed copies of **different** interior variables has absolute expectation at most the product of their \(R\)'s, taking 1 in unused cells. The root is subadditive. Every lattice token is interior on the fine tail by its fixed stencil, gauge invariance and continuity (YM/Source/Construction.lean, lines 103–126). By linear combination, \(R(O-B)\le\delta\) holds for complex tokens too, since scalar multiplication multiplies \(R\) by the modulus. In particular \(R(O)\) is uniformly bounded on that tail, by first requesting accuracy 1. The resulting bound **does not grow as the later accuracy improves**.

**PROVED from these citations · Using a site plane despite the link tiling.** It suffices to use words with coordinates in \(2b_J\mathbb Z\) in each direction for some sufficiently large \(J\), \(b_J\) the coarse physical mesh. Take times at least \(2b_J\) and distinct. The nested grids have dense union and can be refined for any finite list of grades. By [YM/Lattice/Scale.lean, Schedule and toDepth_odd](_releases/OpenAI-YM-20261104/lean/YM/Lattice/Scale.lean#L21), \(n=b_J/a\) is odd, the numbers of cells in the torus are even, and integer physical shifts are multiples of \(b_J\). Begin with a word on this grid translated by any fixed nonnegative integer \(s\) in time. Center the tiling at \(s\). Its occupied indices are even in every coordinate. They are pure translates of the original cell. Give each letter its bounded substitute in that cell. Call the difference of the two products \(D'\).

Reflect in the two link planes at times \(+b_J/2,-b_J/2\) and denote the conjugate reflections by \(\Theta_+,\Theta_-\). For a letter with relative time index \(2u\) its reflected index is
\[
                  \pm1-2s/b_J-2u .
\]
It is odd, with spatial indices still even. This is exactly the prescribed reversed, conjugated copy. In fine coordinates the copy bias \(n-1\) cancels twice the setback \((n-1)/2\). There is no shared cell between a word and its mirror or between distinct letters on the same side. In each side of \(E[(\Theta_\pm D')D']\), telescope the product difference one letter at a time. Each of the at most \(l^2\) terms for word length \(l\) has **two** root costs at most \(\delta\). All remaining roots are at most some fixed \(K\ge1\), by the accuracy-1 bound and subadditivity for \(\delta\le1\). Therefore
\[
         0\le E[(\Theta_\pm D')D']\le l^2 K^{2l-2}\delta^2 .
\]
The desired reflection in (6) is at a **site**, where that array argument alone would have the wrong parity. Both \(D'\) and \(\tau_{b_J}D'\) are inside the positive half for the plus plane eventually. Since \(\Theta_+\tau_{b_J}=\Theta_0\), link reflection Cauchy–Schwarz gives
\[
 E[(\Theta_0D')D']\le
       \sqrt{ E[(\Theta_+D')D']\ E[(\Theta_-D')D'] } .         \tag{21}
\]
For the second factor translate the whole pairing back by \(b_J\). Thus the physical projection error is at most \(lK^{l-1}\delta\). Apply separately at \(s=jd\) and \(s=jd+1\) and subtract the substitutes. This proves (16), even with a uniform sup bound for each accuracy. No estimate of a contact moment is required. The resulting support stays in a fixed positive interval.

For the gap, apply §§3 and 5.2 to these grid words. In each sector the separated tube readings are continuous in positions, so the diagonal Laplace transforms converge at all \(r\ge0\) as grid positions tend to arbitrary ordered ones. Equivalently take the moments on \(e^{-E}\in[0,1]\), including the total mass, and approximate continuous tests by polynomials. The common closed spectral support restriction passes to every ordered word. The rest of the density argument in §3 is unchanged.

**PROVED · Payoff for §4.** For these words (13) now works on the cited published family **without S3**. At fixed accuracy use the bounded substitute for the appropriate translate, then apply (11). The square root of \(V_u(t)\) is the norm of a projection error, hence changes by at most the second norm of the change in \(u\) on the original law. This is at most the error of (21) summed over the two placements, also for \(p_i\) by nesting and for \(b\) by translation. Take both limits, then send the accuracy error to zero. Thus for SU(2) the middle integral (18) on this dense grid with precisely (13) and (12) suffices and is necessary for a common gap with suitable constants. For other simple groups on the cited construction the same conditional equivalence uses \(\ell_i\) itself. Only the explicit noise estimates here use the quaternion calculation.


## 6. A Wilson estimate for the proposed inequality

**PROVED · One projection, including a nonzero range of couplings.** Put open slabs of radius \(d/2\) about each of the \(k\) near walls in (18), rounding the dividing planes between neighboring walls to the same lattice cut on both sides. Fix \(k\) and take the period large and the mesh fine enough that each central wall is strictly inside and \(Y=X_h\) lies outside the slabs. Denote all open interiors by \(S\), and all remaining links except \(Y\) by \(Q\). In particular all dividing spatial walls are in \(Q\). Given \(Q,Y\) the interiors are independent. With \(H=H_k\), put
\[
     J=E\operatorname{Var}(H\mid Q,Y)
       =\sum_{i<k}w_i^2 E\operatorname{Var}(p_i\mid Q,Y)
       \le\sum_{i<k}w_i^2\ell_i.                               \tag{22}
\]
For the inequality first condition on all but slab \(i\), which gives the same variance for \(p_i\) as conditioning on \(Q,Y\). The predictor \(p_{i+1}\) is then fixed. The identity needs no approximation. It is unaffected if the observable itself originally occupied a redrawn slab, since its *prediction* uses only two walls. Thus a sufficient one-step input for (18) is
\[
 E|E(H\mid Q,Y)-E(H\mid Y)|^2
     \le (1-\gamma) E|H-E(H\mid Y)|^2 +o(1),\quad
             \gamma>0,\quad (1-1/r)^2\le\gamma.                \tag{23}
\]
Indeed \(E(H\mid Y)=r^{k-1}E(F\mid Y)\) vanishes in second norm in the ordered limits at fixed \(k\) by §5.1. Take \(C=1/\gamma\). This version has even more pins than (20). I separate its proof at small coupling from its potential use on a scale of order one.

For SU(2) Wilson, at **every finite size** as above, with
\[
                b=18\tanh\beta<1,
\]
(23) holds with \(\gamma=1-b^2\) and zero error, uniformly in \(Y\). Here \(\beta\) multiplies the real quaternion component per plaquette. The proof gives a way to locate the failure at large coupling.

Changing just one other link in the full conditional density at a link changes its log unnormalized weight by a function with range at most \(4\beta\) if the two share a face, zero otherwise. Lattice sides are at least four. For two normalized densities with ratio in \([a,A]\), \(0<a\le1\le A\), the total variation is at most \((A-1)(1-a)/(A-a)\) when \(A>a\), by the chord upper bound on the positive part at 1. For fixed ratio \(A/a=t^2\) this is at most \((t-1)/(t+1)\), by \(t^2 a+1/a\ge2t\). This proves the one-link bound \(\tanh\beta\). For several changes add the bounds by the triangle inequality. There are at most \(6\cdot3=18\) other links in the faces.

Here are details for entire blocks, since a sum of individual link variances would lose the desired uniformity. Fix the common \(Y\). For any pair of boundary laws coupled with each site disagreeing with probability at most \(D\), couple the conditional draws inside a block as follows. First draw each whole interior in its own conditional equilibrium. Sweep its sites in a fixed order, coupling the two single-site conditionals by their common mass and drawing the remainders separately. All marginals stay correct, and this is measurable by the density formulas. When the current maximum interior disagreement probability is \(z\), each updated site has disagreement at most \(b\max(D,z)\), by the preceding influence estimate averaged over the coupling. After \(m\) full sweeps the maximum is at most \(\max(bD,b^m)\), by induction since the old bound enlarged to at least \(bD\) is preserved during a sweep. Thus the new block has disagreement at most \(bD\) per site, up to arbitrarily small error. The block can be disconnected. There is no prefactor for its size in this assertion.

On \(S\) run the return which samples \(Q\) and then \(S\) conditionally. Starting from any two \(S\)'s, after \(j\) returns the discrepancy at each site can be made at most \(b^{2j}\) plus arbitrarily small error. The oscillation of the return applied \(j\) times to a bounded test is at most \(\#S\, b^{2j}\) times its original oscillation by a union bound. The factor \(\#S\) disappears upon taking the spectral edge at **fixed finite size**. Indeed the return is positive self-adjoint, with quadratic form the squared norm after conditioning on \(Q,Y\), and the moment argument of §4.2 gives spectral upper bound \(b^2\) off the conditional constants. Apply to \(H-E(H\mid Y)\) at each \(Y\) and integrate. This proves (23).

**FAILED · Applying this proof at the physical cutoff.** The link bound exceeds one on the desired trajectory. A small change of a single staple can move a sharply concentrated conditional distribution by many of its own widths. Even the true worst one-neighbor coefficient tends to one. Set the five other staples equal to 1 and turn the sixth from 1 to a fixed imaginary unit by its private opposite link. The two conditional laws concentrate at different directions, \(1\) and \((5+\mathbf i)/\sqrt{26}\), as is seen by comparing a cap at the maximum with its complement outside a slightly larger cap. The same construction works for each choice of neighbor by taking the other links to be identities and using that two different incident faces share no other link. Thus optimizing the worst one-link influence matrix still fails. This does not refute (23), which only measures the actual \(H\) after one block projection. Nor does the small-\(\beta\) result put a point on the physical continuum trajectory.


### 6.1 Turn the lower bound around

**PROVED · A second, equivalent target.** There is a way out of having to show a fixed fractional loss at all intermediate scales. In (14) the residual at infinity is **known to vanish without a gap**, since \(v_j\le N_j\) and (9) tends to zero. Put \(R>1\), with any fixed \(d\), for instance 1. Ask for
\[
 \boxed{\displaystyle
    \text{for each grid word }F,\quad
    \sup_{k\ge1}\limsup_h\limsup_a
          \sum_{i=0}^{k-1} R^{2i}\ell_i \le C_F<\infty .}       \tag{24}
\]
Only \(R,d\) are common. For SU(2) replace \(\ell_i\) by \(I_i\) if desired. This is an **upper bound** on responses. It permits any finite cost at the entrance and an arbitrary delay depending on the operator. It gives (17) with \(\rho=1/R\), because for fixed \(j<k\)
\[
       v_j\le N_k+R^{-2j}\sum_{i=j}^{k-1}R^{2i}\ell_i .
\]
Take the limits, then let \(k\to\infty\). Conversely a common gap \(m\) gives (24) for every \(1<R<e^{md}\) by summing the geometric series from (9). There is no claim for the endpoint. In particular no uniform summability over the *words* is needed. Having a different \(R_F>1\) for each word does not give this proof.

**PROVED · A dual for (18) or (24) using only the Wilson action.** On the open interval from \(-(i+1)d\) to \(h\) take a real smooth vector field \(V_i\) in the link variables with both boundary walls frozen. Coefficients may depend on all links there and the pins. Write \(S\) for the action, with density proportional to \(e^{-S}\), and
\[
        Z_i=\operatorname{div} V_i-\nabla S\cdot V_i,\qquad
        L_i(V_i)=E[p_i Z_i].
\]
Use complex test fields by linearity. Then \(E(Z_i\mid D_i)=0\) with \(D_i=(X_{-(i+1)d},X_h)\). For any real weights \(t_i\) and finite run,
\[
  \sum_i t_i^2\ell_i =
   \sup_{\sum E|Z_i|^2\le1}
              \left|\sum_i t_i L_i(V_i)\right|^2 .             \tag{25}
\]
The right side is a lower certificate for a chosen perturbation. For an upper certificate one must control **all** such tests, or an explicitly dense set. To prove equality, the orthogonal complement of the divergences in the bridge space consists exactly of functions of the pins. Indeed multiply a test field by \(e^S\) on the finite product and by arbitrary smooth pin functions, then integrate by parts. An annihilator has all distributional first derivatives along the open links zero. In a coordinate patch this means a constant in the open variables, by mollification on smaller patches. A countable patch cover and connectedness of the product group identify the constants for almost every pin. The converse follows by integration of a divergence. Products of smooth tests in the pins and a countable dense set of compactly supported smooth tests on each patch suffice for this argument. Closed span and ordinary Hilbert space duality give (25). All weights at finite cutoff are strictly positive and smooth. There is no uniform elliptic estimate hidden in the density assertion.

The numerator can be computed using a signed Wilson covariance. Only derivatives on the wall \(X_{-id}\) act on \(p_i\). With \(S_+\) the part inside its interval up to \(h\), differentiation of the conditional quotient gives
\[
      L_i(V_i) =
       E\left[E(V_i^{\rm wall}\mid X_{-id},Y)\cdot
                 E((F-p_i)\nabla_{\rm wall} S_+\mid X_{-id},Y)\right].
                                                                  \tag{26}
\]
There is no derivative of \(F\) there. This formula uses the minus sign from integrating by parts and a second one from differentiating \(e^{-S_+}\). Pure wall terms cancel. In SU(2) the derivative is a sum of the oriented staples on the inside of the wall, times the Wilson coefficient with the action sign. For a real field \(V\) the price has the exact form
\[
 E Z^2=E\left[\operatorname{Tr}((\nabla V)^2)
                    +(\operatorname{Ric}+\nabla^2 S)(V,V)\right].      \tag{27}
\]
Indeed write \(E Z^2=-E V^j\nabla_j Z\), commute the derivatives in \(\nabla_j\nabla_i V^i=\nabla_i\nabla_j V^i-\mathrm{Ric}_{kj}V^k\), and integrate the \(i\)-derivative by parts against the density. The two terms containing \(\nabla S\) times \(\nabla V\) cancel. Use orthonormal frames at a point, summing over all open link directions. For complex vectors sum the costs of real and imaginary parts. The trace in (27) is \(\sum_{ij}\nabla_i V^j\nabla_j V^i\). Replacing it by a sum of absolute squares, or taking absolute values of plaquette terms, can charge motions along almost flat directions at their full bare stiffness.

Thus (18) asks for a witness in (25) with \(t_i=w_i\) and squared response at least \(E|H_k|^2/C-o(1)\). Equation (24) asks for uniform boundedness of the same functional with \(t_i=R^i\). The former permits an explicit trial direction. The latter tolerates arbitrarily weak initial loss. Neither formulation needs another continuum construction.

### 6.2 What a thin perturbation necessarily misses

**PROVED · An obstruction within this approach.** Interpolate the nested setup along the mesh by \(p(s)=P_{-s,h}F,\ v(s)=E|p(s)|^2\), \(s\ge0\) of bounded physical size. For *any* score in (25) confined to the open region \((-s-b,-s+b)\), \(0<b\le d\) on the mesh, one has
\[
       |E[p(s)Z]|^2\le E|Z|^2\,[v(s)-v(s+b)] .                 \tag{28}
\]
The coefficients may see the rest of the bridge. Integration over the varied links gives conditional mean zero given their exterior. In particular \(p(s+b)\) is fixed. Subtract it and use projection orthogonality. For \(b=ma\) and a run of \(n\) consecutive starting positions \(s=s_0+ja\), the **sum of the optimal right-hand differences** is at most \(m v(0)\) by cancellation, including \(m>n\).

This can rule out a *relative* claim. Fix a word with \(\lim N_0>0\). For any fixed physical range \([0,A]\), \(v(s)\) is bounded below on ordered tails there. Choose \(l\) with \(ld>A\). The mixed raw reading \(E[(\Theta\tau_{ld}F)F]\) tends to \(\int x^l d\nu>0\) by (9) and the absence of mass at \(E=\infty\). Use (16) with one fixed accuracy so small that replacing the left word by \(U_m\) retains at least half this positive modulus, by reflection Cauchy–Schwarz after translation. The replacement lies in the exterior at every \(s\) in range. Ordinary Cauchy–Schwarz with its finite norm gives the assertion, uniformly by nesting. It follows that as \(b\to0\) no such perturbations, even optimized separately at every location, can certify a fixed fraction of \(v(s)\) on a positive fraction of a mesh run of fixed nonzero physical length. The upper fraction is \(O_{F,A}(b)\) for a fixed requested saving and fixed run length. The argument allows arbitrary lateral extent, and any coupling. It says nothing about an isolated preferred cut or a *sum* of many small gains.

**PROVED · Nonzero response in the actual continuum sequence.** There is also a positive result at the scale of a word. For each such \(F\) choose a finite physical integer \(d_F\) with \(\lim N_1\le\lim N_0/8\) at \(d=d_F\), possible by (9). Then \(\liminf I_0\ge7\lim N_0/8\) and \(\limsup B_0\le\lim N_0/8\), by (5), (14)–(15) and §5.4. The first conclusion holds for the middle integral on SU(2), or the full loss generally. A single \(d\) suffices for any **finite** list; zero limiting norm requires no test. This is also true with visible massless states. At a fixed position one must not mistake a positive lower bound or even a large fractional loss on a finite list for the uniform input. A proof of (24) would exclude any visible massless continuum by the common exponential rate, including light with residue decaying faster than any power at the edge.


### 6.3 How much is lost by moving the wall alone?

**PROVED · Eliminate the other velocities exactly.** This is the first calculation I would use in a search for a trial field. Fix \(i\), \(X=X_{-id}\), \(D=D_i\). Prescribe a smooth wall velocity \(u(X,D)\). Write \(Z^0\) for its score when all other links are left still. Allow a compensating vector field on a subset \(A\) of the other open links, with coefficients depending on the full bridge. Put \(\mathcal F_A\) equal to the data of the bridge outside \(A\), including \(X,D\). Then
\[
 \begin{split}
 C(A,u)&:=\inf_{V^{\rm wall}=u,\ V^{\rm other}\ {\rm supported\ in}\ A}
                     E|Z(V)|^2=\|E(Z^0\mid\mathcal F_A)\|_2^2,\\
 C(A,u)-C(B,u)&=\|E(Z^0\mid\mathcal F_A)-E(Z^0\mid\mathcal F_B)\|_2^2
                                      \quad(A\subset B).       \tag{29}
 \end{split}
\]
The numerator in (26) is identical for all these trials. To prove (29), the added scores have closed span equal to the orthogonal complement of functions of \(\mathcal F_A\), by precisely the derivative argument of (25) in the \(A\) variables. Subtract the hidden part in the closure, then use nesting. An infimum suffices. No smooth uniform optimizer is asserted. With the full complement \(A_*\),
\[
 C(A_*,u)= E|\operatorname{div}_X u+
                   u\cdot\nabla_X\log p(X\mid D)|^2,\qquad
 C(\varnothing,u)-C(A_*,u)
       = E\operatorname{Var}(u\cdot\nabla_X S\mid X,D),         \tag{30}
\]
where \(p\) in this display is a conditional density. Differentiation under its integral gives the mean force. In particular no unmeasured positive remainder is implicit in (30). For intervals cut short on either side, (29) gives the same formula using the ordinary kernels from the two nearer cut planes. For general \(V^{\rm wall}\) conditional averaging at \(X,D\) leaves (26) unchanged, and its conditional score is exactly the marginal divergence of that average by testing against functions of \(X,D\). Thus restricting the **prescribed** velocity to \(u(X,D)\) and allowing the optimal extension loses nothing in (25). The marginal data are smooth at fixed cutoff by compactness.

**PROVED · Strict cost on the actual SU(2) family.** For fine enough spacing and all \(\beta\ge0\) there is a numerical \(c>0\), independent of size, pins and \(u\), such that
\[
 C(\varnothing,u)-C(A_*,u)
           \ \ge\ c\,\frac{\beta^2}{(1+6\beta)^2}\,E\|u\|^2 .   \tag{31}
\]
This controls a term which a proof by wall stiffness alone would include, even though the optimized cost removes it completely. It is a **lower** bound on wasted cost. It gives no lower bound on the remaining cost.

Take the opposite spatial links one time step into the arm towards \(h\). They lie strictly away from the two pins. Color the links on this new slice so that no two of one color lie on a common face. At most 19 colors suffice by the degree count in §4.2 and greedy coloring. Given all other links of the bridge, the links of one color are independent tilted Haar spheres. Each appears in just **one** face differentiating a wall link. For wall edge \(e\) the part of the derivative in its opposite link is a linear functional of Euclidean length \(\beta |u_e|\): the two time links act by orthogonal quaternion multiplication, with inversion or conjugation also orthogonal. The vector \(u_e\) is fixed under this conditioning. No approximation by a flat configuration is involved.

For \(x\) on the unit three-sphere with density proportional to \(\exp(a x_1)\), \(a\ge0\), every coordinate direction of unit length has variance at least \(c_0/(1+a)^2\). For \(a\le1\) compare the density to Haar and minimize mean squared distance to constants. For \(a>1\), the density of \(z=a(1-x_1)\) in §4.2 gives uniformly positive probability to each of \([1/8,1/4]\) and \([1/2,3/4]\), since its normalizer is bounded above by the integral on the positive half-line with the last factor replaced by \(\sqrt2\). Independent copies then give \(\operatorname{Var}z\ge c_1\). This proves the axial bound. Transverse variance is \(E(1-x_1^2)/3\ge c_2/a\) from the first interval, with all cross covariances zero by symmetry. Thus the conditional variance from one color is at least \(c_0\beta^2\sum_{e\ {\rm in\ color}}|u_e|^2/(1+6\beta)^2\). Total variance dominates the mean of this conditional variance for **each** color. Average the inequalities. Complex velocities follow by components. This proves (31). In fact the one-layer adjustment alone can save at least this much by (29).

**ARGUED · Consequence.** A trial can now be specified by a family of wall velocities and *two scalars per slab*, its signed response (26) and its residual price (29). Analytic estimates for the latter must preserve the force variance subtraction. Charging the whole unextended price is especially suspect in view of (28). This gives a way to test a calculation on the physical sequence even before estimating the gap. I do not know how large a fraction of the true price is left after extending through a fixed physical width.


## 7. The new entries and the allocation to 20:00 UTC

**CITED · Change in the evidence.** The [index](drafts/push/README.md#L134) grew from 41 to 43 while I worked. Entry 42, [2704 §§1–2, 4–6](drafts/push/2704.md), reports a check of the band reduction, excluding the six formulas listed in §1. Its rare-sector example bears on requirement 7. Its §8 was unfinished in the copy here. Entry 43 reports a Wilson counterexample to SIGN-tw on flat twisted boxes and failures of RATIO for *other* actions. I found no copy of the named carbon-em-sign archive in the supplied record. I use 43 as a reported warning about the shape and action quantifiers in requirements 3 and 4, without inferring failure on isotropic Wilson cubes, or failure of an infinite-volume sign.

**PROVED · Why the moving ends can go.** Here is the short calculation behind 42, avoiding a parity restriction by putting the exchange on a cut. For \(K=T^h\), \(s=2h\) in **lattice steps** in this paragraph, take
\(A=K(x,y)K(z,w),\ B=K(x,w)K(z,y)\).
Use four independent Haar walls as reference with density proportional to \((A+B)^2\). Each of the two arms chooses which pairing to use, conditionally independently. The prediction of that choice is \(f=(A-B)/(A+B)\). By plain convolution,
\[
 \int A^2=\int B^2=(\operatorname{Tr}T^{2h})^2,\quad
 \int AB=\operatorname{Tr}T^{4h},\quad
 E f^2=\frac{1-e^{-p_0}}{1+e^{-p_0}},\quad
 p_0=\log\frac{(\operatorname{Tr}T^{2h})^2}{\operatorname{Tr}T^{4h}} .
\]
The exchange commutes with the identical transfers, so it may be inserted anywhere along its arm. This directly removes the band endpoints. For successive dyadic predictions use the nested sections of 2704 Theorem 1 with its placement conventions. One low middle prediction is **still a purity condition**, sensitive to the number of states. This calculation frees the method from the factor counting pieces. It does not turn a gap in a selected sector into a small thermal trace.

**ARGUED · Decisions.** These recommendations use the [assignment ledger, rows 2700–2709](record/FINISH.md#L2808) and the available session files. I changed no jobs. For 2706–2709 I saw assignments, not completed results. No absence of a file counts as a negative result.

* Stop 2700 and 2701 as proofs of (I). [2700 §§22–23](drafts/now-2700.md#L995) has no uniform signed comparison yet. [2701 §§5, 8](drafts/now-2701.md#L261) explains saturation under subdivision and the tilted escape price. There is now a way to remove the count that required (I). Stop 2703's two-loop compression as a primary route, given [its residual problem](drafts/now-2703.md) and entry 41. Keep its noncommuting holonomy question separate from spectral coverage.
* Release 2702 from the annulus. [Its §23](drafts/now-2702.md#L1311) leaves a conditional response bound for a particular noise range. Take only those estimates that apply on actual time slabs. Close 2704 after its check. Keep 2705 closed. No new endpoint interpolation, separate seam averaging or positive fixed-support currents.
* Give 2706 and 2708 only their already-started derivation if it gives a signed estimate beyond a pressure identity or a bound on a common physical rate. For 2707 replace the implication from cheap twist by the probability inequality in §2C. Continue only with a count or purity estimate, or a genuine light neutral example satisfying the proposed Wilson hypotheses. For 2709 retain an already obtained absolute overlap saving, but stop work whose end product just telescopes back to the entrance. Do not pay for both a band-by-band and a whole-exchange proof of the same sufficient condition.

### Three starts, in priority order

**GUESS · 1. A trial velocity with compensated price.** On the SU(2) published sequence take \(r=3/2,C=4\) in (18), leaving \(C(1-1/r)^2=4/9\). Choose one physical integer \(d\), recorded before widening the word list. At each \(i\) try the span of gradients of conditional wall predictions of the same word translated by \(0,1,2,4,\ldots,2^j\) physical units, with \(j\) allowed to grow. Form the signed functional (26) and matrix (29) on that span. With \(a_i\) the column of responses and \(B_i\) the Hermitian matrix of full residual prices, the exact target is
\[
          4\sum_{i<k}w_i^2 a_i^* B_i^\dagger a_i
                   \ge E|H_k|^2-o(1) .                        \tag{32}
\]
Choose the response convention so that the functional on coefficients \(c\) is \(a_i^*c\); the dagger is the inverse on the range, zero on the kernel. Null scores have zero response. Diagonalization and Cauchy–Schwarz give the optimal squared response in this span, so (25) proves sufficiency. A finite-width compensation can be used for a sufficient bound by (29).

**Two-session decision.** First obtain an upper bound on a *compensated* price through a positive physical thickness at the same beta, for a nonzero projected trace or shear reading. In the second session require a signed lower bound paying \(N_0/4\) at \(k=1\) at the preassigned \(d\), or an upper bound below it for the proposed span. With neither, release that ansatz. A bound on \(C(\varnothing,u)\), a thin-layer gain or taking \(d\) to infinity for that one reading does not pass. Even a pass is a test for extending the calculation to all words and \(k\).

**GUESS · 2. Bound the tail instead.** Work on (24) with \(d=1\). Use a scale \(m\) in positive integer lags. Seek \(R>1\) common and \(C_F\) such that
\[
  \limsup_h\limsup_a \sum_{i=m}^{2m-1}\ell_i
                   \le C_F R^{-2m}\qquad(m=1,2,4,\ldots).     \tag{33}
\]
By (25) the left side is the supremal squared response to a unit sum of score costs on just this interval, supremum taken before limits. For \(1<R'<\sqrt R\), the sum of \((R')^{4m}R^{-2m}\) over dyadic \(m\) converges. Thus (33) suffices for (24) with \(R'\). In particular the job is to estimate the entire *late* signal, with no lower bound demanded on the incoming prediction.

**Two-session decision.** First test for a scale-independent \(q<1\) in the reduced recursion \(v(2m)-v(4m)\le q^m[v(m)-v(2m)]+o(1)\) on the ordered tails for large dyadic \(m\), using the \(d=1\) notation of §6.2. Multiplication gives \(q^{m-m_0}\), sufficient for (33). This test is stronger than (33). By session two require a bound with a positive coefficient of \(m\) in the negative logarithm, uniform over a specified class of probes, or a rigorous failure of the proposed comparison on that class. Stop a calculation yielding only a fixed factor per doubling, which can give a power law. Check any proposed implication on a visible continuous band with positive density down to zero in (9). Such a control cannot pass (33) at a common rate.

**GUESS · 3. One thermal fallback.** If retaining an entrance calculation, move 2702 to the whole exchange. On the bounded-physical-size boxes of [2704 Theorem 1 and target E](drafts/push/2704.md#L75) prove
\[
  \|f_{\rm mid}\|^2\le\tanh(1/92)
\]
along the qualifying unbounded couplings, using the actual clock and box hypotheses of the entrance implication. For instance on seven allowed doublings, while above threshold, ask \(\|f_{2t}\|^2\le\|f_t\|^2/2\). Then \(2^{-7}<\tanh(1/92)\), since \(e^{2x}\ge1+2x\) gives \(\tanh x\ge x/(1+x)\). The normalization at the beginning is at most one.

**Two-session decision.** Fix the allowed sizes first. Require a Wilson upper bound of \(1/2\) on the squared ratio on one specified physical doubling still above threshold, or an upper bound on the loss proving this doubling cannot do it. Stop if the only comparison is at small bare beta, uses a different cap law at each step, or assumes the normalized trace already small. This line is conditional on a separate entrance-to-continuum argument, which I have not reverified.

**ARGUED · Clock.** Use the next two sessions for the above decisions. Retain at most the successful derivations through 16:00 UTC on 29 December. Use 16:00–18:00 for their quantifiers and negative controls and 18:00–20:00 for the handoff and independent check of whatever would actually be used. Silence, a numerical fit, or merely restating the target is a stop for the attempted derivation. None is a refutation of the target.


## 8. Evidence and limits

**PROVED · Finite algebra.** The local Lean 4 driver with one worker and a 540 MB Lean allocation limit returned status 0 for all three final files. Each theorem is followed by its axiom report. There are 56 in [Bridge.lean](work/Bridge.lean) ([log](work/Bridge-final.log)), 10 in [Lift.lean](work/Lift.lean) ([log](work/Lift-final.log)), and 4 in [Orders.lean](work/Orders.lean) ([log](work/Orders-final.log)). The union of listed axioms is propext, Classical.choice and Quot.sound. No native evaluation or admitted proof is used. Bridge covers projection and sign algebra, parity, the Gram and weight identities, sliding sums, the geometric tail and the exchange calculation. Lift covers the variance, quaternion and color calculations. Orders covers the small rational and dyadic budgets.

**CITED · Reproduction scope.** The 25 selected release source files in [the inventory](work/sources.sha256) matched their supplied SHA-256 manifest entries. This checks file identity only. The integrals, probability arguments, support passage, analytic estimates, the full gauge construction and its imported lemmas were not checked by that small Lean program. There is no Monte Carlo, floating-point proof step or external job change. I did not measure peak resident memory. An initial external timing command failed on the system clock-rate query after the axiom reports ([log](work/Bridge-1.log)). Earlier development logs [Bridge](work/Bridge.log), [Bridge-3](work/Bridge-3.log), [Bridge-4](work/Bridge-4.log) and [Lift](work/Lift.log) include failed proof attempts or a simplifier warning, fixed in the final files. Use only the three final logs for the kernel results.

**FAILED · Uniform physics.** No estimate here establishes (18), (24) or (32) on the physical Wilson sequence. No obstruction here rules out the mass gap. The main change is that a common spectral threshold can be tested with an upper bound paying only for losses of actual local words, and the Wilson action gives a definite subtraction in the cost of a perturbation used to test those losses.

RESULT: PARTIAL — Conditional common-gap criterion (18)/(24), bounded word approximation (21), Wilson noise bounds, thin-layer obstruction (28) and compensated force estimate (29)–(31) proved at the stated scopes. The macroscopic uniform response remains open. Start with (32).

