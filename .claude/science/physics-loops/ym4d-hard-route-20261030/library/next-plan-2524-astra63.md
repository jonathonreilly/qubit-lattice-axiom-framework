**Expert prompt · Arthur Jaffe, my choice of expert. I wrote this imagined brief. No endorsement is implied.**

> Win by proving the weakest missing implication from a controlled construction to an identifiable, nontrivial four-dimensional Yang–Mills theory with a gap. Try to break the implication before assigning it. A direct construction has to cross all scales at once, a single spectral channel can miss states, and another pass at the team's targets can just rename the missing estimate. Make each compete on the same test.
> Specify which observables survive, which states they see, and what fixes the physical unit. Pay for every uniform limit. Give me executable briefs, a hostile check for each return, and the observation that would change the decision.

**Owner action needed now — none.** No purchases, new accounts or external posting. This is a local plan for row 2524, based on the staged lane at `bf81ade46` and outside snapshot at `45d75281d24b796f54f64a754a2e62fda690f4b4`.

**Question audit (ARGUED).** Keep the Jaffe–Witten problem. The short parenthesis in the brief leaves “Yang–Mills” doing essential work. Abstract axioms and a gap do not identify the fields or their short-distance physics. Ask which genuinely new estimate or implication would make a construction pass *both* identification and a gap on the full physical space, for every compact simple group. A choice of first case is a choice of experiment, never a change of goal.


**Decision (ARGUED).** Use a spatial rotation of the stress tensor. Its charge can test every sector where the stress implements rotations. Put the next two physical estimates on **vacuum two- and three-point distributions**. The first question is how large one component of the ordered triple can be when both external signals are weak. In parallel with its check, ask if the signal ever becomes small in a suitably weighted interval arbitrarily far into the infrared. The separate start below gives an argument from those two bounds and the action of stress on all local words to a full gap. The bounds are open. Together they cost a gap. My third choice is an independent identification problem with an exact tensor to compute. The old round counts need no ruling to start.

**Dispatch first** [0 · Opus review](ym4d-plan-2524/0.txt). Subject to that review, use [I · ordered triple](ym4d-plan-2524/I.txt), [D · spectral dip](ym4d-plan-2524/D.txt) and [U · invariant cluster](ym4d-plan-2524/U.txt), with [C · check](ym4d-plan-2524/C.txt) for each. Reserve [P · repair](ym4d-plan-2524/P.txt) for one checked failure meeting §3. The complete send texts are also in §2.

# 1. What to run and why

## 1.1 Evidence and scope

CITED · [Jaffe and Witten, *Quantum Yang–Mills Theory*, pp. 5–6, especially §4 and footnote 1](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6), local copy `ym4d-plan-2524/public-jw/yangmills.pdf`. In this file LANE is the staged hard-route directory. Bare `library/`, `FINISH.md` and `GOAL.md` are relative to it. N is `_releases/OpenAI-YM-20261104/lean/YangMills`. BLD is LANE's `ym4d-fresh-attack-astra63/build.md`. I use the public OpenAI November construction's **statements as hypotheses**. No underlying theorem has been replayed. No result of the outside branch is assumed.

CITED · There are two stale pointers in the background. `GOAL.md:22–24` selects `library/cmtev-contract-r8.md:63–115`, whose digest matches the pin, and supersedes §0 of r1. Keep r1:89–96 as routes. `library/assembly-status.md:1–7` calls itself historical. Even the front of `FINISH.md:73` needs the qualification at **row 2496**, line 2604. The checked bare SU(2) bound goes through 0.8165 for even D at least \(10^9\), conditional on the specified walk inputs. Keep the earlier 0.816009490 result with its own periods and scope. Neither a running-family entrance nor a new endpoint follows. See also r1:91 and `FINISH.md:2603–2604,2622–2631`.

ARGUED · Work to the following finish line. For each compact simple gauge group, with compact connected groups of simple Lie algebra including central forms as the working convention, produce one pure theory on \(\mathbb R^4\) with the full Wightman properties or a reconstruction that yields them. Require a unique vacuum, a joint identification of the gauge-invariant curvature and covariant-derivative fields allowing justified mixing, and the Yang–Mills short-distance predictions, stress and operator products on that same phase. Require
\[
           0<\inf\operatorname{spec}(H|_{\Omega^\perp})<\infty .
\]
No threshold particle or common gap over groups is required. All finite orders as asymptotic expansions is r8's working precision for (S). Jaffe and Witten do not specify a truncation order. A fixed-order answer across the whole scope with the other clauses complete would go to the owner under r8:88. A theorem about one group, a formal series or the vacuum orbit of one operator leaves the goal open. The continuum argument below is group independent. Use the defining SU(2) Wilson action as the first place to press a proof that needs specific dynamics. A group-free proof is preferable. Each global form needs a witness or a justified transfer.

## 1.2 The two physical estimates

DEFINITIONS · Fix one November MatchedRun, one increasing sequence of periods, its returned refinement and the **selected** character. Use the stress of the same hierarchy throughout. No passage from a mixture to a character by assertion. The sources are N/PerturbativeMatching.lean:17–53, Existence.lean:18–37, CorrelationHierarchy.lean:117–152,177–197, VacuumReconstruction.lean:35–149, Wightman.lean:73–112,226–277. Take the limits that define the theory before varying a physical energy. Choose any fixed positive energy unit. Frequencies below multiply \(e^{i(Et+k\cdot x)}\). Denote time by 0 in Minkowski formulas (last coordinate in N). Write
\[
 j_i=T_{0i},\qquad W_{ij}=\partial_i j_j-\partial_j j_i,\quad 1\le i<j\le3.
\]
Indices \(I,J,K\) on W stand for pairs. The curls are Hermitian distributions, with zero mean. For their summed positive vacuum measure \(\nu\), use \(\sum_I\langle W_I(x)W_I(0)\rangle=\int e^{-ipx}d\nu(p)\). Set
\[
 w(b)^2=\nu\{0<E\le b\},\qquad v(b)=b^{-5}w(b).
\]
This defines the notation without requiring a point operator. The curl kills longitudinal scalar and light-cone terms. A scale-invariant timelike spin-two density gives constant positive \(v\). The two powers of energy which a curl pair adds to a stress pair explain the fifth power in the normalization.

