**Expert prompt · David Brydges (my reconstruction)**

> Start with a proof that has to tell the two phases apart. Put the actual four-dimensional gauge measure and a gapless control through the same argument. Find the first inequality that can distinguish them and prove it at the scales the continuum limit needs.
> A new sufficient criterion can hide the entire problem, a bare-coupling improvement can disappear in the limit, and simulation alone cannot certify the inequality. Read the failures as evidence. Fund the next calculation only if either outcome changes what we do.

**Owner input needed now — none.** No purchase, account, posting or change to the record.
**ARGUED · Question.** Keep the Clay goal. Change the unit of planning from the next criterion to the missing physical estimate that deserves sustained work. Which step can acquire information about the vacuum that would actually be false for a gapless control, and how will we know if we have got it?


# 2569 · Make the Wilson vacuum pay for repeated stress insertions

## 1. Decision

**ARGUED.** Spend the next allocation on one experiment in the selected vacuum, with two separately accountable questions. One asks how much of the radiation signal survives at long times. The other asks how much larger the response per insertion can become in an arbitrarily long row than in a single pair. Give each an author who can work across sessions. Keep the first question on the books even if the proposed way of using the second fails. Charge it to the old dip question. There is no ninth allowance to change the diagnostic and call the change progress.

**GUESSED on the actual law.** A row of equally spaced curls of momentum density eventually has very small growth per insertion in physical units. There is a useful reason to risk higher moments. With the same spacing, reflection across a plane *beside* the row can pay for arbitrary states at its ends. A quadratic rotation identity can then use two insertions at a time. The candidate theorem in §5 gives a universal exclusion threshold at **one spacing**. It does not need a fitted mass, control at every smaller mesh simultaneously in the length of the row, or an operator regularity postulate. The price is real. In a long product a rare sector can dominate even when the pair is tiny. If we cannot bound that cost, the pair alone has no such consumer here.

### Goal and choices

**CITED.** [Jaffe and Witten, §§3–4 and footnote 1](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6) specify the existence and positive gap problem, with the field and short-distance requirements in the surrounding discussion. I find no contradiction. **ARGUED.** Make the identification with Yang–Mills precise in the same vacuum as the gap. Use for each compact connected group with nonabelian simple Lie algebra, including its global form, a positive local covariant theory with forward spectrum, cyclic unique vacuum, the renormalized invariant local fields of pure Yang–Mills, their stress and short-distance products, and
\[
 0<\inf\operatorname{spec}(H|_{\Omega^\perp})<\infty .
\]
No pole at the bottom or rank-independent constant is needed. Keep the team's all-finite-order identification as a sufficient working standard. Clay does not spell out that particular order convention. A decoupled massive theory, or ultraviolet data in one phase and decay in another, would miss the point.

**CITED.** Paths beginning L/ refer to the staged lane, B/ to its library and N/ to _releases/OpenAI-YM-20261104/lean/YangMills (Lean extensions implicit). Library basenames below are relative to B. L/GOAL.md:10–24 replaces the old skeleton opening with cmtev-contract-r8.md:38–55,63–104. I verified the staged contract's pinned digest. See cmtev-skeleton-r1.md:89–108 for the distinct full, scalar, neutral, other-group and identification obligations. The live numerical reference is L/FINISH.md:73. The signed even-torus bare endpoint is still \(816009490/10^9\) at minimum period 26. The effective-action balls lack weak-side entry. The weak \(y_F>2^{2800}\) is existential. Nothing here moves an endpoint.

**ARGUED.** Use the defining SU(2) Wilson law first because its marks can be tracked back to a specified probability measure and its implementing stress has a checked full-space use. Keep the argument independent of rank where it is. A proof for this group would leave representation, global-form, other-group and any unpaid ultraviolet requirements. There is no inference from a subgroup or large rank to all groups. No base verification or replay now.

### Binding for the experiment

**CITED as premises.** Use one N/PerturbativeMatching:17–53 construction and MatchedRun, one strictly increasing period sequence and the refinement the run returns, its hierarchy, its own selected character and the associated Phases witness. See N/Existence:18–37, CorrelationHierarchy:24–49,117–152,177–197, VacuumReconstruction:35–149, Wightman:226–277 and StressTensor:57–91. For SU(2) use product Haar with weight proportional to
\(\exp[-\beta\sum_p(1-\operatorname{ReTr}U_p/2)]\) on the matched trajectory. Hold physical positions and the finite word fixed. Take mesh to zero at fixed period, then the refined period limit. For a train representation take station separation next and localize to the selected character before the final measurements. Take physical differences to derivatives at separated points. Only then increase word length, and only after that vary physical sizes in the test. See N/WilsonLattice:20–78, CutoffTrajectory:30–39, FiniteVolume:33–42, Phases:13–48. A common specified choice suffices. An existence assertion with a different choice for each estimate does not.

**DEFINITIONS.** Call the last axis 0. Write \(W=W_{23}=\partial_2 T_{03}-\partial_3 T_{02}\) for the Minkowski curl. Use its Euclidean letter \(D=i(\partial_2 T^E_{03}-\partial_3 T^E_{02})\). At separated points this means derivatives of the continued stress correlations, with both Wick factors included in a pair. Use the selected expectation throughout. Put
\[
 c(2t)=\langle D(-t,0)D(t,0)\rangle,\qquad
 y(t)=t^5\sqrt{c(2t)},\qquad t>0 .
\]
The single component suffices by rotations. In the notation of plan-2524-D-astra63.md:21–44, \(3c(s)=C(s)\) and \(y(t)^2=Y(2t)/(3\cdot 2^{10})\).

Let \(F_n(t,r)\) be the product of the \(2n\) letters \(D\) at \(x_1=r>0,\ x_2=x_3=0\), times \(\pm t,\pm3t,\ldots,\pm(2n-1)t\). Let \(\Theta_1\) be OS reflection at \(x_1=0\), with conjugation, acting on the Euclidean tensor and derivatives. It takes D to minus the mirrored D. Define
\[
 d_n(t,r)=\langle(\Theta_1 F_n)F_n\rangle,\qquad
 l(t,r)=t^5\liminf_{n\to\infty}d_n(t,r)^{1/(4n)},\qquad
 l(t)=\inf_{r>0} l(t,r).
\]
Two parallel rows, \(4n\) letters in total. Infinite growth is allowed. The infimum is **outside** the length limit. Replacing it by a separation tending to infinity at each fixed n could erase exactly the effect being sought. No raw product of coincident plaquettes and no absolute values inside the expectation.

**CHECKED inputs.** Row 2529, Claude Opus 5.5, plan-2524-D-astra63-check.md:54–85,458 covers the positive curl measure and the single-dip issue. Rows 2525 and 2542 cover the use of an actual hole. See next-plan-2524-astra63.md:398–453, its check:253–320, plan-2533-H-astra63.md:327–363 and its check:635. Under those implementation, cyclicity, locality, spectrum, boost and identification hypotheses, \(m_W/2\le m_{\rm phys}\le m_W\) for the nonzero summed curl measure. The lower bound uses rotations on **all** words. The short-distance nontriviality input is retained. I use no unreviewed extension from a checker's appendix.

### The two questions and the payoff

* **E, the physical priority.** Prove on that law \(\liminf_{t\to\infty}y(t)=0\). This is exactly the late dip of row 2528. A positive radiative floor, however small, fails it. A support extending all the way to zero with extremely small weight can pass it.
* **P, the independent price of repetition.** Prove on the same law, with some \(t_0>0,\ 0<K<\infty,\ 0<\alpha\le1\),
\[
                    l(t)\le K y(t)^\alpha\qquad(t\ge t_0).                \tag{P}
\]
A bound tending to zero with y, uniform on that tail, also pays. For a proof avoiding a rate it suffices to give a finite bound there and the uniform small-y implication there. A stronger direct win for either author is \(\inf_{t>0}l(t)=0\). Keep the latter as a finish, never as a substitute assignment for a stalled estimate.

**Proposed theorem · pending check 0.** Under the stated continuum laws there are universal constants \(\kappa,\eta>0\) such that
\[
          y(t)\le l(t),\qquad l(t)<\kappa
               \quad\Longrightarrow\quad m_{\rm phys}\ge\eta/t .          \tag{1}
\]
The first inequality holds without the smallness condition. Universal refers to the stated four-dimensional normalization. Thus E and P together suffice. Proof and limitations in §5. No numerical value of \(\kappa\) is being offered for a table of measurements. The infimum-zero finish avoids needing that number. **No assertion that E or P has been paid.** In particular the implication is worth zero by itself under rule 13(d). Even a genuine gap does not by definition give finite growth as the number of point insertions increases. P may impose extra regularity. This is a disadvantage relative to a two-point test.

**Additional finding from L, pending the same check.** §§5.10–5.11 argue that the exact additional demand of the pair E and P beyond a physical gap is finite exponential growth at one spacing and one transverse separation, called F below. Check that converse separately within 0. The dispatch does not depend on its success. The direct comparison (1) is the part P needs.

**ARGUED · why do both.** E and P constrain different data of the same experiment. A completely scale-invariant finite response can pass the amplification bound. E alone misses arbitrarily thin spectra. P asks for an upper bound on the *total* response in a precisely repeated geometry, so that even proving finiteness at a single physical spacing has a testable use in §5. It need not make any worst-case statement over pinned exteriors or over trial actions. The chief risk is the direction of all the easy inequalities. Reflection makes a pair a lower bound on growth. Suppression of individual terms gives no upper bound on the whole row. I would spend more effort on E than P. If only E lands it can also feed the checked conditional route with \(I_1\) of row 2529.


### The comparisons that decided the allocation

**CITED evidence, ranking ARGUED.** I compared paths by the next physical estimate, what a negative answer teaches, and the cost of getting back to the original vacuum. These are scheduling choices. The alternatives remain open at the indicated scopes.

