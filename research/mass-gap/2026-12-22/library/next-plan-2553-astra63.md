# 2553 · Which experiment can change the proof?

**Expert prompt · I chose Arthur Jaffe. I wrote this prompt for the decision.**

> Start with a theorem that would distinguish four-dimensional Yang–Mills from a gapless theory with the same known bounds. Work backwards from a full-space spectral detector to the cheapest missing estimate at fixed physical length.
> A spectral reformulation can hide the whole problem. A sharper lattice bound can vanish in physical units. Separate attacks on V, K and S risk paying for three estimates that never hold together.
> Find where the theory itself makes the difference, test it against the strongest counterexample, and fund only runs whose returns can change the proof.

**Owner needs · none identified.** No purchase, account, submission or change to the record. This is a decision for the team to check before use.

**Question check · ARGUED.** Keep existence, identification as Yang–Mills, nontriviality, reconstruction and a strictly positive gap for every compact simple group. A gap for one chosen field, a cutoff-dependent energy or a theory obtained by tuning in a mass does not answer that question. I would change the unit of planning. Ask which *unproved input can actually come off the list* on the way to a gap in a single nontrivial continuum theory. More names for the same input, and a pile of separate improvements with incompatible witnesses, can both leave that list unchanged.


## 1. Decision for the lead

**ARGUED · fund one experiment, in stages.** Use one bounded vector of local spatial differences of mixed stress. Predict it from a surrounding four-dimensional shell. Cut a much more general observation box into two overlapping boxes. After fixing its exterior, how much of the *same* fluctuation can be predicted from either of two **separated** private parts? Measure the *signed* agreement of the predictions under the actual exterior law. Seek a bound on how often that agreement accumulates over scales. The first unproved step is a uniform bound on the sum in (A) on enough radii. The intervening links enter through a signed product difference of four guard partition functions, as shown in (23)–(24). Section 5.10 separates the two jobs on strictly positive comparison laws. The conditional implication by itself earns no progress under rule 13(d).

The choice is to spend the next physics slot on **A, the accumulated small agreements**, even if there is no proof about almost perfect agreements yet. One nearly perfect agreement costs at most one unit in A. A scale-invariant small positive agreement on many scales could defeat A. A bound on A is useful even if a finite number of severe scales is later found. Give **B, the severe agreements**, a slot only on the rule in §3. Each is a question about a joint law of three regions on a specified family. A partial answer must remove a specific unpaid contribution on that law. No parallel search for another sufficient condition.

### What problem this answers

**CITED.** [Arthur Jaffe and Edward Witten, *Quantum Yang–Mills Theory*, §4, p. 6](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6), local excerpt ym4d-plan-2553/jw/clay.txt:9–26. In the lane, GOAL.md:12–24 points to library/cmtev-contract-r8.md:38–54,61–96. Its §0 supersedes the skeleton's §0. Use the one-check update in FINISH.md:69–71 and the present brief. Below, bare local filenames refer to library/ unless prefixed by LANE, the staged lane root.

**ARGUED.** The problem is meaningful. “OS or Wightman plus a gap” alone leaves the choice of theory underdetermined. I would ask for a single pure, nontrivial, positive-energy, vacuum-cyclic theory with the joint renormalized gauge-invariant local fields, their short-distance laws including stress and the OPE, and a nonempty positive spectrum bounded away from zero, for each group. The lane's connected simple-Lie-algebra convention includes central quotients. Its every-finite-order reading is a completion convention. Jaffe and Witten do not specify a perturbative truncation. Neither a unique regulator nor an isolated particle at threshold nor a common gap across groups is needed. Start with the matched SU(2) family because there is a conditional detector for the entire cyclic space and an identifiable source for bounded readings. The finite probability argument uses only finite-range factorization. It does not transport the dynamical estimates to other groups.

**CITED as hypotheses, never replayed.** N is the staged November release, _releases/OpenAI-YM-20261104/lean/, Y its YangMills/ directory, with extension .lean. Fix one construction, matched run, increasing periods, returned refinement and hierarchy including its selected vacuum, as in next-plan-2545-astra63.md:24–35, adding Y/CutoffTrajectory:30–39. See Y/Geometry:16–45, WilsonLattice:20–57, PerturbativeMatching:17–53, Existence:18–37, LatticeFields:49–83, CorrelationHierarchy:117–143,177–197, Phases:13–48, StressTensor:57–91 and VacuumReconstruction:35–149. Take mesh first at fixed period, then the refined periods. Call this order *. A lower or upper limit with * means the nested limits of that kind. Use the genuine periodic Wilson weight against product Haar, each plaquette once, with action
\[
 \beta\sum_p(1-\operatorname{ReTr} U_p/2).
\]
The bare parameter follows that matched run all the way to the continuum. No prescribed crossover side. A single compatible choice suffices.

**CHECKED imports at stated scope.** The separated reflected Gram matrices are positive in every character under the hypotheses of plan-2514-R-astra63.md:43–68, check:437. For a central spatial difference of the tokens for \(iT_{0j}\) use the sign and limit of plan-2524-D-astra63.md:226–249, check:249–264,458. In the selected vacuum the sum for the three curls \(W_{ij}=\partial_i T_{0j}-\partial_j T_{0i}\) at one spatial point and positive time separation is
\[
 C(t)=\int e^{-tE}\,d\nu(E),\qquad
 m_W=\inf\operatorname{supp}\nu,\qquad m_W/2\le m_{\rm phys}\le m_W .
\]
This last comparison uses the checked rotation-charge argument on *all* words, locality, boosts and the other hypotheses in plan-2533-H-astra63.md:327–363, check:635, also next-plan-2545-astra63.md:24–35. Keep its nontriviality and normalization premises. No inference from a gap for a subalgebra alone.

### What the last five decisions change

**CITED · ranking evidence, with decisions ARGUED.** I would retain the detector and change how we try to pay for it.

* The finite inequality in next-plan-2545-astra63.md:76–114 passed its check at :536. V still needs a relative displacement of the prepared signal, plan-2545-V-astra63.md:373–399, check:767. K still has the slow force component and exceptions, plan-2545-K-astra63.md:327–352,409, check:481. S still needs joint information on both rows, plan-2545-S-astra63.md:286–319,324–345, check:530–572,650. The growing flip is outside the Wilson class. It kills a proposed inference in its comparison class. It cannot close S. I would require a common witness before budgeting more work on those three terms.
* The spectral and force alternatives have real uses. H gives the detector above. J has short-distance information and M still lacks the required order on displaced links (LANE/FINISH.md:2649–2652, plan-2533-J-astra63-check.md:600, plan-2533-M-astra63-check.md:355). The dyadic loss in D is quantitative, but a fixed fractional loss on doubling permits a power law (plan-2524-D-astra63.md:259–268). I leaves a power deficit (plan-2524-I-astra63.md:469, check:592). Inverse moments and pressure have unpaid tails (plan-2514-repair-T-fable-check.md:303, plan-A-astra63-check.md:251, plan-B-astra63.md:856 and check:756). Another entry condition with no means of propagating it ranks below a physical-length estimate.
* A genuine blocked-action estimate reaching a checked strong-coupling class would compete immediately. A small increment of bare coupling, a conjectural large-rank extrapolation, or a deformation without control back to the same four-dimensional vacuum does not supply one. See LANE/FINISH.md:2431 and next-plan-2545-astra63.md:132–143 for the comparison and the handover issue. I make no rejection test out of the unreviewed large-N run, the outside thread at 2c9e049a0f, a scan, or a checker's extra arguments.
* Product-box pair norms and worst pinned exteriors are dangerous comparators. See gap-brainstorm-max.md:42,72 and the scope warnings of gap-obstruction-inventory.md:44–51,125–140. These are pointers, not grounds here to reject a proof. The test below never asks two touching observation regions to have small angle, takes no supremum over boundary data and makes no claim about all functions in a box. In particular it is not a spectral-gap request for a Monte Carlo algorithm. The sweep used below is one deterministic operation on a given signal, with its entire cost proved in §5. Removing the cost of touching updates is useful even when no pair norm is small.

**ARGUED · comparison with nearby proposals.** The concrete competitors include the signed sum of microscopic residuals in prior/arxiv-scan-2026-12-21-astra63.md:413–441, the noisy-link sum and signed cube merger in prior/openai-dec-methods-astra63.md:587–591 (Opus 5.5 check:474 leaves their targets open), and the auxiliary gradient estimate at _astra-thread/research/mass-gap/ym4d-20261215/followup/kinetic27.md:1–3,58–60. I prefer to retain the signed cross term but test it across a guard whose width survives refinement. Here a first step already bounds the sum of leaf costs on the actual law, and (14) specifies how the mark reaches every required accuracy. The November witness is still an assumption. Reconsider a competitor as soon as there is a checked payment of a physical-scale term or a comparison into the same observable with its discarded part bounded. The small-volume Hamiltonian comparison noted in prior/craig-chiral-lattice-2026-12-21.md:17–24 and the proposed large-rank seed in opus56-largen-attack.md:51–58 would need additional transport to this target. These are reading pointers. No adverse finding is imported from a scan or the outside thread.