Use the **ordered** three-point distribution in translation differences
\[
 \langle W_I(x)W_J(0)W_K(z)\rangle
       =\int e^{-iqx+irz}\,dF_{IJK}(q,r).
\]
Here \(dF\) denotes Fourier pairing, with all constants included. No measure or total variation is presumed. Both energy-momenta belong to the forward cone. The zero argument denotes an origin in difference coordinates. For an integer \(M\ge0\) let
\[
 A_M(b)=b^{-15}\max_{I,J,K}
 \sup_{\phi}|\langle dF_{IJK},\ \phi(q/b,r/b)\rangle|.
\]
Take complex smooth compact tests on two four-vectors \(u,z'\) supported in
\(|u_0|,|z'_0|\le1,\ |\mathbf u|,|\mathbf z'|\le2\), with sup norms of every Cartesian derivative of orders 0 through \(M\) at most one. The two cutoffs concern the states on the two sides of the middle insertion. For the assignment itself take only
\[
 B_M(b)=b^{-15}\sup_{\phi}
 \left|\operatorname{Im}\langle dF_{23,12,13},\ \phi(q/b,r/b)\rangle\right|.
\]
Impose the same caps and support and require real tests, symmetric under interchange of their two arguments and invariant under simultaneous spatial rotations. Define \(L_*(v)=1+\max(0,\log(1/v))\) at positive v. At zero interpret the full right side in I as zero.

| Order | What success supplies |
|---|---|
| **I** | For some finite integer \(M\ge0\), finite \(C,b_0>0,\ \lambda>2(5+M),\ p\ge0\), all \(0<b\le b_0\) satisfy \(\displaystyle B_M(b)\le C\,v(b)^2(1+v(b))^p L_*(v(b))^{-\lambda}.\) |
| **D** | For some fixed finite real \(d>0\), \(\displaystyle \liminf_{a\downarrow0} V_d(a)=0,\quad V_d(a)=\sup_{a\le b\le1}(a/b)^d v(b).\) |

ARGUED · **I** asks for a logarithmic gain over the two outer signals when they are small. Any positive power gain suffices. Polynomial losses in a large signal are harmless. A contribution of order \(v^2\) can already implement a rotation. The gain is the entire issue. **D** asks for rare low readings with a discount on higher energies. One tiny bin can have a very large neighbour. One unweighted reading does not give this condition. There is no prescribed rate, past length, box or value of \(d\). Both questions are about the actual theory. In particular a vanishing trace alone cannot give D.

PROVED conditionally in §5, pending check 0 · **I + D imply a gap** on the indicated vacuum. Conversely a genuine gap gives I and D. A useful intermediate conclusion is quantitative. If I holds, there is a fixed threshold such that one sufficiently small \(V_d(a)\), at sufficiently low \(a\), forces a **literal hole** in the curl spectrum through \(a/2\), then a full spectral gap of at least \(a/16\). The threshold can depend on I, \(d\) and the theory. This does not compare I or D strictly with an old Wilson premise. The value of the calculation is that the inference uses the compact Ward law, causal support and vacuum distributions. No affiliation of point fields, bound on their operator norms between arbitrary excited states, thermal pressure estimate or classification of infrared fixed points is a premise. All of this is subject to the single non-author check. A failure in the passage to the full spectrum changes the allocation.


## 1.3 Dispatch order

ARGUED · Each author is one fresh wave. Use maximum effort for everyone, including the checks. The first mathematical run is I, started in §5. Order 0 is the first outbound job.

| Order | Model and machine | Text | Payoff and check |
|---|---|---|---|
| 0 | Claude Opus 5.5, laptop | 0 | One independent decision and proof check of this packet, including the actual attempt. Confirm whether I and D still have a joint consumer and which stand alone. |
| 1 | gpt-6.3-astra, Mini | I | Finish the low-energy three-point estimate. This is the last ordinary I allocation, subject to §3. If already solved in a checked start, skip to its consumer. |
| 1c | Claude Fable 5.2, laptop | C | Independently test the gain, norms, spectral edges and scale uniformity. |
| 2 | gpt-6.3-astra, Mini | D | Attack the dynamical question of a dip in timelike spin two. Run even if I merely stays open. |
| 2c | Claude Opus 5.5, laptop | C | Test the infrared upper bound against a radiative density, selection and the entire intervening energy interval. |
| 3 | gpt-6.3-astra, Mini | U | Determine whether an invariant cluster leaves a weight-two two-gauge-leg term. Seek an all-orders cancellation, beginning with the first unresolved order. |
| 3c | Claude Fable 5.2, laptop | C | Independently reconstruct that coefficient and the implications at precisely the claimed order. |
| 4, only if earned | Claude Fable 5.2 if Opus diagnosed, Claude Opus 5.5 if Fable diagnosed, laptop | P | One different-author repair of a specified failure with a surviving estimate. A dispatch-critical repair goes first. |
| 4c | gpt-6.3-astra, Mini | C | Check the repair from primary material, including the transfer back to the original question. |

After 0, start the next independent author when the preceding author files. Overlap checks, keeping unchecked arguments out of the next assignment. If both checks would require the same resource, give priority to the earliest unfinished one. Keep at most one Lean job and one heavy numerical job on the Mini, including the outside worker. Serialize compute, allow paper work to continue. The laptop Astra and Google session are unneeded. There is no commitment of future capacity or assumption of a reset hour. Reserve enough capacity to check every dispatched job, review by the 25 December reset and finish outstanding checks even if an interrupt stops new authors.

This uses the owner's preferred available capacity for fresh proofs. Opus can compare the implication against the exact Q issues of its earlier check. Fable can test the projected estimate without authoring the new attempt and check the U boundary it previously audited. Each must give a fresh derivation from the primary data. Choosing the other Claude for P separates the proposed fix from the diagnosis. A second ordinary try at the same stalled residual would give us no such change.

## 1.4 Why this order

* **I before D (ARGUED).** Each is necessary. I tests possible amplification by a middle field when both vacuum overlaps are tiny. It has a direct foothold in the finite-word bounds of the supplied phase. The calculation below gives a quantitative remainder to improve. D has the highest dynamical value. It would force a gap already with other sufficiently strong detector hypotheses. It needs a property of pure Yang–Mills that excludes radiation. An abstract theory of positive two-point functions is insufficient. These bets can fail independently as arguments. I would not spend the week repeating the same bet with different models.
* **Compared with the last allocation (CHECKED at the cited scopes).** Opus on row 2514, `library/next-plan-2514-astra63-check.md:88–110,199–216,272–295`, and Astra on the repair, `library/plan-2514-repair-T-fable-check.md:203–249`, isolate extra hypotheses Q for going from a small logarithmic shear mean to a full gap. Opus's row 2519 two-point result, `library/plan-2514-T-astra63-check.md:194–216,229–233,303`, supplies the physical spectral reading, **not** Q. The correction at the author's line 505 stands. Fable's row 2517 check, `library/plan-2514-R-astra63-check.md:239–247,273–331,437`, identifies (24) as R and gives the exact scope of the repeated-loop counterexample. Row 2523, `library/plan-2514-repair-T-fable-check.md:93–142,227–252,293–303`, leaves the low trace moment unpaid and corrects two screening inferences. I would not resurrect either test. The new proof does not add a third measurement to R and T. It omits the scalar channel altogether.
* **Compared with the large notebook (CITED, prospective inputs only).** BLD:353–409 already has a nonlinear *Euclidean* rotation bound whose signed version telescopes. BLD:654–683,754 warns of a fourth moment that can be large even in a massive model. BLD:34572–34688 treats shear with power-domain estimates. I uses ordered compact spectral tests, no normalization by a possibly tiny external vector, and no operator action on an arbitrary sharp band. A true gap makes the tested triples zero on a whole tail. A matched bound on Q itself would be useful but would still need a dynamical input. A review or replay of the construction to look for it would violate the hold.
* **Compared with changing regulator or pressure route (ARGUED from the cited record).** A direct construction is welcome and would need identification as well as the gap. None of the candidate estimates I could substantiate pays for that restart. The pressure path has outstanding upper and frequency estimates. See Opus, `library/plan-A-astra63-check.md:235–251`, Fable, `library/plan-B-astra63-check.md:756`, and the record's open-interior correction at `FINISH.md:2607`. The fixed-noise question still needs the whole retained cost, with a free-field pass and a gapped control failure (Opus, `library/plan-F-reopened-astra63-check.md:444`). The December scan check `library/prior/openai-dec-methods-astra63-check.md:474` identifies no strict saving there. F remains open under the owner's reopening. The outside thread is already testing force and pressure rates in the staged snapshot, `_astra-thread/.claude/science/physics-loops/ym4d-gap-20261215/parts/gap.md:6–16`. The check at `FINISH.md:2595` and unchecked extension at line 2605 have different scopes. Leave that allocation alone.
* **Why U rather than a third physical proxy (ARGUED).** Fable's `library/plan-2514-S-plus-astra63-check.md:415–475,637` confirms the common-convention germs and gives the different depth for (W). Its first unconfirmed later claims include the Maxwell and triangle calibrations. Its OPEN rows include the direct exterior analysis. The author's own first missing direct cancellation is further along, `library/plan-2514-S-plus-astra63.md:718–750,877–885`. U asks for the coefficient directly from the prescribed renormalized kernels. The proposed identification of the coefficient with an obstruction in a physical operator product needs its **own proof within that return**. This makes U independent of the unchecked continuation. It buys more than recomputing a normalization if it removes a forbidden field in every invariant cluster. Neither a nonzero gauge-fixed tensor alone nor agreement in one common scheme decides (S). Scheme changes and actual short-distance errors still have to be addressed. If a checked physical result offers an immediate path, that takes priority.

# 2. Verbatim run texts

ARGUED · Send one block unchanged per order inside the owner's frame and the fixed process and logistics. The same bodies are in `ym4d-plan-2524/`. The footer binds PLAN (this file and its attachments), LANE, N, and for a check INPUT (one return with supporting files) and BRIEF (its actual brief). For P bind ORIGINAL to the original brief and FINDING to the precise checked failure and surviving estimate. For the local start use I as ORIGINAL, with this file as the attempt. No mathematical instructions need adding. Checks receive primary sources with earlier verdicts separately identifiable.


### 0 · Check the decision and first attempt

~~~text
Give the one top-effort non-author check of PLAN, including its separate first attempt. The decision needed is what the team can safely run next toward Jaffe–Witten. Derive your own verdict from the primary sources before using other assessments. Check both the mathematics and the exact applicability of the decision tests. No review or replay of the base construction.

Reconstruct the ordered two- and three-point quantities from the stated hypotheses. Check every step of the claim that I and D on the same vacuum imply a gap, and both converses from a gap. In particular test the compact Ward action on derivatives, signs, contact terms, the two Fourier orderings, the single imaginary component and symmetry restrictions, sharp versus smooth cutoffs, spatial moments, scale and derivative costs, control outside the causal region, the high-energy tail, both iterations including the logarithmic exponent, and the last step from an empty curl band to the full Hilbert space. Look for any implicit operator energy bound, net, mass-shell regularity, assumption on a phase or hidden import of Q. Check separately the estimates actually obtained on a matched witness, including the complex-time and finite-word claims, and the comparisons with X0. Try a radiative stress, a scalar improvement, a hidden spectator and an arbitrarily thin soft component. Use your own kernel work for exact computations. A control that meets only some premises has only that scope.

Check the allocation, including the alternative U, from the relevant primary statements and recorded checks. Pin the exact rules you would apply under FINISH 12–14, rows 2337, 2340, 2491, 2499 and 2515–2523, and the present owner instructions. Examine possible overlap with earlier attempts, counts, the three headers, the old scope questions and any test used to stop or steer. Give a HOLD, FAIL or OPEN register with source lines and reasons, distinguishing an incorrect proof from a false conclusion. State the first unsupported step and what would still be safe to send if any implication failed. Give exact corrected text for dispatch-changing errors. Say which result proves a new input and whether any strict weakening is actually demonstrated on the intended class. No credit or novelty verdicts.
~~~

### I · How much can the middle stress insertion amplify?

~~~text
G1' Interface — close the missing nonlinear bound for a vacuum three-point distribution with both adjacent energies low. A contribution of the size of just two outer overlaps can defeat it. Radiation can satisfy it. A spectator invisible to the chosen stress must fail the full implementation premise.
G2 — this is a distributional estimate on an ordered triple, with no low-block count, uniform cylinder covariance, pressure or seed assumption. Test this distinction.
G3 — leave the physical unit and all box sizes free.

Prove or refute the following bound. Its purpose is to convert sufficiently small spin-two weight into absence of low spectrum without an operator norm hypothesis on stress between arbitrary excited states. The issue is whether the third insertion gives any gain when both external signals are small.

Work on a single pure four-dimensional Yang–Mills vacuum. Use a fixed November MatchedRun, one strictly increasing period sequence, the refinement it returns and the selected character there. Use its own implementing Minkowski stress T, with time denoted by 0. See N/PerturbativeMatching.lean:17–53, Existence.lean:18–37, CorrelationHierarchy.lean:117–152,177–197, VacuumReconstruction.lean:35–149 and Wightman.lean:73–112,226–277. Treat construction statements as hypotheses. Do not verify or replay the base. Prefer arbitrary such choices for compact simple groups. The defining SU(2) Wilson theory on one characterized admissible choice suffices for this run. Give the exact witness, normalization, assumptions and order of limits. A mixture is not automatically the selected character.

Use any fixed physical energy unit after the limits defining the theory. Put W_ij = partial_i T_0j - partial_j T_0i, for 1 <= i < j <= 3. Capital indices label these pairs. With p x = E t + k dot x_spatial, define the summed positive measure nu by
 sum_I <W_I(x) W_I(0)> = integral exp(-i p x) d nu(p).
Set w(b)^2 = nu(0 < E <= b), v(b) = b^(-5) w(b), w >= 0. These are vacuum distributions in translation differences.

Define the ordered Fourier distribution F by
 <W_I(x) W_J(0) W_K(z)> = integral exp(-i q x + i r z) dF_IJK(q,r).
The origin is a choice of translation differences. No point operators or measure for F are assumed. Let B_M(b) be b^(-15) times the supremum of
 |Im <dF_{23,12,13}, phi(q/b,r/b)>|.
Use real smooth compact tests of two four-vectors, symmetric under interchange of the arguments and invariant under simultaneous spatial rotations. Both time coordinates lie in [-1,1], both spatial vectors have Euclidean norm at most 2, and all Cartesian derivatives of total orders 0 to M inclusive have sup norm at most 1.

Does there exist a finite integer M >= 0 and finite C > 0, lambda > 2(5+M), p >= 0 and b0 > 0 such that for every 0 < b <= b0
 B_M(b) <= C v(b)^2 (1+v(b))^p / (1+max(0,log(1/v(b))))^lambda ?
At v(b) = 0 require zero. Any positive power gain over v^2 at small v would also suffice with the indicated large-signal control. No presumption of a gap, bounded soft density, infrared conformality, a dip in v, or regularity of the unsmeared spectral kernel. A different sufficient estimate must pay the full consumer, with all additional premises priced. An identity for the signed charge alone leaves the bound open. This is a fresh proof attempt. Use only checked results of the packet if you use them at all.

Begin with a cheap falsifier, stating the criterion before testing and the direction of any guide. Check the decisive step against free Maxwell, weak four-dimensional U(1), weak five-dimensional SU(2), coexistence twins, a hidden spectator and a thin slab wherever meaningful. Identify the missing premise in the other cases. A control passing one necessary condition is allowed. An outside control does not refute a claim about the Wilson law.

Spend most of the run on the proof. Identify the step using the actual dynamics. Stop a false claim at an exact counterexample to its stated quantifiers. Stop a broken method at the exact inference that fails. After serious alternatives, stop at the first missing estimate you cannot improve. Preserve every proved bound with its consumer and compare any replacement with the original in both directions on the same class. Changing coordinates or increasing only the bare strong endpoint earns no progress. Give the first unproved step at its actual physical scale. If a different question better serves the full mass gap, say why and attack it.
~~~

### D · Can the transverse signal become small?

~~~text
G1' Interface — find a low spin-two signal with control of preceding energies on one physical extraction. Constant positive timelike spin-two density down to zero must fail the inequality even if the trace vanishes. A spectator must not be dropped and a coexistence mixture cannot stand in for a vacuum.
G2 — the target is a discounted supremum of one vacuum spectral weight. No torus trace threshold, all-observable correlation bound or scalar trace criterion. Check the distinction.
G3 — no box side, coupling at crossover or preferred system of units is fixed.

Prove or refute this estimate on pure Yang–Mills. The physical issue is persistent radiation at long distances. Even occasional sufficiently deep dips with the stated control could suffice for the whole gap given a separate bound on three-point amplification.

Work on a single pure four-dimensional Yang–Mills vacuum. Use a fixed November MatchedRun, one strictly increasing period sequence, the refinement it returns and the selected character there. Use its own implementing Minkowski stress T, with time denoted by 0. See N/PerturbativeMatching.lean:17–53, Existence.lean:18–37, CorrelationHierarchy.lean:117–152,177–197, VacuumReconstruction.lean:35–149 and Wightman.lean:73–112,226–277. Treat construction statements as hypotheses. Do not verify or replay the base. Prefer arbitrary such choices for compact simple groups. The defining SU(2) Wilson theory on one characterized admissible choice suffices for this run. Give the exact witness, normalization, assumptions and order of limits. A mixture is not automatically the selected character.

Use any fixed physical energy unit after the limits defining the theory. Put W_ij = partial_i T_0j - partial_j T_0i, for 1 <= i < j <= 3. Capital indices label these pairs. With p x = E t + k dot x_spatial, define the summed positive measure nu by
 sum_I <W_I(x) W_I(0)> = integral exp(-i p x) d nu(p).
Set w(b)^2 = nu(0 < E <= b), v(b) = b^(-5) w(b), w >= 0. These are vacuum distributions in translation differences.

Is there some fixed finite d > 0 with
 liminf as a decreases to 0 of sup over a <= b <= 1 of (a/b)^d v(b) = 0 ?
The exponent is chosen once before the sequence. No rate in a, continuum of good endpoints or special numerical threshold is required. The supremum includes all intermediate energies. Do not assume a bound on the ordered triple, the scalar trace criterion, a limiting conformal theory, a particle description or a gap. Distinguish a statement about the absolute size of the spectral weight from a statement about its support, and give a proof of each change of observable you use.

Begin with a cheap falsifier, stating the criterion before testing and the direction of any guide. Check the decisive step against free Maxwell, weak four-dimensional U(1), weak five-dimensional SU(2), coexistence twins, a hidden spectator and a thin slab wherever meaningful. Identify the missing premise in the other cases. A control passing one necessary condition is allowed. An outside control does not refute a claim about the Wilson law.

Spend most of the run on the proof. Identify the step using the actual dynamics. Stop a false claim at an exact counterexample to its stated quantifiers. Stop a broken method at the exact inference that fails. After serious alternatives, stop at the first missing estimate you cannot improve. Preserve every proved bound with its consumer and compare any replacement with the original in both directions on the same class. Changing coordinates or increasing only the bare strong endpoint earns no progress. Give the first unproved step at its actual physical scale. If a different question better serves the full mass gap, say why and attack it.
~~~

### U · The first possible unphysical output of an invariant cluster

~~~text
G1' Interface — settle the weight-two output of a cluster of invariant insertions after renormalization. Agreement of the continued one-mark germs does not decide this tensor. An undifferentiated quadratic gauge-potential term has no weight-two physical curvature field to receive it.
G2 — short-distance identification only. No pressure, low-block or spectral conclusion.
G3 — use the reference scales of the comparison, with no physical box size prescribed.

Give a direct cancellation theorem or an explicit surviving tensor for the following question. A result at every finite order is the goal of this run. The first author-open case is order three. The relevance to Jaffe–Witten is identification of the output fields of the operator product expansion.

Use the common ordinary and November conventions of LANE/library/plan-2514-S-plus-astra63.md (SPLUS), §§2–7. N is the November YangMills directory and M is its sibling YM/MS. Use the physical invariant films with their prescribed lifts, the same bulk, marked vertices, regulator, subtraction, signs, normalization and reference parameter y. Work with each simple gauge group, giving the scope if narrower. For any nonempty labelled cluster a at mutually separated unit-scale positions x, use F_a(s,y) of SPLUS:635–648, the sum over all partitions of translated renormalized marked blocks with external words retained. Use its order-n coefficient in the coupling after removing the regulator at fixed upper log length s. For all physical spacetime and colour indices, is
 lim as s tends to infinity F_{a,n}(s,y; (A_mu^c,0),(A_nu^e,0)) = 0
for every such cluster and all y? Both gauge legs have zero momentum. Establish existence where used. Start at the first unresolved order and carry the result as far as possible. In interpreting a higher-order residual, include any earlier subtractions that actually survive. State the implications for the weight-two output and exterior spectator readings at the orders proved.

SPLUS:660–687,718–750,877–885 specifies the proposed interpretation and what is missing. Its check LANE/library/plan-2514-S-plus-astra63-check.md:353–475 limits reliance. Use the checked germ identities only with their stated premises. Derive any needed unconfirmed statements independently in this proof. Do not take earlier claimed cancellations, projected physical determination, a scheme change, or the absence of a physical weight-two field as proof that the coefficient vanishes. Do not replay or verify the base construction. This question asks for a new result on the specified kernels. No inference from a formal coefficient to an actual mass.

Start with a cheap falsifier and predeclared criterion. Include a control where the inputs lack gauge invariance. Explain what would actually distinguish a nonzero tensor from a scheme or basis artifact. Spend most of the run on a proof. Kill a false equality only for explicit admissible data with a certified mismatch. If a method breaks, identify its first failed inference. Stop after serious alternatives at the earliest open order, preserving the exact scope and consumer of any proof. Report the regulator and limit order and the outstanding physical identification. If a better question for the full goal supersedes this one, say why.
~~~

### C · One check of one return or new adverse test

~~~text
Give the one different-model, top-effort check of INPUT against BRIEF. Derive your own verdict from the primary definitions and actual files before consulting other verdicts. Reconstruct the load-bearing steps by a distinct argument, computation or data path wherever possible. Check every claimed result and negative finding at its exact scope. Give a register with source lines, HOLD, FAIL or OPEN, premises, reasons, and the first unsupported step. State which claimed facts, if any, you did not verify. Independently kernel-check any proof computation. A second execution alone is not independent.

For I test the single component and symmetry restrictions, the two exterior cutoffs of the ordered distribution, the normalization, uniform seminorms, every energy and derivative loss, the gain at the claimed M, thresholds and small nonzero signals. For D test the common witness, transverse polarization, quantitative upper bound, limits, fixed exponent, all intervening scales and sensitivity to persistent radiation. For either, test the application to the whole vacuum space, hidden sectors and any exchange of point forms, fields, limits, phases or groups. For U derive the claimed tensor at the stated order including earlier terms, projection and subtractions. Check each link to the physical field claim and the status of the inputs. For a repair, check both what changed and whether it pays the original consumer. For a redirected return check the corresponding actual assertions in full. Do not replay or verify the base.

Compare the old premise with any proposed replacement in both directions on the stated class. Say exactly what new proved input survives, whether strict weakening is demonstrated there, and what remains open. Test all decisions that would use this return adversely, including method exclusions, counts, K labels and proposed stops. Pin the exact test text, source revision, scope, control and application under FINISH 12–14 as amended and PLAN §3. For a stand-alone test, INPUT is that test with its proposed uses and BRIEF is the affected assignment. Identify every affected rejection if a test fails. Distinguish a counterexample to a target, a false step, a failed style and an unresolved estimate. Give any dispatch-changing correction and the next branch authorized by the facts. Keep any new proof of your own distinct and unapproved for use pending its own check. Do not assign credit or novelty.
~~~

### P · One earned repair

~~~text
G1' Interface — resolve the exact failed step or replace the failed proof style in FINDING to pay ORIGINAL's stated consumer. The checked countertest must cease to defeat the changed assertion at its original scope.
G2 — the assigned estimate is the one in ORIGINAL with the change identified by FINDING. Keep its exclusions. No substitute low-block, heat-count, covariance or seed restatement.
G3 — no hardcoded physical side or crossover coupling.

Prove the missing estimate in ORIGINAL with the precise correction or changed style identified in FINDING, or a better sufficient theorem that pays the same consumer. A repair of PLAN's implication must actually restore the missing implication at justified hypotheses. This is one repair. State which surviving estimate you have and what the consumer needs from it. Keep the witness, quantifiers, controls and proof obligations in ORIGINAL. Identify any new input and establish it or show why the replacement is strictly weaker on the same class.

First give a cheap falsifier with its decision criterion, testing the exact failure and a case in which the intended target should survive. An irrelevant comparator cannot kill an assertion. Spend most of the run on the missing proof. Repeating the failed method, introducing an unsupported premise or merely proving an equivalent residual is a failed repair. Stop there if serious alternatives leave it unchanged. Preserve any usable bound, show both directions of every claimed comparison and give the first remaining unproved step. Do not verify the base or assess credit or novelty.
~~~

# 3. Decisions on the returns

CITED · Operative sources are the present owner instructions, `FINISH.md:69–71,2426,2431,2599,2607,2622–2631`, `library/cmteq-owner-decisions-neon.md:65–71`, `committee-Y/opus/index.md:43–54`, `library/test-registry.md:25–27,52–53` and the checks cited above. The current one-check instruction and row 2491 supersede older counts and effort levels. The following decisions are ARGUED, for order 0 to check before use.

1. **Dispatch.** Use 0 first. Apply the three header checks to each proof job. I, D and U name different handovers. Check for overlap by mathematical content. No (3.7)/low block, BI/BI-chi, H4/cylinder tail, trace sandwich or uncalibrated side is being requested. A gap implies each physical inequality in the stated setting. Neither inequality can fail there just because a massive model has a bad normalized fourth moment. Treat G2 as a dispatch screen only, with its exact prior scope. The owner allows a better question. A speculative reversal trigger or an unchecked filter cannot reject a route. A stand-alone question needs affirmative clearance of its role if the joint implication fails. If it cannot be repaired, take a new decision on that pairing. U can survive independently.
2. **Check before use.** Each return, including this one, every negative result and any repair gets one different-model top-effort check. A confirmation needs no check of the check. A checker-originated replacement proof or independently proposed new test to build on needs C, by Astra max for a Claude author or Opus max for an Astra author. For an unanticipated same-model conflict use Fable max if different from the author. A new adverse use needs a pinned text, revision, exact application and such a check before steering. Combine it with the scheduled check when possible. Keep the route live pending that check. The lead records rejections and redos under rule 14. If a test fails, reopen everything it rejected in registry order and redo it under the corrected test before further work of that kind. No registry edit here.
3. **Progress.** Record the precise new input, its proof and its consumer at the proved scope. For a strict relaxation W of P require W to suffice, \(P\Rightarrow W\), and a checked failure of \(W\Rightarrow P\) with the applicable class and quantifiers. A toy can break a general argument but cannot supply that separation on the Wilson class. An exact equivalence, a conditional theorem with unpaid new hypotheses, an attractive numerical profile or a change in coordinates earns no crux advance. Keep an ingredient of (S) separate from (G), and both separate from an endpoint. A checked analytic ingredient may be used at its true premises. This packet declares no new Wilson discriminator or strict weakening.
4. **Branch.** Record group and global form, action, trajectory, periods, refinement, hierarchy, character, stress, unit, extra assumptions and order of limits. Verify that the allowed choices actually intersect. Two existence statements alone do not combine. If I holds, specialize D to an eligible choice. If D holds first, prioritize the missing amplification bound or an independently justified full-spectrum theorem on that vacuum. A result on a different choice needs a proved transfer. If both hold together, interrupt for review of the entire path and same-theory obligations. A checked counterexample to a necessary condition would exclude its own witness under the stated assumptions. To refute an existential choice requires exclusion of all its choices. If both remain open, finish U and at most the earned repair. A nonzero formal output triggers review of projection and allowed scheme changes. Only a verified scheme-independent discrepancy can bear on the theory's identification. No base work in this allocation, even after an apparent success. The owner's hold needs a checked path through the crux.
5. **Stop and count.** K1 is a counterexample to the target or a specific method input at its own scope. K2 is a repairable wrong inference. K3 is a failed method while the target stays open. An open estimate with no failed inference is neither. K4 ends ordinary attempts under the exact clause “two rounds of a line without a proved lemma at a named coupling in the band end that line”. Count §5 and I as rounds one and two on I, D as one. Checks do not count. A continuum result is not a named-coupling lemma. Carry forward prior rounds if 0 finds real overlap. Do not extend this allocation automatically even after a named-coupling result. K4 leaves the mathematics open. K1 against a method input alone does not close its parent theorem.
6. **Old counts and U.** I would leave R as recorded, two rounds, and treat (22) as a scoped negative result on association with repeated walks. It gives no estimate in a proof of R at any particular coupling. The owner has not ruled on counting it. No R slot under either reading. T's repair failed and ended that allocation. S+ was round two of the common-germ comparison. I accept the reasoning of row 2515 at `library/next-plan-2514-astra63-check.md:207–216` and Fable's facts at `library/plan-2514-S-plus-astra63-check.md:456–475`. An identification equality is outside the named-coupling crux stop. U is a **new decision** on projection onto physical operators, a different assertion from equality of germs even if both are counted in the S history. There is no attempt three on (14)/(21). Record U as one projection allocation with no automatic repeat. If 0 finds a binding contrary application, omit U pending resolution of that count. No owner ruling on either scope is assumed. These are allocation choices, not new adverse findings.
7. **Repair.** Spend at most one P across this decision. Require a checked K2 or K3, including such a last failure at K4, a named surviving bound, consumer and a concrete change. Order by restoration of a common-witness path first, then I, D, U. Use the unused Claude author and check via 4c. No repair for a refuted target, an unexplained open residual or a failed repair. A failed repair closes that attempt line for this allocation. Other eligible defects wait. No inference of falsehood from exhaustion.
8. **Review.** Stop new dispatches for a checked physical or in-band discriminator with a consumer, a checked path, a selection contradiction or obstruction that changes the decision, a row 2340 trigger (new top-model crux return, concrete qualifying mechanism in a scan or row, owner target or gate change), exhaustion or the reset, whichever comes first. Resume after a decision about the changed evidence. A planned return by an already participating model is not a new-model event. If there is simply no progress, retain the open statements and failed routes. Do not automatically renew these jobs or a committee.

# 4. What the owner needs to supply

ARGUED · Nothing for these orders. No money, new access, publication or change to the team's record. No run has been dispatched from this packet. If only the deferred finite-order finish question of r8:88 remains, that would require a future ruling. Orders 0, I, D, U, C and P above are complete. What follows is a separate author return.


# 5. First run started here — I, low-energy stress insertions

**Author work for check 0.** PROVED below means a written deduction from specified inputs, awaiting that check. I get a family of estimates using arbitrarily high finite moments, with pairwise spectral cutoffs of the stated size, and an implication from I and D which does not require Q. **I itself remains OPEN.** The losses are explicit in (5.5) and §5.8. No verification of a base theory is involved.

For the derivation I first use the stronger **power estimate** \(A_M(b)\le C v(b)^{2+\epsilon}(1+v(b))^p\), some \(M\ge0,\ C,b_0,\epsilon>0,\ p\ge0\), for all \(0<b\le b_0\). Section 5.8 reduces the gain to a logarithm and §5.10 reduces the tests to one imaginary component. The assignment in §2 uses both reductions.

## 5.1 Falsifier first and premises

ARGUED · Criteria before using the estimates. A gapped control must pass both inequalities even with bad ratios just above a particle threshold. A scale-invariant stress with nonzero timelike spin two must fail at least one. A formal scalar improvement cannot rescue a bad shear test. A proof in which an invisible direct factor gets a gap from the visible tensor is wrong. In particular it is insufficient to obtain rapid decay of the cumulative weight without an actual zero. These are sign and homogeneity tests, no fitted data.

PROVED · If the lowest nonvacuum energy is \(m>0\), both exterior energies in \(F\) have zero spectral weight below \(m\), including at zero since W has zero mean. To see this one can smear the fields on the vacuum ends, use the translation spectral theorem there and then use density of products of tests. Thus \(A_M(b)=v(b)=0\) for \(b<m\). The supremum defining D tends to zero from the remaining compact interval, or is empty there. No large ratio at the edge enters. Conversely, if \(d\rho_2=c\,ds,\ c>0\) at small positive squared mass, the formula (5.1) below gives \(w(b)^2=\mathrm{const}\, b^{10}\) for small b by scaling, so D fails for every \(d\). A homogeneous vacuum triple of three dimension-five curls has constant \(A_M\) for sufficiently large M by distributional homogeneity and finite order on compacta. Such radiation can pass I. For a free Maxwell stress the field-strength two-point function is homogeneous of degree \(-4\) and Wick products give the corresponding degree for every stress word. The two-particle timelike shear is nonzero, for instance opposite waves along axis 3, both electric polarizations along 1, have opposite magnetic polarizations along 2, so their cross term in the difference of the 11 and 22 stresses is nonzero on an open patch. Scaling gives the same failure of D. This uses the free-field definition as a control. For a scalar improvement the change in \(j_i\) is a spatial gradient and its curl is zero. A stress of just one tensor factor commutes with every word of the other factor, so cannot implement rotations of a moving spectator. The proof will need the charge on *all* words.

ARGUED · A weak four-dimensional abelian phase with such radiation should fail D. No theorem about its phase diagram is needed. The five-dimensional comparator changes the spectral powers and spatial geometry. A box with one thin direction lacks the required continuous four-dimensional Lorentz action. A coexistence average can have more than one invariant state. None tests the conclusion under all the premises. A thin positive measure, for example a spin density \(\exp(-1/s)\) on \(0<s<1\), passes D by (5.1) and has no hole. The three-point and charge constraints have to do actual work.

CITED premises · Use exactly §1.2 and the matched selection there. From N/VacuumReconstruction.lean:50–87,92–149 take the tensor, compact implementation, Hermiticity, finite-word tubes, uniform bounds at fixed imaginary gaps and tempered boundary values. N/Wightman.lean:73–114,226–277 gives the common domain, covariance, cyclicity, locality, cone and uniqueness. The compact implementation for one field extends to products by the commutator product rule with a common cutoff covering the union. The derivative of the represented rotations on these vectors is the sum of their individual derivatives. Indeed the label curves in the stated finite grades and the pulled-back compact tests differentiate there. Word vectors depend continuously on tensor tests since the square norm of a difference is a pairing of the joint tempered vacuum distribution of twice the word length with the adjointed and original tests. This also justifies approximations of Schwartz words by compact ones. The generator identity is needed only on compact words and in distributions obtained from them.

CHECKED background · Under these statements the two-point part of V is available by row 2519 (Opus, `library/plan-2514-T-astra63.md:29–77` and `-check.md:194–200`), also `library/plan-2514-repair-T-fable-check.md:27–41,207–225`. Use the positive rest-spin measure normalized so that contraction by a traceless spatial matrix \(B\) has rest weight \(s^2\operatorname{tr}(B^*B)d\rho_2(s)\) in shell element \(d^3k/(2E)\). With \(E=\sqrt{s+|k|^2}\), the exact curl measure is
\[
 d\nu= |k|^4 s\,d\rho_2(s)\frac{d^3k}{2E},\qquad s>0.                 \tag{5.1}
\]
PROVED · Align \(k\) with axis 1. At rest the time row vanishes by conservation. A boost makes the transverse time entries \(\pm |k|/\sqrt s\) times the 12 and 13 rest entries. The two curls supply a further \(|k|\) apiece and the two symmetric off-diagonal tests have total squared matrix norm one. The scalar term drops out, as does the null tensor proportional to \(p_\mu p_\nu\). Summation over pairs is invariant under spatial rotations. In particular \(w(b)^2\le C b^6\int_{(0,b^2]}s\,d\rho_2(s)=o(b^8)\) by local finiteness. This gives only \(v(b)=o(b^{-1})\). For a power law vanishing at every order the elementary bound \(e^{-1/s}\le n! s^n\), any fixed integer \(n>0\), verifies the thin control above. No assertion that it admits the Ward triple.

## 5.2 How to read the dip from Euclidean data

PROVED · Let \(Z_X(t)\) denote the Gaussian-rest reading of \(J_{11}-J_{22}\) with the \((2\pi)^{-3}\) convention of row 2514. The same two-point input gives \(Z_X(t)=\int s^{3/2}e^{-t\sqrt{s}}d\rho_2(s)\). Define
\[
 h(t)=t^4\int_t^\infty Z_X(u)\,du
      =t^4\int s e^{-t\sqrt s}\,d\rho_2(s).
\]
For \(0<b\le1\) there are positive absolute comparison constants with
\[
 v(b)^2\ \lesssim\ h(1/b),\qquad
 h(1/b)\ \lesssim\ \sum_{j\ge0} e^{-2^{j-1}}2^{4j}v(2^{j+1}b)^2 .    \tag{5.2}
\]
In the zero-th term absorb a fixed constant. Indeed, integrate (5.1) first over space. For \(s\le b^2\) the integral of \(|k|^4/(2E)\) through energy b is at most \(C b^6\). For \(s\le b^2/4\) it is at least \(c b^6\) by taking \(b/4\le|k|\le b/2\). These two bounds and \(e^{-\sqrt s/b}\ge e^{-1}\) on the first mass range give the first comparison. For the second use the lower bound with cutoff \(2^{j+1}b\) on \(2^{j-1}b<\sqrt s\le2^j b\), including everything below b for \(j=0\).

For the **same d**, D is equivalent to
\[
 \liminf_{a\downarrow0}\ \sup_{a\le b\le1}(a/b)^{2d}h(1/b)=0 .
\]
For the nontrivial direction use \(v(u)\le V_d(a)(u/a)^d\) through 1. For \(u\ge1\) use \(v(u)\le C u^k\) for a fixed nonnegative k by temperedness. In (5.2) such terms after weighting are bounded in sum by \(C_{k,d} a^{2d}\) since \(u=2^{j+1}b\ge1\) implies \(b^{-1}\le2^{j+1}\). Conversely use the first comparison. This is a choice of data path and **no saving of a premise**. It explains why a single missing power at the bottom cannot be supplied by fitting an exponential over a finite range.

## 5.3 An estimate on the actual ordered triples

PROVED · Here is a bound available from the stated phase, without I, D or Q. For every integer \(l\ge0\), put \(\theta=2^{-l}\). For every integer \(M\ge5\) and constants depending on the theory and l,
\[
       A_M(b)\ \le\ C_l\, b^{-4-4\theta}\,v(b)^{2-\theta},
                \qquad 0<b\le1 .                                  \tag{5.3}
\]
Five derivatives work for all l. The external energy radius on the right really is b. Enlarging it to \(2b\) would be unsafe if v rose sharply. The argument is about finite vacuum words. It gives no bound on an operator on the entire unit ball of a spectral subspace.

**Step 1.** For any fixed number n of curl letters smear each by a spacetime Schwartz function with Fourier multiplier \(f_i(p/b)\), smooth and supported in a fixed bounded momentum box. The multipliers may be reflected or conjugated for adjoints. Then
\[
  |\omega(W_1(f_{1,b})\cdots W_n(f_{n,b}))|
      \le C_n b^n\prod_i\|f_i\|_{C^s},                              \tag{5.4}
\]
with fixed finite s, for example any sufficiently large even integer greater than the spacetime dimension. The subscripts 1 through n here specify any components. Expand each curl as a derivative of stress. In unscaled Fourier variables of the distribution this differentiates by a multiplier \(\pm i p_j\). To justify using the uniform tube bound, shift the real times by imaginary heights \(0,1,\ldots,n-1\) as in N/VacuumReconstruction.lean:111–138. For a wave \(e^{i\sum p_i x_i}\) the Fourier multiplier of the shift is \(e^{-\sum h_i p_i^0}\). Test the boundary distribution with compact-frequency tests by multiplying their frequency factors by the inverse shift before testing at height h. Indeed at heights \(\lambda h,\lambda>0\), the Cauchy–Riemann equations differentiate the shifted distribution to \(-\sum h_i p_i^0\) times it in frequency. This follows distributionally by integration by parts, with local uniform derivative bounds on compact positive \(\lambda\)-intervals by the tube estimate and Cauchy's formula. Pairing with a compact-frequency test times \(e^{\lambda\sum h_i p_i^0}\) is constant. Passage to \(\lambda=0\) follows from the stated distributional boundary and equicontinuity of a converging family on Schwartz space (uniform boundedness), or first keep a fixed test and solve the multiplier identity from a fixed positive height down to zero. Tensor products at the boundary have exactly the stated vacuum readings. In this argument and below the test for a wave is its integral against that wave, including its sign.

At unit imaginary gaps the stress wave is uniformly bounded at all real points. Each inverse transformed test, with its inverse shift and one derivative, has \(L^1\) norm bounded by \(C_n b\|f_i\|_{C^s}\). To see this, rescale the momentum to the fixed box. The shift multiplier and its fixed derivatives are bounded for \(b\le1\), the derivative contributes b, and integrating by parts with a power of \(1-\Delta\) gives an integrable majorant in the rescaled position. This proves (5.4). There is no need for uniform control as n tends to infinity.


**Step 2.** For a product of two exterior test multipliers, bounded in \(C^s\), use a fixed real even middle multiplier one on all the differences and supported in a larger fixed box, at scale b. Its Hermitian field B reproduces the middle insertion exactly by translation invariance. Indeed in the full Fourier distribution the total momentum is annihilated by all its coordinates, hence gives just a delta, with no derivatives, and the momentum of B is \(q-r\). The Wightman spectrum condition used here follows by translating a whole suffix of the word, which is a matrix element of the translation representation. Smearing the remaining variables and using tensor-test density proves the support assertion distributionally.

Write the resulting matrix element as \(\langle X\Omega,BY\Omega\rangle\), with the sign of each test chosen accordingly. The exterior multipliers have \(|p_0|\le b\), hence \(\|X\Omega\|,\|Y\Omega\|\le w(b)\) for sup norm at most one. Put \(m_j=\|B^jY\Omega\|\). On the common word domain,
\[
 m_j^2\le m_0 m_{2j},\qquad m_{2^l}\le C_l b^{1+2^l}
\]
by adjunction, Cauchy–Schwarz and (5.4) on the squared norm. Iterating the first inequality l times from \(j=1\) gives \(m_1\le m_0^{1-\theta}m_{2^l}^\theta\), with the case \(l=0\) read directly. Thus the product test costs at most
\[
           C_l w(b)^{2-\theta} b^{1+\theta}
\]
times the two \(C^s\) norms by homogeneity. If an exterior vector vanishes the whole product vanishes. No self-adjoint extension was used.

**Step 3.** The passage to all the joint tests costs just five derivatives. For each time variable use a smooth partition of \((-1,1)\) into an interior piece and dyadic collars with thickness and distance to the edge comparable to \(2^{-j}\), bounded overlap, a bounded number at each j, and order-k derivatives \(O_k(2^{jk})\). Differences of a rescaled smooth step function of distance to the endpoint give such a partition near either edge. Take products in the two variables. For a piece \(\phi_{jk}\) with collar indices \(j,k\) (interior index zero), put \(m=\max(j,k)\). For any integer \(h\ge0\),
\[
 \|\phi_{jk}\|_{C^h}\le C_h\|\phi\|_{C^h},\qquad
 \|\phi_{jk}\|_{H^h}\le C_h 2^{-(j+k)/2}\|\phi\|_{C^h}.
\]
Indeed if r of the derivatives hit cutoffs they cost at most \(C_h2^{mr}\). Taylor's formula in the nearer time edge on the remaining derivative of \(\phi\) gives \(C_h 2^{-mr}\|\phi\|_{C^h}\), by vanishing there to all orders. Interior pieces only change the constant. The second estimate uses the support volume. On a fixed larger eight-dimensional cube expand \(\phi_{jk}\) in Fourier series with coefficients \(c_n\). Plancherel and Cauchy–Schwarz give
\[
 \sum_n |c_n|\le
 \left(\sum_{n\in\mathbb Z^8}(1+|n|^2)^{-5}\right)^{1/2}
 C\|\phi_{jk}\|_{H^5}.
\]
The squared weight is summable by dyadic shells. Multiply the separated waves by enlarged time collar cutoffs equal to one on the relevant supports and still strictly inside the original time range. Use fixed smooth spatial cutoffs equal to one on the two spatial balls. Work inside the larger cube so that no periodic copy enters.

The product estimate of Step 2 on **these** separated tests costs a constant independent of n, j and k. In fact a Fourier character only translates the inverse transform, preserving its \(L^1\) norm. A translated and dilated fixed smooth collar bump also has invariant inverse-transform \(L^1\) norm, as is seen by substitution. Their sup norms in momentum are bounded. For the \(L^1\) estimate of Step 1 put the derivative factor and the inverse imaginary shift on a fixed smooth multiplier equal to one on the whole enlarged box. Its inverse transform costs \(C_l b\) with the derivative included. Multiplication by the collar, spatial bump and character costs a bounded factor by convolution and translation. This works on both adjoints. The middle multiplier can stay fixed in scaled variables. The exterior vector bounds still use precisely w(b).

Thus the sum of the costs is bounded by a constant times \(\sum_{j,k\ge0}2^{-(j+k)/2}\|\phi\|_{C^5}\). For legitimacy in smooth distribution tests, first sum the Fourier series for each fixed piece, which converges in every smooth norm since that piece is smooth. The pieces then sum in every smooth norm on a fixed compact set. In the first estimate above one further Taylor order gives a summable extra \(2^{-m}\) at each fixed derivative order, with at most \(O(m+1)\) pieces for each m. The sum equals the test, including at both endpoints. Substituting \(w=b^5v\) and dividing by \(b^{15}\) proves (5.3).

**What failed (ARGUED).** For \(0<v(b)\le1\) the factor by which this upper estimate exceeds the desired \(v(b)^{2+\epsilon}\), apart from constants, is
\[
                  b^{-4-4\theta}v(b)^{-\theta-\epsilon}.          \tag{5.5}
\]
The phase supplies bounded words at fixed imaginary gaps. That gives only the derivative scale b for each curl in (5.4), not its natural \(b^5\). Even replacing b there by \(b^5\) would leave the exponent \(2-\theta\). Sending l to infinity has no justification and would still miss the required strict gain. I do not infer a lower bound on the actual triple from the large upper estimate.

## 5.4 A local Ward identity in just two independent momenta

PROVED · I now give the proposed consumer. Fix distinct spatial indices \(i,j,k\), extend curls antisymmetrically, and take \(I=ij,\ J=ik,\ K=jk\). Use the infinitesimal rotation with velocity \(x_i e_j-x_j e_i\). Its charge is the spatial integral of \(x_i j_j-x_j j_i\), understood with a smooth cutoff which equals one on the causal shadow. It is also the spatial integral of \(P(x) W_I(t,x)\) in a commutator, with \(P(x)=-|x|^2/2\). Integration by parts gives the former integrand, and terms differentiating the cutoff commute by locality. The sign convention is that \(i_{\mathbb C}\) times the charge commutator differentiates the rotation, with \(i_{\mathbb C}=\sqrt{-1}\).

At the origin the rotation sends \(W_{ik}\) infinitesimally to \(W_{jk}\). In detail the tensor law rotates the component \(j_i\) into \(j_j\) and fixes \(j_k\). Differentiating the orbital variation \((x_i\partial_j-x_j\partial_i)j_k\) in coordinate i gives \(\partial_j j_k\) at zero. The k derivative of the orbital coefficients is zero. Together this gives \(\partial_j j_k-\partial_k j_j\). The uncut expression is a distribution identity about a translated center, not a product evaluated on a diagonal.

For clarity define
\[
 B(z,y)=\langle W_K(z)[W_I(y),W_J(0)]\rangle,\quad y=(t,x).
\]
Take common translates of all three entries and use translation differences. All products here are vacuum Wightman distributions in the two differences. They have no evaluation on a collision submanifold. Locality gives support in \(|x|\le |t|\). For any Schwartz test in z and any Schwartz time test g of integral one,
\[
 i_{\mathbb C}\int P(x)g(t) B(z,y)\,dy
                    =\langle W_K(z)W_K(0)\rangle.                 \tag{5.6}
\]

Here are details of that distributional reading. First use compact tests for the three letters, time and spectator. Center the charge polynomial temporarily at a fixed spatial point c. The compact implementation law, differentiated on the tested current by integration by parts, gives the spin action just computed plus orbital velocity at the middle letter's location relative to c. The cutoff can cover a common compact neighborhood of all those centers and locations with slack. Both sides are polynomials in c. Equate their coefficients as distributions, then multiply those distributions by the corresponding powers of the middle location and sum, setting c equal to that location **after** differentiation. This kills the orbital part. Translate all coordinates by the middle location, use an arbitrary compact average of that location with integral one, and take differences for z and y. This operation is legitimate first for general compact joint tests by tensor-product density. The time probability can be translated with the middle location since the identity is linear in the time test with its integral on the right. It extends from real compact probabilities to every compact test by linearity (the stated implementation only requires integral one and reality). Spatial cutoffs can now be removed against the compact temporal support by locality. Finally insert a smooth spatial cutoff equal to one on \(|x|\le\sqrt{1+t^2}\), zero beyond twice that radius, for example by a smooth function of \(x/\sqrt{1+t^2}\). With P and any Schwartz g this is a Schwartz test in y and depends continuously on g. This proves (5.6) by density. The same construction applies after rescaling both difference variables by any fixed positive energy. No contact term has been discarded.

Write \(Q\) for the Fourier variable of the bra (wave \(e^{-iQz}\)). In the first ordering the y wave is \(e^{i(Q-r)y}\) with distribution \(F_{KIJ}(Q,r)\). In the reversed ordering it is \(e^{iry}\) with \(F_{KJI}(Q,r)\). In particular a transfer frequency cutoff alone does **not** limit both state energies. The bra cutoff is indispensable.


## 5.5 A bound with adjustable energy clearance

PROVED · Without I or D, for sufficiently large fixed M there is a finite m such that for \(0<b\le1,\ 0<\delta<1/2,\ L\ge1\), and every sufficiently large integer N,
\[
\begin{split}
 v(b)^2\ \le\ & C\,\delta^{-m} L^m A_M((1+\delta)b)\\
 &+ C_N\,\delta^{-m} L^{-N}
            \sum_{j\ge0} 2^{-Nj} A_M(2^{j+2}b).                  \tag{5.7}
\end{split}
\]
Here N in a formula is an exponent. In file paths N continues to mean the November directory. Increasing M in the power estimate is allowed since the test sets decrease. Take M also at least a tempered order for the finitely many triples. Thus \(A_M(u)\) is bounded by some polynomial on \(u\ge1\), and bounded on compact positive intervals. Indeed a rescaled test is supported in a box of diameter \(O(u)\), and its derivatives through that order cost at most a fixed power of \(1+1/u\). The spatial moment in (5.6) costs five powers of inverse energy. The independent factor of b used to normalize the time probability cancels the time Jacobian.

**Proof.** Set dimensionless variables \(Y=by,\ Z=bz\) and divide the triple by \(b^{15}\) in these variables. Equivalently its spectral pairings are \(b^{-15}\langle dF,\phi(Q/b,r/b)\rangle\). The right side of (5.6) then uses \(b^{-10}\) times its rescaled two-point function. In the rest of this proof use dimensionless momenta \(q=Q/b,\ r'=r/b\). Test the bra by a nonnegative smooth multiplier \(\psi_\delta(q)\) equal to one through energy 1 on the cone, supported in \(|q_0|\le 1+\delta/4\) and \(|\mathbf q|\le 3/2\), with derivatives through order k at most \(C_k\delta^{-k}\). Choose spatial plateau through \(1+\delta/4\). The result on the two-point side is at least the component's contribution to \(v(b)^2\). Use the three choices giving all K, so that this comparison applies to the sum.

Use the time probability in the sense of unit integral, \(g_\delta(T)=\delta g(\delta T)\), with g real Schwartz, smooth Fourier transform supported in \((-1/4,1/4)\), value one at zero. Split the polynomial weight into the part cut off by \(\chi(\delta X/L)\) and its complement, for \(Y=(T,X)\), with \(\chi\) smooth, one on the unit ball and zero outside the double ball.

For the first part the time frequency \(\lambda_0\) of the charge obeys \(|\lambda_0|\le\delta/4\). In the two orderings \(\lambda=q-r'\) or \(r'\), so \(0\le r'_0\le1+\delta/2\) on the spectrum. Insert an extra smooth cutoff on \(r'\) equal to one on a neighborhood of this relevant cone piece and supported in \(|r'_0|<1+\delta,\ |\mathbf r'|<2(1+\delta)\). It can cost \(C_k\delta^{-k}\) in k derivatives. The same room holds on the q side. Equality on an open neighborhood of the support is used here because F can be a distribution. After changing both momenta to units \((1+\delta)b\), the product of cutoffs and the transformed charge weight has \(C^M\) norm at most \(C\delta^{-m}L^m\). Indeed the Fourier transform of the time factor is \(\widehat g(\lambda_0/\delta)\) and the spatial factor is \((L/\delta)^5\widehat{P\chi}(L\boldsymbol\lambda/\delta)\). All the changes of variables in these derivatives have bounded coefficients apart from the shown dilations. The normalization factor \((1+\delta)^{15}\) is bounded. This gives the first term.

For the second part exploit the support of the **commutator before splitting the orderings**. The complement can be replaced by
\[
 \delta^{-1} G_L(\delta T,\delta X),\qquad
 G_L(t,x)=P(x)g(t)(1-\chi(x/L))
       \eta\!\left(x/\sqrt{1+t^2}\right)
\]
where \(\eta\) is one on a neighborhood of the closed unit ball and supported in the double ball. This agrees with \(P(X)g_\delta(T)(1-\chi(\delta X/L))\) near the causal support. The definition by cutoffs in (5.6) gives exactly this pairing, since the product with either admissible shadow cutoff is Schwartz and their difference vanishes near the support. **Every fixed Schwartz seminorm** of \(G_L\) is \(O_N(L^{-N})\) for every N. On the support \(|x|\ge L,\ |x|\le 2\sqrt{1+t^2}\). Derivatives cost at most polynomial weights, absorbed by g with as many extra powers as needed. Its Fourier transform therefore gives
\[
 |\partial^\alpha_\lambda(\delta^{-5}\widehat G_L(\lambda/\delta))|
   \le C_{N,J,M}\delta^{-5-M}L^{-N}(1+|\lambda|)^{-J}
 \quad (|\alpha|\le M)
\]
for every J. In particular the loss in \(\delta\) is independent of N and J.

Now split the orderings. Partition \(r'\) smoothly by size, with the first term supported in the Euclidean ball of radius 2 and term \(j\ge1\) between radii \(2^{j-1}\) and \(2^{j+1}\), using differences of rescaled bumps. In units \(2^{j+2}b\) these and the q cutoff are inside the test box. On large annuli either \(\lambda=r'\) or \(\lambda=q-r'\) has size at least a constant times \(2^j\), since q stays bounded. At most \(C_M2^{jM}\) is needed for changing derivative units and \(2^{15(j+2)}\) for the distribution normalization. Choose J larger than \(N+M+15\), increasing the constant for the first few annuli. The q cutoff costs at most another \(C_M\delta^{-M}\). This proves the second term with, for instance, \(m=5+3M\) for both terms. The decomposition is convergent in Schwartz tests for each fixed choice of parameters. This proves (5.7).

**Failure test (PROVED).** Substituting only the bound (5.3) gives a power of v strictly below the left power, with an additional negative power of b. Even the formal inequality \(v^2\le C v^{2-\theta}\) at fixed \(C>0\) permits every sufficiently small positive v. Throwing away the second term in (5.7) because the original time test was band limited would be another error. Localizing its spatial tail with the causal support destroys that frequency support. The second term is what permits both compact energy control and iteration.

## 5.6 Why an arbitrarily small gain would suffice

PROVED conditionally on the power estimate · Write \(\gamma=2+\epsilon\), fix \(d>0\), set \(e=V_d(a)+a\), and suppose a is small with \(e\le1\). On \([a/2,a]\) one has \(v(b)\le 2^5 e\) by monotonicity of w. For \(u\ge a\) through 1 one has \(v(u)\le e(u/a)^d\). Hence for all \(u\ge a\),
\[
                  A_M(u)\le C e^\gamma (u/a)^k                    \tag{5.8}
\]
for some finite k. Up to \(\min(1,b_0)\) use the power estimate with \(k\ge d(\gamma+p)\). Above that fixed positive endpoint use the tempered polynomial growth and \(e\ge a\), increasing k to exceed both \(\gamma\) and the growth degree. All constants are independent of a. There is no assumption about derivatives of a density.

Let \(a_n=a(1+2^{-n})/2,\ \delta_n=2^{-n-3},\ s_n=\sup_{a/2\le b\le a_n} v(b)\). Then \((1+\delta_n)a_{n+1}\le a_n\). Apply (5.7) through \(a_{n+1}\) with \(L=2^n\), using the power estimate on the first term, and (5.8) at \(u=2^{j+2}b\) on the second. With \(N>k\),
\[
 s_{n+1}^2\le C 2^{2mn}s_n^\gamma
                  + C_N 2^{(m-N)n} e^\gamma .                     \tag{5.9}
\]
Choose \(h>2m/\epsilon\) then \(N>\max(k,m+2h)\), also large enough for (5.7). Fix \(B\ge2^5\). Inductively \(s_n\le B e\,2^{-hn}\) if e is small enough. Indeed the right side is at most
\((CB^\gamma+C_N)e^\gamma 2^{-2hn}\). Choose the threshold so that
\((CB^\gamma+C_N)e^\epsilon\le B^2 2^{-2h}\).
This proves \(v(a/2)=0\). The nested intervals shrink **to a positive energy**, so no lower bound on an individual small overlap was needed. One successful a below the thresholds suffices. D supplies it without knowing the constants.

ARGUED · Concentration between the two nearby cutoffs in (5.9) is a serious hazard for replacements of the power estimate or I. An inequality with \(v(2b)\) in place of \(v(b)\) cannot be inserted here. A fixed doubling iteration could give tiny weights at energies tending to zero without producing any empty band.


## 5.7 From a curl hole to the full spectrum, without point-operator bounds

CITED method · I use the extra momentum coordinate of the Jost–Lehmann–Dyson method and the double-cone argument. See [Bernd Kuckert, *Spin & Statistics, Localization Regions, and Modular Symmetries in Quantum Field Theory*, §3.3](https://www.esi.ac.at/preprints/esi589.pdf#page=35) and BLD:4522–4639 for the method of Freeman Dyson and a stronger support argument. The latter is source material, not an assumed checked lemma. A weaker constant lets us use a single horizontal Cauchy surface. Here is the proof needed.

PROVED · First a support fact. Use units in which the proposed lower energy is one. Suppose B is tempered, supported in \(|x|\le |t|+D\) with D finite, and
\[
 \operatorname{supp}\widehat B\subset
 \{\omega\le2-|k|\}\ \cup\ \{\omega\ge8\}.                       \tag{5.10}
\]
Then \(\widehat B\) vanishes on \(|\omega|<1/2\), for **all** k. The gap in (5.10) by itself does not give this conclusion at \(k=0\).

Smooth in the four frequency variables by convolution with a compact smooth probability supported in a ball of radius \(\xi<1/8\), whose inverse transform and every fixed derivative decay as \(C_{\xi,l}\exp(-c_\xi |(t,x)|^\alpha)\) for some \(\alpha>1/2\). One construction takes independent one-dimensional convolutions of uniform intervals of half-widths \(c j^{-\zeta},\,1<\zeta<2\), with c sufficiently small. The infinite sums of the underlying bounded variables converge absolutely and their transforms are products of sinc functions. For large real argument u at least \(c'|u|^{1/\zeta}\) initial factors have argument of modulus at least two, hence gain a factor at most \(1/2\) each. On a complex disk of radius one use the bound by the exponential of the imaginary part of each argument, with the same gain for the large real parts. The product of these exponential costs is bounded by the exponential of the summable widths. Cauchy's formula gives the derivative bounds. Fourier inversion gives a smooth density. Tensor products and shrinking widths give the claimed family.

Write \(b_\xi\) for the smoothed frequency function. In its Fourier representation insert the multiplier
\[
                     \cos(y\sqrt{t^2-|x|^2})
\]
defined by its entire power series in the squared argument, with one extra coordinate \(y\in\mathbb R\). Call the result \(U(\omega,k,y)\). It is smooth, with
\[
 U_{\omega\omega}=\Delta_k U+U_{yy},\qquad
 U|_{y=0}=b_\xi,\qquad U_y|_{y=0}=0 .                              \tag{5.11}
\]
Indeed the multiplier on the support thickened by a further fixed distance, together with any fixed derivatives for bounded y, grows at most polynomially times \(\exp(C\sqrt{1+|t|})\), since the positive part of \(|x|^2-t^2\) there is at most \(C(1+|t|)\). Use the series near zero argument and differentiation of cosine or hyperbolic cosine away from it. Insert a smooth cutoff around the support with bounded derivatives by convolving a slightly enlarged cone indicator with a smooth bump. The transform of the smoothing probability dominates that growth, so every pairing with B and differentiation is valid. The sign of (5.11) follows by differentiating the frequency waves and the cosine.

The entire jet of U vanishes on
\[
            y=0,\qquad 9/4-|k|<\omega<31/4 .
\]
Indeed the lower branch in (5.10) can move by at most \(2\xi\), the upper by \(\xi\), and (5.11) gives the normal derivatives inductively. The open region on this hyperplane contains the straight segment between any of its timelike related points, by the Lipschitz constants of the graphs.

**Propagation from a segment.** A smooth wave with zero jet along an open timelike segment vanishes in the open double cone between its ends. Translate and boost the segment to \((-T,T)\) on the time axis of the wave equation. These changes preserve the equation by the chain rule. Write \(z=(k,y)\), \(d_s=\dim z\). For every spherical harmonic \(Y_l\) of degree l, set
\[
  u(\omega,r)=r^{-l}\int U(\omega,r n)Y_l(n)\,dS(n).
\]
The jet condition makes u and its first derivatives tend uniformly to zero at radius zero on compact subsegments by Taylor expansion. The polar Laplacian gives
\(u_{rr}+(d_s-1+2l)u_r/r=u_{\omega\omega}\), using the angular eigenvalue obtained by applying the Laplacian to \(r^lY_l\). The integral of \(|u_r|^2+|u_\omega|^2\) from \(-T'+r\) to \(T'-r\), \(T'<T\), is nonincreasing in r. Differentiate and integrate the \(u_{\omega\omega}\) term by parts. At the moving endpoints the negative energy densities dominate the fluxes \(2|\operatorname{Re}\overline{u_r}u_\omega|\), and the interior term is \(-2(d_s-1+2l)\int |u_r|^2/r\). Hence the integral is zero and u vanishes. All such harmonics determine a continuous function on the sphere. In each homogeneous degree multiplication by \(|z|^2\) is adjoint to the Laplacian for monomial squared norms \(\alpha!\). Orthogonal splitting and iteration express restrictions of all polynomials in harmonics. Polynomial density on the sphere proves the assertion.

Apply this with observation point \((3,k,y)\), any k and \(|y|\le4\). Upper tip \((15/2,k,0)\), lower tip \((5/2-20,k+20n,0)\), taking n a unit vector in the direction of k, arbitrary at zero. Both tips are in the zero region because \(|k+20n|=|k|+20\). Both displacements to the point are strictly timelike, since \(4<15/2-3\) and \(20^2+4^2<(3-(5/2-20))^2\). Thus U vanishes on a neighborhood of the entire indicated strip at time 3. For \(|\omega|<1/2\) the closed ball of dependence from \((\omega,k,0)\) at time 3 has radius \(3-\omega<4\). To see the dependence directly, integrate the wave energy density \((|U_\omega|^2+|\nabla_z U|^2)/2\) over balls expanding with unit speed from this point up to time 3. Its derivative is the boundary integral of that density plus the real normal flux, nonnegative by the square inequality. Its final value is zero, so the gradient and time derivative vanish throughout, and the value is zero by continuity up to time 3. This proves the support fact by restricting to \(y=0\) and letting \(\xi\downarrow0\).

**Application.** Let \(w(a/2)=0\). Use energy unit \(a/16\), so each \(W_I\Omega\) has no weight below 8, the zero energy part being absent. Suppose \(\psi\) is any vector in \(0<H\le1\) in these units. For a compactly smeared word A use
\[
               B(t,x)=\langle\psi,[W_I(t,x),A]\Omega\rangle .
\]
This is tempered by the word bounds, with the indicated thickened causal support by locality. The term with A on the left has frequencies at least 8. For a domain bra, move \(A^*\) to the left and apply the vacuum assertion. Approximate any bra in norm since \(A W_I(f)\Omega\) is a vector for each test f. The other term has frequencies \(p-q\) for p in the bra support and q in the forward cone. Here is a way to justify this without applying an unbounded field to a sharply projected state. Use \(U(s)W_I(f)U(-s)\) on \(A\Omega\), first smeared in f. In independent translation variables u,v, the scalar
\(\langle\psi,U(u)W_I(f)U(-v)A\Omega\rangle\)
has the stated first frequency support by spectral resolution. For the second use a domain bra, move the adjoint left, and approximate in norm on test functions. All these functions are smooth with polynomial growth of each fixed derivative by translating compact test letters, using the joint tempered word bounds and bounded bra energy. Restricting to \(u=v\) adds the frequencies. Explicitly average \(v-u\) against a compact approximate identity, Fourier transform in u and then pass to the limit against Schwartz tests. At each averaging stage the frequencies are confined to the closed sum of the compact first support and the negative cone. Varying f removes the smearing, since its Fourier multiplier can be chosen nonzero about any specified point. Consequently
\[
          \omega=p^0-q^0\le1-|k-\mathbf p|\le 2-|k|,
\]
and (5.10) holds.

The spatial moment against \(P(x)\) now vanishes for time tests with frequencies in \((-1/2,1/2)\). Insert first a finite spatial cutoff tending to one. Each pairing vanishes by the support fact. In the limit insert the causal-shadow cutoff of §5.4 enlarged for D, then use Schwartz convergence. But for all compact time tests this same moment, times \(i_{\mathbb C}\), is the constant distribution given by the bra applied to the infinitesimal rotation of \(A\Omega\). The equality extends to Schwartz time tests by continuity, including a test in the indicated frequency interval of integral one. Hence that bra pairing is zero for all three infinitesimal rotations.

This vanishing applies also to every rotated compact word. Integrating the derivative along each rotation subgroup and using density shows that **all** rotations act trivially on the band. Rotations commute with the energy projection. Thus spatial translations on it are also trivial. A rotation sending x to \(-x\) gives \(U(x)=U(-x)\) there, and taking half the displacement gives identity. The band has momentum zero. A nonzero Lorentz boost sends its strictly positive energies into a disjoint momentum set by covariance, so its matrix elements within the band vanish for boosts arbitrarily close to identity. Strong continuity forces the band to be zero. This proves the promised bound \(m\ge a/16\).

Finally the positive trace amplitude of N/CorrelationHierarchy.lean:177–197, on the selected phase, excludes a vacuum-only space by the centered two-point spectral representation. Any positive-energy spectrum makes the supremal gap finite. This last use of the trace requires none of T. Thus the two assumptions I and D suffice on that same witness. Nothing here proves the existence of a witness or its Yang–Mills identification independently of the hypotheses.


## 5.8 A sharper target for I, using only a logarithmic gain

PROVED conditionally · The power estimate can be replaced by the following bound for the same conclusion. Put \(L_*(v)=1+\max(0,\log(1/v))\) for positive v and set the entire right side to zero at zero. Require some fixed M, \(\lambda>2(5+M)\), finite \(p\ge0,\ C,b_0>0\) with
\[
        A_M(b)\le C\,v(b)^2 (1+v(b))^p L_*(v(b))^{-\lambda}
                        \quad(0<b\le b_0).                         \tag{5.12}
\]
The power estimate implies (5.12) since \(v^\epsilon L_*(v)^\lambda\) stays bounded at zero and we may increase p for \(v>1\). I make no claim that the reverse fails on the Wilson class. This is an alternative way to attack the same missing estimate. D and either bound together still have gap strength.

Here the derivative count matters. In the **first** term of (5.7) one may take just \(m=5+M\). Every derivative falling anywhere on the product costs at most a further constant times \(L/\delta\), and there are at most M in total. For the **tail** one may independently use \(M'\ge M\) large enough for tempered growth, \(m'=5+3M'\). In (5.8) one then has
\[
       A_{M'}(u)\le C e^2 (u/a)^k,\qquad u\ge a,
\]
by (5.12), dropping the logarithmic gain. This does not increase M in (5.12).

Choose \(1<\zeta<2\) close enough to one and \(\sigma>1\) such that \((\zeta+\sigma)m<\lambda\). Use the compact frequency bump construction of §5.7 for the time test g of §5.5. For a bump nonzero at frequency zero, take the autocorrelation of the real compact density and divide by its value at zero, shrinking the support to the required interval. This keeps the time function and its fixed derivatives bounded by \(C_l\exp(-c |t|^{1/\zeta})\). Consequently in the second term of (5.7) \(L^{-N}\) can be replaced by \(\exp(-c' L^{1/\zeta})\) with \(c'>0\), while retaining \(2^{-Nj}\) for any fixed N. In the support estimate for \(G_L\), large L forces \(|t|\) at least a constant times L. Spend half of the exponential there, and the rest on the fixed seminorms for all required frequency derivatives and decay. This proves the replacement. It is unnecessary to optimize any constants.

Take \(\delta_n=c_0(n+1)^{-\sigma}\) so small that \(\sum\delta_n<1/4\), \(a_0=a\), \(a_{n+1}=a_n/(1+\delta_n)\). The limiting radius is greater than \(a/2\) since the product is bounded by \(\exp(\sum\delta_n)\le(1-1/4)^{-1}<2\) by the series. Again set \(s_n=\sup_{a/2\le b\le a_n}v(b)\). Use \(L_n=B_0(n+1)^\zeta\), with \(B_0\ge1\), and \(N>k\). On taking e small so that \(2^5 e<1\), monotonicity in the signal gives
\[
 s_{n+1}^2\le C B_0^m(n+1)^{(\sigma+\zeta)m}
            s_n^2 L_*(s_n)^{-\lambda}
      + C_N(n+1)^{\sigma m'}e^2
             \exp(-c' B_0^{1/\zeta}(n+1)).                         \tag{5.13}
\]
Zero is interpreted as in (5.12). The letter e in this proof is the small number \(V_d(a)+a\).

Induct with \(s_n\le 2^5 e\exp(-n)\). First fix \(B_0\) large so that the second term is at most half the desired squared bound at \(n+1\), uniformly in n. For example \(\log(n+1)\le n+1\) lets a single large coefficient in the exponential absorb the polynomial and the target rate. Then choose e small. Indeed with \(R=1+\log(1/(2^5 e))\) the remaining coefficient, after division by the claimed bound at n squared, is at most
\[
          C B_0^m (n+1)^{(\sigma+\zeta)m}(R+n)^{-\lambda}
                \le C B_0^m R^{(\sigma+\zeta)m-\lambda}.
\]
It can be made smaller than \(\exp(-2)/2\). Thus the induction holds, \(w(a/2)=0\), and §5.7 applies. This proves the variant. Even here (5.3) loses at least the factor \(b^{-4-4\theta}v^{-\theta} L_*(v)^\lambda\) for small positive signals, up to constants. Neither variant follows from that bound.

## 5.9 How D compares with the previous shear question

PROVED at the level of the two-point data · If X0 holds, meaning
\[
   \liminf_{T\to\infty}(\log T)^{-1}\int_1^T t^4 Z_X(t)\,dt=0 ,
\]
then D holds for **every** \(d>0\), without Q. Indeed \(Z_X(u)=O(u^{-3})\) for \(u\ge1\) by maximizing \(z^3 e^{-z}\) at bounded z and using polynomial mass growth with exponential damping at large mass. Therefore
\[
 \int_1^{\sqrt T}h(t)\frac{dt}{t}\le
       \tfrac14\int_1^T u^4 Z_X(u)\,du
       +\tfrac{T^2}4\int_T^\infty Z_X(u)\,du .
\]
The last term is bounded. Let \(H(s)=h(\exp s)\). Then \(\exp(-4s)H(s)\) is nonincreasing. For \(s\ge1\) bound \(H(s)\) by \(\exp(4)\int_{s-1}^s H(u)\,du\). It follows that
\[
 \sup_{0\le s\le x}e^{-2d(x-s)}H(s)
 \le C_d e^{-2dx}+ C_d\int_0^x e^{-2d(x-u)}H(u)\,du .
\]
The part \(s<1\) uses compact boundedness. Integrating in x from zero to \(\frac12\log T\) shows the left side has vanishing average on a sequence of growing intervals by Tonelli. Nonnegativity gives a sequence \(x\to\infty\) where it tends to zero. Apply (5.2).

PROVED countertest on positive spectral data only · In a fixed unit give \(\rho_2\) density one with respect to \(ds\) below mass one, except put density zero on mass intervals where
\[
 -\log \sqrt s\in [2^{j^2},\, 2^{j^2}+j],\qquad j=1,2,\ldots .
\]
Use density one above unit mass as well. The union of the displayed intervals has asymptotic density zero in the log variable (the cumulative lengths are at most quadratic in the last index). On \(t=\exp x\) with \([x-\log2,x]\) off these intervals, integration over \(1/t\le\sqrt s\le 2/t\) gives a fixed positive lower bound for \(t^5 Z_X(t)\). Thickening the omitted intervals by that constant preserves zero density. Hence X0 fails. On the other hand \(v(b)\) is uniformly bounded by comparison to full constant density. Choose \(-\log a=2^{j^2}+j/2\). On \(a\le b\le a\exp(j/4)\), only masses below \(a\exp(-j/2)\) contribute, giving \(v(b)^2\le C b^{-4}(a\exp(-j/2))^4\). The rest of the supremum has discount at most \(\exp(-dj/4)\). This proves D for all d. There is no asserted three-point law or implementing charge for this example.

ARGUED · A proposal simply to use X0 as the next run would still have to justify the power-domain and affiliation steps or replace them. Here the discount permits genuinely different two-point behaviour in the test class. It is possible that on actual Wilson vacua all successful D tests occur only in gapped theories. The countertest proves **no** strict weakening there.


## 5.10 Narrowing the actual assignment to one real functional

PROVED · Define \(B_M(b)\) by the normalization and test box of \(A_M(b)\), taking only
\[
 b^{-15}\left|\operatorname{Im}
          \langle dF_{23,12,13},\phi(q/b,r/b)\rangle\right|.
\]
In the supremum require \(\phi\) real, symmetric on interchanging its two four-vectors and invariant under simultaneous spatial rotations. **All the conclusions of §§5.5–5.8 hold with this smaller quantity in the upper-bound hypotheses.** Here are the details.

Choose radial spatial cutoffs everywhere in §§5.4–5.5, the real time test even with real even Fourier transform, and real bra and partition multipliers. The shadow factor in \(G_L\) is even in time and radial in space. Thus the transformed weights are real and invariant under simultaneous spatial rotations of the momenta. The left-hand side after taking the real part of (5.6) is positive after the bra test, and on the triple side only imaginary parts contribute. This remains true separately on the two orderings and all annuli. On the support of these cutoffs the unit boxes and derivative bounds from §5.5 are unchanged.

Proper signed permutations of the three spatial axes carry every ordered triple of three distinct curl components to the displayed one up to a sign. For instance interchanging 2 and 3 while reversing 1 interchanges the last two components of the displayed triple up to signs. The simultaneous invariance of the test removes the change of variables. In particular interchanging 1 and 2 while reversing 3 sends the list \((23,12,13)\) to \((-13,-12,-23)\) in component notation. Taking the adjoint in the ordered vacuum expectation reverses the list and interchanges q and r on conjugation. Hence for real simultaneously invariant \(\phi\), writing \(F=F_{23,12,13}\),
\[
       \overline{\langle dF,\phi\rangle}
                 =-\langle dF,\phi^{\mathrm{op}}\rangle,\qquad
       \phi^{\mathrm{op}}(q,r)=\phi(r,q).
\]
The imaginary part is unchanged on replacing the test by \((\phi+\phi^{\mathrm{op}})/2\). The support and the Cartesian derivative caps are preserved. All the triples in (5.6) have three distinct components. Thus the proof uses at most \(B_M\) throughout. At high frequencies \(B_{M'}\le A_{M'}\) still supplies the tempered majorant. In estimating the low portion do **not** increase the M in the exponent restriction of (5.12). This is why §5.8 split off the tail derivative count.

PROVED control · Dropping the imaginary part in favor of the real part on these symmetric tests gives the identically zero functional by the last formula, even in the Maxwell control.

ARGUED · The Ward identity uses the imaginary part. I find no uniform upper bound for it from positivity of the two-point measure or the particular signed integral supplied by the commutator. In particular replacing the imaginary part by the real part in this proof would leave (5.7) unsupported.

ARGUED · I would send the single projected logarithmic question. For example at the five derivatives already available in (5.3) it suffices to beat the logarithmic exponent 20. An estimate at fewer derivatives could reduce this cost further. Equations (5.3), (5.7) and the spectral comparisons are potential inputs for the check. The narrower statement would still be automatic in any gapped theory. I have no proof of a strict separation on actual Yang–Mills vacua.


## 5.11 Exact calculations and outstanding check

PROVED in the Lean kernel · See `ym4d-plan-2524/Window.lean`. The statements cover the margins and energy unit in the support argument, the normalization and interpolation powers, a nested interval step with \(u=2^n\), cutoff and tail arithmetic, the signs of the two signed permutations on the ordered coordinate blades, the rational comparison for the radius in §5.8, the interior shell and the joint-test derivative count. The signs encode a directed blade by the sign and the two ordered axis digits. These are finite calculations. The distribution theory, analytic estimates, representation theory and physical conclusions are written mathematics awaiting check 0.

Execution record · In `ym4d-plan-2524/` the final command was `zsh kernel.zsh 4`, invoking `ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0 ~/.elan/bin/lean -j1 -M 4000 Window.lean`. The local process check found no other visible Lean or Lake process. Free memory was 80 percent. See `check4.pre` and `check4.source`. The initial attempt to lower scheduling priority failed. Lean ran and its first proof of the interval inequality failed to normalize a product, so the recovery axiom in `check1.log` invalidates that run. The corrected proof rewrites the coefficient before integer arithmetic. The direct runs in `check2.log` and `check3.log` passed on their smaller files. Their axiom lines are the corresponding prefixes of the final report. All source snapshots and preflights are alongside the logs. No numerical job or base replay was performed.

Verbatim `#print axioms` output from `check4.log`

~~~text
'Window2524.tipClearance' depends on axioms: [propext, Classical.choice, Quot.sound]
'Window2524.causalBalls' depends on axioms: [propext, Classical.choice, Quot.sound]
'Window2524.halfWindow' depends on axioms: [propext, Classical.choice, Quot.sound]
'Window2524.curlScales' does not depend on any axioms
'Window2524.exponentLoss' depends on axioms: [propext, Quot.sound]
'Window2524.intervalStep' depends on axioms: [propext, Quot.sound]
'Window2524.cutoffMargin' depends on axioms: [propext, Classical.choice, Quot.sound]
'Window2524.tailChoice' depends on axioms: [propext, Classical.choice, Quot.sound]
'Window2524.derivativeBudget' depends on axioms: [propext, Quot.sound]
'Window2524.adjointAxes' does not depend on any axioms
'Window2524.swapAxes' does not depend on any axioms
'Window2524.logRadius' depends on axioms: [propext, Classical.choice, Quot.sound]
'Window2524.shellInterior' depends on axioms: [propext, Classical.choice, Quot.sound]
'Window2524.jointTests' does not depend on any axioms
'Window2524.radiusBudget' depends on axioms: [propext, Classical.choice, Quot.sound]
~~~

**Disposition of the start (ARGUED).** The available finite-word bound (5.3) gets the exact exterior energy radius. It still grows too fast relative to \(v^2\) at small positive signal. The causal charge estimate (5.7) works in the other direction. It tells us what a nonzero signal requires of the triple. Neither proves the upper bound in I. The first new physical step is a uniform gain for the imaginary projected distribution at the **same** exterior radius, including through arbitrarily small nonzero spectral tails, or a sufficient replacement with all its costs paid. D is independently unpaid. A gap on a matched theory would still leave the full identification and group obligations of §1.1.

RESULT: PROVED in writing subject to check 0 and the stated witness hypotheses — (5.3) with five derivatives, the two-point comparisons and the implication from projected I plus D to a full gap. Fifteen finite Lean checks passed. FAILED — the moment argument loses both scale and signal, and the charge identity does not give the missing upper estimate. FIRST UNPROVED — the same-radius gain in I on a physical witness. D and U remain open. No strict weakening on the Wilson class, endpoint change, checked path or mass gap is claimed.