| Alternative | Reason for the decision |
|---|---|
| Reopen the last three plans | In 2553 the unsummed costs remain. In 2558 a cap can absorb the response. In 2564 the available bounds on the whole ratio separate in the wrong directions. The small-instanton objection did not settle it. See plan-2553-A-astra63-check.md:547, plan-2558-I-astra63-check.md:404, plan-2558-J-astra63-check.md:1284, next-plan-2564-astra63-check.md:599, plan-2564-section-I-astra63-check.md:359, plan-2564-S-astra63-check.md:367. No repair of S, no renaming its norm. An actual bound on the retained response could reverse the choice. |
| Shell selection or a better crossover theorem | The December 22 scan, prior/arxiv-scan-2026-12-22-astra63.md:16–30,454–510, suggests choosing favorable tails. Even if verified it still needs enough favorable shells. In 2545 the displacement and slow and joint contributions still need bounds. See plan-2545-V-astra63-check.md:767, K check:481 and S check:650. A blocked Wilson law actually entering a checked strong class would jump the queue. Incrementing the bare constant would leave this handover unpaid. |
| Short-distance sign, attenuation and spectral inversion | In 2533 the short-time sign has additional imports and applies near zero. An arbitrarily faint radiation component can survive a finite history of steep decline. An extraordinarily thin spectrum can keep steepening without a hole. See plan-2533-J-astra63-check.md:600, plan-2533-M-astra63.md:317–336 and check:355, H check:635. E directly charges that first failure. The long row is intended to catch the second. |
| Return to 2524 or 2514 in full | The checked 2524 three-point estimate still loses powers as the band shrinks. Its partner D asked for control of earlier readings. E is the least costly physical target with two possible consumers here. See plan-2524-I-astra63.md:33–40,92, check:592 and D:170–220,335–365, check:458. On 2514 the lower-bound method needs Q, including polynomial point bounds on excited states and affiliation, absent from the reconstruction statement. See next-plan-2514-astra63-check.md:89–105 and plan-2514-repair-T-fable-check.md:212–223. I would buy a single exponential bound if it could be used without that assumption. |
| Pressure, deformations, large rank, classification of possible infrared limits | The checked pressure route carries substantial imports and a dynamical obligation at low temperature. See check-november-pressure-carbon.md:139–172,363–374 and plan-F-reopened-astra63.md:372–427 with check:444. I have no comparable controlled return from compactification or infinite rank to one finite-rank four-dimensional vacuum. The long attempt L/ym4d-fresh-attack-astra63/build.md:31273–31312,45067–45080,45163–45254,56180–56196 suggests using growth in word length. It is an idea source here. No result in that unchecked construction is an input. Likewise opus56-approaches.md:59–71 and the outside thread at 64866cb137, research/mass-gap/ym4d-20261215/README.md:1–15. Leave the latter independent under row 2488. |

**ARGUED.** The habit I would change is closing a research job whenever a new implication is written down. The scarce item is sustained work on its first unpaid sign or upper bound. Conversely, mere persistence has already been proposed (L/committee-Y/opus/report.md:239–275 and rows 2485–86). Keep exactly the same observable and the same residual between sessions. Hold the author accountable for both sides of a cancellation. A number of hours or number of pages earns no renewal.

**ARGUED · concrete source for E.** A change in the scale of the two normalized marks probes the *interacting* dilation response of the shear. On a differentiable family of finite Wilson integrals this includes the signed connected response of the pair to the action and the change of each mark, including its counterterms. The scalar trace autocorrelation in 2514, the ultraviolet coefficient in 2533 and the two prediction gains in 2528 each leave this joint response unpaid. There is no supplied sign theorem, no assumed continuous interpolation of the calendar, and no license to identify an integrated trace with a scale derivative after taking limits. The challenge is to control the accumulated physical change, including any recovery between drops. This is why I would allow the remaining attempt on E. The author is free to find a different source. The measured upper bound in P has a separate source of information, the joint distribution of repeated marks over arbitrarily many intervals. No claim about novelty is needed.

### Queue, with the model for every slot

1. **L, here only.** Mathematical attempt by the present planning author in §5, for the gpt-6.3-astra maximum-effort Mini slot. Try to prove (1), including the actual lower bound on every gapless phase. This is worthwhile now because the tempting interchange of row length with separation and the use of a point field on arbitrary states could both be fatal. Do not resend L.
2. **0, first external dispatch.** Claude Opus 5.6, maximum effort. One check of this decision and L, including every rule used adversely. It decides which statements may be consumed. A numerical check of a model alone would miss the main dangers.
3. **E, then C(E).** gpt-6.3-astra, maximum effort on the Mini, with a persistent working file. Claude Opus 5.6, maximum effort, once on the completed return. Give the scarce author capacity to actual suppression first. If (1) fails there is still the checked row 2529 use with the independent open hypothesis \(I_1\). Do not commission another I by default.
4. **P, then C(P).** Same respective models and efforts, in a new author context. Release in the next wave after C(E) if 0 cleared (1), the physical branch remains live and no decision trigger intervenes. Even a checked open E gets this **one** different experiment if E has not been refuted and 0 has confirmed P is distinct. P can finish directly, and a finite bound pays for an actual operator estimate. No follow-on inequality just to create a second P. If E has fixed a particular witness, use that one. Otherwise seek a bound uniform in the choice in the sense of being true separately for each, with constants allowed to depend on it.
5. **At most one R, then C(R), conditional.** Claude Opus 5.6 maximum on the Mini for the changed obligation, gpt-6.3-astra maximum on the Mini for its check. Use a fresh context for each. A checker who discovered a replacement proof is its author. A substantive new proof in a check gets the separate N check below if it would change dispatch, never automatic adoption. Any such check of an Opus result is by gpt-6.3-astra maximum on the Mini, and conversely by Opus 5.6 maximum for an Astra result. No third reading of a confirmation.

**ARGUED · resources.** Reserve roughly half the available author headroom for E, a third for P and the remainder for interruptions, any Astra check and one eligible repair. These are priorities on remaining capacity after ongoing commitments, not forecasts from the reported 54 percent. Keep only one new proof job active. No race between duplicates. No numerical search allocation. One heavy numerical job and one Lean job globally at most, with the stated preflights. A reset on December 26 permits resuming a live argument, never revives a spent line. Do not displace the existing independent run. The checkers need the actual sources of the paper arguments and the exact Lean inputs and logs.

## 2. Literal texts

The lead supplies just the stated common frame, process appendix and logistics. PLAN is this file, N the November source directory of §1, B the lane library, INPUT and BRIEF the assigned return and its actual brief. Include the check of PLAN, the prior verdicts needed at their cited scope and the shared witness description with later jobs. Stage only checked results for use. No body needs handwritten mathematical additions.

### L · included for reproducibility, already assigned here

~~~text
G1' · The missing step is from growth of repeated separated stress insertions at ONE physical spacing to absence of arbitrarily soft states. Radiation must force a positive lower bound. A rare sector must be allowed to dominate long words. A hidden sector must be charged through full implementation.
G2 · No trace bound, resampling estimate, low-block count, or assumption of a point operator bound on excited states.
G3 · No fixed numerical physical side.

Prove or refute (1) of PLAN on the stated selected phase, including the universal quantifiers and the direction of each inequality. We want a test of how the actual signal can grow with the length of a row, with a finite physical consequence. Do not assume Q, a mass shell, a rate of clustering or high-order uniformity from fixed-order reconstruction. Check an exactly radiative reading and a rare large response before trusting the test. If an implication fails, locate its first false or unpaid step. Do not replace it by another conditional wrapper.
~~~

### 0 · check of 2569

~~~text
Give the one top-effort non-author check of PLAN, including §5. Read the actual primary sources and derive your verdict independently. Do not verify or replay the base construction. The operational question is exactly which jobs can be sent, on what hypotheses.

Check (1) line by line. Test the signs and rotation of the mixed stress, positivity and density at a single character, every order of limits, the bound on both ends of the long row, the root exponent and liminf, and whether growth controls all the required vectors. Check continuation back to compact energy transfers and the point-form interpretation including product insertion, locality, the charge on derivatives, treatment of the large intermediate spectrum including nearly null transfers, the shrinking bands, iteration and the passage to the whole physical space. Look for hidden polynomial energy bounds, an unproved uniformity in word length, or a constant depending on the witness or spacing. Test free radiation, an invisible translating sector, very thin soft weight and rare high moments. Re-derive the decisive estimate via a second argument, implementation or data path where possible. Identify precisely what any Lean code checks. Redo exact computations in the kernel under the appendix.

In this same check give a distinct verdict on (17)–(23). Check the complex deformation for the error-function multiplier, its uniform dependence on exterior energy, the causal cutoff, the spacelike product and the simultaneous Euclidean pair, and both directions of the claimed equivalence. Identify what remains usable if only this part fails. Do not presume that a finite rate follows from fixed-order bounds.

Check the choice and count of E, P and any repair against the actual returns, the owner instructions, FINISH 12–14, rows 2337, 2340, 2491, 2529 and 2564–68, and the applicable registry. Test G1', G2, G3 and the scope of every adverse use. A schedule is a judgment. State which mathematical premises of it hold. Include a HOLD, FAIL or OPEN register with source lines, first failed or unpaid steps, exact consequences for dispatch and the smallest corrected wording when needed. Identify any proved new input and any demonstrated strict weakening with its witness class. Isolate your own new arguments. No further check of an old confirmation or credit verdict.
~~~

### E · pay for loss of radiation

~~~text
G1' · The missing physical source is the signed scale response of TWO separated, Ward-normalized curl insertions to the interacting pure-gauge law, including the response of the measurements themselves. A persistent Maxwell component of any fixed strength must defeat the desired loss. The same is true of a radiative weak U(1) control. A mixture cannot stand for a selected character. A hidden translating sector defeats incomplete stress implementation.
G2 · Charge this as the remaining late-dip attempt of row 2528. No trace, low block, generic covariance or algorithmic gap test. No renewal of the three-point or attenuation windows.
G3 · All physical sizes free. The scale must be on the matched trajectory.

Prove or refute liminf as t tends to infinity of y(t) = 0 in §1 of PLAN. This is the E of B/plan-2524-D-astra63.md:33–44, with an inessential fixed normalization. The question is whether radiation of arbitrarily small fixed strength can survive forever in the actual selected pure four-dimensional Yang–Mills vacuum. The single short-distance sign and the checked two-power deficit at :335–365 leave precisely this open. Obtain a result on the total signal. A proof of a full physical gap on the same witness also answers this job.

Take one defining SU(2) November MatchedRun with its own refinement, selected character, stress and continuum identification as in PLAN §1. Give the exact quantifier or construction of the choice and retain it. Use the actual running Wilson law or prove the estimate from its genuine established consequences. The construction statements are premises. No base verification or replay. The three spatial curls have the same two-point reading. The positive pair c(2t) uses i times the Euclidean curl at both points. The required number is t^5 sqrt(c(2t)). Keep character selection before changing the final physical time. There is no prescribed rate or starting time.

Choose the method. First challenge it with a positive scale-invariant spin-two density of arbitrarily small fixed amplitude added to an otherwise rapidly dying spectrum. State which fact about the actual theory would have to exclude that case. Do not reject a Wilson claim on spectral data alone. A smaller result must bound a previously unpaid part of the TOTAL long-distance reading with a proved size after all error terms, or demonstrably weaken the needed input on the same class. Report the best bound including its remaining deficit, the first missing sign or inequality, and what happens under the control.

This is one sustained author job under PLAN §3. Preserve one checkpoint through sessions. A criterion, a small component with no lower bound on its share, and a finite history of favorable signs do not finish it. Stop on proof, precise refutation, or the exhaustion rule. Return one integrated result for one check. Do not work on P as a substitute.
~~~

### P · the price of repetition

~~~text
G1' · Missing handover from one positive selected pair to the growth per insertion in two parallel rows of separated curls at that spacing. A rare large response can defeat uniformity in length. Maxwell and radiative U(1) may pass this comparison and must then fail E. Mixing characters can change the root. A spectator requires the full implementing stress.
G2 · This is a higher moment bound on one specified family of measured words. No general contraction of a transition operator, overlap work ratio, low-block count or pressure of an unmarked trace.
G3 · The physical spacing and transverse separation are both free.