**CITED for methods only.** I used [Anurag Anshu, Itai Arad and Thomas Vidick, *A simple proof of the detectability lemma and spectral gap amplification*](https://arxiv.org/abs/1602.01210) for the ordering idea, and the overlapping bisection technique described in [Cristina Toninelli, §4.1](https://www.ceremade.dauphine.fr/~toninelli/KCM_springer_brief.pdf#page=37) for the comparison with larger regions. No gap bound from those models is imported. LANE/ym4d-fresh-attack-astra63/build.md:9852–9885,20589–20629 suggests bounded readings and nested surfaces. Its statements are not checked imports here. The arguments used below are given afresh, conditional on explicitly named construction inputs. In particular the question below does not take an infimum over shell events.

### 1.1 One experiment, revision 2553.1

**DEFINITIONS.** The handover from the regulator needs the following premise **L**. Fix a sequence of physical displacements tending to zero. For each displacement \(r>0\) use the vector \(X_r\) of three central-difference curls of \(iT_{0j}\) at time zero. Use opposite lattice displacements converging to \(r\), with the same microscopic token at both ends of each difference. Time is last in Y. For a fixed small positive time unit \(u\), common to all these r, and every accuracy \(\epsilon>0\) in a sequence decreasing to zero, take bounded gauge-invariant vector readings \(F=F_{r,\epsilon;P,a}\) of mean zero on the same tori. Support is in a common fixed physical cube. The supremum bound \(M_{r,\epsilon}<\infty\) is uniform on the ordered tails. It may diverge with accuracy. Require
\[
 K_{X_r-F}(u_a)\le\epsilon^2,\qquad
 K_Z(s)=\mathbb E\big[(\Theta_0 Z)\cdot \tau_s Z\big] .                  \tag{L}
\]
Here \(\Theta_0\) takes the complex conjugate and reflects time around the origin including link reversal, \(\tau_s\) translates forward, and the dot sums matching components without further conjugation. Choose \(u_a\to u\) in even lattice steps so the reflected pair has disjoint supports with positive margins, including from the far seam. A nested upper limit at most the displayed bound suffices. The same F works for all larger separations in the experiment. The precise sufficient approximation hypotheses and proof are in §5. Keep L explicit if their compatibility is in doubt. Do not assume a bounded raw variance for a point stress.

**The one signal used in (1), A and B.** Enumerate all pairs of those displacements and accuracies by \(i\ge1\). Call the resulting vectors \(F_i\), with bounds \(M_i\), and extend each by zero before its own guaranteed tail. From here use
\[
               F=F^\circ=\bigoplus_{i\ge1}2^{-i}(1+M_i)^{-1}F_i .
\]
Squared norms and inner products sum over every component. All scores are for this single bounded vector. Section 5.6 proves the handover. Fix the readings, enumeration and positive weights before testing. A proof using separate readings with a common rate is also sufficient. A result for one fixed accuracy alone is insufficient.

**DEFINITIONS.** Choose a free physical length \(\ell>0\). In each coordinate partition the lattice circle into the same even number \(m\) of consecutive cells, as equally as possible, with physical lengths between \(\ell\) and \(3\ell\) eventually. For instance take the largest even integer at most \(P/(2\ell)\), where P is the physical period. Assign a positively oriented link to its starting cell in the resulting four-dimensional grid. Use the whole grid with cyclic translations in *cell indices*, including all origins. The cell widths need not be equal.

Start with a rectangle of side m in every coordinate. At each round replace each side of the current common length \(n>64\), one coordinate at a time in a fixed order, by
\[
             l(n)=\lceil n/2\rceil+\lceil\sqrt n\rceil .
\]
Each replacement is one level s. For a parent D, the two children A and B are the two end subintervals of length l along that coordinate, unchanged along the others. On the first split of a full circle start them a half period apart, so both seams have overlap. Stop at common length \(w\le64\). These are counts of cells defining the cover, never a physical calibration. Average over every translation of the indicated parent with its children, even if some sets repeat. The next level has the uniform translate law of either child.

Write \(P_D h=\mathbb E[h\mid\text{all links outside }D]\), \(V_D(h)=\|h-P_Dh\|_2^2\) in the actual torus law. Use the real Hilbert structure on components. One leaf box of side w per origin gives a family \(\mathcal B\). Join boxes if they intersect or a plaquette meets both. Fix a uniform degree bound d at least one and a deterministic proper coloring with at most \(d+1\) colors. For definiteness allow \(d=(2\cdot64+3)^4\), greedy in lexicographic order. One sweep Q applies each \(P_B,\ B\in\mathcal B\), once, in color order. Ties commute. Let b be any fixed physical spacing larger than the propagation bound in §5, for example
\[
                     b>3\ell(64+3)(d+2).
\]
Sharper valid constants or a different fixed coloring with its bound are welcome. Fix all choices before fitting the estimates. No iteration in simulation time.

For large integer j use the cubic surface of radius \(jb\) about the reading, rounded to lattice steps, with links whose two endpoints are at exactly that maximum-coordinate distance. Denote its information by \(X(j)\). Set
\[
 f_j=\mathbb E[F\mid X(j)],\quad q_j=\|f_j\|^2,\qquad h_j=Q f_j .
\]
Use only \(N\le j<2N\), after the support fits strictly inside, and periods large enough to surround all surfaces with ample margins. At fixed N this is eventual in *. There is no diagonal passage to infinite physical separation at fixed mesh.

At level s set \(z=h_j-P_Dh_j\) and define the two predictions
\[
 U=P_Bh_j-P_Dh_j,\qquad V=P_Ah_j-P_Dh_j.
\]
Thus U sees the private part \(A\setminus B\) as well as the exterior, V sees \(B\setminus A\) and the exterior. Neither sees the guard between them. With the bar denoting the translated average set
\[
 v_{js}=\overline{\|z\|^2},\qquad
 r_{js}={(\overline{\operatorname{Re}\langle U,V\rangle})_+\over v_{js}},
 \qquad a_j=\sum_s r_{js},\qquad p_j=\max_s r_{js}.                 \tag{1}
\]
Use zero for a zero denominator or empty maximum. All expectations, translations and components are combined **before** taking the positive part and dividing. Keep the sign. The symbols r with two subscripts concern prediction, not the stress displacement r.

**GUESSED · dynamical bets A and B.** Seek one compatible family, including the hierarchy, readings, weights and fixed physical lengths. Disproving a particular choice has only that scope. A success at one radius is \(a_j\le C\). For this vector ask for \(0\le C<\infty\) and \(0<\theta\le1\), fixed throughout the limits, such that
\[
 \liminf_{N\to\infty}\liminf_*\,
 {1\over N}\#\{N\le j<2N:a_j\le C\}\ \ge\theta .                  \tag{A}
\]
B asks for \(0<\eta\le1\) and \(0<\theta'\le1\) such that on that same choice
\[
 \liminf_{N\to\infty}\liminf_*\,{1\over N}
 \#\{N\le j<2N:a_j\le C,\ p_j\le1-\eta\}\ \ge\theta' .           \tag{B}
\]
B's job *given A* is to bound the fraction lost to a nearly perfect prediction. A uniform bound strictly below \(\theta\) on the corresponding upper density of losses suffices. A retention bound on all radii, without the restriction \(a_j\le C\), has to leave enough for the intersection. One can aim straight for the joint conclusion. Allow the approved estimates to choose all free scales and readings consistently. There is no demand that every shell be good. There is also no presumption that A by itself implies B.

**PROVED conditionally in §5, pending check 0.** For a geometric constant \(D_0<\infty\), on a joint good radius
\[
              q_{j+1}\le D_0 e^{2C/\eta}(q_j-q_{j+1}).              \tag{2}
\]
Consequently the bounded readings have exponentially small reflected correlations in physical distance. Positivity transfers a common exponent through L *without a rate in accuracy*, and then from the periodic mixture to the chosen character. Taking spatial differences to derivatives and using the checked detector gives a positive full physical gap under the stated hypotheses. This is a sufficient route. No necessity or strict weakening of the last packet is asserted.


### 1.2 Order, budget and checks

**DECISION · ARGUED.** Use the following order. PLAN means this file as landed for row 2553, with its accompanying folder. Supply PLAN, the pinned source files, the run being checked and each already cleared dependency with its single verdict. In particular later authors get the same definitions and the exact constants or witness restrictions already earned. The brief bodies in §2 need no editing. Fable 5.2 checked R. Opus 5.5 checked D and H (their check files:1–5). They are not being asked to check those again.

| Slot | Model, fresh at maximum effort | What buys the slot and how to test it |
|---|---|---|
| P, here in §5 | gpt-6.3-astra, Mini | Pay the physical-box comparison and the passage from bounded readings. A single finite estimate with no projection-angle assumption is a better test of viability than asking for a uniform dynamics gap. This is part of 2553. Do not run it twice. |
| 0, first outbound | Claude Opus 5.6 | One independent check of the decision and P together, including admissibility and all adverse uses. It can prevent spending a week on a sign or a changed witness. |
| A | gpt-6.3-astra, Mini | Get a bound independent of the number of physical scales, allowing even a few complete obstructions. A mere per-level constant is useless here. The ability to leave the worst scale entirely unpaid makes this the first physics bet. |
| Ac | Claude Fable 5.2 | Check A once. Reconstruct the exterior average, all uniformities and the actual saving. The different provider is essential. |
| B, conditional | gpt-6.3-astra, Mini | Spend on excluding the remaining near-perfect predictions once there is a controlled count or a specified surviving part of A as in §3. A pointwise angle bound alone would not control a diverging sum. |
| Bc | Claude Opus 5.6 | Check B once. In particular prove that enough of A's own radii remain and trace the common constants to the claimed conclusion. |
| R then Rc, only if earned | Claude Fable 5.2 then gpt-6.3-astra on the Mini, both max | A different author gets one well-specified repair. The checker of that repair must derive the verdict from primary sources. This pair preempts the next dependent slot. |

No Google concurrency or heavy numerical campaign is needed. Use one proof author per wave. Census the number of attempts at an inequality across names. Replace the routine “one main, one narrower” and automatic single-session stop by a proof obligation. At the first genuine obstruction, allow **one continuation of the same work before submission**, only if there is already a written estimate paying a named term and a specified remaining calculation that could finish the assigned inequality. Preserve the file and the witness. No extra check or interim result is created by continuing the same draft. Once submitted, even a negative return goes to its one check before anyone builds on it. No quota deadline is evidence. Spend the available capacity on completing a viable calculation.

## 2. Texts ready to send

The headings delimit the bodies. Each is independent of any unstated conversation. The frame, fixed appendix and logistics are the lead's only additions. Where the appendix describes the general paths, use the staged equivalents in the logistics.

### P · already taken here

> G1′ · Close the exact interface between the joint signed split bounds (1), bounded microscopic readings of mixed stress and the selected full-space detector in PLAN 2553.1. Test the interface first on a law with shared information across a guard.
>
> G2 · No physical covariance, low block, seed, all-function block gap or local pair norm is an input to be commissioned. A conditional implication alone earns no crux movement.
>
> G3 · Keep physical lengths free and preserve the order of limits.
>
> Establish or refute (2) with a constant independent of mesh, period, radius and accuracy, and the claimed conditional full gap. Establish exactly what approximation premise L costs. We need to know whether the projected signal loses an area factor, whether the bound retains a physical length and whether the selected character can escape the estimate. Leave unproved construction premises explicit. Stop this route at a false implication, an unavoidable unpriced factor in a claimed proof, or a proof with its first dynamical input exposed. Do not verify the base.

### 0 · check of the whole 2553 return

> Serve as the one independent top-effort other-model checker of PLAN, row 2553, including its first run, any additional claims after it, arithmetic, named sources and proposed tests. Work from the primary statements and derive your own verdict. Use a different derivation or exact comparison where possible. Do not replay the base.
>
> Check (1) to (2) including the normalization over origins, signs, the two seams, propagation through a color, noncommuting projections, the number of boxes, and the zero-variance cases. Check the large-box estimate (9)–(11), the choice of bounded approximants, the countable sum before taking signs (14), the reflected adjoint, parities, common support, all orders of limits, all uniformities and the implication for a character of measure zero. Check the detector at its imported scope. Distinguish construction premises assumed from consequences actually proved. Check (19)–(21) with its lower limits, the two positive column comparisons of §§5.9–5.10 and the trace assertion (23)–(24). Check every claimed comparison and any Lean receipt at the stated scope.
>
> Test the dispatch itself against FINISH rules 12–14 as updated, rows 2337, 2340, 2491 and 2553, contract revision 8, the actual earlier block, projection and shell attempts and the registry. Is the proposed physical estimate just a spent restatement, an excluded filter criterion or an uncalibrated comparator? Give a precise source and identical obligation for any such finding. State which texts can run unchanged and which cannot. Pin every adverse verdict to exact text and scope. No priority assessment and no new study of a rejected route.
>
> For each load-bearing assertion return HOLD, FAIL or OPEN with source lines, reason, failure type if applicable and the first unpaid step. State explicitly whether there is a dispatch blocker, a single eligible repair, a gap or an endpoint change. Keep any argument of your own that would add a new result in a separate unchecked section. Stop after this check.

### A · accumulated agreement

> G1′ · Test whether two separated private regions can repeatedly predict the same part of the actual stress fluctuation at many scales under the matched SU(2) law. The physical quantity is the signed correlation of the two trace predictions across the guard, (1) and (23)–(24), with the exterior drawn from its actual law. A radiative Maxwell or weak U(1) signal may accumulate small agreements. A coexistence label may instead pass A and fail B at a single scale. An independent hidden spectator is invisible to this experiment and challenges the full-space detector premises. Treat those comparisons as scope tests. No theorem about those models is being supplied.
>
> G2 · The target is (A) of PLAN, revision 2553.1. No request for a low-block estimate, physical two-point decay, bare-link resampling filter, seed inequality, worst-pinning bound or uniform sampler gap. Do not return the target in equivalent coordinates as an advance.
>
> G3 · Use a common matched witness and free physical lengths. The integer geometry in (1) fixes no physical side.
>
> Prove or disprove (A). The issue is growth with the number of scales after the continuum limit. Even perfect agreement on a bounded number of levels is affordable here. We need a bound that survives the physical limits for the single bounded stress vector of PLAN (14), with the full component sum before the sign test. State precisely which scales remain after the already paid part (9). A direct joint success with (B) is welcome. A changed observable needs its full payment through the same detector.
>
> Start with a cheap exact challenge to the inference on which you will rely, or a guide whose direction and failure condition are specified first. Do not use a comparison law to refute a claim confined to Wilson. If the full estimate resists, what matters is a proved Wilson bound removing a specified contribution that could otherwise grow without limit, with its residual stated in (1) and its uniformities tracked. No fixed number of summands, change of variable, or bound growing with the cutoff earns that result. Give the source, witness, cost and first unproved estimate. Stop on success, an exact-scope refutation, or exhaustion under PLAN §3. No method is prescribed. Do not verify the base.

### Ac · one check of A

> Check the submitted A once as the independent top-effort other-model checker. Use PLAN 2553.1, its check 0 and A's primary sources. Establish what is actually bounded, especially the positive part after the full component and translation averages, the coverage of spatial differences and accuracies, which radii count, dependence on the cutoff, the growing number of levels, and whether any near-perfect levels have implicitly been excluded. Independently test the hardest inequality. Trace the price through (1) and (2). The partial bound already present in §5.4 cannot earn B on its own. No replay of the base.
>
> Distinguish a proof of A, a usable partial Wilson estimate removing an unbounded contribution, a genuinely strictly weaker replacement, an equivalent formulation, an adverse test and an ordinary open return. A strict comparison needs the old-to-new implication and a proved failure of the reverse on the same class under contract r8. For a negative verdict pin scope and primary evidence. Give HOLD, FAIL or OPEN per material claim, the surviving estimate, its precise witness and the first missing line. Apply PLAN §3 literally. State whether B can run unchanged, or the exact single eligible repair if any. Keep additional arguments of your own separate and unchecked. Stop after this verdict.

### B · nearly perfect agreement

> G1′ · In the same translated private-region experiment as A, test whether almost the entire conditional stress fluctuation can be read separately on both sides of a physical guard. A shared phase label could defeat this step. Maxwell or weak U(1) radiation could already defeat A with no almost perfect level. A tensor spectator need not be read by the mark and tests the implementation and cyclicity hypotheses. Give each comparison its true scope.
>
> G2 · The target is the loss of good radii to the maximum in (1), on the precise set paid for by A. Exclude worst-case pair norms, filter gaps, seeds and reformulations of physical-separation covariance. If the assigned estimate is already a spent equivalent, give the proof of that fact and stop.
>
> G3 · Retain A's compatible physical choices and their actual quantifiers. No fixed uncalibrated physical side.
>
> Prove or refute that some \(\eta>0\) leaves a positive lower density of A's radii with \(p_j\le1-\eta\), as in (B) of PLAN 2553.1. Use the exact A return and verdict. If dispatch is on a partial estimate under §3, the target is the same conclusion for the certified candidate set there, stated conditionally on the one named residual and with no other new premise. The surviving density and the margin must retain a common physical rate. A bound at a different optimizer or in almost every character without the specified transfer does not pay this.
>
> Start with an exact cheap challenge or a guide with its direction and failure condition fixed first. A partial answer must actually exclude a specified source of near-perfect prediction on the Wilson law and state the remaining price in the joint density. State separately what the sum bound buys and what controls the worst level. Stop at a proof, an exact-scope refutation or exhaustion under §3. No method is prescribed. Leave base verification untouched.

### Bc · one check of B

> Give the one independent top-effort other-model check of B. Derive the verdict from B and its primary sources on the exact witness frozen by PLAN, check 0, A and Ac. Test the hardest small-denominator and rare-event estimates independently. Recompute the joint density after all exclusions, with every limit in order, and trace any claimed consequence through the physical constants and phase selection. If A was partial, keep that residual visible. Do not verify the base.
>
> For each claim give HOLD, FAIL or OPEN and the reason. Pin counterexamples, adverse uses and repairs to the exact assertion and class. Say whether the whole crux has a path, what remains conditional, whether any endpoint actually moved, and the first unpaid line. Identify an eligible repair under §3 if there is one. Separate your own additional arguments as unchecked. Stop after the verdict.

### R · one earned repair only

> G1′ · The object of repair is exactly the single defective implication or failed method identified as eligible in the immediately supplied verdict under PLAN §3. That verdict's source lines, surviving estimate, changed obligation and original consumer define the handover. Keep its original falsifiers, including the relevant radiative, phase and spectator controls. Stop if they do not determine a unique task.
>
> G2 · Restore the specified implication at its paid scope or prove the specified altered inequality with its consumer. No return to a spent equivalent, low block, all-function filter gap or seed.
>
> G3 · Keep physical scales free subject to already proved witness restrictions.
>
> You are the different repair author. Test the identified defect first by a cheap exact challenge or a guide with declared direction. Resolve this one obligation on the original witness, or document exactly why the surviving bound does not reach it. A new sufficient condition still owed is not a repair. State the first missing line. Stop after this attempt. Do not verify the base.

### Rc · one check of the repair

> Independently check R at top effort against the single original defect, surviving proof, specified replacement and consumer in its dispatch verdict. Use primary sources. Check the corrected implication, constants, adverse scope and witness through to the first downstream use, without replaying the construction. Identify any new hypothesis and whether the repair actually removed the defect. Give HOLD, FAIL or OPEN for every material claim, the first unpaid step, and exactly which dependent work if any is now cleared. Keep new arguments of your own separate and unchecked. No further repair is commissioned.

## 3. Return rule, revision 2553.1

1. **Admission.** Apply the one other-model check at maximum effort before any use, including a negative test. Check 0 covers all of this return. No automatic second check of a confirmation. Quarantine any additional result invented in a check until it gets its own such check. For the gate history see LANE/FINISH.md:69–73,2426,2431,2654,2661 and cmteq-owner-decisions-neon.md:65–69. Precisely the signed, occupied, separated-private-region estimate is proposed for G1′. Compare cmteo-collar-wilson.md:225–232 and the caution in plan-2545-V-astra63-check.md:692–699. Here a prior averaging operation is fully paid, and the proposed source of gain is (23) across separated regions. A fresh name for an excluded resampling filter would fail. If check 0 identifies that identity, withhold dispatch. Use one cheap falsifier inside each author job in place of a separate GUIDE row for this allocation, as in row 2546. Cap routine obstruction study at about one fifth. An exact-scope disproof may end a job immediately.
2. **Progress.** A new paid input has to be proved and checked with a consumer. A replacement earns progress only if proved or checked strictly weaker on the stated common class with all new costs included. Require old implies new, evidence that the converse fails there, and sufficiency with the retained inputs. See cmtev-contract-r8.md:48–54. A finite inequality has its own scope. No physical credit for the existence of (2), a favorable example, a bound on finitely many summands of A, or a physical constant tending to zero in a later limit. Report endpoints only under LANE/FINISH.md:73. No endpoint is changed here.
3. **Release.** If 0 clears the interface, send A, then Ac. If A already proves the joint claim, skip B and decide again on the checked path. Otherwise send B only for checked A or for the following precise partial success. There must be a common family, a certified set of lower density \(\theta>0\), and a specified subset of levels on each of those radii whose total was previously unbounded in the estimate and is now uniformly bounded. The sole residual for A must be the sum on the complementary levels on that same set. B must bound the maximum on the certified set, retaining positive lower density, with the residual sum bound needed there still explicit. Do not multiply two marginal fractions. Require Ac to certify that the surviving statement can use B as written. If an author uses the local alternative §5.8, the cost (T) is an extra open input until proved. It earns no extra slot. On a plain open A or incompatible choices stop the allocation after Ac. Do not spend B as consolation.
4. **Failure.** K1 refutes the assertion in its own class. K2 breaks a proof. K3 excludes a method only in its proved scope. K4 spends a budget. One unproductive submission ends ordinary work on that line in this packet. The older two-attempt ceiling remains binding across renamings. Preserve earlier counts and rule 13(g) eligibility. Assign at most one R followed by Rc in the packet, at the first checked K2 or K3, including one at a K4 stop, with exactly one identified repairable step, a proved surviving estimate and an unambiguous corrected obligation restoring the consumer. Prioritize P then A then B in a tie. No repair for mere openness or the false assertion of K1. If the eligibility or correction is ambiguous, carry it to the fresh decision. A failed repair ends that approach. These allocation limits do not by themselves kill a mathematical direction.
5. **Adverse uses.** Pin exact test, source revision, authority, scope and one verdict before relying on it. The lead records rejections under rule 14 and reopens and redoes every affected item in registry order if the test falls, before further work of that kind. The staged registry calls itself incomplete (test-registry.md:69–77). Absence there is not clearance. A comparison theory can break an inference using only its common hypotheses. It cannot refute a Wilson-only assertion merely by sharing a symmetry.
6. **Decide again** at the first blocker with no eligible repair, exhaustion, a checked path or counterexample changing the decision, a revised adverse test, a genuinely competing physical estimate, a new top-model crux return or an owner target change. At a joint success record exactly which base and group hypotheses remain. Do not start base replay in this packet. At exhaustion report what came off the input list and what did not. No repeat of V, K or S is queued.

## 4. Owner and handoff

**ARGUED.** Nothing additional is needed from the owner. Keep physics on the Mini, serialize Lean and heavy numerics, and use the existing model access for checks. No purchase, external posting, account, record change or new scheduler is part of this return. The literal run bodies are also under ym4d-plan-2553/briefs/. The decision above is complete without treating the next section as checked.


## 5. First run P · started here after the decision

**Status.** The proofs below are written by the author of this plan. All await 0. In this section PROVED refers to the stated hypotheses. No dynamical assumption about SU(2) is included in that label unless explicitly listed.

### 5.1 First challenge · an invisible guard is not independent noise

**PROVED · analytic control outside Wilson.** Let a real standard Gaussian G be the guard. Take left and right readings \(Y=\lambda G+\sqrt{1-\lambda^2}\,Z_1\), \(Z=\lambda G+\sqrt{1-\lambda^2}\,Z_2\), where the noises and G are independent standard Gaussians and \(0<\lambda<1\). The private parts are conditionally independent given G. Use no exterior, and the centered bounded signal \(h=\tanh Y\). The left prediction is h. The right prediction tends to h in second norm as \(\lambda\uparrow1\), because its squared error is at most \(\mathbb E|\tanh Y-\tanh Z|^2\le\mathbb E|Y-Z|^2\to0\). The squared norm of h is fixed and positive. Thus the normalized agreement tends to one while the sum of the two conditional variances divided by the original variance tends to zero. With two independent copies of the entire experiment, the same assertion holds for the difference of the two marks by orthogonality. A centered difference alone cannot guarantee the margin. In contrast, when the private parts are independent conditional on just the exterior, the agreement is zero by conditional centering. These two tests fix the sign and the need for the severe-level clause. They give no estimate on the Wilson family.

### 5.2 The area cost can be removed at fixed physical width

**PROVED · finite periodic Wilson probability.** Work in the realification of the vector-valued \(L^2\). Conditional expectations are orthogonal projections, including with several components. All support statements below mean measurable versions. The Wilson density is positive and bounded above and away from zero at each finite cutoff by compactness. In particular the conditional integrals used here exist and can be chosen by the density formula. No uniform bound on that density is used.

A link outside the surface list has an endpoint strictly inside or an endpoint strictly outside. It cannot have both. No plaquette can see both kinds, since its vertices have maximum-coordinate diameter at most one lattice step. Thus, given the listed links, Haar measure and the density split the remaining integration into independent inside and outside. This also handles edges and corners. Conditioning on the entire exterior including the separating links therefore gives \(f_j\). These exterior information sets are nested, so
\[
 \mathbb E[f_j\mid\text{exterior at }j+1]=f_{j+1},\qquad
       \|f_j-f_{j+1}\|^2=q_j-q_{j+1}.                              \tag{3}
\]
The same holds between any two of the indicated radii. The sweep acts in the full four-dimensional law, with no choice of a preferred temporal boundary.

The support of \(P_B h\) when h has support S lies in \(S\setminus B\) together with the outside links of plaquettes meeting B. This follows by canceling factors in the conditional density. If S misses B, there is no change. Nonadjacent boxes have conditionally independent interiors given their joint exterior, so their projections commute and their product integrates out their union. One color therefore propagates support by at most one box diameter plus a plaquette in maximum distance, even when that color has very many boxes. A plaquette uses starting cells separated by at most one in each circular index. A side-w box can consequently conflict only with starts within w cells per coordinate, so the d in §1 suffices. The number of colors is bounded by \(d+1\) by choosing an unused color at each step. Each layer enlarges the relevant set by at most \(3\ell(64+3)\) on sufficiently fine meshes, allowing for endpoints. By the strict choice of b, even the union of boxes active during the sweep misses \(X(j+1)\). For this assertion one may simply omit, in each layer, all boxes missing the current support bound. The remaining integration is identical. Rounding the two surfaces costs at most two mesh lengths, absorbed by the slack.

Every retained projection fixes \(f_{j+1}\). The resulting product and its adjoint fix it. Hence
\[
  \langle h_j,f_{j+1}\rangle=q_{j+1},\qquad
 q_{j+1}\le\|h_j\|^2\le q_j,\qquad \mathbb E h_j=0.                \tag{4}
\]
This assertion is about the product with inactive operations omitted **on this input**. It would be wrong to claim that the full sweep fixes an arbitrary function on the next surface.

For the energy estimate keep every projection, writing \(x_0=f_j,\ x_i=P_i x_{i-1}\) through the last box, \(x_{\rm last}=h_j\), and \(e_i=\|x_i-x_{i-1}\|\). Orthogonality gives
\[
                     \sum_i e_i^2=q_j-\|h_j\|^2 .
\]
After step i the residual for i is zero. At a later commuting projection its norm cannot increase, since \(I-P_i\) commutes with that contraction. At a later neighbor k its increase is at most \(e_k\) by the triangle inequality. Squaring the sum of those later increments costs at most d by Cauchy–Schwarz. Each k enters the sums for at most d earlier neighbors. Thus
\[
 \boxed{\quad\sum_{B\in\mathcal B}V_B(h_j)
    \le d^2(q_j-\|h_j\|^2)\le d^2(q_j-q_{j+1}).\quad}              \tag{5}
\]
This is the ordering argument of Anshu, Arad and Vidick applied directly to conditional integration. There is no factor for shell area, inverse mesh, bare coupling, slow force, or a far-row likelihood. The left side is for the once-integrated signal. Replacing it by the original signal in this proof would lose the zero-residual step.

### 5.3 From small signed agreements to (2)

**PROVED.** Suppress j. In the Hilbert direct sum over all origins with normalized counting weight, let \(v=\|z\|^2\), \(S=\|U\|^2+\|V\|^2\) and \(c=\operatorname{Re}\langle U,V\rangle\). Here and in this paragraph the norms include the average. The tower property gives
\[
 \langle z,U+V\rangle=S,\qquad
 \overline{V_A(h)+V_B(h)}=2v-S,\qquad S^2\le v(S+2c).             \tag{6}
\]
Indeed \(U,V\) are the projections of z on their respective information sets. The second equality follows by subtracting each squared projection, and the third by Cauchy–Schwarz. In particular \(c\le v\). If \(v=0\) both child costs vanish. Otherwise put \(r=c_+/v\). Then
\[
 {2v-S\over v}\ \ge\ {3-\sqrt{1+8r}\over2}
 = {4(1-r)\over 3+\sqrt{1+8r}}
 \ \ge\ {1-r\over1+r}\ \ge\ (1-r)^2 .                           \tag{7}
\]
The penultimate comparison uses concavity of the square root at one. One can also check the direction of the estimate without taking a square root. The exact identity
\[
 v=\overline{V_A(h)+V_B(h)}+2c-\|z-U-V\|^2
\]
shows why negative agreement never has to be paid. It gives a weaker estimate near one.

Let \(b_s\) be the cell count of a level-s rectangle with \(b_0=m^4\), and let \(v_s\) include a final leaf level. Translation averaging gives \(2v_{s+1}\) for the two child costs. Thus
\[
 {v_s\over b_s}\le {2l(n)\over n}\,(1-r_{js})^{-2}
                              {v_{s+1}\over b_{s+1}} .             \tag{8}
\]
Use (8) only for \(r_{js}<1\). It uses no invariance under moving a cell of one width to a cell of a different width. It uses the permutation of all origins by adding the child's offset.

Here the geometry has a finite price \(\Gamma\) independent of m. Indeed
\(l(n)\le n/2+\sqrt n+2\le 3n/4\) for \(n>64\), and
\(\log(2l(n)/n)\le 4/\sqrt n\). These follow by dividing by n and using \(1/\sqrt n<1/8\). The sum of inverse square roots of successive common lengths, counted backwards before stopping, is bounded by a geometric series with ratio \(\sqrt{3/4}\). There are four splits per round. One can take
\[
                 \Gamma=\exp\!\left({16\over1-\sqrt{3/4}}\right).
\]
This loose choice also covers no rounds. For a joint good radius, \(-\log(1-r_{js})\le r_{js}/\eta\) by integration. The initial cost is \(\|h_j\|^2\) since the initial exterior is empty, and the final one is \(m^{-4}\sum_B V_B(h_j)\). Multiplying (8) and using (4)–(5) gives
\[
 q_{j+1}\le \|h_j\|^2
 \le {\Gamma\over w^4}\exp(2C/\eta)\sum_{B\in\mathcal B}V_B(h_j)
 \le \Gamma d^2 \exp(2C/\eta)(q_j-q_{j+1}).
\]
This proves (2) with \(D_0=\Gamma d^2\). No uniform mixing assertion went into it. In particular the increasing number of boxes cannot by itself defeat the leaf estimate. The sum and maximum in the question are still unpaid.


### 5.4 A part of the growing sum can be bounded now

**PROVED · all scales larger than the support, with an explicit qualification on the denominator.** This is an additional estimate on A. It is useful because the limit of periods precedes the limit of shell radii. For a fixed j the number of levels larger than the whole experiment is already unbounded. The result does not assume any mixing or (A).

Put \(H=\|h_j\|^2\), and enclose the support of \(h_j\) in a cell cube of side R, with \(R=O(1+(j+1)b/\ell)\) by §5.2. Write \(W_s=m^4 v_s/b_s\) and \(J_s=m^4(\overline{\operatorname{Re}\langle U,V\rangle})_+/b_s\). For the initial segment of levels with \(l(n)\ge R\),
\[
       \boxed{\quad\sum_{s:\, l(n)\ge R} J_s\ \le K H,\qquad
       \sum_{\substack{s:\, l(n)\ge R\\ W_s\ge \delta H}}r_{js}
                       \le K/\delta\quad(\delta>0).\quad}          \tag{9}
\]
K is an absolute geometric constant. If \(H=0\) all terms are zero. The second statement pays even a scattered subset, and the positive part is after translation averaging. Keeping the factor \(W_s\) in the first bound matters.

**Proof.** At an origin where either child misses the support, one of U and V equals z. Then the local inner product is the squared norm of the other prediction, and equals \(V_D(h_j)-V_A(h_j)-V_B(h_j)\). Indeed the child missing the support has zero cost, and the squared norm of the other residual is the parent cost minus the projection square. The inner product is nonnegative there. At any remaining origin its absolute value is at most H, and the error in this equality is at most \(4H\), by contraction. Write \(e_s\) for the number of origins where both children meet the enclosing cube divided by \(b_s\). Averaging the equality with error, we obtain
\[
             J_s\le W_s-(2l/n)W_{s+1}+5H e_s
                   \le W_s-W_{s+1}+5H e_s .                       \tag{10}
\]
Here the extra \(H e_s\) permits taking the positive part, since the negative contribution is supported only on the exceptional origins.

For clarity about the counting, in the split direction the set of offsets at which an interval of length l meets a fixed R-interval has at most \(l+R-1\) members. The union of the two offset sets has at least n members, by fixing just one point of the R-interval and using the fact that the children cover the parent. Thus at most \(2l-n+2R\) offsets meet both, including on the periodic first cut. In each unsplit direction of length t there are at most \(t+R\) offsets, with \(t\ge l\). Consequently
\[
             e_s\le 2^3\big(4/\sqrt n+2R/n\big).
\]
Both sums on the right are bounded by geometric series going back from the last included round, with at most four levels per round and \(R/n\le1\) there. Summing (10) uses \(W_0=H\), \(W_s\ge0\). Take K to be one plus five times the resulting geometric sum bound. Dividing by \(W_s\) only where it is sufficiently large proves (9). \(\square\)

**PROVED · the margin at the same large scales.** If both \(W_s,W_{s+1}\ge\delta H>0\) and \(l(n)\ge R\), then \(1-r_{js}\ge\min(1,\delta/2^5)\). Indeed \(2c\le S\) in (6), so for \(c\ge0\) the margin is at least \(v_{s+1}/v_s\). At this size the number of translates touching the support is at most \(2^4 b_s\), so \(W_s\le2^4 H\). Use \(b_{s+1}/b_s=l/n\ge1/2\). The negative-sign case costs nothing.

**PROVED · a sufficient way to identify the unpaid large boxes.** Choose a further surface k, for instance \(k=3j\) at the same spacing, with room in the torus. Let I be the links with an endpoint strictly inside it. The omission argument in §5.2 gives \(P_I h_j=f_k\), because every active integration takes place inside I and the exterior prediction of \(f_j\) is \(f_k\). Thus any D containing I has \(V_D(h_j)\ge H-q_k\) by monotonicity of conditional variance in the resampled set. Enclose I and the support in a cube of \(R_k\) cells. At side lengths at least \(2R_k\), at least \(b_s/2^4\) origins contain that cube, by choosing the offset separately in each axis. Hence
\[
                         W_s\ge 2^{-4}(H-q_k).                     \tag{11}
\]
In particular on radii with \(q_k\le(1-\zeta)q_{j+1}\), \(\zeta>0\), all levels with \(l\ge2R_k\) have both a bounded total charge and a margin depending only on \(\zeta\) and the geometry. This assertion uses (4) and applies to parent and child. The case \(H=0\) is harmless.

**OPEN.** This identifies why a calculation for the remote levels can still fail. A near-persistent prediction can have a vanishing normalized *conditional* variance even at boxes containing the whole mark. I have no Wilson bound on the frequency of those radii, or on the growing sum at the levels below the support scale. In particular the checked bound on \(C(2t)/C(t)\) is not a bound on \(q_{3j}/q_{j+1}\). Neither (9) nor (11) authorizes dispatching B without A. A must remove an additional unpaid contribution. This is a limit on the use of the result even if 0 upholds it.


### 5.5 Bounded readings on the same family

**CITED premises only.** Here is the promised scope of L. Use the specific published witness of Y/WilsonProof/Construction:95–103 and PublishedLattice:11–26. The family is \(E.{\rm paths}.{\rm family}\) with E as in N/YM/Integration/WilsonGraphPaperCorrelations:51–59,69–76 and SignedWilsonExpansion/Public/World:43–47. In the rest of this paragraph paths without Y are relative to N/YM. FullVolume/Cross:30–54,65–75 supplies the Run, Makes and Ties including tabs and scrim. Use Y/PerturbativeMatching/NativeLattice:12–22,32–36 and Extraction/LatticeFamily:20–26 for identification of the microscopic reading. These are assumptions on the actual construction witness. It would not follow from the leading bare running or from the type of an arbitrary continuum hierarchy.

The precise approximation statements used are MergeProof/South/FinalG:14–31,47–48,74–81 (inTime with the indicated open level), Next/UV_STRESS/Atom:24–39 (Origin), Extraction/Orders:20–47 (full and late), Push/GRID_APPROXIMATION/Palette:18–26 (real basis) and Source/Construction:103–126 (locality, invariance, continuity and linearity). Fix the finite list of microscopic representatives for the \(iT_{0j}\) labels once. Take a common fixed reference level J above the grade reference levels. For each grade use the auxiliary level supplied by the tabs choice at \(1,J\), at least J and open, as in FinalG:78–81. For each basis vector fixed by star, each fixed tolerance \(e>0\) and the full extraction order assume the stated conclusion Origin. It gives a uniformly bounded interior reading for which the error D has
\[
                 \mathfrak r(D)
 =\left|\mathbb E\prod_{i\ \mathrm{cells}}\operatorname{copy}_iD
              \right|^{1/\#\mathrm{cells}}\le e .                \tag{12}
\]
The order is eventual in period and then eventual in cutoff for each period. The readings may depend on both. Restricting to the chosen periods preserves this statement. The raw readings are interior on this tail by the fixed stencil, continuity and gauge invariance. Use Cells/Cut:21–33,105–117, Lattice/Path:190–195, Cells/Packing:21–42,76–79, Cells/Tiling:22–38,49–72,220–227 and Cells/Certificate:14–24 for the chambers, copies, reflection positivity and product bound. Specifically the modulus of a moment with a different interior reading in each cell is bounded by the product of their individual roots. These hypotheses are used as statements. I have not checked the construction or its proof. The following is also a conditional proof from just these approximation and reflection premises if the identification of a release witness is held open.

**PROVED under those premises.** The centered cell has odd lattice width n and fixed physical width \(h=na\) at level J. Oddness follows from the successive odd blocking factors in Y/CutoffTrajectory:30–39. The cell period is even. The cell index \(p e_0\) refers here to the time direction, with p odd. Its copy reverses just that coordinate and conjugates the reading. Indeed the origin setback is \((n-1)/2\), and twice that setback cancels the reversal bias \(n-1\) in the copy formula. The time coordinate of a site x is sent to \(pn-x_0\), with corresponding oriented link reflection. Use the error at the origin, its copy there and unit functions elsewhere. Their moment equals \(K_D(ph)\) by translation. Therefore \(|K_D(ph)|\le e^2\) for p equal to three and five, on sufficiently large periods.

To put this on an even separation use link reflection in the plane half a step from zero. The two translates with centers \(1/2+3n/2\) and \(1/2+5n/2\) in lattice units are at integer positions and strictly in the same open half with their supports. Their Gram diagonals are \(K_D(3h),K_D(5h)\) and the off-diagonal is \(K_D(4h)\) by translation of the reflected pair. The seam positivity just cited gives
\[
                    0\le K_D(4h)\le e^2 .                         \tag{13}
\]
Nonnegativity at the even spacing also follows by site reflection. This avoids assuming the copy at cell four is an adjoint. It is not.

Spatial translation preserves the reflected seminorm at \(u=4h\). Expand the finitely many fixed representatives in the real coordinate basis with complex coefficients. Take the same bounded substitute for both spatial translates of each basis component, with tolerances small enough that the sum of absolute coefficient times tolerance, including the factors of \(1/(2r)\), is at most \(\epsilon\). Use the denominator \(2r\) with displacements rounded to opposite sites. The triangle inequality for the positive Gram seminorm proves L componentwise and for the full vector. This uses no aligned tiling between different spatial displacements. The mixed terms are controlled by reflection Cauchy–Schwarz. By translation invariance each difference has mean zero, its supremum bound is uniform at fixed accuracy and displacement, and the time support stays inside the fixed cell. We can use a common spatial cube by restricting all r to a bounded interval. This proves the asserted L on the stated inputs with \(u_a=4na\).

### 5.6 A single bounded vector is enough

**PROVED · choice of experiment.** Fix a sequence of positive spatial displacements tending to zero and a sequence of positive accuracies tending to zero. Take every pair from those two sequences in a countable enumeration indexed by \(i\ge1\). Denote its bounded vector by \(F_i\) and a fixed common-in-cutoff bound for it by \(M_i\). On tori before the guaranteed tail for i, put that component equal to zero. This can be arranged by always checking the support and bound and using zero when unavailable. It does not change any fixed component's eventual assertion. Use the direct Hilbert sum
\[
       F^\circ=\bigoplus_{i\ge1} d_i F_i,\qquad
       d_i={2^{-i}\over 1+M_i}.                                   \tag{14}
\]
Take the physical support cube common to all. A finite number of distinct stress representatives and a fixed J suffice. The tail of the vector is uniformly bounded in supremum norm by the tail of \(\sum_i2^{-i}\), so it is a bounded, centered, gauge-invariant local reading. Conditional expectations and real Hilbert inner products commute with passage from finite truncations by norm convergence. In particular (3)–(11) hold for this vector. A ratio is always formed from the limiting sums with the zero convention. No claim of uniform convergence of ratios near a zero denominator is needed.

Use (1) for this one vector, including the sum over i inside every inner product and **inside the sign test**. Only one pair of densities and one pair of constants are asked for. No bound on the individual angles of an accurate or rare component is required. The weights can be changed to any strictly positive fixed weights with \(\sum_i d_i M_i<\infty\). Set them before taking shell or volume limits. Allowing a weight to vanish as the cutoff changes would break the next step.

**PROVED · physical exponent.** Write \(D_*=D_0 e^{2C/\eta}\) and \(\kappa=\log(1+1/D_*)\). At a good radius (2) gives \(q_{j+1}\le e^{-\kappa}q_j\), also when \(q_j=0\). At other radii use (3). By the lower densities in (B), for every sufficiently large fixed N there are at least \(\theta'N/2\) joint good radii on the ordered tails. This follows by using strict slack successively at the three lower limits. Let \(M=\sum_i d_i M_i\). Then
\[
                q_{2N}\le M^2 e^{-\kappa\theta'N/2}.               \tag{15}
\]
For a fixed large physical separation \(t=k u\) with k an integer, choose \(N=\lfloor t/(4b)\rfloor\). On the fine and large tails the distant reflected reading is entirely outside the last surface. Indeed its center is at distance tending to t while the radius is at most \(t/2\) up to rounding. Reflecting the full integral about zero if necessary puts the unreflected F at the origin. Conditional expectation on the exterior and Cauchy–Schwarz bound the modulus by \(M\sqrt{q_{2N}}\). Reflection about the midpoint, an integer plane since \(k u_a/a\) is even, gives nonnegative diagonal readings for every component. More explicitly, on the even torus condition on both spatial rows fixed by this reflection. Each remaining half has the reflected law of the other and they are independent given those rows, by the plaquette separation used in (3). Thus the integral is a sum of squares. We have
\[
   0\le d_i^2 K_{F_i}(k u_a)\le K_{F^\circ}(k u_a)
        \le M^2 e^{-\kappa\theta' N/4}.
\]
For each i, therefore,
\[
 \limsup_* K_{F_i}(k u_a) \le L_i e^{-\gamma k u},
 \quad
 \gamma={\kappa\theta'\over16 b}>0,\quad
 L_i=d_i^{-2}M^2 e^{\kappa\theta'/4}.                             \tag{16}
\]
The statement is for all sufficiently large fixed k. There is no common tail in cutoff for infinitely many k. Small \(d_i\) can delay a visible effect arbitrarily, but they cannot affect the exponent. If the separate-reading option of §1 is used instead, exactly (15)–(16) hold with the individual bound and weight one at each fixed i, provided the exponent is common.

### 5.7 Removing the bound and selecting the phase

**PROVED · two interpolations.** On the finite torus let Z have support within the stated time margins. For integer distances x and y in lattice units with supports in the open positive half, the Gram form of translates has entries \(K_Z((x+y)a)\) by translation. It is positive by the two-row argument. Consequently K at successive even separations is nonnegative and log convex between the two margins. Explicitly the square of a middle entry is at most the product of its two neighbors by the Gram inequality at successive centers. Iterating gives geometric interpolation between any two endpoints in that range. To include zeros one may add a positive constant to all entries, a positive constant Gram kernel, interpolate the logarithms and let the constant decrease to zero. The same applies on the grid of multiples of \(u_a\), using centers separated by \(u_a/2\).

First fix i and \(Z=X_r-F_i\). At the opposite end \(K_Z(P-u_a)=K_{\Theta_0 Z}(u_a)\), by translating the factors around the circle. This endpoint is bounded on the ordered tails at fixed i. The part from the reflected raw vector is bounded by convergence of finitely many separated token pairs, Y/LatticeFields:55–66, FiniteVolume:33–42 and Existence:20–31. Those pairs have positive fixed separation. The bounded substitute costs at most \(M_i\) in seminorm. The triangle inequality gives the assertion. Interpolate from \(u_a\) to \(P-u_a\) at \(k u_a\). For fixed k the weight of the far endpoint, \((k-1)u_a/(P-2u_a)\), tends to zero after the mesh limit. Therefore
\[
               \limsup_* K_{X_r-F_i}(k u_a)\le\epsilon_i^2 .       \tag{17}
\]
Use any slightly larger positive bound at the near endpoint first and then decrease it to the given bound. This shows that L alone at one spacing is enough with the stated support and reversed raw-pair hypotheses. Equality of the two endpoint readings for an arbitrary mark has not been assumed.

Second, denote the limiting unselected raw reading by \(K_r(k u)\). It exists by the same separated-pair limits. For \(1<j<k\), interpolate the bounded mark between \(u_a\) and \(k u_a\), take upper limits at fixed k, and then let k increase. At the first endpoint use the seminorm triangle inequality and L. At the other use (16). This gives
\[
 \begin{split}
 \limsup_* K_{F_i}(j u_a)
    &\le \big(\sqrt{K_r(u)}+\epsilon_i\big)^2 e^{-\gamma(j-1)u},\\
 \sqrt{K_r(j u)}
    &\le\epsilon_i+\big(\sqrt{K_r(u)}+\epsilon_i\big)
                                     e^{-\gamma(j-1)u/2}.
 \end{split}                                                       \tag{18}
\]
Indeed the weight on \(\log L_i\) is \((j-1)/(k-1)\), tending to zero at fixed i. The second line uses (17). Send the accuracy to zero at fixed r along its own subsequence of indices. The resulting bound is \(K_r(j u)\le K_r(u)e^{-\gamma(j-1)u}\). Sending accuracy to zero in (16) directly would have had an uncontrolled prefactor.

**PROVED · no loss at an exceptional character.** Write \(K_{r,\chi}\) for the corresponding raw, reflected finite-difference reading in character \(\chi\). It is continuous in the character at each fixed separation, has mixture \(K_r\) for the full-support probability, and is positive in the Hankel Gram sense. These are Y/CorrelationHierarchy:117–134 and the checked phase positivity of R cited above, applied to sums of single-site words with the actual adjoint. The latter application uses time translation invariance within each character. For completeness, this invariance follows on strictly time-ordered separated points from translation covariance of the boundary fields and tube uniqueness, and on the separated set by continuity, as used in plan-2524-D-astra63.md:240–246. Only the two-point case with distinct times is needed. For a fixed pair of translation times the Gram entries thus depend on their sum.

If some character had \(K_{r,\chi}(2u)>e^{-\gamma u} K_{r,\chi}(u)\), its first reading must be positive by the Gram inequality with the third. By continuity there would be a nonempty open set with first reading bounded below by a positive constant and ratio exceeding a fixed number \(\alpha>e^{-\gamma u}\). Successive ratios cannot decrease by log convexity. Integration over that open set would give a positive constant times \(\alpha^{j-1}\) as a lower bound on \(K_r(ju)\) for every j. This contradicts (18) after the accuracy limit. The same argument at any consecutive pair gives
\[
                   K_{r,\chi}((j+1)u)
                    \le e^{-\gamma u} K_{r,\chi}(ju)
\]
for every character and integer \(j\ge1\). No measurable choice of a uniform onset in \(\chi\), or atom at the selected character, is required.

At the selected character take the spatial displacement sequence to zero at fixed j. Separated smoothness and the checked curl identification give \(C(ju)\le C(u)e^{-\gamma(j-1)u}\). If the positive measure had weight below \(\gamma\), some compact energy interval with upper endpoint strictly below \(\gamma\) would have positive weight, violating this inequality as j increases. Thus \(m_W\ge\gamma\). With the detector premises of §1, \(m_{\rm phys}\ge\gamma/2\). A nonempty positive spectrum still belongs to the nontriviality and detector hypotheses. This proves a conditional statement about the entire physical space, without assuming a uniform spectral gap on the cutoff tori or passing a sharp projection through a weak limit.


### 5.8 How much physics would still be missing with only local scales?

**PROVED · an alternative with a qualitative residual.** There is a way to test a partial answer without asking it to price an unbounded list of levels between a given experiment and the period. It does not silently assume that extremality of a reconstructed phase controls microscopic tail information.

At fixed N take \(k=3N\), with k now a shell index. Enclose I of (11) and every relevant swept support for \(N\le j<2N\) in a cube of \(R_*\) cells, with \(R_*\) bounded by a constant times \(1+Nb/\ell\) uniformly on the fine tails. This follows from the lower cell width and the propagation bound. Increase \(R_*\) to at least 64. Starting at the full torus, stop at the last common length \(n_*\ge 2R_*\) before a complete round would give a length below \(2R_*\). Such a round exists eventually in *. Then \(n_*<4R_*\) since \(l(n)\ge n/2\). Retain only levels from this common length **down** to the leaves, with all translates as before. At fixed N their number is bounded independently of both cutoffs. Let local success mean the same sum and maximum bounds on just those levels.

Suppose a positive lower density of radii have joint local success in the same order as (B). By (11),
\[
    2^{-4}(q_{j+1}-q_{3N})\le W_* .
\]
Starting (8) at that length and terminating at (5) gives for every such j
\[
        q_{j+1}-q_{3N}\le 2^4D_*(q_j-q_{j+1}).                    \tag{19}
\]
Subtract the *same* \(q_{3N}\) throughout the interval. All differences are nonnegative and nonincreasing. On successful steps they contract by \(1/(1+1/(2^4D_*))\). With the same slack in the density as in (15),
\[
     0\le q_{2N}-q_{3N}\le M^2 e^{-\lambda N},
 \qquad \lambda={\theta'\over2}\log(1+1/(2^4D_*))>0 .             \tag{20}
\]
For \(N\le n\) and \(2n\le R'\le 3n\) the loss from \(2n\) to \(R'\) is bounded by (20) at n. In particular for every fixed integer \(J\ge2N\), sum (20) at the integers from N through \(\lceil J/2\rceil\). Since \(2(n+1)\le3n\) for \(n\ge2\), monotonicity gives
\[
    \limsup_* (q_{2N}-q_J)
          \le {M^2 e^{-\lambda N}\over1-e^{-\lambda}} .           \tag{21}
\]
Only finitely many comparisons at once are used before the limits.

In this version the following qualitative input would suffice.
\[
                         \inf_{J\ {\rm large}}\liminf_* q_J=0.    \tag{T}
\]
In fact fix N, take the lower limits of \(q_{2N}\le q_J+(q_{2N}-q_J)\), use (21) and then take the infimum over \(J\ge2N\). The lower limits are nonincreasing in J. This gives the same exponential estimate for \(\liminf_* q_{2N}\). One must still handle the upper limits used in §5.7. For a fixed i and fixed integer \(k>j>1\), the pointwise inequalities of §§5.6–5.7 bound the raw reading at \(ju_a\) by the approximation error plus the seminorm interpolant at \(u_a,k u_a\). Its first endpoint and the error have upper bounds from L and (17). Its last endpoint is at most \(d_i^{-2} M\sqrt{q_{2N}}\) for \(N=\lfloor ku/(4b)\rfloor\), exactly as before. Take a lower limit on that last factor, using the upper bounds on the others with arbitrary positive slack. This is legitimate at each nested limit because the raw reading has an actual limit. More explicitly at fixed period the liminf of a product of nonnegative factors is at most the product of the finite limsups of all but the last times the last liminf, and the same inequality holds at the period limit. Then let k increase and accuracy improve in that order. The exponential in (21) gives a positive rate by (18), with only its prefactor changed. Phase selection and the detector apply unchanged.

**OPEN.** The local sum and maximum, as well as (T), are unproved. Equation (21) shows why even controlling every scale comparable with or below the support does not let one drop the larger scales without comment. A nonzero limiting prediction can remain. Qualitative loss of this one prediction would suffice, with no required power or exponential rate in (T). This alternative is a precise way to assess a local return. It creates no extra slot and is not recorded as a strict weakening of the full packet.


### 5.9 Does the split between the two jobs survive a test on whole hierarchies?

**PROVED · two analytic controls, outside Wilson.** Here are tests on the *same sliding geometry* through an unbounded number of levels. They are useful for deciding what a partial result on either job means. Use spins at sites, assign a site to its cell, replace the surface by its sites and take any fixed order of coordinates. The two controls use columns parallel to time, independently at every spatial lattice site. Use the scalar bounded mark F equal to the difference of the two time-zero spins on two distinct columns a fixed physical distance apart. Its squared norm is a fixed positive constant. The mesh tends to zero first. The spatial locations lie in a fixed cube and the surfaces considered enclose that cube. Conditional projections, translated boxes, and the sweep use the same definitions with sites and nearest-neighbor bonds. No part of the comparison uses the continuum identification.

**One severe level.** Give each column one symmetric random sign throughout the period. This control has a hard constraint. The exterior of any box missing part of the time circle already knows every sign. Every leaf integration leaves F unchanged and every enclosing surface reads F. Until the first temporal split the parent boxes have full time length. A split in a spatial direction has zero agreement because it exposes disjoint sets of independent columns given the exterior. At the first temporal split each private region sees all the remaining signs of its parent, so \(U=V=z\) wherever the parent has a fluctuation. The translated variance is positive and the agreement ratio is one. Every subsequent parent has zero variance. Hence A holds, and B fails at every radius. This is an example of a single common label. Strict positivity of Wilson density excludes this particular construction at fixed cutoff. No uniform quantitative margin follows from that observation.

**Accumulation without a severe level on the scales that cause it.** On each column independently put a Poisson process of intensity \(1/P\) on the physical circle, conditioned on an even total, and change a fair sign at each point of the process. Sample the spins at the lattice sites. This law has strictly positive finite-dimensional densities with respect to counting measure. In fact the probabilities of even and odd parity on every elementary arc are positive. Before imposing total evenness these parities are independent. On a cycle the spin-increment parities already have even total, so the finite law is proportional to the product of the corresponding nearest-neighbor edge weights. It has the requisite shielding and disjoint conditional integrations. The scaling here deliberately keeps the number of changes tight on the whole period.

Fix j, so that its physical support radius is fixed as P grows. I show that \(a_j\) diverges even if we keep only levels on which \(p\) restricted to those levels is bounded away from one. All constants in the following comparisons are independent of m and the mesh. Constants indexed by j may depend on j.

Let t now count the **time cells** in a translated level-s box, and write \(W_s(Z)\) for its normalized mean variance on an arbitrary reading Z as in §5.4. There exist \(c,C>0\) such that, for all sufficiently large cell lengths in the hierarchy,
\[
                         c\,t/m\le W_s(F)\le C\,t/m .              \tag{22}
\]
For the full time axis a covered column has the variance of a fair sign. For a proper interval one has \(t\le3m/4\). If the marked site is inside, the closest exterior endpoint sign gives an estimator whose mean squared error is at most a constant times \(t/m\). Indeed a disagreement requires a Poisson point on an arc of length at most \(3\ell t+2a\). The conditioning on even total costs at most the reciprocal of the probability of no points, a fixed constant, and \(P\ge m\ell\).

For a fixed positive fraction of the t offsets covering the marked time, there are at least a quarter of the interval's cells to either side up to rounding. Take the offsets in the middle third and t large. Both arcs from that time to the nearest exterior sample on each side then have length bounded below by a fixed positive multiple of \(\ell t\). The complementary arc has length at least \((m-t)\ell-2a\), a fixed positive fraction of P eventually. With probability at least a constant times \(t/m\) the nearest exterior signs are opposite. To see this, restrict to two points on the circle, one in the interval between those exterior samples and one in the complementary arc. The probability of two points under the conditioned law is a fixed positive constant, and given that count the points are uniform. Conditional on the outside spins with opposite endpoints, the internal Poisson process is conditioned just on odd parity. This follows by independence on disjoint arcs and the fair orientation sign. The probability of exactly one internal point given odd parity is bounded below uniformly. For mean \(x\le1\) it is at least \(xe^{-x}/x\) since the probability of any point is at most x. Its position is uniform, so both marked signs have conditional probability bounded below. The conditional variance is therefore bounded below on this event. In each spatial coordinate the proportion of offsets covering one given column is exactly the side length divided by m. Combining these facts gives (22) for one column after normalization by box volume fraction. Conditional independence adds the two variances for the difference. This proves (22) without any assumption of equal cell widths.

Now \(\|f_j-F\|^2\le C_j/P\). Read the same columns on the positive-time face and use the elementary arc bound. The same holds at \(j+1\). Also \(\|h_j-f_j\|^2\le (d+1)(q_j-\|h_j\|^2)\), by applying Cauchy–Schwarz to the color increments, each a projection increment. Thus \(\|h_j-F\|^2\le C'_j/P\) by (4). Enclose their union of supports in \(R_j\) cells per side independently of P on the fine tails, as in §5.4. At levels with minimum length at least \(R_j\), only translates touching the support contribute. The same count as in (9) gives
\[
 W_s(h_j-F)\le 2^4 C'_j/P,\qquad
 \big|\sqrt{W_s(h_j)}-\sqrt{W_s(F)}\big|
                      \le \sqrt{2^4 C'_j/P}.
\]
The second inequality is the triangle inequality in the translated direct sum. Since \(P\ge m\ell\), choose a fixed \(T_j\) large enough. On the entire initial segment down to the last common length at least \(T_j\), (22) consequently holds for \(h_j\) with adjusted positive constants. Include the final common-length level as a terminal cost. The child time length is at least half the parent time length, and the volume ratio is at least one half. Hence \(v_{s+1}/v_s\) is bounded below uniformly on these splits. By (6), \(1-r_{js}\ge v_{s+1}/v_s\) for nonnegative agreement, with margin one for negative agreement. Call a common positive margin \(\eta_0\).

At the terminal level the length is less than \(2T_j\) because the next halving with overlap would cross \(T_j\). The terminal \(W\) is therefore at most a constant times \(T_j/m\). The initial W is bounded below. Multiplying (8) on this segment alone gives
\[
         0<c'\le \Gamma\exp\!\left({2\over\eta_0}
                     \sum_{\rm segment} r_{js}\right)\, C' T_j/m .
\]
Thus the sum diverges as m grows, on levels with the stated margin. At every fixed N there are only finitely many j in the tested interval. This failure at each fixed j therefore defeats A in its ordered limits. The estimate is consistent with (9) since the normalized variances on progressively smaller boxes shrink like their time fraction.

**ARGUED · significance for dispatch.** One cannot pay A simply by excluding individual near-perfect agreements. One cannot infer B from A in the general conditional-projection setting. At this stage the first control has hard constraints and the second establishes accumulation on a segment with a margin. The next section removes both qualifications. Neither asserts a separation within the Wilson class or a new exclusion test against Wilson work. The two controls use analytic estimates throughout.


### 5.10 Stronger controls · both distinctions hold with positive densities

**PROVED · still outside Wilson.** There are two questions left by the preceding controls. Could some finer level always defeat the margin in the accumulating example? Could strict positivity alone forbid a bounded sum with a severe obstruction? The answers are both no. I give the details because these would change what one would be entitled to infer from A.

Use the same circular process with arbitrary intensity \(\lambda>0\) per unit physical length. Denote the column spin by S. The mean of the sign change on an unconstrained arc of length u is \(\rho(u)=e^{-2\lambda u}\), by the Poisson exponential generating function. Given endpoint signs a and b at distances u and v on the two sides, the conditional mean of the internal spin is
\[
  {a\rho(u)+b\rho(v)\over 1+ab\rho(u)\rho(v)} .
\]
Indeed weight the first arc by the chance of the required second parity, proportional to one plus b times the intermediate sign times \(\rho(v)\), then normalize. This mean is a linear combination of the endpoints with nonnegative coefficients of sum at most one. Multiplication by \(1-ab\rho(u)\rho(v)\) gives coefficients proportional to \(\rho(u)(1-\rho(v)^2)\) and \(\rho(v)(1-\rho(u)^2)\), with common denominator \(1-\rho(u)^2\rho(v)^2\). Their sum is at most one because \((1-\rho(u))(1-\rho(v))\ge0\).

**Effect of the sweep.** Each marked column meets the surface in just its two temporal endpoints, for the enclosing radii in use. Other columns are independent. On that column the prediction of its original spin is a positive combination of those two endpoints. At each color layer a spin is either unchanged or replaced by a combination of the two nearest exterior endpoint spins. Disjoint boxes in one color are separated, so no later replacement within that color acts on these endpoints. The final column reading is a nonnegative linear combination of at most \(2^{d+2}\) spins, with coefficient sum at most one, before applying the sign of the spatial difference. The two column variances add even conditional on the exterior. No independence of spins in the *same* column has been assumed.

On an individual column (4) bounds the swept norm below by the absolute correlation between the original spin and one spin on the next time face. The latter is at least \(\rho(x)\) at distance x along the arc. Indeed conditioning on even total weights the first parity sign by one plus that sign times \(\rho(P-x)\), giving correlation \((\rho(x)+\rho(P-x))/(1+\rho(x)\rho(P-x))\). Thus for \(\lambda=1/P\) or any smaller intensity there is an absolute positive lower bound on some swept coefficient, uniformly in j on the ordered tails for each fixed j. This follows since the coefficient sum dominates the norm and \(\rho((j+1)b+O(a))\) tends to one. For a fixed intensity \(\mu>0\) there is still a positive lower bound depending on j, uniform on its ordered tails.

**First distinction.** For \(\lambda=1/P\), (22) holds for \(h_j\) itself down to the leaves with constants independent of j on those tails. For the upper bound apply the triangle inequality in the translated residual norm separately to all coefficient terms, using the one-spin upper bound in (22). For the lower bound follow one spin of coefficient bounded below. Use exactly the middle-offset event in (22), with the time origin shifted to that spin. The final length after a split from above 64 exceeds 32, so even at the leaves a fixed fraction of covering offsets leaves at least a quarter-length of cells on either side up to rounding. On the opposite-endpoint event, take two conditionally independent internal paths each with exactly one change. Require the first change to be before the chosen spin and the second path's change after it. These events have probability bounded below as in (22). All spins between the changes differ in the same direction, and none of the other terms cancels the chosen coefficient. Half the conditional mean squared difference of two samples is the variance. For a full time circle, two independent constant paths of opposite sign already give a uniform lower bound since no points has fixed positive probability. This proves the claim at all levels.

As in §5.9, the lower bound on \(v_{s+1}/v_s\) therefore gives **one uniform margin at every split**. The terminal normalized variance at the leaves is at most a constant times \(w/m\). Inequality (8) now forces \(a_j\to\infty\) with no severe split anywhere. This proves failure of A even under a uniform maximum bound on the entire hierarchy in this comparison.

**Second distinction.** Take the direct vector of two independent column-difference marks as above. Give the first system intensity \(1/P^2\) and the second a fixed intensity \(\mu>0\). Every joint cylinder on a finite lattice has positive mass. Each component's prediction and sweep depend only on its own system by product structure. For simplicity split time first. This is an allowed fixed order throughout the two comparisons.

For the slow component, any proper temporal interval has normalized variance at most \(C/P\), uniformly in its position after averaging as in (22). A single spin can be predicted from an exterior endpoint with error probability at most a constant times \(1/P\), by the probability of any point on the full circle. Average the indicator of covering that site, and use the coefficient sum bound for \(h_j\). For the fixed-intensity component, \(W_s\) is bounded below by a positive \(c_j\) at **every** level on the tails for fixed j. To see this, choose one spin with the coefficient bound above. On middle offsets contain a short interval around that spin in D on its column, with both distances to the nearest exterior samples between \(\ell/2\) and \(2\ell\). Resample just that short interval. Its cost is a lower bound on \(V_D\) by monotonicity. Opposite endpoints have probability bounded below, since an odd count on this interval and an odd count on its complement have joint probability bounded below before conditioning on total evenness. This follows from the parity means \(\rho\), with the complement growing to infinity. The one-change argument on the short interval works with a positive constant depending on \(\mu,\ell\), since its mean count is in a fixed compact subinterval of \((0,\infty)\). The translated coverage fraction cancels the normalization. This proves the lower bound.

Here the fixed-intensity component has a further useful property. For a time split of a proper interval, condition on its exterior. The two private histories in a particular column have a joint density relative to a product of left and right path weights proportional to
\[
                    1+S_LS_R e^{-2\mu g},
\]
where \(S_L,S_R\) are the private signs nearest the guard and g is the distance between them. This follows by integrating the intermediate arc, whose endpoint transition is given by its parity mean. Factors to the fixed endpoints belong in the two separate path weights. A split of a whole circle has two such factors. Each relevant column contributes at most two factors, and only the two marked columns are needed. Inactive columns integrate out independently. The guard length is at least \(\ell\sqrt n\) up to one mesh step by the overlap rule, including at both seams of the first split. Spatial splits have independent private columns conditional on the exterior.

For precision, take \(\tau=e^{-\mu\ell\sqrt n}\) on the fine tails. The product weight lies between \(L=(1-\tau)^4\) and \(U=(1+\tau)^4\) against the normalized product of the two separate weights, before final normalization. Its joint density relative to its own two marginals combined differs from one by at most \((U/L)^2-1\). Indeed the ratio is the original weight times its mean divided by its two partial means. For \(\tau\le1/2\) this bound is at most a constant times \(\tau\) by the mean value theorem. Conditional centering of both forecasts makes their product integral against independent marginals zero. Cauchy–Schwarz therefore bounds the modulus of their conditional agreement by this error times the conditional second moment of the parent residual. For larger \(\tau\) use the bound one on the relative price. The sum of these bounds over all levels is uniformly finite. There are at most four levels per decreasing integer n and \(\sum_n e^{-\mu\ell\sqrt n}<\infty\) by the integral test.

It follows that A holds for the two-component mark. The first time split costs at most one. At proper temporal lengths the slow component adds at most \(C/(P c_j)\) per level to the preceding summable bound, since its absolute agreement is bounded by its own variance and the joint denominator contains the fixed-intensity variance. There are \(O(1+\log m)\) levels. The error disappears for each fixed j, hence for each fixed finite interval of radii before N grows. One common finite C in (A) suffices with slack.

Yet at the first time split the slow component retains the full original norm in the limit at each fixed j, by the arc estimate and (4). Its two child costs tend to zero by the proper-interval estimate. Both its predictions thus approach its parent residual in second norm. On the fixed-intensity component, the two endpoint formula at the jth surface bounds the norm of the initial prediction by a constant times \(e^{-2\mu jb}\) on the fine tails, and the sweep is contractive. Hence its absolute contribution to the numerator and denominator there tends to zero as j increases after *. The ratio at the first time split tends to one in that order. More precisely its lower limit for each j is at least one minus a constant times \(e^{-4\mu jb}\), by the positive limiting norm of the slow component. Thus **no fixed margin retains a positive density**, even though A holds. This proves failure of B given A on strictly positive comparison laws.

**Scope.** These are scale-dependent one-dimensional spin laws repeated independently over space. They lack the pure four-dimensional Yang–Mills dynamics, and the first mark of the last control develops a static component. They show why the two requests have different content even for positive nearest-neighbor measures with a bounded spatial difference, conditional shielding and the specified finite sweep. They do not establish that either control occurs on a matched trajectory. No obstruction to Wilson is inferred.


### 5.11 The physical quantity in A is a signed moment on two faces

**PROVED · exact Wilson interpretation.** Fix one translated split and the exterior O of D. Call the two private regions L and R and their intervening region \(G=A\cap B\). The full-circle case includes both pieces of G. Each separating width in the split coordinate is at least \(\ell\sqrt n\) on the cell rule before allowing endpoint rounding. At a nonperiodic subinterval the other way around the circle goes through the outside of D. Its complement has at least a quarter of the circle in cells after the first split in that axis. Thus on fine lattices no plaquette meets both L and R. Define \(L_0,R_0\) to consist of their respective links that occur in a plaquette also touching G. The term “face” here includes all these links, also where the guard meets O. On conditioning on O, plaquettes containing only fixed exterior links give constants.

Set
\[
 u=\mathbb E[z\mid O,L_0],\qquad v=\mathbb E[z\mid O,R_0].
\]
Then
\[
       \mathbb E[U\cdot V\mid O]=\mathbb E[u\cdot v\mid O]          \tag{23}
\]
with real scalar product. In fact the interiors of the private regions integrate independently conditional on both traces and O. The left interior law depends on its own trace and O only, because every plaquette that can couple it to G would put its involved private links in \(L_0\). The corresponding assertion holds on the right. Apply this to U and V, and the tower property gives (23). This assertion concerns the forecasts. The original h can still depend jointly on the interiors.

For explicitness assign every plaquette touching G to a guard action. Assign the remaining nonconstant plaquettes to their unique private region. With exterior fixed, let \(\alpha,\beta_R\) be the two unnormalized trace measures obtained by integrating the private actions against product Haar and retaining the traces. Define \(K(l,r)\) by integrating the exponential of minus the guard action over G with trace values l and r. Its dependence on O is suppressed. Write \(Z=\int K\,d\alpha\,d\beta_R\). The conditional two-trace law is exactly \(K\,d\alpha\,d\beta_R/Z\). The centered quantity (23) equals
\[
 {1\over4Z^2}\int
 \big(u(l)-u(l')\big)\cdot\big(v(r)-v(r')\big)
 \big[K(l,r)K(l',r')-K(l,r')K(l',r)\big]\,
 d\alpha(l)d\alpha(l')d\beta_R(r)d\beta_R(r').                    \tag{24}
\]
Indeed using only the first product in brackets, division by \(Z^2\) gives twice the conditional covariance by using two independent trace pairs. Interchanging the right variables changes the sign and gives the second product. All integrations are finite at a fixed cutoff. For the Hilbert sum pass by bounded convergence. Average over the original exterior law and translations before taking the positive part in (1). In particular the coefficient of a product kernel is zero even if both factors fluctuate wildly with the exterior.

**ARGUED.** This makes the focus of A explicit. The physics cost is the signed interaction transmitted through a region of nonzero physical width in the occupied directions, at successively larger scales. No estimate of a bare-link filter, no mixing time, and no uniform bound on the worst ratio of four partition functions is being proposed. The preparatory sweep in (5) only gives an upper budget. The identity (24) is a representation, earns no progress by itself and prescribes no method for proving A. The missing Wilson estimate is the same in (1) and (24).


### 5.12 Audit and disposition

**PROVED at the stated scope, pending the one independent check.** The one-pass comparison (5), the variance estimate (7) and the cancellation in (9) do not require a hypothesis on a transfer spectrum. The constants are independent of the period and lattice spacing. Only (9) in its weighted form is unconditional across the large levels. Its unweighted use requires the lower bound on the denominator. The local version (21) has the separate qualitative residual (T). The two positive spin controls check that the distinction between accumulated and near-perfect prediction can matter. They give no Yang–Mills estimate. The extension from the mark to an actual physical gap uses L, the matched limits and the checked detector throughout.

**OPEN · decision risk.** Phase or tail information detectable from arbitrarily distant enclosing surfaces might be absent in all the limiting separated two-point experiments. This could make the signed shell test unnecessarily demanding even in a gapped theory. A massless radiative sector could instead maintain agreement at many scales. I do not know which holds on the matched law. The pilot does not classify an obstruction, show strict weakening of V/K/S, move the yardstick, or supply the missing nonabelian estimate. If a gapless comparison passes a proposed proof of both inequalities, check the detector and the proof's hypotheses on that comparison explicitly.

**Computation and record.** The arguments above are hand proofs, including the analytic Poisson and Gaussian controls. No finite numerical enumeration, machine evaluation or measured value is used as a proof step. No Lean run or kernel claim. The Mini reported 67 percent free memory at the preflight, but the process list was unavailable to this session. The failed process checks and their messages are recorded in ym4d-plan-2553/preflight.txt. I did not infer an idle slot from an empty pipe. There are no theorem declarations or axiom outputs to report. No base construction verification, replay, outside-thread validation, independent check 0 or dependent dispatch was undertaken. The primary paper and method search extracts are data in the accompanying jw/ and refs/ directories. The packaging check flagged a trailing blank line after RESULT. I removed it and reran the extraction. The check and file hashes are in packet-check.log and manifest.tsv. They check file structure and verbatim extraction only. Only this output and its support directory were written. No commit, push, posting, purchase, account creation or record edit.

RESULT: Proposed A, then only an earned B, with one top-effort other-model verdict before each use. PROVED by hand pending check 0, the fixed-width sweep and signed split bounds, the qualified large-box estimate, the local residual estimate, the comparison controls and the conditional transfer to a full spectral gap. No proof of the Wilson dynamical bounds, no strict weakening established, no endpoint change and no Clay solution. First unproved physics step on the stated construction inputs is (A), bounded accumulated signed prediction on a positive density of radii for the single vector (14). The separate margin (B) remains open.