Prove or refute (P) of PLAN §1 on the actual matched Wilson law. Use the same witness as any checked E result in the packet. Otherwise prefer each defining SU(2) matched choice with constants depending on it, or identify one admissible choice for both questions. Take its selected character, its own implementing stress and the ordered limits in §1. No base verification or replay.

For t,r positive put a row of D = i (partial_2 T^E_03 - partial_3 T^E_02) at x_1=r, x_2=x_3=0 and times ±t, ±3t, ..., ±(2n-1)t. Multiply by its conjugate spatial reflection across x_1=0. Let d_n(t,r) be the selected expectation of that whole product. Put l(t) = inf over fixed r>0 of t^5 liminf as n goes to infinity of d_n(t,r)^(1/(4n)). Take the physical limits for each finite separated word before n. Put y(t) = t^5 times the square root of the selected pair at ±t on a single row. We want l(t) <= K y(t)^alpha for all sufficiently large t with some finite K and some 0 < alpha <= 1. Any uniform finite upper bound there that tends to zero with y suffices. A direct proof that inf l(t) = 0 also finishes. We need an upper bound including every sector that survives the length limit. No hypothesis of small pairs, termwise factorization, or bounded point fields is supplied.

Check your proposal first against a fixed rare large amplitude in a positive moment problem, and against free radiation. A merely formal moment problem has only that scope. Method free. If the full comparison resists, a first real payment would be finite exponential growth of the entire specified array at one physical t,r, uniformly in length in the sense needed in PLAN. State what still separates the proved per-insertion bound from the desired one. A bound for each fixed n with uncontrolled constants is not that payment. Continue the same author job under PLAN §3, stop on proof, scoped refutation or exhaustion, and submit a single integrated result for one check.
~~~


### Continue · only within the same unfinished author job

~~~text
Resume the unfinished job identified by BRIEF and the single working file and checkpoint accompanying it. Its original question, witness and kill rule stay in force. Read the actual proof in progress and check the current sources at the point of use. This is continuation by the same author, with no reliance on another unchecked return. State the best surviving total bound and resolve the specific open alternative recorded at the checkpoint. You choose how. Do not repeat a passed check or start a new sufficient condition. Update that same file and checkpoint. Under PLAN §3 finish with one integrated return or record the concrete outstanding work and the reason to continue. Log any failures. No edits to the team record.
~~~

### C · one check of the assigned E, P or R

~~~text
Give the single top-effort non-author check of INPUT against BRIEF and the cleared scope of PLAN. Include all legs of the integrated author result, including negative results and any control used to stop work. Read the primary statements. Do not verify or replay the base construction. Derive the load-bearing estimates independently and identify the different calculation or data path. Check each proof line, every advertised error and any finite calculation in the required Lean kernel. Report the exact scope of the kernel work.

For each claim give HOLD, FAIL or OPEN, the source lines, assumptions, first failure or unpaid step and its consequence. Verify the actual family, phase, signs, normalization, limit order, scale range and compatibility with any other paid input. For E test an arbitrarily small fixed radiation floor, and distinguish a gain on the total at large scales from a short-distance gain. For P check each quantifier, arbitrarily long rows, rare contributions, dependence of prefactors and the passage to the infimum. For R check the exact corrected obligation and all downstream uses. Do not import an unchecked appendix.

State whether a new input is proved or a strictly weaker sufficient input has been separated on the same class. Quantify the change in the complete bound and the unpaid part. Pin every adverse test to its evidence and scope. Distinguish a false statement, a broken proof, a spent method and a resource stop. Specify any single repair justified by the evidence and the surviving estimate it would use. Say what dispatch this permits under PLAN §3. Isolate any new arguments of your own. No credit or novelty verdicts.
~~~

### R · conditional, only for the one designated correction

~~~text
G1' · The exact objective is the single changed obligation quoted in the accompanying check's repair finding for BRIEF. Keep its physical measurement and controls. The failure exhibited there must be resolved on its actual class.
G2 · No replacement by the same unpaid estimate, a new wrapper, trace, low-block or resampling test.
G3 · Retain the free physical scales and the same witness.

Prove or refute the corrected step and finish its stated use in the original inequality. The changed obligation, the surviving estimate and the falsifying case are those in the sole designated repair finding staged with this job. Test that case first. Keep every unrelated hypothesis and all limits of BRIEF. Choose the method. If the corrected step cannot be isolated from the finding, report that immediately. An unchecked idea is not a premise. No base work. Stop after this correction succeeds, is refuted, or fails with its exact residual. No second repair. Submit the proof, controls, effect on the complete original bound and first unpaid step for one check.
~~~

### N · only a new result authored inside a check

~~~text
Give the one top-effort non-author check of the separately marked new mathematical result in INPUT that would change dispatch under PLAN §3. It has not been checked. Establish its exact scope from the primary hypotheses and rederive the decisive part independently. Test its counterexamples or controls at the actual quantifiers, verify any exact finite computation under the kernel rule, and say whether it changes a previous adverse use. Return HOLD, FAIL or OPEN with precise source lines, first unsupported step, the effect on the pending job and the safe statement. Do not recheck a confirmation, verify the base, add a research assignment or give credit verdicts.
~~~

## 3. Rule after returns

**ARGUED · proposed operating rules, subject to 0.**

1. Use L/FINISH.md:69–71,2426,2431,2599 (rows 2337, 2340, 2491), cmteq-owner-decisions-neon.md:65–69 and the current owner's instructions. One other model at maximum effort before use. No relying on news from an unfinished job. Log a verdict against the exact source, revision, witness, evidence, discriminator and the range of every adverse use. If a test is overturned, reopen and redo affected rejections in registry order before spending new work of that kind. The inventory itself may be incomplete (test-registry.md:67–77, gap-obstruction-inventory.md:125–139). A negative comparator outside the class limits only the inference it actually tests.
2. Check 0 first. If E's consumer through (1) fails, keep E only if 0 confirms the row 2529 consumer, eligibility and remaining debit. Hold P if its use fails. If only the double-row lemma fails, no silent substitution of a postulated operator estimate. If 0 finds an exhausted debit, adverse conflict or missing genuine source, hold the affected job for decision. E is round two of the late-dip work at most (FINISH:2637), even though the 2528 principal target was stronger. Count L as one row on repeated insertions and P as its second and last ordinary row. P is the attempt to bound their growth from above on the actual law. A continuum lemma does not reset the named-coupling count. The three-point effort already spent does not earn another round by changing its name. One current-model exploratory dispatch per wave. A later job may use only a checked and compatible return.
3. **One author across sessions.** Work until a proof, a refutation, or exhaustion, with no half-hour cutoff. One scratch history, one current checkpoint, one evolving answer and one result. At a session boundary save the current theorem, previous best bound, present best bound including *all* losses, the hardest surviving case, failed approaches and the next decisive calculation with opposite possible outcomes. Resume an interrupted live calculation. Allow an initial serious attempt and a distinct attack on the same residual if the first stalls. A restart is justified by a new concrete way to decide that residual, or an improved bound needing exploitation. Two completed attacks on it without any paid change end the job. Two empty reductions end it sooner if applicable. Changing coordinates, norms or the stopping time of a failed argument does not reset these counts. Do not keep a finished lemma unchecked while another job builds on it. If it is to be handed off, close and check the result first.
4. **Progress.** Record separately a new proved input and its effect on the crux. E must lower the certified total on the actual vacuum at arbitrarily large physical scales, or control a provably nonvanishing share with all other losses stated. For orientation the old result is \(y(t)=o(t)\), still a whole power short in the square root. Even \(O(1)\) would leave a radiative floor. P needs an upper bound after taking the length root. Finite growth at one spacing would pay for an actual heat-damped insertion, with its constants, but would leave smallness open. Show the actual change in each bound. A control, a formal coefficient, a fixed-n estimate with no growth information, a proof under a new dynamical premise or a mere equivalent criterion earns no crux progress. Strict weakening needs sufficiency, the old-to-new implication and a verified failure of the converse with every retained hypothesis and added debt on the same intended class (r8:48–54).
5. **Branches.** C follows every completed job even if open. On E success keep exactly its witness for P. A refutation specific to a choice changes only that choice. Do not run P on an excluded witness. If no already specified live choice remains, decide again. A refuted E for the entire intended witness set requires a fresh decision at once. On an open E use the P slot as specified in §1, without assuming E. If just P lands, preserve its exact hypothesis for a future actual E result. If the inputs land on incompatible witnesses, there is no path. A direct win stops unused jobs for a fresh decision. No second packet of rephrasings on exhaustion.
6. **Stops.** K1 ends the refuted assertion at the proven scope. K2 marks a defective step, K3 a failed method at its actual scope, K4 a budget stop. Carry forward all old debits and the two-unsuccessful-round ceiling across packets. A K2 or K3, including the last failure at K4, is repair-eligible under rule 13. Use at most one R/C pair in this allocation when the check states one precise changed obligation with a surviving estimate. Give priority to a failure that blocks (1), then E, then P. The lead stages that finding verbatim. A K1, simple openness or an unspecified different method earns no repair. Failed repair closes that approach. If a check contains a new decisive result, isolate it and use N once before reliance. If this would generate another research branch, decide again.
7. **New decision.** Stop for a checked path, a scope-changing refutation, a changed adverse test, a blocking failure with no live authorized branch, a competing concrete physical estimate, a new top-model crux result, an owner change, or exhaustion after the checks. A resource stop with a live interrupted calculation is a checkpoint. Exhaustion is a scheduling result. Success requires an import ledger including nontriviality, same-phase identification, other groups and outstanding ultraviolet issues before any decision about base work. This packet authorizes none.

## 4. Owner and handoff

**ARGUED.** No owner action is needed. The next outgoing text is 0. The committee decision above is complete without presuming the outcome of the attempt below. Nothing sent, scheduled, purchased, committed, pushed, posted or changed in the record.


---

## 5. First run L · started here, separate from the decision

**Status.** PROVED below means a written proof by the planning author under the stated premises, pending its single non-author check. I am testing (1) without assuming E or P. In particular I want to know if the order of quantifiers in P really avoids a hypothesis on point fields.

### 5.1 Tests before drawing the inference

**ARGUED · preset failures.** The proof must allow a radiative vacuum to force positive growth at every spacing. It must not bound long words from above by small fixed moments alone. It must not turn a gap for one factor into a gap for a decoupled translating spectator.

* **CITED and PROVED at control scope.** The checked positive stress formula in plan-2524-D-astra63.md:21–28, check:54–71 has measure \(|k|^4s\,d\rho_2(s)d^3k/(2\sqrt{s+|k|^2})\). A positive constant density in s gives \(C(u)=C(1)u^{-10}\) by rescaling, with finite positive \(C(1)\). Hence \(y\) is a positive constant. The same lower obstruction holds with any persistent fixed fraction of this radiation. Maxwell realizes the radiative scaling (next-plan-2524-astra63-check.md:408–409). A statement about weak U(1) here is conditional on such radiation.
* **PROVED · moment control.** For a scalar taking value M with probability p and zero otherwise, the pair's square root is \(M\sqrt p\) and the \(4n\)-th root of its \(4n\)-th moment tends to M. Take p small even at fixed M. More generally \(p=e^{-M}\) hides growth from any fixed finite list as M increases. This commutative moment example says nothing against Wilson. It forbids an inference using only low orders and positivity. An arbitrarily light component in a mixture can have the same effect on roots.
* **PROVED · domain of the conclusion.** In a tensor product a stress acting only on the first factor commutes with every second-factor word. It cannot implement rotations of a word transforming nontrivially on that factor. In particular a visible-sector bound cannot invoke the full-space comparison in that example. A change of spacetime dimension would change both the moment power and the normalization. A thin slab does not supply the required boosts.

### 5.2 The proposition and why an exponential estimate may suffice

**PROVED below, conditional on the stated laws.** For every t,r in §1, \(d_n\ge0\). There is a bounded symmetric insertion \(A_t\) whenever \(l(t)<\infty\), on the closed space generated by all stress words in this phase, with
\[
 t^5\|A_t\|\le l(t),\qquad \|A_t\Omega\|^2=c(2t).                  \tag{2}
\]
It represents \(e^{-tH}W(0)e^{-tH}\) in a sense proved below. We only need the stress-word space for (2) and the nonlinear estimate. Denote that space by \(\mathcal K\), its joint energy-momentum projections by \(P(\cdot)\) and its energy projection through b by \(P_b\). It includes the vacuum and reduces translations and Lorentz transformations by covariance. The conclusion about the whole space will come from a **vacuum spectral hole**. No assumption that \(\mathcal K\) is the whole space is made.

More precisely there are absolute \(s_*,a_*>0\) such that, even using just the insertion norm,
\[
 t^5\|A_t\|<s_* \quad\Longrightarrow\quad
       P_{a_*/(2t)} W_{ij}(0) P_{a_*/(2t)}=0
       \quad\text{on }\mathcal K\text{ for all }i,j .               \tag{3}
\]
Here and throughout, point values between bands denote bounded forms defined by restriction of distributions. No point field on a general vector is postulated. Thus one can take \(\kappa=s_*,\,\eta=a_*/4\) in (1). In particular if the phase is gapless, for **every** fixed \(t,r>0\)
\[
          \liminf_n d_n(t,r)^{1/(4n)}\ge s_* t^{-5}.               \tag{4}
\]
The inequality includes infinite growth. It is a statement about repeated separated measurements in the same limiting vacuum, independent of any uniformity in order of the assumed reconstruction.

**CITED method sources.** The repeated-insertion idea occurs in L/ym4d-fresh-attack-astra63/build.md:31273–31312 in another setting. The checked rotation iteration in next-plan-2514-astra63.md:348–374, check:89–105 uses polynomial energy bounds. I do not import them. The curved cutoff and its Fourier estimate in plan-2524-D-astra63.md:84–132, checked by Opus 5.5 at :90–108 of its check, are decisive. An ordinary compact time cutoff cannot simply absorb an exponential loss. The step here is to control each of the two **operator blocks** in a high intermediate cell in one suitable Lorentz frame and to leave low cells unboosted. The proof uses neither I nor an estimate on a vacuum triple.

### 5.3 Separated words on the stress subspace

**PROVED.** I give some distribution details since a replacement of a form by an unsmeared Hilbert-space operator here could invalidate (2). Use \(U(x)=\exp(iP x)\) with the translation pairing of the source. Take all components of the Hermitian Minkowski stress. Their pure imaginary-time letters are the corresponding Euclidean components multiplied by the Wick factors of N/VacuumReconstruction:35–40. Derivatives are by translation, or equivalently N/StressTensor:59–65 for separated insertions. The single mixed component carries \(i\). In a word acting on the vacuum from the left write the times in increasing order
\[
       0<\tau_1<\cdots<\tau_k .
\]
Write \(|X\rangle\) for that word at real spatial points and imaginary times \(i\tau_j\). The following construction gives meaning to this notation.

1. Real stress words on \(\Omega\) smeared by joint Schwartz tests are Hilbert vectors. On products of tests this is the field definition. Their norm square and mixed inner products are the tempered vacuum surfaces with the left word reversed and adjointed. Finite sums of products are dense in joint Schwartz space, for example by the rapidly decreasing Hermite expansion. Continuity of the joint distributions on the doubled tests gives the extension. Concatenation by further tests is legitimate in such matrix elements by the same joint continuity. A null word remains null when acted on by a smeared letter, by adjunction against the dense real words. One can equivalently do all calculations on product tests and take these limits.
2. Write \(p_i\) for the momentum of each translation wave \(e^{ip_i x_i}\) and \(q_j=\sum_{i=j}^k p_i\) for suffix momenta. Each suffix is forward. Translating it inserts the unitary group between two words, so smearing the translation gives its spectral multiplier. This proves support by tensor-test density and applies also to the full word's total momentum. The same argument in a vacuum correlation uses total momentum zero. In particular the full word has spectral support in the range of its total momentum on a compact frequency test. Smearing translated words by an approximate identity in frequency or taking compact frequency cutoffs tending to one is valid by the joint continuity just proved.
3. The multiplier for ordered imaginary times is
\[
      \exp\left(-\sum_j(\tau_j-\tau_{j-1})q_j^0\right),
                    \qquad \tau_0=0 .                              \tag{5}
\]
On the joint support this damps all suffix variables. It can be made Schwartz by a smooth cutoff equal to one in a neighborhood of the forward cones, supported, for each q, where \(q^0\ge-2,\ |\mathbf q|\le q^0+3\), with polynomially bounded derivatives. One may smooth a slightly enlarged cone by a compact mollifier. Fixed real positions and any finite derivatives preserve this. Thus \(|X\rangle\) is a Hilbert vector. Different extensions outside the support agree. Its inner products are the separated Euclidean words with conjugate time reflection on the left. Indeed the ordered tube is exactly the exponential shift of its boundary on compact frequency tests. Differentiate along the height ray using the Cauchy–Riemann equations and cancel the multiplier by its inverse on that compact set. Pass to height zero by distributional boundary convergence, with equicontinuity on Schwartz space for the convergent family. This proves equality on compact frequency tests. On a strictly ordered slice, forward support and (5) on the relative variables give a smooth inverse transform. Uniqueness of distributions and continuity identify the values everywhere. This argument also works when the full vacuum word has a common height shift, since total momentum is zero. See N/VacuumReconstruction:92–149 and the checked compact-frequency argument in next-plan-2524-astra63.md:274–282. Time reflection on Euclidean stresses conjugates coefficients and reverses the sign on mixed components, directly by the Wick factors and adjoint. Thus D is self-adjoint for this reflection.
4. Translations of the whole word up by u act by \(e^{-uH}\) for \(u\ge0\), by the multiplier at the first suffix. The span of the \(|X\rangle\) is dense in \(\mathcal K\) even with all points in any prescribed open spatial half-space. In fact a continuous linear functional annihilating these vectors annihilates them for arbitrary spatial points at those times. The damping in (5) permits a complex neighborhood of every real spatial position by \(|\mathbf q|\le q^0\), so real analyticity gives this continuation. At each set of spatial points vary the complex times. Holomorphic dependence in the strictly ordered positive imaginary tube follows by the same damping on compact subsets. Vanishing on an open set of pure imaginary times gives vanishing throughout by uniqueness in each variable. Taking the boundary after real Schwartz smearing recovers the real words. For this last assertion the multipliers with shrinking heights on Schwartz tests converge on the support with all derivatives in the Schwartz seminorms after the fixed cone cutoff, by splitting off a large compact set and using the rapid decrease outside. This proves density.
5. Reflection positivity for time follows from the inner product above. Equal-time ties within either open half at distinct spatial points are harmless by approximating with distinct times and using smoothness of the separated correlations, N/CorrelationHierarchy:125–134. Reflection positivity for coordinate 1 on these stress words follows by rotating it to time, using the actual Euclidean tensor law of N/StressTensor:67–82, N/Existence:35. Conjugating the tensor reflection gives precisely the spatial tensor reflection including the derivatives by the chain rule. In particular \(\Theta_1 D=-D\) at the mirror since neither derivative nor tensor index is 1. Translation invariance follows from total momentum zero and continuation, with ties by continuity. These arguments use the selected moments themselves. No assumption about spontaneous breaking of a lattice mirror is involved.

### 5.4 Removing both end words at a cost independent of length

**PROVED.** At position \((r,0,0)\) define the formal operation A on positive-time Euclidean words by shifting the word up by \(2t\) and prefixing D at time t. It is symmetric by moving the time mirror in the separated correlation. Specifically reflection of an insertion at t gives one at \(-t\), and translating the configuration by \(2t\) exchanges the two expressions for the inner product. It descends through null vectors by this symmetry against the dense span, preserves the span and all its powers are defined there. Its vacuum norm squared is \(c(2t)\).

Take first a single end word X with all its spatial points strictly in \(x_1<0\). In \(\|A^n X\|^2\) the middle row is precisely \(F_n\). Write \(X_n\) for X translated up by \(2nt\). The remaining two end words form \(G_n=(\Theta_0 X_n)X_n\). Spatial reflection Cauchy–Schwarz gives
\[
        \|A^n X\|^4\le d_n(t,r)
          \,\langle(\Theta_1 G_n)G_n\rangle .
\]
The last expectation is a time norm square. The positive half is \((\Theta_1 X_n)X_n\), the translate by \(2nt\) of \((\Theta_1 X)X\). Its norm is bounded by the norm of that fixed word, since \(e^{-2ntH}\) is contractive. For equal-time ties the norm and the inequality pass by the separated approximation in §5.3. All points mirrored in space stay distinct. Thus for any fixed finite linear combination v of those end words
\[
                     \|A^n v\|\le C_v d_n(t,r)^{1/4}                 \tag{6}
\]
by the triangle inequality. The end-word cost may be arbitrarily large. It is independent of n at fixed r. The empty word is allowed.

For a symmetric operation on an invariant span the numbers \(m_j=\|A^j v\|\) obey \(m_j^2\le m_{j-1}m_{j+1}\) by adjunction and Schwarz. Thus \(m_1\le m_0^{1-1/n}m_n^{1/n}\) for \(n>1\), with zeros handled by backward propagation. Take the liminf in (6). This bounds A on the dense negative-half span by \(t^{-5}l(t,r)\) when finite. Its bounded extension agrees with A on **all** the original words by testing symmetry against the dense subspan. Translating the position to zero gives the same norm independent of r. Taking the infimum now proves (2) and \(y\le l\), including the trivial inequality if l is infinite. The spatial translates and rotated curls have the same bound.

**PROVED · further lower tests.** An immediate consequence with empty ends is \(d_n(t,r)\ge c(2t)^{2n}\). Also \(d_n^{1/(4n)}\) is nondecreasing in n. For the latter make a single positive-time letter of the pair \((\Theta_1D)D\) at opposite spatial positions. It is time self-adjoint. The same symmetric prefix operation using that pair gives \(d_n\) as the squared norm of its nth power on the vacuum by time reflection. One can use formal Gram forms on the span of these pair words, with ties handled as above. The log-convexity just proved and unit initial norm give the assertion. In particular the liminf is a supremum. A large enough finite moment therefore certifies a **lower** bound at its fixed t,r. A small one gives no upper certificate. This distinguishes the physical question from fitting a few moments.


### 5.5 What is bounded on a band and how to multiply two insertions

**PROVED.** Suppose \(A_t\) is bounded as proved in §5.4. First take real word vectors v,u with smooth compact **joint frequency** tests. Write \(W_I\) for any spatial curl and \(A_{t,I}\) for its corresponding translate and rotate at zero. Between these words the insertion of \(W_I\) as a distribution of its position has compact Fourier support. Indeed momentum transfer is the difference of the total momenta of the two words. It therefore has a smooth value at zero. The precise relation is
\[
      \langle u,W_I(0)v\rangle
          =\langle e^{tH}u,A_{t,I} e^{tH}v\rangle .                 \tag{7}
\]
To see this first compute \(\langle X,A_{t,I}Y\rangle\) between ordered positive Euclidean words. By the definition of the prefix operation and a common translation, the middle letter is at zero and the two ends are each moved a distance t away from it. On their total momenta this is multiplication on each end by \(e^{-tE}\). This equality extends to the ordered complex times of the two end words, with conjugation of the bra coordinates. Both sides are analytic separately there by (5) for vectors and by the ordered tube for the scalar word. The intermediate gaps next to the fixed letter are at least t. Continue from the pure imaginary times one variable at a time. Smear at real end coordinates by the compact-frequency tests and let the extra heights in each end word decrease to zero. On the vector side this is Hilbert convergence as in §5.3. On the scalar side all individual end frequencies are now cut off and the middle frequency is fixed by total momentum. Endpoint damping by \(e^{-tE}\) remains. This proves the identity with the two damped words around \(W_I(0)\). Multiply the tests on the two total momenta by \(e^{tE}\) on their compact supports to get (7). The single-letter and empty ends obey the same calculation.

The band forms consequently agree under compression, are Hermitian, and satisfy
\[
          \|P_b W_I(0)P_b\|\le e^{2tb}\|A_t\| .                   \tag{8}
\]
For precision, (7) defines the extension on every bounded band since \(e^{tH}P_b\) is bounded. Compact-transfer word vectors with total energies below \(b+\epsilon\) approximate every vector through b. Apply a smooth compact joint energy-momentum cutoff one on the given band in the cone, supported below \(b+\epsilon\), to dense vectors. The same approximation works with support in arbitrarily small enlargements of bounded momentum sets. Thus the extensions transform by translations, rotations and boosts as the stress derivatives on compact transfers, using a common larger bounded band for the approximation. For boosted components this assertion means the transformed **linear combination** compared on the transformed bands. The individual components needed to expand it will be addressed in §5.7. For real x the blocks at x are unitary translates of the blocks at zero.

Here are details of the two-letter use of (7). With compact-frequency external words, use the relative variable z of the two inserted positions and their common center w. The Fourier variable dual to w is bounded by the exterior supports. Evaluation at \(w=0\) after a Schwartz smear in z is therefore legitimate. For the ordering \(W_I(z)W_J(0)\), spectral resolution between the letters gives phases \(e^{i(p-q)z}\), where p is on the bra and q runs over the intermediate spectrum. For \(W_J(0)W_I(z)\) the phases are \(e^{i(q-p')z}\), with \(p'\) on the ket. These statements mean support and multiplier identities, with no scalar measure on pairs of spectral variables assumed.

For a z-test with compact Fourier support the intermediate momenta are bounded. One can insert compact smooth multipliers equal to one on the transfers of **both** letters allowed by those supports. To justify this, translate the suffix starting at the second letter to expose q, and the whole suffix starting at the first letter to expose the exterior total. The spectral multipliers for those translations follow as in §5.3. The difference of the two variables is the first transfer. Conservation fixes the remaining transfer. On these compact sets each point insertion can thus be realized by an ordinary smeared letter whose Fourier test equals one on a neighborhood of the required transfers. The smeared vectors have bounded total momentum. Their inner product with an intermediate spectral projection is the product of the corresponding blocks by (7), adjunction and the density just stated. Smooth cutoffs of intermediate bands can be replaced by Borel projections inside a bounded band by the spectral theorem on these vectors. Equivalently one can insert a smooth upper cutoff equal to one first, then partition its bounded range by disjoint Borel sets. This proves the block formula for compact Fourier tests. For a Schwartz z-test insert a compact Fourier cutoff tending to one. The original word converges by temperedness. Below we give a summable absolute bound for the tested **blocks**, uniform also with that cutoff, so no high-energy product assumption is used. In particular bounding the variation of a putative joint scalar spectral measure is unnecessary.

### 5.6 A smooth charge with a high-frequency estimate

**PROVED with one checked analytic estimate cited.** Work in energy units \(a>0\) for now. Replace \(H,P\) by \(H/a,P/a\), \(W_I(z)\) by \(a^{-5} W_I(z/a)\), keeping the symbols for these scaled objects through §5.9. The charge test has spatial degree two and three spatial integrations, with a unit-mass time average. Its scaling exactly cancels the fifth power. Let
\[
 \delta=ta,\qquad \epsilon=a^{-5}\|A_t\|,\qquad
 x(u)=\max_I\|P_u W_I(0)P_u\|\le\epsilon\,e^{2\delta u}.            \tag{9}
\]
Here \(A_t\) on the right of the definition of \(\epsilon\) is in the original units. We shall fix \(\delta>0\) universally small independently of every band width.

For \(R\ge1\) and \(z=(s,\mathbf z)\) take the real test
\[
 g_R(z)=-\frac{|\mathbf z|^2}{2R}\,g(s/R)
     \int_1^2 h(v)\,{\bf1}_{|\mathbf z|\le\sqrt{s^2+R^2v^2}}\,dv ,
 \qquad g(\tau)=c_p e^{-\tau^{2p}} .                               \tag{10}
\]
Here \(p\ge1\) is a fixed integer, g and the smooth interior h are probability densities as in plan-2524-D-astra63.md:94–132. This is Schwartz, equal to the uncut quadratic moment times the time density on a neighborhood of the closed causal cone. In particular \(g_R(z)=R g_1(z/R)\) and \(\|g_R\|_1=C R^5\). For three distinct spatial indices i,j,k, as a matrix element on compact-frequency words,
\[
 W_{jk}(0)=\pm i_{\mathbb C}
       \int g_R(z)[W_{ij}(z),W_{ik}(0)]\,dz .                       \tag{11}
\]
The sign has modulus one and depends on the rotation orientation.

For detail, N/VacuumReconstruction:52–87 implements the rotation with velocity \(x_i e_j-x_j e_i\) on a compactly smeared current. Integrating by parts in the spatial curl against \(-|x|^2/2\) gives \(x_i T_{0j}-x_j T_{0i}\) and the spatial cutoff derivative is spacelike to the central test. On differentiating the current action, the derivative of orbital velocity and the tensor action give \(\partial_j T_{0k}-\partial_k T_{0j}\) at the center, up to the convention sign. The remaining orbital term vanishes there. To implement the center without assuming sharp multiplication, use a fixed translated origin c and compact central positions in a common cutoff with slack. Equate coefficients of the polynomial in c, multiply by the corresponding powers of the central location, then set c to that location after differentiation. This is the compact charge argument of next-plan-2524-astra63.md:320–338, check:114–146. It is valid between arbitrary stress words since the compact implementation is an equality on the common domain. For compact time averages and compact central tests the growing ball in (10) can be substituted in relative coordinates since the difference from a large fixed cutoff vanishes near the commutator support. A time partition or joint test approximation justifies dependence on the time difference. For each compact truncation normalize the time density, then remove the truncation in the Schwartz topology of (10). Locality holds on the spectator distributions by smearing their arguments. Compact-frequency end tests finally allow evaluation at the specified common center by §5.5. There is no restriction of an untested product to its coincidence set.

**CITED Fourier estimate.** Write \(w=|\lambda_0|,\ k=|\boldsymbol\lambda|\). For each fixed \(C_0\), for \(k\le w+C_0\), and each fixed order j,
\[
 |\partial^j\widehat g_R(\lambda)|\le C_j R^{5+j}
       \exp[-c\sqrt{(1+w)(1+(w-k)_+)}] .                          \tag{12}
\]
This is (8) of plan-2524-D-astra63.md:115–132, reviewed at plan-2524-D-astra63-check.md:100–108,288–289. Only this bound is needed in addition to ordinary Schwartz scaling. The curved surface is essential to this use of the estimate. The contour shift on each ball after rescaling has imaginary size proportional to \(\sqrt{1+\tau^2}/R\). The spatial phase costs less than the time gain by a fraction of order \(1/(1+\tau^2)\) at the light cone. The time density pays for bounded \(k-w>0\). This explains the square root in the exponent.


### 5.7 Two different costs for the intermediate spectrum

**PROVED.** I claim that for all \(0<u<u+\lambda\le1\), \(R\lambda\ge1\), with \(\delta>0\) sufficiently small and fixed, and any fixed positive integer N,
\[
 x(u)\le C_N R^5\left(x(u+\lambda)^2+
                  \epsilon^2(R\lambda)^{-N}\right).                \tag{13}
\]
Here N as an exponent is unrelated to the source directory. It suffices initially to test (11) between compact-frequency vectors of norm one supported below u. The boundary of a sharp band is addressed below.

**Low and moderate energies.** For intermediate energy at most \(u+\lambda\), take the two block norms inside the integral against (10). Each costs at most \(x(u+\lambda)\). For energy above \(u+\lambda\) through a fixed large constant B, the time transfer of the translated letter is at least \(\lambda\) in modulus in either ordering. Multiply the Fourier transform of the test by \(1-\chi(\lambda_0/\lambda)\), where \(\chi\) is smooth, supported in \((-1,1)\), and one on a neighborhood of zero. The modified test has \(L^1\) norm at most
\[
                   C_N R^5(R\lambda)^{-N}.
\]
Indeed in the rescaled variables this deletes the range up to a constant times \(R\lambda\). All needed integrals of finitely many derivatives of the remaining Schwartz transform decay faster than any power there. Fourier inversion with an integrable position weight gives the bound. By (9) the two blocks cost at most \(\epsilon^2 e^{4\delta B}\) together. These estimates use only the support statement in §5.5. For example on bounded bands one can approximate the spectral resolutions by steps, then use dominated convergence against the position test. A cutoff of the Fourier test at a large outer radius does not increase the bounds beyond fixed factors.

**High energies.** Partition the remaining cone into intersections Q with disjoint unit four-cubes (take half-open faces). In each nonempty cell choose a point \((h,\mathbf k)\) on the cone in that cell and set
\[
      D_0=1+h-|\mathbf k|,\qquad U=\sqrt{h D_0}.
\]
Here “on the cone” includes its interior. Since \(h\ge B\), U is at least \(\sqrt h\), and \(D_0\le1+h\). No number of states or density of the spectrum enters the estimates.

There is a real boost taking Q **and the entire exterior unit band** into an energy band through \(C U\), with boost and inverse of matrix norm at most \(C\sqrt h\). If \(D_0\ge h\) use the identity. Otherwise boost along \(\mathbf k\) so the two null coefficients of twice the new energy are \(b^{-1},b\), where \(b=\sqrt{h/D_0}\ge1\), with \(b\) multiplying the small null component. On Q this costs at most \(C(h/b+bD_0)\), since variations within a unit cube are bounded and \(D_0\ge1\). On the unit band it costs at most \(Cb\). Both are \(O(U)\). This balances the cost even for a nearly null cell. A boost to the exact rest frame might not exist.

The boost does **not** preserve the three measured curl components. To justify the resulting bound, work in the fixed finite real vector space of formal first derivatives of a rank-two tensor. Lorentz action there has entries polynomial in the matrix and inverse, by tensor covariance and the chain rule. Let V be the linear span of the orbit of the three formal curls. Choose once and for all a basis from this orbit, each basis vector obtained by a *fixed* Lorentz transformation of one curl. Use independent formal slots if there are extra field relations. The coefficient functionals in this basis are bounded on V for a fixed Euclidean coordinate norm. Thus after the cell boost each original curl expands in the basis with coefficients bounded by \(C h^p\) for some fixed p. Every basis vector on an energy band of radius \(C U\) costs at most \(C\epsilon\exp(C'\delta U)\) by undoing its own fixed transform and using (9). These constants are kinematical. This construction needs no inverse map from the fields of the theory to formal tensors. It works with a quotient by any field identities. Compact-frequency words transform to compact-frequency stress words, giving the same bounds on the extended blocks by (7). Hence in the original coordinates
\[
 \|P_1 W_I(0) P(Q)\|+\|P(Q) W_I(0) P_1\|
       \le C h^p \epsilon\, e^{C'\delta U} .                      \tag{14}
\]
Translations commute with the spectral cuts, so the same estimate holds at z. Applying a fixed enlargement at every **low** step would spoil the shrinking-band argument. We use (14) only above B.

For clarity about converting Fourier decay to an operator estimate, the transfer from Q to the exterior band, or its negative, lies within a fixed distance of the corresponding signed cell center. Choose a smooth translated cutoff one on a neighborhood of this set, of fixed bounded support and with uniform derivatives. On its support \(w=h+O(1)\), \(k=|\mathbf k|+O(1)\). Take B larger than twice the fixed errors. Then \(k\le w+C_0\) and
\[
 1+(w-k)_+\asymp D_0 .
\]
In particular (12) bounds each needed derivative by \(C_j R^{5+j}e^{-c_1 U}\). Ordinary Schwartz scaling also bounds it by \(C_{j,M}R^{5+j}(Rh)^{-M}\) for any M. Take the geometric mean and apply the product rule to include the translated cutoff. For every integer L the inverse Fourier transform of this localized multiplier has \(L^1\) norm at most
\[
                    C_L R^5 (Rh)^{-L} e^{-c_2 U}.                 \tag{15}
\]
Indeed a fixed finite number of Fourier derivatives suffices by integration by parts on the fixed-size support, and M can absorb all their powers of R as well as the displayed power. A smooth additional outer transfer cutoff tending to one has uniformly bounded derivatives, so (15) still holds. The translated frequency center itself adds only a unit phase. This argument avoids taking absolute values of distributional Fourier coefficients.

The test localized this way has exactly the same action on the Q term by spectral support. Use the position \(L^1\) estimate (15) times the product of the two norms in (14). Choose a fixed \(\delta>0\) so small that \(2C'\delta<c_2\). The polynomial in h and the number of cells per energy interval, at most \(C(1+h)^3\) per unit height by enclosing the spatial ball in a cube, are summable with the remaining \(\exp[-(c_2-2C'\delta)\sqrt h]\). This gives at most \(C_N R^5\epsilon^2 R^{-N}\) for the entire high part, and justifies removal of the auxiliary outer cutoff in §5.5 by domination.

Combining the three regions proves (13). For sharp exterior bands one may first approximate their vectors with compact-frequency words supported through \(u+\xi\) and keep the intermediate cut at \(u+\lambda\). Use \(\xi<\lambda/2\), costing a factor \(2^N\) in the moderate estimate (for \(1\le R\lambda\le2\) use the unmodified norm). The left matrix element converges by (8) in a fixed larger band. This gives (13) without right-continuity of operator norms. None of the constants depends on the chosen witness, its ultraviolet temper orders or a word length.

### 5.8 Shrinking to a nonzero band

**PROVED.** Take \(j=0,1,\ldots\) and
\[
 u_j=(1+2^{-j})/2,\quad \lambda_j=u_j-u_{j+1}=2^{-j-2},
 \quad R_j=4^{j+1},\quad B_0=4^5 .
\]
Then \(R_j\lambda_j=2^j\). With \(N=20\) in (13), \(x_j=x(u_j)\), increase the fixed K to absorb \(C_N4^5\). We obtain
\[
 x_{j+1}\le K B_0^j(x_j^2+\epsilon^2 2^{-20j}),\qquad
 z_{j+1}\le K B_0(z_j^2+\epsilon^2),\quad z_j=B_0^j x_j,           \tag{16}
\]
since \(B_0^2=2^{20}\). Set \(M=e^{2\delta}\). We have \(z_0\le M\epsilon\). If \(K B_0(M^2+1)\epsilon\le M\), induction gives \(z_j\le M\epsilon\) forever. Thus \(x(1/2)\le x_j\to0\) by compression. The constants in (3) may be taken to be
\[
       a_*=\delta,\qquad
       s_*=\delta^5\,\frac{M}{K B_0(M^2+1)} .
\]
Indeed \(a=\delta/t\) and \(\epsilon=\delta^{-5}t^5\|A_t\|\). This is a universal existential threshold, since the charged constants above involve only fixed smooth functions, dimensions, the finite tensor representation and the fixed support choices. It is not an evaluated numerical test.

### 5.9 Returning to the full spectrum

**PROVED using the checked comparison.** Undo the scaling. Taking a vacuum leg of the vanishing block shows that every vacuum-to-curl amplitude vanishes through \(a/2\). Explicitly, pair with compact-frequency stress words in the open band and translate the vanishing forms. A curl smeared on the vacuum with any smooth test supported in that frequency band gives zero against those vectors, dense in the open band, and is itself in that band in \(\mathcal K\). Equivalently (7) applies to the vacuum leg and its translates. Smooth tests exhausting the open band kill its positive measure. The vacuum expectation is zero by translation differentiation. Thus \(m_W\ge a/2\) with no need to settle a possible atom at the endpoint. Apply the checked full-space estimate cited in §1 to obtain \(m_{\rm phys}\ge a/4\). If the entire curl measure vanished the hole inference would apply at every radius and contradict nontriviality. In the present use the nonzero short-distance normalization is already retained. Equations (2)–(4) and (1) follow.

The proof gives a disjunction on the **actual** matched observations without a prior high-moment assumption. If \(0<m_{\rm phys}<\eta/t\), or if the selected phase is gapless, *every fixed separation* r has asymptotic root at least \(\kappa t^{-5}\). If a row root falls below that threshold, the whole physical space has the asserted lower edge. It does not show which side Wilson chooses.


### 5.10 A further test of the cost of P

**Question.** Could a genuine mass gap still leave the entire comparison P to prove, even after one finite-growth bound? The difficulty is the simultaneous pair on opposite sides of the transverse mirror. A bound for each of the two letters with imaginary time on both sides cannot simply be multiplied when there is **zero** time between the letters.

**PROVED below, independently pending 0.** Define \(p(s)\) to be the norm of the symmetric single-letter prefix at padding s on \(\mathcal K\), infinite if unbounded. There are numerical constants \(C<\infty,\ L>1\), independent of s and of the witness, with
\[
             s^5 p(s)\le l(s),\qquad
             l(Ls)\le C s^5 p(s)\quad\text{if }p(s)<\infty .        \tag{17}
\]
A fixed separation proportional to s suffices in the second bound. As a result, on witnesses where \(l\) is finite at **one** spacing, the gap implies P. In particular under E on that class, P has gap strength. This does not certify a strictly weaker formulation. It isolates exactly why finiteness alone is worth paying for. Here is the proof of the reverse estimate, including its analytic ingredients.

**Set the units.** As in §5.6 set \(a=\delta/s\) with a sufficiently small universal \(\delta>0\) now to be chosen for this estimate. Work in those scaled units with \(\epsilon=a^{-5}p(s)\). The derivation of (7)–(9) needs only boundedness of the prefix. Write \(W=W_{23}\) in these units. I claim that for a fixed spatial separation d large enough, the real spacelike product at a simultaneous pair has forms satisfying
\[
 \left\| P_E W(0,d e_1) W(0,0)P_E\right\|
               \le C \epsilon^2 \exp(C_1 E),\qquad E\ge1 .          \tag{18}
\]
Use for instance \(d=8\) *in these auxiliary units* so that a whole neighborhood stays away from the curved tube of radius at most 2 at time zero. It is a separation determined relative to s in the proof, with no prescribed physical box size for the experiment. We will obtain the same bounds with derivatives of any fixed order near this pair, with constants depending on the order. This claim concerns real products in correlations. The continuation to equal Euclidean times is a separate step below.

#### 5.10.1 A frequency split with a kernel regular off the origin

**PROVED.** Use a Fourier sign for the relative position z in which the first ordering \(U(z)=W(z)W(0)\) has frequency \(\xi=q-p\) in the wave \(e^{-i\xi z}\), with q the intermediate momentum and p the exterior bra momentum. The reverse ordering V has the opposite sign for high intermediate energy. For exterior compact-frequency words through E let \(S=U-V\) be their commutator matrix element. It is supported on \(|\mathbf z|\le |z_0|\). All three here denote tempered distributions on the relative variable. Use the same common-center convention as in §5.5. Write
\[
 H_E(\xi)=\sqrt{E^2+|\xi|_{\rm Eucl}^2},\quad
 m_E(\xi)=\tfrac12\big[1+\operatorname{erf}(\xi_0/H_E(\xi)^{1/2})\big],
 \qquad \operatorname{erf}(w)=\frac{2}{\sqrt{\pi}}\int_0^w e^{-v^2}\,dv .
\]
The denominator involves the **fourth** root of the quadratic. With \(m_E(D)\) denoting this Fourier multiplier, use the exact identity
\[
              U=(1-m_E)(D)U+m_E(D)V+m_E(D)S .                    \tag{19}
\]
The first two terms retain only exponentially small multipliers at the respective high energies, with every fixed number of derivatives. Indeed when \(h=q^0\) is above a sufficiently large multiple of E, \(|\xi_0|\ge h-E\), \(H_E(\xi)\asymp h\) and the sign is the appropriate one. Gaussian decay of the tail of the real error function gives \(C_j e^{-c h}\) on each such region, absorbing derivative powers. Globally all real derivatives grow at most polynomially uniformly for \(E\ge1\).

Let \(k_E\) be the inverse transform of \(m_E\). Possibly singular at zero, it is holomorphic in a complex neighborhood of the following form away from zero. For any fixed \(\rho>0\), when \(|x|\ge\rho,\ |y|\le c_\rho |x|\),
\[
          |\partial^j k_E(x+i y)|\le C_{j,\rho}\exp(-c'_\rho E |x|).
                                                                    \tag{20}
\]
All absolute coordinate lengths in this argument are Euclidean. To verify this insert the entire Gaussian regularizer \(e^{-\gamma(E^2+\xi\cdot\xi)}\), \(\gamma>0\), and deform the real frequency plane in the damping direction by an imaginary displacement of size \(\sigma H_E(\xi)\) parallel to x, with the sign chosen for the inverse transform. The fourth root with positive real value extends on the swept region since the real part of its radicand is at least \((1-\sigma^2)H_E^2\). The displacement has bounded derivative, and the Jacobian of the graph is bounded. The imaginary part of the error-function argument is at most \(C\sigma H_E^{1/2}\), by differentiating the quotient on this region. Integrating first on the real axis and then along a vertical segment bounds the symbol there by \(C(1+H_E)e^{C\sigma^2 H_E}\). The regularizer has modulus at most one there. For fixed \(\gamma>0\) the deformation follows by contour homotopy on large bounded regions, with boundary integrals tending to zero by Gaussian decay. The transformed wave contributes at most
\[
                     \exp(-\sigma H_E |x|+H_E |y|).
\]
Fix \(\sigma>0\) small depending on \(\rho\), then take \(c_\rho\) small. The integral and all fixed derivatives are dominated by a polynomial times \(e^{-c H_E |x|}\). The same deformation works in a neighborhood with the direction fixed. Remove the regularizer by domination there and by tempered convergence on the real boundary. Since \(H_E\) dominates both E and \(|\xi|\), integration gives (20). No bound at \(x=0\) is claimed.

#### 5.10.2 Applying the split on the causal support

**PROVED.** Write \(b=(0,d e_1)\) or a point in a sufficiently small fixed neighborhood of it. Use
\[
  \chi(z)=\int_1^2 h_0(v)\,{\bf1}_{|\mathbf z|\le\sqrt{z_0^2+v^2}}\,dv
\]
for a smooth interior probability \(h_0\). This equals one in a neighborhood of the support of S. In (19) the last term at b is the pairing of S with
\[
                         f_{E,b}(z)=\chi(z) k_E(b-z).              \tag{21}
\]
Indeed after smearing b nearby, Fourier multiplication is convolution against the resulting Schwartz test. We may then multiply that test by \(\chi\) since S has causal support. On the support of \(\chi\) the kernel argument stays a fixed distance from zero and grows at least as \(c\sqrt{1+z_0^2}\). By (20) the integral against the b-test can there be taken in Schwartz space, including all b-derivatives. This proves (21) in distributions locally, with no convolution of two unrestricted tempered distributions.

The improvement over ordinary rapid decay that is needed here is, for \(w=|\xi_0|,\ k=|\boldsymbol\xi|\), any fixed \(C_0\), and \(k\le w+C_0 E\),
\[
 |\partial_\xi^j\partial_b^i\widehat f_{E,b}(\xi)|
          \le C_{ij}\exp[-c\sqrt{(E+w)(E+(w-k)_+)}] .             \tag{22}
\]
Here is a direct derivation. Use each ball inside \(\chi\) separately, with \(\mathbf z=\sqrt{\tau^2+v^2}\,Z,\ |Z|\le1,\ z_0=\tau\). Put \(H_0=\sqrt{1+\tau^2}\). Shift the time contour to \(\tau+i\,\operatorname{sgn}(\xi_0)\lambda H_0\) for the positive Fourier sign (opposite for the negative sign). For \(\xi_0=0\) use either sign. Choose fixed \(\lambda>0\) sufficiently small. The spatial radius stays on the principal branch. Its imaginary part in modulus is at most \(\lambda H_0(1-c/H_0^2)\), by the square-root identity used in the checked estimate (12). Explicitly if the modulus divided by \(\lambda H_0\) is q, then \(q\le1\) and
\[
 (1-q^2)(\tau^2+v^2+\lambda^2 H_0^2 q^2)=v^2 .
\]
The real part of the radius is at most \(\sqrt{\tau^2+v^2}\), by the same square-root formula. Thus along the deformation the real kernel argument is at least \(c H_0\) in length (use the time coordinate at large \(|\tau|\), the spatial separation otherwise), and its imaginary part at most \(C\lambda H_0\). Estimate (20) supplies \(C e^{-c_0 E H_0}\), also for b-derivatives. The volume, contour Jacobian and fixed moments cost at most a polynomial in \(H_0\). The waves cost at most
\[
                  \exp\{-\lambda[(w-k)H_0+c k/H_0]\}.
\]
For \(k-w\le C_0 E\) any growing part is absorbed by choosing \(\lambda\) small in terms of \(c_0,C_0\). These bounds hold throughout the contour homotopy and dispose of the closing segments. Retain some of the time decay for integrability. What remains in the decreasing exponent controls
\[
      [E+(w-k)_+]H_0+k/H_0
       \ \gtrsim\ \sqrt{(E+w)(E+(w-k)_+)} .
\]
This follows by bounding both \(E+(w-k)_+\) and the geometric mean of the two summands. The constants can be chosen with the same exponential rate for each fixed derivative order by retaining a fixed fraction for the polynomial costs. This proves (22).

#### 5.10.3 Convergence in operator norm on bounded bands

**PROVED.** In (19) for the first two terms use the original compact-frequency approximation and partition the intermediate momentum into unit cells as in §5.7. At b the transfer multiplier includes the evaluation phase. For the last term use (21) on the two orderings, with (22). The following estimates give the convergence for all three terms.

* For intermediate energies \(h\le B E\), where B is a sufficiently large absolute constant, there are at most \(C(1+E)^4\) cells. Transfer lies in a ball of radius \(C E\). A smooth cutoff one on it and supported on twice that ball gives a position \(L^1\) cost polynomial in E for every fixed number of b-derivatives. This follows by integrating a fixed finite number of derivatives of each multiplier. The real symbol bounds and (20)–(21) suffice. The product of the two operator bounds is at most \(C\epsilon^2 e^{C\delta E}\).
* For each high cell take a point \((h,\mathbf k)\) and put
\[
              D_1=E+h-|\mathbf k|,\qquad U_1=\sqrt{hD_1}.
\]
Use the boost in §5.7 with \(D_1\) in place of \(D_0\). The exterior band now costs \(C E\sqrt{h/D_1}\le C U_1\), and the remaining estimates are identical. Each block has norm at most \(C h^p\epsilon e^{C'\delta U_1}\). On the transfer support, enlarged by a smooth cutoff of radius \(C E\) about the appropriate signed center, \(w\asymp h,\ k\le w+C_0 E,\ E+(w-k)_+\asymp D_1\). Choose B after the cutoff size. Estimate (22) gives a factor \(e^{-cU_1}\). In the first two terms the Gaussian tail gives at least this much up to changing c, since \(U_1\le C h\). Evaluation phases and derivatives on a fixed neighborhood cost only powers of h. The inverse transforms of the localized multipliers have \(L^1\) norm at most \(C h^q e^{-c' U_1}\) by integration by parts on a set of volume \(O(E^4)\). This is a bound on each **tested block**, without a variation norm on pairs of spectral variables. Choose \(\delta>0\) so small that the two operator exponentials cost less than half this decay. The sum converges uniformly with the remaining exponential since \(U_1\ge\sqrt{h}\).

All estimates remain valid with smooth outer frequency truncations removed as in §5.5. They prove that in the specified neighborhood U is a smooth function of b between compact-frequency words and extends there as bounded band forms satisfying (18). For each fixed number of derivatives the polynomial losses in E can be absorbed by increasing \(C_1\) by one fixed amount, independently of the order, at the cost of order-dependent prefactors. A slight band enlargement as in §5.7 deals with sharp endpoints. Common real translations preserve the bounds and their derivatives cost at most powers of E on these bands. This proves (18) also for the translated pair at \(\pm d e_1/2\).

#### 5.10.4 Justifying the simultaneous Euclidean pair

**PROVED.** Let \(B_d\) denote this last family of consistent band forms. For fixed \(v>C_1+2\), increasing \(C_1\) beforehand for the derivatives just discussed, \(e^{-vH}B_d e^{-vH}\) defines a bounded operator of norm at most \(C_v\epsilon^2\). Indeed split both energies into unit intervals with left endpoints m,n. The bound for the block is
\[
 C\epsilon^2 \exp(C_1(1+\max(m,n))-v(m+n)),
\]
summable in both indices. The same construction gives smooth matrix elements in a spacelike neighborhood. I give the identification with the separated imaginary-time word, since a bare exchange of the equal-time boundary and an energy cutoff would not follow from the bound for just one insertion.

Take strictly ordered Euclidean end words with nearest distances from zero at least v. Keep the two middle real positions variable near the spacelike pair. As a **real distribution** there, the vacuum surface shifted on the end words agrees with the smooth function from the band sum. To see this, use compact frequency cutoffs on each end word in (5). For these vectors the band formula is exactly the real distribution by (19). Remove the end cutoffs first after a real joint test on the middle positions. The end multipliers are Schwartz on the relevant support as in §5.3. For the left end use adjunction of the reversed word. For the right use suffix support. Thus the vacuum surface converges distributionally. In the band sum, remove the same cutoffs with end vectors undamped by any fixed \(v'<v\) still above \(C_1\). Their norms converge by (5), since the first gap remains positive. The absolutely convergent band sum gives the claimed smooth representative. In the empty-end case only the vacuum is needed.

To see that the Euclidean value agrees, put the second middle time at zero by translating the common real time, and let the first approach zero from the ordered imaginary side. Equivalently keep a real common center as a parameter. The exterior damping makes real common-center evaluation harmless, since its frequency is the difference of the two exterior totals. For a smooth compact spatial test supported near the two positions, the ordered tube then gives a one-variable holomorphic function of the relative time. Its local distributional boundary on the real interval is the smooth representative just obtained. In detail the intermediate q on the ordered side is damped by \(e^{-\tau q^0}\) with \(\tau\downarrow0\), and the shift on the exterior costs at most \(e^{\tau p^0}\) on one end. This passes against real relative-time tests and spatial tests by the joint spectral support and Schwartz convergence with the spare end heights. The same relative-variable argument as for (5) identifies the shifted surface with the given tube at \(\tau>0\).

For clarity, smooth real boundary on the interval gives ordinary boundary values there after this spatial smearing. Apply the Cauchy integral formula with a smooth cutoff in a small half-disk, one near the desired point and zero near the curved boundary, initially with the straight edge a positive distance inside the half-plane. The straight-edge term converges for each interior evaluation to the Cauchy integral of the cutoff times the smooth boundary distribution. Its limit from inside is continuous locally, by subtracting the value at the pole in the integral of a smooth compact function. The area term involving a derivative of the cutoff is supported away from the point. It extends continuously across there, because the distributions on lines parallel to the edge are equicontinuous on compact tests as the edge is approached, and the denominator is separated from zero on this support. This argument follows by integrating the Cauchy formula by parts, or applying it to the cutoff times the function on the truncated half-disk. The resulting continuous trace must be its distributional trace. Thus the imaginary-time limit at the tied time has the claimed value. On the Euclidean side ordinary smoothness at **distinct** separated spatial points gives the same limit. Removing the spatial tests is now legitimate by continuity on both sides. This reasoning uses no claim about a coincident stress product.

Consequently the symmetric prefix operation for the pair at \(\pm d e_1/2\) with padding v is, up to its reflection sign, exactly the bounded operator just constructed. Equality follows by the matrix elements on the dense Euclidean words. Ties in a word follow by separated approximation, or by testing the bounded operator against the dense strict words. Its powers on the vacuum give \(d_n\) as in §5.4. Thus the \(1/(4n)\)-th root in scaled units is at most \(C_v^{1/2}\epsilon\) for every n. Undoing the units,
\[
        l(v/a,d/(2a))\le v^5 C_v^{1/2}\epsilon
                   =v^5 C_v^{1/2}\delta^{-5}s^5 p(s).
\]
This proves (17) with \(L=v/\delta>1\).

### 5.11 Exact logical price on a regular witness

**PROVED, using the preceding argument.** Let F mean \(l(t_0)<\infty\) at some one physical spacing. This asks for one fixed finite transverse separation with finite exponential growth. Equivalently \(p(s_0)<\infty\) for some \(s_0>0\), by (17). It is a separate regularity question.

If \(m=m_{\rm phys}>0\) and F holds, take \(s\ge s_0\). The prefix operations give
\[
 A_s=e^{-(s-s_0)H} A_{s_0} e^{-(s-s_0)H},\qquad
 p(s)\le 3p(s_0)e^{-m(s-s_0)} .
\]
The first identity holds on the Euclidean words by shifting the two gaps and then by extension. The vacuum-vacuum block is zero by the derivative. Each of the other three blocks has at least one excited leg. Equation (17) now bounds \(l(t)\) at all sufficiently large t by \(C' t^5 e^{-mt/L}\). On the other hand some finite positive energy interval through b has nonzero weight in the one-component curl measure by nontriviality and rotation symmetry. Thus \(y(t)\ge c_b t^5 e^{-bt}\). Choose \(0<\alpha\le1\) with \(\alpha b<m/L\). This proves P. E follows from the gap by extracting exponential decay at fixed positive initial time in the pair.

Conversely E and P give (1) at some spacing and F. In fact the following three statements are equivalent on the specified class:
\[
 \boxed{\quad {\rm F}\ \&\ m_{\rm phys}>0
        \quad\Longleftrightarrow\quad {\rm E}\ \&\ {\rm P}
        \quad\Longleftrightarrow\quad \inf_{t>0} l(t)=0 .\quad}     \tag{23}
\]
The direct direction from the last condition uses one spacing below the universal threshold. From F and the gap we just obtained exponential decay of l. The alternative uniform small-y comparison in the brief has the same joint implication with E. None of this establishes F by itself.

**ARGUED · consequence for dispatch.** The first part of L, §§5.1–5.9, stands independently of §§5.10–5.11. Include the latter in check 0. If only the converse fails, keep the sufficient route exactly as in §1, with the extra cost of P unresolved. If the converse holds, the exact possible surcharge over a gap is F. This identifies the useful intermediate result on which to insist. Do not count the equivalence or a proof of P conditional on a gap as payment. An especially interesting failure would be infinite growth at every spacing on an otherwise acceptable construction. That would defeat this route on that witness without disproving a physical gap.

**PROVED · consequence for a fixed geometry.** There is even a fixed aspect ratio \(\rho=d/(2v)>0\) in the proof of (17) such that \(l(Ls,\rho Ls)\le C l(s)\) whenever the right hand side is finite. Consequently the last infimum-zero condition in (23) could use only that aspect ratio. Equivalently, for every \(\varepsilon>0\) there is one t such that for **every** integer \(n\ge1\)
\[
              d_n(t,\rho t)\le (\varepsilon/t^5)^{4n}.
\]
This follows from the finite-n bound in §5.10.4 and the monotone roots in §5.4. The reverse implication follows from the infimum over r. This is a relative separation determined by the proof. It does not prescribe the size of a physical torus. Neither quantifier permits choosing t again as n increases.


### 5.12 What survived an attempt to use the result on the measured law

**PROVED · a useful separation of the outstanding tasks.** If \(m_{\rm phys}=0\), (3) gives \(t^5p(t)\ge s_*\) whenever the prefix is bounded, and the same inequality with the extended value otherwise. With \(P^\circ=1-|\Omega\rangle\langle\Omega|\) on \(\mathcal K\) this forces
\[
 t^5\|P^\circ A_t P^\circ\|\ \ge\ s_*-y(t)                          \tag{24}
\]
at each finite prefix norm. Indeed the off-diagonal vacuum blocks together have norm \(\|A_t\Omega\|\), as is seen by squaring that block matrix. The vacuum diagonal vanishes. Thus if E holds in a gapless theory, along its dip sequence either the insertion is unbounded or its excited-to-excited block stays large in units in which its vacuum vector disappears. Under F all sufficiently late prefixes are bounded by the padding identity. The latter alternative then has to occur. This localizes what a proof on a model with very thin low-energy weight must address. It does not infer a physical upper bound on that block from the small vacuum vector.

**PROVED · what a stronger regularity theorem would buy.** For example, if one actually has polynomial point-band bounds as in Q, one can sum the two-sided damped unit band blocks at any positive padding. The exponential weights dominate every polynomial. On ordered end words the form is the prefix by the compact-frequency identity in §5.5 read in the other direction, first cutting both end frequencies and then removing the cutoffs using the end gaps. This proves finite \(p(s)\) and hence F by (17), without invoking affiliation. A fixed number of separated insertions in N only has the bounds with the quantifiers of VacuumReconstruction:119–126. In particular the constants can depend on the number and the actual list of letters. Taking \(4n\)-th roots of those bounds supplies no finite upper bound unless that dependence is controlled.

**FAILED routes · ARGUED at this scope.** I considered sending \(r\) to infinity first and using vacuum factorization to price the endpoints. Even granting factorization at each finite length, the resulting order would be \(\liminf_n\inf_r\), a lower estimate for the required \(\inf_r\liminf_n\). In (6) the end-word cost depends on the chosen half-space and on the position of the row. There is no license to move the row with n while holding that argument fixed. I also tried to use the first few reflected moments for an upper estimate. Their monotonicity goes the other way. The scalar control in §5.1 shows why upper control from a fixed finite list can be arbitrarily poor. These are failures of those inferences. No adverse verdict on a Wilson phase follows.

**Open on the actual family.** I have no proof of F on the nominated witness from the allowed inputs. More importantly, I cannot force the total y below every positive floor at late distances. The exact dip remains open even if F is granted. With just the stated two-point information the radiative example in §5.1 survives. I have no verified strict weakening on the Wilson class. No inference here gives a bound on the 2564 overlap ratio.

### 5.13 Kernel, provenance and handoff

**CHECKED by the Lean 4.36.0 kernel, author runs only.** The directory is `ym4d-plan-2569/`. Each invocation was local on the Mini from that directory, with a fresh all-process name check showing zero Lean processes and an immediate memory check. No SSH. The commands were

~~~sh
ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0 ~/.elan/bin/lean -j1 -M 4000 Rows.lean
ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0 ~/.elan/bin/lean -j1 -M 4000 Iteration.lean
~~~

The preflight scripts, source snapshots, exit status files and logs are beside the inputs. Rows job 1 had 60 percent free and exited 0. Iteration job 1 had 54 percent free and exited 1. A redundant rewrite did not match in the radius proof. That failed log contains sorryAx and is excluded. Removing that rewrite and limiting the order assumptions to the ordered lemmas gave Iteration job 2 with 50 percent free and exit 0. The successful logs are reproduced verbatim below.

**Scope.** Rows checks the listed integer identities, induction slack and natural exponents, including the matching of the tail with the squared geometric weight. Its rotation test is only scalar coefficient bookkeeping. Iteration checks the boost and contour algebra in a commutative ring, the contour cost and normalized induction step in an ordered ring, and the zero conclusion for an arbitrary sequence given the normalized recurrence, initial and lower bounds, smallness and the explicit growth premise. In that last theorem take \(q(j)=B_0^j,\ D=KB_0,\ y=x(1/2)\). Divergence against each positive constant holds in the reals by geometric growth. No Hilbert space, analytic continuation, physical inequality, source theorem or proof of the recurrence from the fields was checked by Lean.

~~~text
'Rows.curl_spin' depends on axioms: [propext, Classical.choice, Quot.sound]
'Rows.boost_balance' depends on axioms: [propext, Classical.choice, Quot.sound]
'Rows.boost_null' depends on axioms: [propext, Classical.choice, Quot.sound]
'Rows.band_gap' depends on axioms: [propext, Quot.sound]
'Rows.radii' depends on axioms: [propext, Quot.sound]
'Rows.growth' depends on axioms: [propext, Quot.sound]
'Rows.tail' depends on axioms: [propext, Quot.sound]
'Rows.renormalize' depends on axioms: [propext, Classical.choice, Quot.sound]
'Rows.invariant_slack' depends on axioms: [propext, Classical.choice, Quot.sound]
'Rows.invariant_step' depends on axioms: [propext, Classical.choice, Quot.sound]
'Rows.root_count' depends on axioms: [propext, Quot.sound]
'Rows.pair_scale' does not depend on any axioms
'Iteration.boost' depends on axioms: [propext, Classical.choice, Quot.sound]
'Iteration.radius' depends on axioms: [propext, Classical.choice, Quot.sound]
'Iteration.contour_cost' depends on axioms: [propext, Classical.choice, Quot.sound]
'Iteration.one_step' depends on axioms: [propext, Classical.choice, Quot.sound]
'Iteration.kill' depends on axioms: [propext, Classical.choice, Quot.sound]
~~~

**CITED · evidence and scope.** The source snapshot is the staged lane through row 2568, contract r8 SHA-256 4a527a761560b4b5e5fa822d74d0c0dd1a409834c079bdf6c975b5ad81357f11, the November statement files named above and the outside snapshot 64866cb137 for context only. The Clay source text is in sources/jw2.txt, original PDF lines 207–225. The other search captures are exploratory. I used no new outside theorem as a proof input. I read the cited portions of the record for this decision. I did not re-audit all 2,568 historical entries, verify the base, run a simulation, launch any other model or edit the record. This proof and the adverse uses proposed here still require the assigned check. In ym4d-plan-2569/ the files under briefs/ reproduce the bodies in §2. The source fingerprints are in source-pins.sha256. The packaging checks in verify.mjs and verify-final.log are bookkeeping only. Send 0 first.

RESULT: PROVED on paper under the stated reconstruction and detector premises, pending one other-model check, the repeated-row lower bound for gapless phases, the one-spacing implication (1), and the regularity comparison (17)–(23). The finite-moment shortcut and the reversed order of limits do not give the needed upper bound. E, P and even one finite growth bound F remain unproved on the actual Wilson vacuum. First physical step is E, loss of every fixed radiative floor at arbitrarily late separations. No mass gap, strict weakening or band movement is claimed.
