# 2514 · Which implication should the next run prove?

**Proposed prompt in the style of Arthur Jaffe** (my wording, no attribution of an opinion)

> Build a proof map from the physical spectrum back to the first estimate we can actually change. A direct continuum construction wins if it closes more obligations. A lattice route earns its place by controlling the limit, and a proxy such as F loses priority if it cannot distinguish a gap. Find the smallest missing implication that survives counterexamples, attack it, and require a separate check of both the proof and what it buys.

**Owner input** — None required for this plan. No purchase, account, external submission or change to the record.

**ARGUED · Change the first question.** The gap in Clay is precise. “A gauge theory satisfying OS with a gap” by itself would underdetermine *which* theory. And choosing a test because Wilson noise, a torus count or a scalar mass is accessible can miss the spectrum we are charged with excluding. Ask instead **can the physical trace field rule out a continuum of soft transverse stress, even when its own two-point function is small?** I would spend the first two proof slots on the sign of a specified connected four-point measurement and the size of a separate two-point measurement in the same vacuum. The sign is the harder bet. It can fail in exactly the radiative situation that needs excluding. Neither estimate is in hand.

**ARGUED · Decision in one line.** Check this packet including the start below. Then send **R**, **T**, **S+**, one fresh author at a time, with one check each. Use at most one earned repair, with the exceptions and interrupts in §3. Keep the existing outside allocation separate. No dispatch by this author.

## 1. Decision, scope and order

### 1.1 What would finish the problem

**CITED.** [Arthur Jaffe and Edward Witten, *Quantum Yang-Mills Theory*, pp. 5–6 and footnote 1](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6). Locally `LANE/GOAL.md:12–24` points to `library/cmtev-contract-r8.md:63–115` for the target. `library/cmtev-skeleton-r1.md:89–110` gives possible entry points. I use LANE-relative paths below. `N` means `_releases/OpenAI-YM-20261104/lean/YangMills` in this staging. `BUILD` means `ym4d-fresh-attack-astra63/build.md`. These references fix definitions or identify premises. No construction is certified here.

**ARGUED · target I would use.** For each compact simple gauge group in the Jaffe–Witten sense, exhibit a nontrivial pure four-dimensional vacuum theory. Require the full Wightman properties or a reconstruction giving them, joint local gauge-invariant curvature and covariant-derivative fields up to justified mixing, the Yang–Mills short-distance predictions including stress and operator products, and
\[
  0<\inf\operatorname{spec}\!\left(H\!\upharpoonright_{\Omega^\perp}\right)<\infty
\]
in that **same** vacuum representation with unique vacuum. No isolated first particle is necessary. Adopt r8’s every-finite-order interpretation of the predictions as the working finish line. The order is a choice of precision beyond the words of Clay. No universal gap constant or regulator is required. Treat the compact connected simple Lie groups including central forms, keep the full group quantifier, and require an argument for any passage between groups. A local Lie-algebra calculation alone cannot make the global choice. Focus the physical bets on SU(2) because we can specify the same fields, ultraviolet normalization and phase interface for both. Keep the analytic implication group-free wherever possible.

**ARGUED · reason for the change.** A necessary scalar condition by itself loses traceless radiation. A stress carried by just one tensor factor can lose an entire other sector. A physical trace pair with two orientations is interesting because through dimension four its *difference* can measure the implementing stress. There is then a precise way a proposed sign bound must distinguish the radiation. This makes one scalar field a potential probe of the full gap. It does not make a scalar field family sufficient for the Yang–Mills identification.

### 1.2 Exact questions and their price

**DEFINITIONS · shared by the decision and §5.** Select one infinite-space continuum vacuum of pure SU(2) with the matched Wilson data of OpenAI’s November release. Use one fixed choice of its witnesses, including the stress. Prefer a theorem for an arbitrary such choice. If selecting one, supply the selection and state which properties follow it. Fixed positive physical separations come after the regulator limits of that witness. A torus Gibbs mixture, a selected character and a different subsequence cannot be interchanged. The precise conditional inputs for the implication are in §5. The physical questions can be attacked on their own.

Write \(J\) for Euclidean stress, \(D=\sum_{\mu=1}^4 J_{\mu\mu}-\langle\sum_\mu J_{\mu\mu}\rangle\), \(X=J_{11}-J_{22}\), \(Y_i=J_{ii}-J_{44}\), time axis 4. For separated two-point functions use the connected part. Use any fixed length unit. With time \(t>0\), set
\[
 Z_{AB}(t)=\lim_{L\to\infty}(2\pi)^{-3}\!\int_{\mathbb R^3}
 e^{-|x|^2/(2L^2)}\langle A(x,t)B(0)\rangle_c\,d^3x,\qquad
 M_T(Z)=\frac1{\log T}\int_1^T t^4 Z(t)\,dt\quad(T>1).
\]
Abbreviate \(Z_{DD}=Z_D,\ Z_{XX}=Z_X,\ Z_{Y_1Y_2}=K\). This Gaussian convention uses Fourier waves \(e^{ik\cdot x}\) with the measure containing all Fourier constants. The lower endpoint 1 is a choice of units for an infrared mean. No box side or crossover coupling is fixed.

| Order | Target in the common vacuum | What it buys if true |
|---|---|---|
| R | Some constant \(0\le c<\infty\) independent of \(T\) satisfies \(\displaystyle\liminf_{T\to\infty}M_T(K+cZ_D)\ge0\). | A one-sided bound on **crossed** orientations. Allows negative values, all finite short-distance losses and a finite multiple of trace weight. |
| T | \(\displaystyle\liminf_{T\to\infty}M_T(Z_D)=0\). | Arbitrarily long prefixes with sublogarithmic integrated trace weight. No rate, finite inverse moment or decay estimate at every scale is demanded. |
| S+ | At each finite order, equality of the continued bare and recursively subtracted comparisons of row 2506 in their common scheme, starting at unit reference scales. | Advances the independent identification obligation even if both physical bets miss. |

**PROVED conditional implication, subject to the check of §5.** There the crossed measurement \(K\) is also expressed with only the connected four-point function of \(D\) under explicit short-distance inputs. In the rest projection,
\[
 Z_X=\tfrac23 Z_D-6K.
\]
Thus along the good T subsequence, \(0\le M_T(Z_X)\le(2/3+6c)M_T(Z_D)-6M_T(K+cZ_D)\) tends to zero. The lower limit in R must hold against *every* late subsequence. Two unrelated favorable subsequences would fail. Under the additional charge, locality, energy and spectral conditions in §5, a gapless theory costs a strictly positive lower logarithmic mean of \(Z_X\). This last step is indispensable. It tests the whole representation on which stress generates rotations, including states invisible to individual field insertions. None of those conditions may be assumed to follow simply from the name “matched”.

**ARGUED · price and falsifier.** With these assumptions a genuine gap gives both inequalities by exponential damping. Consequently **the pair as a package has gap strength**. Dividing it into two jobs earns no progress by itself. In the rest spectral algebra a pure spin-two continuum with constant density in mass squared down to zero gives \(Z_D=0,\ K=-Z_X/6,\ Z_X\propto t^{-5}\). T passes, R fails for every finite \(c\). Conversely a purely scalar continuum of the same kind can pass R and fail T. These are tests of the implications at the level of measures. They prove no strict separation on the Wilson class. The opportunity is to prove a real inequality about that class. R excludes a purely radiative remainder without demanding a positive lower bound on one guessed mass. T can be attacked without promising a mass or suppressing spin two. If one proves the bound on every sufficiently late T with an \(o(1)\) additive loss, that suffices. Replacing R by a pointwise sign would need separate justification.

**ARGUED · how to interpret the first attempt.** There is already a nontrivial danger to a stronger version of R. Under the named inputs, the ratio \(K(t)/Z_D(t)\) behaves as \(-\frac4{15}\log^2(1/t)\) at short distances, §5.7. A lower sign with a fixed trace penalty at *all* scales would fail. A late logarithmic mean can still succeed. The hardest additional issue in using a positive result is Q in §5.6, especially the energy bounds and affiliation of the time-smeared point fields on the chosen phase. If those cannot be supplied, the team still needs an argument from the measured sector to the full spectrum. These are reasons for check 0 to test the conditional chain before allocating the physical runs.


### 1.3 Allocation and comparison

**ARGUED · decisions.** Each numbered author job is one wave. All sessions fresh, at maximum effort. “Check” below means a different model deriving a verdict from the primary sources, with a different calculation or data path where possible. Repeating an author’s script is a reproducibility check only.

| Order | Author or checker and machine | Text in §2 | Decision on return |
|---|---|---|---|
| 0 | Claude Opus 5.5, laptop | 0 | Check the plan and the entire attached first attempt before any dependent use. Flag the earliest failed premise separately from the merits of each standalone question. |
| 1 | gpt-6.3-astra, Mini | R | First full physical attempt after the local start. The radiation test has priority over another positive-observable bound. |
| 1c | Claude Fable 5.2, laptop | C | Test the claimed bound, especially its sign, phase and cost in trace weight. |
| 2 | gpt-6.3-astra, Mini | T | Independent two-point attempt. Send even if R simply stays open. Use the same primary witness specification, hide the author’s R argument. |
| 2c | Claude Opus 5.5, laptop | C | Test scale summation, subtractions, and actual infrared content. |
| 3 | gpt-6.3-astra, Mini | S+ | Close the earliest unproved analytic step of an independent finish requirement and, if it holds, the next equality. |
| 3c | Claude Fable 5.2, laptop | C | Reconstruct the comparison at the actual scale, scheme and insertion scope. |
| 4, only if earned | Claude Fable 5.2 when Opus diagnosed, Claude Opus 5.5 when Fable diagnosed, laptop | P | One changed proof attempt on the selected checked defect. |
| 4c | gpt-6.3-astra, Mini | C | Check the repair including everything it newly uses. |

**ARGUED · timing.** Allocate by completed handoffs, with a review before the 25 December reset. No assumed number of tokens or promises about completion times. After 0, the next independent author can start after the preceding author files, during that author’s check. Do not show it an unchecked result. A triggered review takes precedence. Hold the shared Lean slot and any heavy numerics to one each across the Mini, including the outside worker. Delay compute when occupied. Keep the limited laptop Astra capacity and the Google session free. Extra parallel copies of a question would consume the two attempts without diversifying the mathematical risk.

**CITED / CHECKED background and ARGUED ranking.**

* Opus on A, `library/plan-A-astra63-check.md:118–145,251`, and Fable on B, `library/plan-B-astra63-check.md:756`, leave the pressure ceiling and escape from each fixed positive interval open. The finite-alphabet comparison in A and (44) in B move the burden back to the respective inputs. A has a one-way step (13), without a checked strict saving. Keep the pressure route available, including the open-interior counting correction in `FINISH.md:2607`. Its full pressure information and thermal limits cost more than the two vacuum readings if the latter can be controlled. No assertion of logical ordering between the individual bets.
* Opus on F, `library/plan-F-astra63-check.md:85` and `library/plan-F-reopened-astra63-check.md:248–280,444`, and the Astra repair check, `library/plan-repair-F-fable-check.md:406–445,545`, leave the collective cost unbounded at the required scope. The reopened (22) has F’s strength. The external Maxwell pass and gapped failure show why even success would still need a specifically Yang–Mills implication. Neither comparator decides Wilson F. No further F allocation now. The owner’s reopening stands.
* Opus on the manuscript scan, `library/prior/openai-dec-methods-astra63-check.md:187–245`, finds no strict reduction. In particular the signed tests do not supply the missing Wilson inequality. Another methods inventory or a pressure rewrite has lower expected return than asking for an inequality with a known sign failure on radiation.
* Opus on S, `library/plan-S-astra63-check.md:341–355,528–548,563`, separates fixed-shell (14a) from the continuation in (14). (21) compares full germs, with overlaps and local insertion tensors, `library/plan-S-astra63.md:400–417`. S+ asks for mathematical work on those missing equalities. This is distinct from verifying the base. It has a known first unresolved step and matters for every claim using this correspondence.
* The outside branch remains separate. `FINISH.md:2595,2596,2605` and `library/check-astra-thread-r63-opus.md:525` concern earlier scopes. No blanket check extends to the staged head. The precise debt to the outside *argument* in §5 is stated there. Checking that implication in this packet is cheaper and more targeted than replaying a construction. No claim that the outside branch has delivered either required Wilson estimate.


## 2. Texts to send

**ARGUED · packaging.** The six complete bodies below are also separate plain-text files. Send the indicated body unchanged inside the lead’s frame, process appendix and logistics. Bind aliases by path in the footer. PLAN is this document with its scratch evidence and BRIEF the assignment of the return being checked. N is the November path in §1.1. For C, INPUT includes all corrections and attachments. For P, ORIGINAL is the exact author brief and FINDING the exact checked failed step or style with its surviving estimate. For a repair of the start use R as ORIGINAL and include PLAN §5 as the returned attempt. A check should have access to the primary files before seeing earlier evaluations. No check of a base construction is commissioned.

### 0 · Packet and local start

~~~text
Give the single top-effort check of PLAN, including its separate first attempt, before the team builds on either. The owner needs the next dispatch decision toward the full Jaffe–Witten problem. Your deliverable is a verdict on what is safe to send, on which implications are true, and on what remains to be proved.

Derive your judgment of the target, the two infrared inequalities and the proposed return tests from the primary definitions. Check the normalization of the angular difference, identity mixing, degree-four sector, spectator and limit orders, the rest projection including any null part, and the transfer from a logarithmic measurement to absence of the entire low spectrum. Test every additional domain, charge, locality and spectral assumption against what the author actually claims. Check the cited outside detector argument insofar as it enters this proof. It has no presumed status. Check each assertion about actual Wilson input separately from conditional implications. Independently recompute the short-distance coefficient in (13), its spatial tail, and the scope of the sign failure. Verify the exact computations in your own kernel work. Look for a failing sign or a hidden sector, and for a proof that would also force a false conclusion on a control.

Check the allocation against the actual A, B, F, S and methods returns and their checks. Pin each decision test you would use, including counts, exposure to G2, gates, stop and repair scope, against FINISH rules 12–14 and rows 2337, 2340, 2491 and 2499. The present owner instructions govern. Specify any dispatch that can survive a failure elsewhere. A full corrected sentence is useful where a wording error changes action.

Give a claim register with HOLD, FAIL or OPEN, exact source locations, premises, independent reasoning and the first unsupported line. Distinguish failure of an inference from refutation of its conclusion. Say whether any proved new input or strict weakening survives, and which quantities on a common physical vacuum are missing. Do not verify or replay the base construction. No authorship, credit or novelty judgments.
~~~

### R · Crossed stress in the physical vacuum

~~~text
G1' Interface — the missing estimate is a lower bound on two different diagonal orientations of the physical stress, allowing a finite loss to the trace. A trace-free radiative continuum must fail the bound. An invisible spectator must fail the full-stress premise. A coexistence mixture must not pass as a selected vacuum.
G2 — this is a signed zero-spatial-momentum infrared average. No finite-box seed, low-block estimate, uniform covariance decay, heat-trace threshold or control of the trace channel is requested. Test this distinction.
G3 — leave the physical scale and all box sides free.

Prove or refute the following estimate on the actual pure four-dimensional SU(2) Wilson theory. It matters because it would prevent soft transverse radiation from persisting without a comparable trace signal. A proof for compact simple groups is better. If another target serves the full problem better, say why and attack it.

Use one fixed November MatchedRun, any fixed strictly increasing period sequence and its MatchedRefinement, with the selected vacuum on that hierarchy. N/PerturbativeMatching.lean:17–53, N/WilsonProof/Construction.lean:55–103, N/CorrelationHierarchy.lean:124–152 and N/StressTensor.lean:57–92 specify the objects. Prefer arbitrary such witnesses. One characterized admissible choice with the needed properties suffices. Any change of vacuum, field or extraction must be explicit. Identify every assumed input. Do not verify or replay the construction.

Write J for the Euclidean stress, 4 for time, D for the centered four-diagonal trace and Y_i = J_ii - J_44 for spatial i. For A,B let Z_AB(t) be the L to infinity limit of
 (2 pi)^(-3) integral over R^3 exp(-|x|²/(2L²)) <A(x,t) B(0)>_connected d³x.
At t>0 take the actual vacuum correlations first, then this limit. In any fixed physical units, is there one finite c >= 0 such that
 liminf as T tends to infinity of
 (1/log T) integral from 1 to T t^4 [Z_Y1Y2(t) + c Z_DD(t)] dt >= 0 ?
Establish the objects you use or name the precise assumptions for them. The bound must survive all sufficiently late endpoints up to a vanishing error. A favorable subsequence alone will not combine with the other measurement. No presumption about the sign at a single separation, a conformal endpoint, the trace budget, confinement or the gap. State what in your proof uses the actual gauge dynamics. A spectral rearrangement alone leaves the question open.

Start with a cheap falsifier and criteria fixed beforehand. Report the direction of any guide. Test the discriminating step against free Maxwell, weak four-dimensional U(1), weak five-dimensional SU(2), the coexistence twins, a hidden spectator and a thin slab where applicable. State the precise scope break for inapplicable controls. An external control cannot refute a Wilson-only statement. Spend most of the run on the proof. Kill a false assertion only at its exact scope. If a method breaks, retain any proved estimate and name the failed inference. Stop this attempt at the first residual you cannot improve after serious alternatives. Give its quantifiers and compare both directions with the target. A rename, a change of variables or an increment of the bare-coupling endpoint earns no progress. Report the named scale, common witness and first unproved step.
~~~

### T · Infrared trace weight

~~~text
G1' Interface — the missing handover is from the normalized trace anomaly at short distance to a sublogarithmic positive trace moment at long distance on the same hierarchy. A positive scale-invariant scalar spectral tail must defeat the estimate. Maxwell may pass. A hidden spectator invalidates use of a partial stress, and a mixture can have a zero-frequency component.
G2 — no bound on spin two, thermal pressure, finite-volume low block, cylinder tail or seed is requested. This one trace measurement permits gapless radiation.
G3 — choose the physical unit freely. No fixed box side.

Determine whether the following positive integral grows more slowly than log T along an unbounded sequence in pure four-dimensional SU(2) Yang–Mills. This is the scalar part of a possible exclusion of soft stress. It could also give a useful input on its own. Prefer a result for all compact simple groups when available. Correct the question if that gives a better route to the full Clay problem.

Use one fixed November MatchedRun, any fixed strictly increasing period sequence and its MatchedRefinement, with the selected vacuum on that hierarchy. Prefer arbitrary such witnesses. A specified admissible choice with the properties needed there suffices. The relevant field is the centered Ward trace D in N/CorrelationHierarchy.lean:145–197. See N/PerturbativeMatching.lean:17–53, N/WilsonProof/Construction.lean:55–103 and N/StressTensor.lean:57–92. Take the physical vacuum first. For t>0 let Z(t) be the L to infinity limit of
 (2 pi)^(-3) integral over R^3 exp(-|x|²/(2L²)) <D(x,t) D(0)>_connected d³x.
In any fixed physical units prove or refute
 liminf as T tends to infinity of (1/log T) integral from 1 to T t^4 Z(t) dt = 0.
Use one common choice throughout, including all good endpoints. Give every needed premise. No assumed infrared fixed point, finiteness of an anomaly integral, infrared subtraction constant, or mass gap. A finite-volume identity, a change of scheme or the ultraviolet trace coefficient alone does not settle this. If you obtain a bound with a remainder, specify what controls that remainder at arbitrarily large physical distances.

Fix criteria and try a cheap falsifier before the proof. Give any guide's direction. Test what the claim would say on a positive scalar continuum, free Maxwell, weak 4D U(1), weak 5D SU(2), coexistence twins, a spectator and a thin slab where applicable. Do not ask a necessary condition to distinguish every control. Identify the exact input an excluded example lacks. Concentrate on a genuine physical estimate. No verification or replay of the base and no bare-coupling increment. Stop a refuted step at its actual scope. For an unsuccessful approach report the last proved bound and first failed inference, or simply OPEN if nothing failed. Compare the residual to the target in both directions. Give a named scale, exact quantifiers, dependence on the vacuum and the first unproved step.
~~~

### S+ · Continued germs and counterterms

~~~text
G1' Interface — row 2507 confirms labelled shells (14a). The missing comparison starts with their continuation (14) and reaches the nonempty subtraction forests (21) at the common reference scale.
G2 — this is the short-distance Yang–Mills identification, with no claim to control low energies.
G3 — the reference renormalization scales in this equality fix conventions only. No physical box side is prescribed.

Prove the next missing equality between the November reference and ordinary renormalized perturbation theory, or find an actual discrepancy after allowed identifications. The Clay problem requires the right local fields and singularities in the theory that will have the gap. A proof at arbitrary finite order would advance that obligation independently of the infrared bets.

Use the exact bulk and one distinguished insertion, including the Booked mark, lifted tensors, dimensions, labels and regulator of LANE/library/plan-S-astra63.md and the November source. Read its check LANE/library/plan-S-astra63-check.md:341–355,528–563. At each finite order and allowed external word in that comparison, is the difference of the continued bare germs in (14) zero, and then is the difference in (21) zero at T=y=0 as a full germ? The closed-cube assertions in the return at lines 338–371 were argued only. Either supply what the equality needs or establish it without those assertions. Include divergent subgraphs with the mark, overlap, local tensor insertions and the overall subtraction at their actual scope. State what is needed for any imported priceR or portDeck premise. Separate a comparison at common conventions from a claim about every justified scheme. Do not verify or replay the base construction.

Begin with a cheap falsifier with criteria fixed before running it. State what it tests and cannot establish. A surviving discrepancy must be pinned to the first order, word, normalization and exact term and distinguished from a removable convention. Kill only the claim actually contradicted. If you prove only the analytic step, give its complete premises and the earliest remaining comparison. If both hold, advance the next necessary equality as far as possible. Distinguish finite lengths, regulator removal, finite calibrations, several insertions and the operator product expansion. No credit or novelty judgments. End with exactly what can be used at what scope and the first unproved step.
~~~

### C · Check one return, including a repair

~~~text
Give INPUT its single top-effort check against BRIEF and the primary sources. If INPUT is a repair, also check the corrected claim against ORIGINAL and FINDING. The purpose is to decide precisely what the next proof may use. Derive the load-bearing steps for yourself before consulting earlier verdicts. Test new assumptions as carefully as conclusions. Do not verify or replay a base construction.

For each consequential claim give a line or declaration, HOLD, FAIL or OPEN, the proof or decisive objection, exact hypotheses and the strongest surviving statement. Reconstruct any finite proof computations independently in the kernel. Repeating a script is a reproduction only. Test the author’s controls and any new obstruction at their actual quantifiers. Separate a counterexample to the target, a wrong inference, a failed method and an open problem. Pin any correction and the usable estimate just before it. Do not convert a check into an unreviewed replacement proof.

For a physical estimate identify the group, field, coupling or physical scale, witness, orders of limits, uniformity in endpoints, and compatibility with the other intended input. Distinguish a scalar condition from a bound on the entire spectrum. For R check the direction of the signed cost and the single finite constant. For T check positivity, subtraction and sublogarithmic growth on one extraction. For S+ check actual analytic continuation, germ equality, recursive subtraction and the exact order and scheme. For a redirected attack check the implication to the full goal with the same care.

Compare any new residual in both directions with its predecessor on the same class. A strict claim needs a proved implication with a reason the reverse fails there. Identify the new proved input if there is one. State the first unsupported step, what still fails to distinguish controls, and whether any precisely specified stop, correction or new-decision trigger in PLAN applies. A test used adversely requires its exact text and scope checked against the owner rules. No credit or novelty judgments. Give the first unproved step and the determination the lead can actually use.
~~~

### P · One earned repair

~~~text
G1' Interface — the handover is the exact failed step or failed style in FINDING, at the scale and with the surviving estimate of ORIGINAL. Its falsifier remains binding at its checked scope.
G2 — no substitution of a known seed, low-block, physical-covariance or cylinder-tail restatement.
G3 — no uncalibrated physical side.

This is the one repair attempt. ORIGINAL and FINDING are supplied verbatim as inputs. The owner still wants the full Yang–Mills problem. Recover the requested estimate after the specific failure in FINDING or prove a useful input that bypasses it. Keep the same quantifiers and the same consumer unless you prove the replacement suffices. Identify what the correction must accomplish before relying on it. No presumption that a false step can be saved.

Run a cheap falsifier first with criteria fixed beforehand, including the example that broke the step where one exists. Re-test the applicable controls of ORIGINAL. A refutation ends the contradicted claim at its demonstrated scope. An equivalent reformulation, an unsupported extra premise or repetition of the failed method ends the attempt without a repair. Otherwise supply the proof, exact scope, comparison in both directions with the old obligation, responsible assumptions and first unproved step. Do not verify or replay the base, move just the bare coupling, or issue a novelty judgment.
~~~


## 3. What to do with the returns

**CITED governance.** §1’s choice of new probes is a judgment, subject to 0. The operative texts are the current owner brief, `FINISH.md:69–71,2426,2431,2599,2607`, `library/cmteq-owner-decisions-neon.md:65–69`, `committee-Y/opus/index.md:43–69` and the count correction in `library/next-plan-astra63-check.md:187–202`. Row 2491 and the present brief say one different-model check at top effort. I use that for this allocation. I do not edit or declare resolved the historical two-provider language in r8:55,87.

**ARGUED · apply these rules in order.**

1. **Authorize from 0.** The lead can send a cleared standalone question after its gate and the plan have been checked. A normalization error in the optional scalar realization need not invalidate the definitions using \(J\) directly. If the link from the pair to the full spectrum fails without a usable correction, suspend the dependent pairing and take a new decision. A standalone T or S+ explicitly cleared by 0 can still run. No spending a run on a renamed blocked seed. G1′ identifies the precise new handover or a physical discriminator. G2 is a real risk if a proposed shortcut turns the target into an old full covariance or trace threshold. G3 leaves sides free. Check those scopes before use. The present owner gives freedom to replace a gate for a better question, with reasons. I find no need to relax it to repeat a blocked brief.
2. **One check per return before use**, including a negative result, a redirected result and a repair. Save a fingerprint of the witness in the return — group and action, normalization, trajectory, periods, extraction, hierarchy, character, implementing tensor, limit order, additional assumptions. A universal result specializes to the other’s permitted choice. If one specifies a new choice, prove it lies in the other’s scope. If the choices are disjoint the conjunction stays open. A new proof supplied by a checker needs its own different-model check before use. Use C with the new proof as INPUT, gpt-6.3-astra max for a Claude author, Opus 5.5 max for an Astra author. No recursive checking of mere confirmations.
3. **What moves.** Require a proved new input with its actual use and assumptions, or a checked strict weakening on the same class with the same quantifiers. For a sufficient replacement \(W\) of a former premise \(P\), show both that \(W\) pays the consumer and \(P\Rightarrow W\), and demonstrate why \(W\Rightarrow P\) fails on the relevant class. An outside toy cannot supply that last step. Record a conditional theorem as conditional. A formal equivalence, a new coordinate for the remainder, a favorable simulation, and a calculation in another regime leave the physical obligation open. Distinguish a proved ingredient of (S) from any movement on (G). No band endpoint moves on this plan.
4. **Branches.** If only R holds, prioritize T on its admissible witnesses. If only T holds, keep its witness and exact good scales for the next decision on radiation. If both hold on one vacuum, immediately review the full-spectrum implication, the outstanding hypotheses and the same-theory map before allocating more work. Only a checked path through the crux can release the hold on base verification, which is outside this allocation. A checked Wilson-only counterexample to R or T on one witness ends only the assertion it contradicts. Reassess the witness and implications immediately. Failure on all admissible witnesses requires a new direction. If both merely stay open, finish S+ and any earned repair. No third physical proxy by default. An S+ proof is used exactly through its last justified comparison. A genuine scheme-independent discrepancy triggers review of that identification, without presuming that it rules out all Yang–Mills theories.
5. **Stops.** K1 requires an actual counterexample at the stated quantifiers. K2 is a failed proof step with room for correction, K3 a failed method. OPEN with no failed step is neither. Apply 13(c) as written — **two rounds of a line without a proved lemma at a named coupling in the band end that line** (K4). A scale, a running family or a conditional restatement adds no exception. Count §5 here as round one of R, the R dispatch as round two, T as one, row 2506 and S+ as two on that comparison if counted as one line. Carry earlier counts forward if a check identifies a continuation of a previous line. Never count checks, and do not reset a count by changing its title. K4 ends ordinary attempts. It leaves the truth of the claim open.
6. **Repair.** One eligible K2 or K3, including the last failure of a K4 end if K2 or K3, may receive P with the precise correction or changed style identified in FINDING. Require a surviving bound and a named consumer. Prefer a defect whose correction would finish a common-witness argument, then R, T, S+ in that order. If the problem in 0 is essential to dispatch and qualifies, spend this slot first on it and check with 4c. A failed repair ends the repaired line in this allocation. Other eligible repairs wait for a new decision. No ordinary encore for K1 or an open remainder. An exhausted budget is distinct from a refutation.
7. **Tests and review.** Before steering adversely, pin the exact test, version, scope and independent top-effort check under rule 14. A new adverse verdict used as a test must itself have that coverage. Use C on the pinned test with the model assignment of item 2 if needed. Until then keep affected routes live. The lead records applications and reopens everything rejected by a wrong test in registry order before more of that kind. This document makes no registry changes. Review at the first of a checked physical-scale or in-band discriminator with a consumer, a checked path, an obstruction changing the choice, a row 2340 trigger (new top-model crux return, concrete qualifying mechanism from a scan or row, owner target or gate change), exhaustion, or the reset. If none of the scientific triggers fires, take stock and retain the unanswered obligations. Do not automatically reconvene a committee or repeat the briefs.

## 4. Owner needs and handoff

**ARGUED.** None now. The assignment already supplies the access, model choices and decision authority. No paid resource would remove the missing inequality I can identify. I would go back to the owner for a finish-line ruling if (E), (F), (G) held and only a fixed finite perturbative order was established, as r8:88 specifies. Nothing here is near that contingency. The lead supplies only the stated wrapper and paths. Orders 0, R, T, S+, C and P are complete above. The plan stands on its own. The following is an author return for 0 to test.


## 5. First run started here · R · one scalar field and soft rotations

**Status.** This is the first analytic attempt, for the check in order 0. The actual lower bound R is **OPEN**. I obtain a normalized angular fusion, a bound with a *finite* arm and spatial window, and a conditional implication to the full spectrum. The finite-arm version gives an inequality for separated scalar four-point functions without assuming a simultaneous double OPE. I give the assumptions separately so that the check can remove a defective step without losing the others.

### 5.1 Falsifier first

**CHECKED by this author as a GUIDE only.** Predeclared in `ym4d-plan-2514/checkpoint.md`. In log time on prefixes of lengths 4, 8 and 16 I built the three-diagonal rest matrix from the scalar and traceless projections, read the off-diagonal entry, and compared its implied shear to the one supplied. For \(t^5(Z_D,Z_X)=(0,1),(1,0),(0,e^{-t}),(1,2)\) the required signs held. In particular the first profile gave mean \(K\) about \(-0.166667\), the last about \(-0.222222\) but positive after adding \(Z_D\). The magnitude for the damped profile decreased on each prefix. Reconstruction errors averaged below \(10^{-9}\). See `guide.py` and `guide.log` in the scratch folder. This is neither an upper nor a lower bound on Wilson. No real-data estimate follows. The light one-thread numerical guide ran with `nice` requested. The sandbox denied the priority change and the command continued. No heavy numerical job ran.

**PROVED · what the control means.** In the matrix with entries \(d/9+(x/2)(\delta_{ij}-1/3)\), the all-ones quadratic form is \(d\), the first difference has square \(x\), and the off-diagonal is \(d/9-x/6\). A spin-two rest measure \(d\rho_2=ds\) gives \(Z_X(t)=\int s^{3/2}e^{-t\sqrt s}ds=Ct^{-5}\) with \(C>0\) by scaling. Taking \(d\rho_0=0\) defeats R independently of \(c\). Conversely take \(d\rho_0=ds,\ d\rho_2=0\) for the failure of T alone. This uses the conventions stated below. No claim that either arbitrary spectral assignment is a full theory. In particular reflection positivity of the matrix supplies **no** desired lower sign. This rules out my first attempted inference from positivity alone.

### 5.2 Exact inputs

**CITED as conditional data.** This section uses OpenAI’s staged November Yang–Mills release. The theorem below uses the *content* of the following hypotheses. I did not replay the release or check the existence of a witness.

* **U, short distance.** Fix the selected character of a single `MatchedRefinement`, with translation-invariant separated correlations, the stated frame, Ward tensor, anomaly, OPE, correlation and product matching at order zero. See N/`PerturbativeMatching.lean:17–53` and N/`WilsonProof/Construction.lean:55–103`. Use the *same* Ward action as in frame equivariance. The finite group of signed axes including reflections acts there, N/`StressTensor.lean:10–12,57–92`, N/`PerturbativeMatching/Measurement.lean:21–50` and `lean/FormalConversion.lean:28–36`. The fixed grade-four sector has the ordinary simple adjoint colors, as for SU(2). Use connected correlations of centered fields at distinct points with the symmetry and smoothness of N/`CorrelationHierarchy.lean:124–158,177–197`. Normalize the empty correlation to 1. Dimension \(d\) below is the real dimension of the color Lie algebra.
* **V, spectral data.** For the stress calculations after fusion assume a positive-energy relativistic vacuum, symmetric Hermitian conserved implementing stress, a simple vacuum and the usual Euclidean time reading of the stress spectral measures. Spatial diagonals have a common Wick sign and the time diagonal the opposite sign, up to a common overall convention. For precision I specify the spectral form used in §5.4 as a hypothesis. This includes a tail condition and the possible null term. No assumption of a density, conformal infrared limit or finite inverse moment.
* **Q, action on the whole space.** For the full-gap conclusion assume the domain, charge, net and boundedness properties in §5.6 on the *same* theory. These are stronger inputs than a Euclidean flux identity at separated points. I do not import their verification for a selected November phase. The four-point inequality in §5.5 uses a separate, explicitly stated reflection-positivity input. R and T as stated in §2 use neither a scalar realization nor that extra four-point input.

**CITED · dependence on prior arguments.** The outside note at `_astra-thread/research/mass-gap/ym4d-20261215/parts/detect.md:14–88,104–117` gives a rotation and local-projection argument with the integrated shear option. Its status here is **unchecked**. I use it as the source of that method, with its hypotheses exposed, and give the needed argument in §5.6 for the same check as this attempt. I do not invoke its conclusion as an established result. The rest-frame convention can also be compared with BUILD:4664–4715. No statement about the outside worker’s later or current results is needed.

### 5.3 A scalar measurement of the implementing tensor

**PROVED conditional on U.** For any fixed exterior word \(A\) of separated fields, put
\[
 U_\mu(r,z)=D(z+r e_\mu/2)D(z-r e_\mu/2),\qquad
 V_{ij}(r,z)=\frac{\pi^2}{2}\,r^4\log^2(1/r)\,[U_i(r,z)-U_j(r,z)] .
\]
Here \(i,j\) can be any two different axes. There is a single scalar \(q(r)\to1\), independent of the word and its positions, such that for each fixed \(\epsilon>0\)
\[
 \left|\langle V_{ij}(r,z) A\rangle
 -q(r)\langle(J_{ii}-J_{jj})(z) A\rangle\right|
 \le C_{A,\epsilon,\delta}\, r^{1-\epsilon}\log^2(1/r).                \tag{1}
\]
The separation between spectator points and from the center must be at least the fixed \(\delta>0\). The bound is uniform even if their distances tend to infinity. No rate on \(q-1\) is used. For Hermitian real readings one can take real parts. The centered contrast has zero mean by rotation.

**Proof, field space.** Use the inverse-frame coordinates of the Maxwell sector, with \(M_r\) the measuring isomorphism through grade four. For each unoriented coordinate face \(B=\{a,b\}\), write \(f_B=|F_{ab}|^2\) in trace-normalized real colors, \(P=\sum_B f_B\), and
\[
 \tau_\mu=P/2-\sum_{B\ni\mu} f_B .
\]
These are Wick polynomials at a single insertion. The convention for the sign of \(\tau\) is exactly N/`FreeFields.lean:90–107`.

Here are the representation details behind the use of this frame. At weights at most four the only possibilities are a constant, a linear jet of order at most two, or two undifferentiated curvatures. The jet constraints are linear in space indices independently for each color. There is no invariant linear functional on the adjoint color space, since a fixed vector would commute with the Lie algebra and hence be central. The zeroth shell is an arbitrary antisymmetric form in each color, because a constant form satisfies both differential constraints. Independent sign flips eliminate products of different faces. The symmetric form of each remaining color square is a multiple of the invariant metric. Indeed the real and imaginary parts give real symmetric operators commuting with the adjoint action, and every eigenspace is an ideal. Simplicity forces each operator scalar. Thus the flip-invariant space is exactly the span of the unit and six independent \(f_B\). The full signed-permutation invariants are the unit and \(P\). An equivariant family indexed by one axis has only three coefficients, on the unit, the incident faces and the other faces, by the stabilizer of one axis. Taking axis differences leaves just one copy of \(\tau_i-\tau_j\). These conclusions also hold in the inverse measured frame. The signed action preserves the linear shell conditions by index substitution. The real inverse color metric exists by the trace normalization and surjectivity in N/`FreeFields.lean:20–56`.

For clarity, the measured unit and the designated unit at grade four agree as fields. To see detection on the interacting grade-four space, choose finitely many free separated spectator evaluations separating its inverse-frame coordinates. They exist by finite dimension and `FreeFields.lean:108–110`, successively decreasing the common kernel. Evaluate the same tests in the measured frame at scaled positions. By N/`ScalingLimits.lean:94–114` their matrix on a fixed basis tends to a matrix of full column rank. Some maximal minor therefore stays nonzero for all sufficiently small radii. Two grade-four units that delete their slots in every such evaluation coincide. This uses the two unit laws in U and avoids any inference of injectivity from the bare declaration of a label map.

Write \(\mathbf1\) for this unit. By the invariant-space calculation, the anomaly and equivariance,
\[
 M_rP=a(r)D+b(r)\mathbf1,\qquad
 M_r(\tau_i-\tau_j)=k(r)(J_{ii}-J_{jj}).                           \tag{2}
\]
The anomaly makes \(D\) independent of the unit. The stress limit in N/`ScalingLimits.lean:108–114` says \(M_r^{-1}r^4(J_{ii}-J_{jj})\to\tau_i-\tau_j\) in fixed coordinates. Thus the second line is nondegenerate for small \(r\) and \(k(r)/r^4\to1\). The one-point Maxwell limit gives \(b(r)\to0\).

**Proof, the leading coefficients.** At separation \(e_\mu\), \(4\pi^2\partial_i\partial_j G=-2\delta_{ij}+8\delta_{\mu i}\delta_{\mu j}\) for \(G(x)=1/(4\pi^2|x|^2)\). Insert this into the double curl of N/`FreeFields.lean:58–88`. The covariance on increasingly ordered faces is diagonal, with entries \(\sigma_{\mu B}/\pi^2\) times the color identity, \(\sigma_{\mu B}=1-2{\bf1}_{\mu\in B}\). The curl is antisymmetric in each pair, so the shell projections in the zeroth-jet coordinates act as the identity. Two contractions give \(12d/\pi^4\) for the free \(P,P\) correlation there. One contraction at separation \(\lambda e_\mu\) gives the grade-four term
\[
 \frac4{\pi^2\lambda^4}\sum_B\sigma_{\mu B} f_B
   =\frac8{\pi^2\lambda^4}\tau_\mu .                                \tag{3}
\]
There are two ways to pair both legs and four choices of a single edge. The finite checks are in §5.8. The centered measured covariance and the anomaly \(r^8\log^2(1/r)\langle DD\rangle\to 3d/\pi^4\) give
\[
 a(r)^2/(r^8\log^2(1/r))\longrightarrow4.                           \tag{4}
\]
This uses the bilinear Euclidean covariance and does not require choosing a square-root sign.

To transfer the Wick computation, we must identify (3) with the interacting reference’s order-zero **output**. By `lean/FormalConversion.lean:41–48,61–95` the order-zero field and inverse conversions are identity and only coupling power zero enters at order zero. The coupling goes to zero by the one-loop law. The compact order-zero correlation bound in N/`PerturbativeMatching/Correlations.lean:18–46` and the all-radii Maxwell limit therefore identify the zeroth graph correlations on every separated tuple with the free moments. N/`PerturbativeMatching/Reference.lean:11–45` uses the reader of `lean/MSOrdinaryOPE.lean:30–94`. For homogeneous \(P,P\) at shape \(\pm e_\mu/2\), take \(h=4,\ k=0,\ \lambda=e^{-u}\) in that reader. The exterior truncation is a sum of \(e^{(8-w)u}\) times log polynomials for \(0\le w\le4\), with error at most \(C(1+u)^L e^{3u}\) against each fixed separated exterior tuple.

Wick’s rule gives the same expansion through four with only the double contraction times the unit and (3). After a single internal edge, all other edges of that term end outside the shrinking pair or join exterior points. Taylor expansion of those smooth kernels about the center costs \(O(\lambda)\) times \(\lambda^{-4}\) for the former error. A term with no internal edge is bounded. This also works for any fixed external jets, as derivatives are away from their poles. If the two expansions first differed at weight \(w\), a detecting exterior tuple for a nonzero coefficient of its vector polynomial would produce a nonzero scalar polynomial. On dividing by \(e^{(8-w)u}\) all higher weights and errors tend to zero. A nonzero polynomial cannot tend to zero at \(+\infty\). Thus the outputs agree through four, in particular at \(u=0\). No equality between two higher-order renormalization procedures was used.

**Proof, removal of lower channels.** Use as measured input on each leg \(P-b(r)\mathbf1\), in free coordinates. Its physical value is exactly \(a(r)D\), by (2). These free inputs stay bounded and converge to \(P\). The uniform order-zero product bound in N/`PerturbativeMatching/OperatorProducts.lean:17–26,42–60` is uniform on bounded inputs, since its right side uses the product of their norms. Multilinearity of the leading term therefore gives the same limit for the measured output as for \(P,P\).

There is no need to assume individual OPE channels are covariant. For a pair in direction \(\mu\) at the origin average its through-four output over the finite signed permutation group, using the transformed pair in each summand and pulling the output back by the inverse Ward action. Use both orders of the pair if a sign reverses it. In spectator evaluations the rotated remainder has the same bound by covariance, permutation symmetry and the finite number of fixed transformed spectator labels. Slot permutations and translations of the coefficient follow also from N/`OPECoefficientLaws.lean:18–27`. The averaged outputs now form an exact equivariant family. Their leading limits are unchanged by (3) and frame equivariance. The difference of the \(\mu=i,j\) outputs in free coordinates is **exactly** \(h(r)(\tau_i-\tau_j)\) with \(h(r)\to8/\pi^2\), by the stabilizer argument. In particular an \(o(1)\) coefficient of a lower field cannot be magnified by the normalization.

Finally apply the physical remainder to two **fixed** \(D\) inputs, cutoff four. N/`CorrelationHierarchy.lean:59–88` gives \(O(r^{-3-\epsilon})\) uniformly at clearance \(\delta\). Inserting the finite output in a correlation agrees with the channel sum by the inclusion and multilinearity laws. For measured inputs the coefficient sum and the error both acquire \(a(r)^2\). Divide by it and multiply by \((\pi^2/2)r^4\log^2(1/r)\). The coefficient on the stress difference is exactly
\[
 q(r)=\frac{\pi^2}{2}\,r^4\log^2(1/r)\frac{h(r)k(r)}{a(r)^2}\to1 .
\]
This proves (1), including the uniformity assertion. \(\square\)

**PROVED under U · successive fusion.** At fixed centers \(z=(x,t),0,\ t>0\), form the double contrast \(V_{14}(r,z),V_{24}(s,0)\), replacing the four-\(D\) moment by its fourth cumulant. First let \(r\downarrow0\) at fixed \(0<s<t/4\), then \(s\downarrow0\). The product of within-pair means cancels by rotation. Cross products of two-point functions stay smooth in the first limit and vanish after its normalization. Centering removes all singleton partitions. Apply (1) first with the two fixed spectators and then with one stress spectator. The result is \(\langle Y_1(z)Y_2(0)\rangle_c\). Reversing the successive limits gives the same answer. Only then perform the Gaussian spatial projection. The constants in (1) can depend on clearance. This proof does **not** put \(r=s\) in two successive remainders.


### 5.4 What survives at zero spatial momentum

**Hypothesis V in detail.** Work with connected stress measures, removing the vacuum atom. Use momentum waves \(e^{ik\cdot x-tE}\), \(E=\sqrt{s+|k|^2}\), \(s>0\). Assume the usual massive-orbit decomposition with nonnegative measures \(\rho_0,\rho_2\) in mass squared, finite near zero with polynomial growth at infinity. For spatial symmetric test matrices \(Q\) in the rest frame the quadratic form before \(d^3k/(2E)\) is
\[
 s^2\{|\operatorname{tr}Q|^2d\rho_0(s)+
  [\operatorname{tr}(Q^*Q)-|\operatorname{tr}Q|^2/3]d\rho_2(s)\}.
\]
Time components vanish at rest. Boost as a symmetric tensor. Allow a massless contribution given by the square of \(p_\mu p_\nu\) times a finite nonnegative constant and the null shell measure. Treat this precise form and the Wick continuation as inputs. It is enough to use the corresponding upper bounds on a null term if its curl vanishes. These assumptions are visible even if a different construction supplies the fields.

**PROVED under V.** Write \(Z^L\) for the integral in §1.2 before its limit. For all pairs of diagonal linear combinations and \(t\ge1,L\ge1\),
\[
 |Z^L_{AB}(t)-Z_{AB}(t)|\le C_{AB} L^{-2}.                           \tag{5}
\]
In particular
\[
 Z_D(t)=\tfrac92\!\int s^{3/2}e^{-t\sqrt s}d\rho_0,\qquad
 Z_X(t)=\!\int s^{3/2}e^{-t\sqrt s}d\rho_2,\qquad
 K(t)=Z_D(t)/9-Z_X(t)/6.                                           \tag{6}
\]

**Proof.** Put \(m=\sqrt s,\ u=|k|\). For \(u>0\) write \(n=k/u\). The spatial part of the boost on a rest leg is \(I+(E/m-1)nn^t\), its temporal row is \(\pm(u/m)n^t\). Each diagonal component on a rest tensor therefore has a test matrix differing from its rest value by \(O(u^2/s)\), since \(2(E/m-1)+(E/m-1)^2=u^2/s\). The error in the quadratic or polarized numerator, including \(s^2\), is bounded by \(C(su^2+u^4)\) against \(d\rho_0+d\rho_2\). After division by \(2E\) and damping this costs at most \(C(u^2m+u^3)e^{-tm}\). Changing the rest multiplier \(e^{-tm}/m\) to \(e^{-tE}/E\) costs, including \(s^2\), at most \(Cu^2m(1+tm)e^{-tm}\), by the derivative bound at \(m\) and \(E-m\le u^2/m\). Both estimates integrate uniformly for \(t\ge1\). The null contribution is \(O(u^3)\). All Fourier integrations at each fixed positive time are justified by the same polynomial bounds and exponential damping, with constants allowed to depend on time below 1. The spatial Gaussian becomes the probability density \(L^3(2\pi)^{-3/2}e^{-L^2u^2/2}\) in \(k\). Its moments of orders two and three prove (5) and give the rest reading even in the presence of arbitrarily small masses.

At rest the trace tests the identity and the shear tests \(\operatorname{diag}(1,-1,0)\). For a second derivation of the sign, let \(a,b\) be the common diagonal and off-diagonal covariances of the three \(Y_i\) at rest. Then \(b=K,\ Z_D=3a+6b,\ Z_X=2(a-b)\). This proves (6). In particular \(K\le Z_D/9\), an **upper** bound. The missing R inequality points the other way. \(\square\)

**PROVED · sufficient input for the shell form in V.** One can replace the specific shell ansatz by a positive tempered matrix measure of connected symmetric stress components on the closed future cone, with tensor covariance, transversality in both slots and no atom at the origin. Keep the separate requirement that this measure gives the Euclidean readings. Here is a derivation to address a possible hidden assumption about small masses.

For \(s>0\) use \(p=\sqrt{s}\,\xi\) on the future unit hyperboloid. Restrict \(s\) to any Borel interval compactly inside \((0,\infty)\) and push the matrix measure to \(\xi\). The result is locally finite, Lorentz covariant and transverse to \(\xi\). Also consider separately the nonzero future null cone without rescaling. Each is a transitive smooth orbit. Use the invariant volume \(d^3\xi/(2\xi^0)\) or \(d^3k/(2|k|)\), obtained by integrating the positive-time mass-shell delta measure in the time coordinate.

On either orbit such a matrix measure has a smooth tensor density. Indeed average its equal covariant translates over a nonnegative smooth compactly supported probability on the connected Lorentz group. For an input point \(v\), push that smooth weight, with the smooth tensor matrices on both sides, through \(g\mapsto gv\). In local coordinates \((g,v)\mapsto(gv,v)\) is a submersion, since the group velocities span the orbit tangent plane. In a chart given by the submersion theorem the pushforward integrates a smooth weight over the surplus coordinates. On a compact output patch only a compact set of input points contributes, by compact group support. A finite partition of unity there gives a smooth kernel with bounded derivatives of every fixed order. Integrating it against the original locally finite measure proves the assertion. Equality of the continuous densities now gives pointwise covariance and transversality. This argument works for singular measures in the radial variable.

At \(\xi=(1,0,0,0)\) only the spatial symmetric tensor remains. Invariance under spatial rotations gives precisely the trace and traceless forms in V. Half turns separate the three off-diagonal lines from each other and from the diagonal subspace. Signed permutations give common diagonal and off-diagonal coefficients in the covariance of diagonal entries and equal norms on the three other lines. A rotation through 45 degrees identifies a diagonal difference with twice the corresponding off-diagonal entry. These facts give the two nonnegative coefficients. As functions of the radial set they are measures, since testing the trace and a diagonal difference in the inverse-boosted frame and integrating over a fixed unit-volume patch recovers them up to fixed positive factors. Call them \(\nu_0,\nu_2\). Since \(d^3 k/(2E)=s\,d^3\xi/(2\xi^0)\), the conventions in V amount to \(d\rho_i=s^{-3}d\nu_i\). Equality on radial intervals and orbit patches determines the product formula and exhaustion removes the radial cutoff.

On the null orbit fix \(p\ne0\). The range of the positive density is a finite-dimensional unitary module for its stabilizer in the metric obtained by transporting the ordinary metric through the positive square root on the range. Indeed \(B=gBg^*\) in the tensor representation gives that assertion on \(\operatorname{ran} B\). The subgroup of null translations acts trivially. To see this choose a null frame \(p,q,e_1,e_2\) with \(p\cdot q=1\), \(e_i\cdot e_j=-\delta_{ij}\), and the other cross products zero. The transformations fixing \(p\) and taking \(e_i\mapsto e_i+a_i p,\ q\mapsto q+\sum a_i e_i+|a|^2p/2\) preserve the metric. They are unipotent also on symmetric tensors. A unitary unipotent operator is the identity. Transversality puts the range in symmetric products of \(p,e_1,e_2\). Invariance under every \(a\) forces the transverse-transverse coefficients to vanish by inspecting the terms linear in \(a\) along \(p e_i\), then the mixed coefficients by inspecting \(pp\). Only \(pp\) remains. This gives exactly the allowed null term.

Finally, the \(00,00\) entry of the massive measure on a spatial annulus \(1\le|k|\le2\) has weight \(|k|^4(d\rho_0+\tfrac23d\rho_2)\,d^3k/(2E)\) by the same boost. Local finiteness of the original measure therefore implies finiteness of both \(\rho_i\) down to zero. Tempered polynomial growth on larger energy balls gives the same property at infinity, losing at most a factor \(C(1+\sqrt s)\) at the upper endpoint. Thus the bounds at the massless edge in (5) and (12) need no unmentioned spectral regularity. \(\square\)

**CITED · exact boundary of this use.** N/`VacuumReconstruction.lean:35–40,50–87,92–111,141` specifies the Wick signs, stress covariance, conservation, compact-test charge action and phase adjoints. The preceding argument is conditional on the stated spectral reading. This leaves open the power-domain and local-net assumptions used next.


### 5.5 A finite-separation bound and a failed sign argument

**PROVED under U and V.** Set \(L=t^3\) and \(r=(1+t)^{-32}\) in fixed units for \(t\ge1\). The exponents are disposable. Let \(G(t)=\operatorname{Re} Z^L_{V_{14}(r),Y_2}(t)\), the separated mixed three-point reading. Then for all sufficiently large \(t\) and \(\lambda(t)=\operatorname{Re}q(r)\to1\),
\[
 |G(t)-\lambda(t)K(t)|\le e(t),\qquad
 e(t)=C\big[t^{-6}+t^9(1+t)^{-16}\log^2(1+t)\big],
 \qquad \int_1^\infty t^4 e(t)\,dt<\infty.                           \tag{7}
\]
Indeed (1) with \(\epsilon=1/2\) costs at most a constant times \(L^3 r^{1/2}\log^2(1/r)\) after integration with the Gaussian. Apply (5). This is a bound uniform in *all late physical times* without a second shrinking spectator.

**PROVED · exact strength.** Replacing \(K\) by \(G\) in R, with the constant allowed to change, is equivalent. To see the difficulty with a signed average, write \(K=B-N\) with \(B=Z_D/9,\ N=Z_X/6\), both nonnegative. Eventually \(1/2\le\lambda\le2\), whence \(G\ge2K-3B/2-e\) and \(K\ge 2G-3B-2e\). The early compact interval contributes \(O(1/\log T)\) when finite. Alternatively start both integrals past the fixed small-arm threshold. Formula (7) controls only the conversion cost. It does not control the negative part that matters.

**PROVED · a one-sided four-scalar bound.** In addition assume reflection positivity on the indicated separated time slices, with the quadratic forms for the Gaussian averages finite. Equivalently for this argument it suffices that the reflected two-by-two Gram matrix of \(X\) and the equal-time spatial pair difference \(V_{12}\), with this Gaussian on the spatial difference, is positive. For a field reconstruction permitting such point limits this follows by testing with identical Gaussian translates on each side of the reflection plane, since convolution of two equal narrower Gaussians gives the displayed weight. Approximate point insertions by disjoint tests at positive and negative heights, and take the separated limit first on compact spatial supports. The stated finiteness or an integrable growth bound is needed when removing those supports. Define \(B_4(t)\) as \(Z^L_{V_{12}(r),V_{12}(r)}(t)\) with just the fourth cumulant of \(D\) in each expanded term. Both arms now have the **same** prescribed length. Then
\[
 B_4(t)\ \ge\ \lambda(t)^2 Z_X(t)-C'e_0(t),\qquad
 e_0(t)=t^{-6}+t^9(1+t)^{-16}\log^2(1+t)                             \tag{8}
\]
for all sufficiently large \(t\). In particular this is a lower bound on what the scalar fourth cumulant must carry in a hypothetical gapless theory obeying Q.

To prove it, evaluate the nonnegative squared norm of \(V_{12}-\lambda X\). Its mixed term is \(\lambda Z^L_{XX}\) up to the error from (1) with a single \(X\) spectator, taking real parts. Thus the full diagonal pair reading is at least \(\lambda^2 Z^L_{XX}\) minus twice the absolute mixed error times \(|\lambda|\). The within-pair disconnected term vanishes upon taking differences. Each remaining disconnected term is a product of two two-point functions at time \(t\), bounded in modulus by \(\langle D(0,1)D(0)\rangle^2\) by positivity of the spectral measure and \(t\ge1\). Their total integrated cost is \(O(L^3r^8\log^4(1/r))\), absorbed in (8). Use (5) to finish. This argument uses only a *single* OPE in the mixed term. It does not require control of the OPE error against a second small pair. \(\square\)

**ARGUED · use and failure.** A proof that \(\limsup M_T(B_4-C Z_D)\le0\) for some finite \(C\ge0\) would imply R by (8), (6) and eventual \(\lambda^2\ge1/4\). A vanishing lower mean for \(B_4\) alone would suffice for the spectral conclusion. Neither upper estimate follows from (8). In fact positivity allows the squared norm of the component orthogonal to \(X\) to be arbitrarily large at fixed mixed term. This defeats the proposed reverse use of the Gram matrix. It does not refute the Wilson bound. I have no strict weakening for this sufficient test. I would keep R in its less prescriptive form.


### 5.6 Why a missing logarithmic mean would exclude the full low spectrum

**PROVED conditional on V and Q below.** On a nontrivial vacuum space, if
\(m_*=\inf\operatorname{spec}(H|_{\Omega^\perp})=0\), then
\[
                   \liminf_{T\to\infty} M_T(Z_X)>0.                 \tag{9}
\]
The lower bound may depend on the theory and may be infinite. This assertion concerns a single phase. A gap for just the subspace generated by a scalar would be insufficient.

**Q, precise extra hypotheses.** Use a strongly continuous covariant local theory in \(3+1\) dimensions, joint spectrum in the closed forward cone, unique vacuum, dense compactly smeared word vectors in the common power domain and in the rotation generator domains. In Minkowski notation write \(j_i=T_{0i}\), \(W_{ij}=\partial_i j_j-\partial_j j_i\), \(P_b=1_{[0,b]}(H)\). Assume the following.

1. The Hermitian point forms \(W_{ij}\) are translation covariant, with spatial derivatives given by momentum commutators on bands and \(\|P_b W_{ij} P_b\|\le C(1+b)^p\) for fixed \(C,p\). Compact smooth time smearings at spatial points act on the power domain, are closable there and have closures affiliated with a covariant local von Neumann net in every double cone containing their support. Local bounded operators act cyclically in union. Assume ordinary locality for the field commutators used below.
2. The moments with weight \(-|x|^2/2\) of these curls implement rotations in commutators with the smeared curls and compact words, on the power domain, after spatial cutoff outside the causal shadow. This is the rotation charge since integration by parts gives \(x_i j_j-x_j j_i\). Assume the charge identity for every compact smooth time average of mass one, and the corresponding constant distribution in time on words. The stress generates rotations on the **whole** space under discussion.
3. The commutators against bounded-energy bras and word vectors are tempered distributions. Products and adjoint words used on those vectors are defined with energy bounds allowing insertion and removal of intermediate band projections against Schwartz tests. The identity on a time-smeared spatial point may also be obtained via a justified radial point limit. These domain hypotheses cannot be replaced here by a formal integral of \(T\).

**Proof, rotation estimate.** Let \(N(b)=\max_{i<j}\|P_bW_{ij}P_b\|\) and fix \(d_0>\max(p,5)\). For \(0<A\le1\) put
\[
 U(A)= A^{-5}\sup_{A\le B\le1}(A/B)^{d_0} N(B).
\]
There is a theory-dependent \(a>0\) such that \(m_*<A/2\) implies \(U(A)\ge a\). To prove this, suppose \(U(A)\le1\). Use energy units \(H'=H/A\), fields \(F=A^{-5}W(\,\cdot\,/A)\) and projections \(P'_y=P_{Ay}\). Then \(\|P'_y F P'_y\|\le C'(1+y)^{d_0}\). Below one use compression, between 1 and \(1/A\) use \(U\), and above \(1/A\) use \(A^{-5}(1+Ay)^p\le C y^{d_0}\) there. For a fixed smooth even probability \(b\) supported in \((-1,1)\), the time average \(J'=F(b,0)\) satisfies \(\|J'P'_2\|\le C_b\) uniformly. On the output shell \([n,n+1)\) pull the phase \(e^{int}\) out of conjugation. The derivatives of the remaining exponentials on the output and input bands cost at most powers of 1 and 2. Integration by parts against \(b\) gives \(C_l(1+n)^{d_0-l}\) at any fixed order \(l\), summable for large \(l\). The same reasoning bounds any fixed output energy moment for a fixed time test.

Write \(x(u)=\max\|P'_u J'P'_u\|\). For distinct \(i,j,k\), the charge of \(F_{ij}\) rotates \(J'_{ik}\) at the origin into \(J'_{jk}\) up to a sign and a unit phase. The rescaling cancels in the quadratic spatial moment. Choose any fixed smooth probability supported in \((-1,1)\) and dilate it to width \(R\) for an additional averaging of the charge. For \(R\ell\ge1\) this test differs in time \(L^1\) by at most \(C_l(R\ell)^{-l}\) from a function with Fourier support in \([-\ell/2,\ell/2]\). In undilated coordinates multiply the Fourier transform by a smooth cutoff equal to one up to \(R\ell/4\) and zero outside \(R\ell/2\). The discarded function and its second derivative have \(L^1\) norms smaller than every inverse power of \(R\ell\), which bounds the \(L^1\) norm after inversion. This polynomial version suffices.

Insert \(P'_{u+\ell}\) and its complement between both orders of the commutator. For \(0<u,\ell\le1\) the first term costs at most \(2x(u+\ell)^2\) at each spatial point, by translation invariance of the compression norm. On the complement the frequency-cut average has zero block to the band \(P'_u\), since their energies differ by at least \(\ell\). The cost of its removal is \(O_l((R\ell)^{-l})\) by the full output bounds just proved and their adjoints. Perform the split inside the causal ball for the original compact average, of radius \(R+2\). Integrating with the quadratic weight gives
\[
 x(u)\le C_l R^5\{x(u+\ell)^2+(R\ell)^{-l}\}\qquad (R\ge4).          \tag{10}
\]
No locality of a frequency-cut field was asserted.

For explicit iteration set \(u_n=(1+2^{-n})/2,\ \ell_n=u_n-u_{n+1},\ R_n=D_0\,2^n/\ell_n\). Then \(x_{n+1}\le K b_0^n(x_n^2+D_0^{-l}2^{-ln})\), \(b_0=2^{10},\ K=C'_l D_0^5\ge1\), with \(x_n=x(u_n)\). Fix \(l>20\) and increase \(D_0\ge1\) until \(D_0^{-l}\le(2Kb_0)^{-2}\). If \(x_0\le(2Kb_0)^{-1}\), substitution gives \(x_n\le(2Kb_0)^{-1}b_0^{-n}\) by induction. Hence \(x(1/2)=0\). Since \(x_0\le U(A)\), a sufficiently small envelope kills this compression. The map on the \(H'\le1/2\) band averaging conjugation against \(b\) differs from the identity in operator norm by at most \(\int |t|b(t)dt<1\) by differentiation on the band. It is invertible. Thus \(P_{A/2} W_{ij}P_{A/2}=0\) for each curl.

Why this kills the whole band takes another argument. Set \(a_0=A/2\), \(0<e<a_0\), \(\psi\in P_e\mathcal H\). In \(\langle\psi,[W(t,x),Y]\Omega\rangle\) for a compact word \(Y\), the first ordering has time frequencies \(\le e-a_0\) and the second \(\ge a_0\) in the convention \(e^{it\omega}\). Intermediate energies at most \(a_0\) drop out by the zero compression in both orders. On bounded intermediate bands the assertion follows by the joint spectral representation, then by Q on removing the bands. Multiplying by a compact spatial cutoff preserves the frequency hole. To take the spatial moment against any Schwartz time test one may insert a smooth spatial cutoff in \(x/\sqrt{1+t^2}\) equal to one on the causal shadow \(|x|\le R_Y+|t|\). The polynomially weighted test so obtained is Schwartz and the additional increasing fixed spatial cutoffs tend to one on it in Schwartz seminorms. Locality therefore preserves the frequency hole in the limit. The moment is constant in time by Q, hence zero. For \(\psi\) also in the rotation domain this implies its rotation generator annihilates \(\psi\) by density of the words. Domain vectors are dense in the band, which reduces rotations. Thus all rotations act trivially there. Covariance forces the momentum vector to vanish there. With positive energy and zero spatial momentum any nonidentity pure boost gives disjoint spectral support, contradicting strong continuity for a nonzero vector. Only the vacuum remains for all \(e<a_0\). This proves the envelope assertion.

**Proof, comparison with a vacuum vector.** In rescaled units let \(F\) be any such Hermitian local form with \(\|P_1FP_1\|=1\) and \(\|P_y F P_y\|\le C_0(1+y)^{d_0}\) for the *same* \(C_0,d_0\). I claim that \(\|P_L F\Omega\|\ge c_0>0\) for some uniform finite \(L\). The following local estimate is the key. For a Hermitian contraction \(Q_0\) localized in a double cone of radius \(r\),
\[
 \|P_E(Q_0-\omega(Q_0))P_E\|\le C E r .                             \tag{11}
\]
Here \(\omega\) is the vacuum. Smooth \(Q_0\) by a fixed spacetime probability rescaled to radius \(r\), obtaining \(B\). This costs \(O(Er)\) in compression by the forward cone, preserves the mean, enlarges the cone by a fixed factor and gives translation derivatives of norm \(O(1/r)\) by differentiating the kernel in \(L^1\).

For \(E>0\) average spatial translates of \(B\) against \(l_R(z)=R^{-3}l(z/R)\) for real Schwartz \(l\) with Fourier transform one on the ball of radius three. The result \(B_R\) has the same compression at \(R=1/E\) because momenta in the band differ by at most \(2E\). This multiplier assertion follows first for step approximations to the spectral resolution on the bounded band and then by dominated convergence against \(l_R\). As \(R\to\infty\), \(B_R\to\omega(B)1\) strongly. On the vacuum this follows from the spectral theorem and uniqueness of the spatially invariant vector proved by the boost argument. On local vectors commute their bounded local operator past the average, with an error tending to zero since only a bounded spatial region contributes. Use cyclicity and uniform boundedness.

Let \(C_i\) be the same average with extra factor \(z_i/R\). Differentiation in \(R\) and integration by parts express \(\partial_R B_R\) as the sum of momentum commutators \(i[P_i^{\rm mom},C_i]\) up to the translation convention. For \(K_\pm=H\pm P_i^{\rm mom}\ge0\),
\(\|[C_i,[K_\pm,C_i]]\|\le C r^2/R^3\).
Indeed the two centers must be within \(O(r)\) by locality, the weights have bounded \(L^1\) norms and supremum \(O(R^{-3})\), and a translation derivative costs \(O(1/r)\). Translation smoothness makes the commutators bounded and preserves the generator domains, also under \(e^{ivC_i}\) by its power series. The expectation of \(K_\pm\) along \(e^{ivC_i}\xi\), \(\xi\) a unit vector in \(P_E\), is nonnegative, initially at most \(2E\), with second derivative bounded by this double commutator. A quadratic upper Taylor bound for both signs of \(v\) forces the absolute initial slope to be at most \(C\sqrt E\,r/R^{3/2}\). Subtract the two signs, integrate from \(1/E\) to infinity and take the supremum of the absolute diagonal forms. This proves (11), with \(E=0\) immediate.

Choose \(r\) small so that (11) at \(E=2\) costs at most \(1/4\). Take a fixed real smooth time probability \(q_0\) supported inside \((-r/4,r/4)\) narrow enough that \(V_0=F(q_0,0)\) has unit-band compression norm at least \(3/4\), by the same conjugation bound as above. Pick a unit \(\psi\in P_1\) with \(v=V_0\psi,\ \|P_1v\|\ge1/2\). The shell estimate gives a common bound on \(\|v\|+\|Hv\|\). Choose a continuous energy cutoff \(0\le\chi\le1\), one on \([0,1]\), zero above 2, and put \(w=\chi(H)v\).

Here the positive-energy condition gives a useful finite approximation. Transforms of smooth time tests supported in \((-r/4,r/4)\) are dense in \(C_0([0,\infty))\). Otherwise by Hahn–Banach and the measure representation of the dual a nonzero finite measure annihilates them. Its Fourier transform vanishes on this interval, is continuous up to the boundary and holomorphic in the upper half-plane with the positive sign convention. Reflection through the interval and uniqueness make it identically zero, contradicting uniqueness of the Fourier transform. Approximate \(\chi\) uniformly, then approximate the resulting time integral on \(v\) by a finite sum using \(\|Hv\|\) for the error. Thus \(w\) lies within \(1/16\) of \(\sum_{j=1}^n c_j e^{it_jH}v\), with fixed coefficients and times \(|t_j|<r/4\), uniformly in all the forms under consideration.

Let \(V_j\) be the closed translated \(V_0\) at \(t_j\). The positive closed form \(\sum_j\|V_j^*\xi\|^2\) on the intersection of adjoint domains is densely defined since it contains the power domain. Completeness in the sum graph norm follows from closedness of each adjoint. Its positive operator \(S\) is affiliated with the radius-\(r\) algebra by invariance of the form under commutant unitaries. Thus \(Q_0=1_{[\eta^2,\infty)}(S)\) is local. By duality \(\|(1-Q_0)V_j\xi\|\le\eta\|\xi\|\) on the domain, and
\(\omega(Q_0)\le n\|V_0\Omega\|^2/\eta^2\), since the adjoints agree with the Hermitian fields on the vacuum. Take \(\eta>0\) with \(\eta\sum|c_j|\le1/16\). Each \(e^{it_jH}v=V_j e^{it_jH}\psi\). It follows that \(\|(1-Q_0)w\|\le1/8\). Since \(P_2w=w,\ \|w\|\ge1/2\), the normalized expectation of the projection is at least \(1-(1/4)^2\), in particular at least \(3/4\). Equation (11) forces \(\omega(Q_0)\ge1/2\). Hence \(\|V_0\Omega\|\) has a common positive lower bound. The shell estimate makes its high-energy tail uniformly small for large fixed \(L\), and \(|\widehat q_0|\le1\) proves the claim for \(P_L F\Omega\).


**Proof, the logarithmic cost.** Suppose \(m_*=0\). Pick \(B\in[A,1]\) attaining at least half the supremum in the envelope. Then
\[
 N(B)\ge(a/2)B^5(B/A)^{d_0-5},\qquad
 N(By)\le 2y^{d_0}N(B)\quad (1\le y\le1/B).
\]
For \(y>1/B\) use the original polynomial bound divided by \(N(B)\ge(a/2)B^5\), and below one use projection. Thus in \(H/B\) units a maximizing curl divided by \(N(B)\) meets the uniform hypotheses of the vacuum comparison. We have
\[
 c N(B)^2\le\sum_{i<j}\|P_{LB}W_{ij}\Omega\|^2
            \le C_L B^{10} h(1/B),\qquad
 h(v)=v^4\int_v^\infty Z_X(u)\,du .                                 \tag{12}
\]
Indeed align \(k\) with axis one. On a massive orbit the two transverse currents are, up to signs, \(u_k/\sqrt s\) times the rest \(12,13\) entries with \(u_k=|k|\). The curl supplies a further \(u_k\). Each off-diagonal rest test has traceless square \(1/2\). The scalar and null parts are longitudinal. The sum of curl measures is therefore \(u_k^4 s\,d\rho_2(s)d^3k/(2E)\). Under \(E\le LB\) the spatial integral of \(u_k^4/(2E)\) is at most \(C_L B^6\) by \(E\ge u_k\). Also \(s\le (LB)^2\), so \(e^{-\sqrt s/B}\ge e^{-L}\). By (6) and positivity, \(h(v)=v^4\int s e^{-v\sqrt s}d\rho_2(s)\). This proves (12).

Put \(T=1/A,\ v=1/B,\ \alpha=2d_0-10>0\). For **each** \(T\ge1\) there exists \(1\le v\le T\) with \((v/T)^\alpha h(v)\ge c_1>0\). By monotonicity of \(h(v)/v^4\) the integral of \((u/T)^\alpha h(u)\,du/u\) on \([v/2,v]\) is at least \(c_2>0\). Integrate the enlarged interval \([1/2,T]\) in \(dT/T\) from 1 to \(R\). Tonelli and \(\int_{T\ge u}(u/T)^\alpha\,dT/T=1/\alpha\) give
\[
 \int_{1/2}^R h(u)\,\frac{du}{u}\ge c_2\alpha\log R .
\]
A sharp endpoint could spoil a naive comparison to the undelayed mean. Set \(R=\sqrt S\). For the part of \(h\) with inner time \(w\le S\), swapping the integrals gives at most \(\tfrac14\int_{1/2}^S w^4 Z_X(w)dw\). The remainder is at most \(S^2\int_S^\infty Z_X(w)dw/4=O(1)\), since \(Z_X(w)\le Cw^{-3}\) for \(w\ge1\). This last estimate follows by bounding \((w\sqrt s)^3e^{-w\sqrt s/2}\) uniformly and integrating \(e^{-\sqrt s/2}\) against the measure in V. Removing the fixed initial interval proves (9). \(\square\)

**PROVED · conclusion of the conditional chain.** Equation (6) and the two limits in §1.2 contradict (9) if \(m_*=0\). Nontriviality excludes infinite mass. Conversely a positive gap on the full space makes both rest autocorrelations exponentially small by the spectral representation, e.g. by pulling the exponential above time one out at the positive threshold. In (6) a positive measure on masses below that threshold would give states in the forbidden energy interval at small spatial momenta, which rules out such a measure. This gives a conditional detector. The conjunction retains gap strength. A failure of Q on a chosen witness leaves (1), (5) and (8) at their own stated scopes.


### 5.7 An obstruction in the matched theory itself

**PROVED under U and V · short-distance answer for R.** Put
\[
 I=(2\pi)^{-3}\int_{\mathbb R^3}(1+|y|^2)^{-4}\,d^3y,\qquad
 \ell=\log(1/t).
\]
The following limits hold on the **same selected fields** as \(t\downarrow0\):
\[
 t^5\ell^2 Z_D(t)\to 3dI/\pi^4,\qquad
 t^5Z_X(t)\to (4dI/\pi^4)(6/5),\qquad
 \boxed{\displaystyle\frac{K(t)}{\ell^2 Z_D(t)}\to-\frac4{15}}.       \tag{13}
\]
In particular for each finite \(c\), \(K(t)+cZ_D(t)<0\) for **every sufficiently small physical time**. A sign principle valid unchanged from the ultraviolet onward would be false even on this matched vacuum. This is relevant to R because it shows which scale information such a proof must use. A fixed negative short interval costs only a finite amount at any fixed positive lower cutoff. It says nothing decisive about the large-time mean in R.

**Proof, passage to an infinite spatial integral.** At Euclidean distance \(w\le1\) the connected diagonal correlations are bounded by \(Cw^{-8}\) by the compact all-radii limit for two marked stresses, smoothness away from zero and bounded means. At \(w\ge1\) they are bounded by \(Cw^{-6}\). For the latter rotate to the time axis, bounding all the rotated components by the finite sum of their absolute bounds. In V each component there has a numerator bounded by \(C E^4\) against the sum of the two measures, since every boosted rest leg costs at most \(CE/\sqrt s\). The null numerator has the same bound. After division by \(2E\), bound \(E^3e^{-wE/2}\) by \(Cw^{-3}\). Use \(E\ge(|k|+\sqrt s)/2\) for the other half of the exponential and integrate, gaining \(Cw^{-3}\) from spatial momentum and a uniform bound in mass. These estimates also justify dropping the Gaussian by dominated convergence at each fixed \(t>0\).

Set \(x=ty,\ R_y=\sqrt{1+|y|^2}\). After multiplication by \(t^8\), the resulting point integrand is bounded by \(C R_y^{-6}\) for \(t\le1\). For the trace with the extra \(\ell^2\), first restrict to \(R_y\le t^{-1/2}\). There \(\log(1/(tR_y))\ge\ell/2\), and the centered anomaly gives the integrable bound \(C R_y^{-8}\) for small \(t\). On the omitted tail the cruder bound integrates to \(O(\ell^2 t^{3/2})\). This proves the first limit and allows use of the Maxwell point limit for the shear. The limits are for the correlation of the actual fixed stress, since the marked inputs in N/`ScalingLimits.lean:94–114` are exactly \(t^4J\).

**Proof, the shear integral.** For \(n=(y,1)/R_y\) let \(S=1-2nn^t\). Differentiating the Green function in (3) at a general point gives face covariance
\[
 (\delta_{\mathrm{color}}/\pi^2 R_y^4)
     (S_{ak}S_{bl}-S_{al}S_{bk})
\]
between faces \(ab,kl\). Indeed the Hessian after multiplication by \(4\pi^2 R_y^4\) is \(-2\delta_{ij}+8n_i n_j\), and the quartic terms cancel in this minor. Write \(A=\operatorname{diag}(-1,1,0,0)\). The coefficient of face \(ab\) in the free shear is \(A_{aa}+A_{bb}\). On two-forms this is the operator \(L_A(v\wedge w)=Av\wedge w+v\wedge Aw\). Conjugating by the orthogonal action of \(S\) gives \(L_{SAS}\). The two Wick pairings thus give
\[
 C_X^{\rm free}(y,1)=\frac{2d}{\pi^4R_y^8}\operatorname{tr}_{\wedge^2}(L_A L_{SAS})
 =\frac{4d}{\pi^4R_y^8}
   [\,2-4(n_1^2+n_2^2)+4(n_1^2-n_2^2)^2\,].
\]
In the trace only diagonal entries of the second operator contribute. The sum of the face weights incident to \(i\) is \(2A_{ii}\) because \(\operatorname{tr}A=0\). The remaining ordinary trace is \(\operatorname{tr}(ASAS)\), yielding the displayed bracket.

Normalize integration against \(R_y^{-8}d^3y\) to a probability. Integrating \(\partial_i(y_i R_y^{-8})\) gives \(\mathbb E n_i^2=1/8\) for spatial \(i\). Integrating \(\partial_i(y_i y_j^2 R_y^{-10})\) gives \(\mathbb E n_i^2n_j^2=(1+2\delta_{ij})/80\). All boundary fluxes tend to zero by their displayed decay. The average bracket is \(6/5\), as checked in `Probe.radial_coefficients`. This proves the second limit. Equation (6) gives the last. \(\square\)

**PROVED · which side of the trace integral is paid.** Equation (13) implies
\(\int_0^{t_0}t^4 Z_D(t)\,dt\sim (3dI/\pi^4)/\log(1/t_0)\) as \(t_0\downarrow0\). It also implies a cutoff-free radial version of T under U and V. For \(C_D(w)=\langle D(w e_4)D(0)\rangle\),
\[
 {\rm T}\quad\Longleftrightarrow\quad
 \liminf_{R\to\infty}\frac{\int_0^R w^7 C_D(w)\,dw}{\log R}=0.          \tag{14}
\]
Indeed \(C_D\ge0\) by the time-axis spectral representation and Euclidean invariance. In the strip \(0<t<T\) the \(t^4\) integral over space contains the entire positive-time hemisphere at \(w\le T\), with positive angular factor \(\int_{n_4>0} n_4^4\,d\omega\). It is bounded above through \(w\le T^2\) by that same angular factor times the longer radial integral, in each case including the fixed Fourier normalization. Beyond \(T^2\), for large \(T\) the spatial radius exceeds \(T^2/2\), so \(C_D(w)\le Cw^{-6}\) bounds the tail by \(C T^5(T^2)^{-3}\). The near-zero integral is finite by the anomaly. Use \(T=\sqrt R\) for the reverse implication along a good radial sequence. This proves (14) without a contact-term assumption. It is an equivalent residual.

**CITED / ARGUED · comparison.** [Vladimir Procházka and Roman Zwicky, *On the Flow of the Box R Weyl-Anomaly*, §2.4, pp. 13–14](https://arxiv.org/pdf/1703.01239#page=14) discuss the fourth trace moment and its endpoint assumptions. Their convergence discussion is exactly where assuming an infrared conformal endpoint could import the desired information. No such assumption is made here. Unlike a convergent integral, T allows sublogarithmic divergence. The ultraviolet part follows directly from the stated matching. The infrared part remains unpaid.

**ARGUED · adverse tests and remaining scope.** For free Maxwell the same Wick calculation is exact at every scale, \(Z_X=(4dI/\pi^4)(6/5)t^{-5}\) and \(D=0\), so R fails and T holds. The anomalous normalization in (4) is absent there. Substituting a zero trace into both arms and then calling the zero answer a measurement of stress would be a false pass. Weak 4D U(1) with a Maxwell infrared stress would have this same sign problem if the rest asymptotics hold. I have not proved that infrared identification for the compact model. Weak 5D SU(2) has different shell volume, charge scaling and face representation. A fixed thin slab lacks the required full spatial orbit at arbitrarily large times. Neither is a four-dimensional vacuum test of (9). A coexistence mixture can retain a connected zero-energy atom after subtracting its overall mean. A tensor-product spectator can preserve both measured functions of the first factor while adding a continuum down to zero. Its rotations are then missing from Q. These scope checks leave the Wilson estimate open.

**OPEN · first physical step.** I cannot bound the negative part of \(K+c Z_D\) in logarithmic mean on the actual large-time Wilson vacuum for any fixed \(c\). No assumption-free passage from the short-distance data, from positivity or from (8) to that lower bound was obtained. The positive part has the elementary ceiling \((1/9+c)Z_D\). Thus if T holds, the entire unresolved cost on the same good endpoints is the negative part. The short-distance failure in (13) concerns the all-scales sign attempt only. R stays open. The quantitative hypotheses for (9) must be discharged or replaced before the conditional route gives a physical gap.


### 5.8 Exact computation record and limits

**CHECKED by Lean 4.36.0 kernel · arithmetic only.** `ym4d-plan-2514/Factors.lean` has 15 theorems. The current source corresponds to **angular.log**. The four-axis face table checks the differentiated kernel entries after clearing \(4\pi^2\), and the contractions and difference check the finite multiplicities and signs. The other statements cover integer coefficient identities in the rest projection and comparison, rational normalization and projection constants, exponent margins, the induced face trace and rational angular averages after the analytic integrations by parts. The integer linear identities check coefficients. Their real versions follow by the displayed algebra. No functional analysis, physical existence, sign at large time, adjoint-domain assertion or strict weakening is machine-certified. The proof terms use `decide +kernel` and `omega` in Lean with its standard library. No compiled decision evaluator, admitted goal or numerical proof. These kernel checks cover only this author’s arithmetic. The required different-model review is pending.

**CHECKED by this author · execution.** `kernel.zsh` serially used `~/.elan/bin/lean -j1 -M 4000 Factors.lean` inside the scratch folder. The three preflight logs `trial1.pre`, `final.pre` and `angular.pre` each show no active Lean or Lake in the user process listing and 70 percent free memory before launch. The shell denied `ps` and `top`, `pgrep` could not obtain the process list, and the graphical monitor was unavailable. A user-scoped `lsof` listing and `memory_pressure` supplied the preflight. All three Lean invocations exited successfully. The first two stages were intermediate versions, with a redundant `pairs` identity in the first, replaced by the explicit stress difference. Their logs follow for completeness.

**Verbatim `#print axioms` · current `angular.log`**

~~~text
'Probe.face_table' depends on axioms: [propext, Classical.choice, Quot.sound]
'Probe.two_contractions' depends on axioms: [propext, Classical.choice, Quot.sound]
'Probe.one_contraction' depends on axioms: [propext, Classical.choice, Quot.sound]
'Probe.normalization' does not depend on any axioms
'Probe.rest_identity' depends on axioms: [propext, Quot.sound]
'Probe.rest_projector' does not depend on any axioms
'Probe.stress_difference' depends on axioms: [propext, Classical.choice, Quot.sound]
'Probe.profile_weights' does not depend on any axioms
'Probe.lower_comparison' depends on axioms: [propext, Classical.choice, Quot.sound]
'Probe.window_exponents' does not depend on any axioms
'Probe.shell_exponents' does not depend on any axioms
'Probe.projection_constants' depends on axioms: [propext, Classical.choice, Quot.sound]
'Probe.induced_trace' depends on axioms: [propext, Classical.choice, Quot.sound]
'Probe.radial_coefficients' depends on axioms: [propext, Classical.choice, Quot.sound]
'Probe.logarithmic_tail' depends on axioms: [propext, Classical.choice, Quot.sound]
~~~

**Verbatim · preliminary `trial1.log`**

~~~text
'Probe.face_table' depends on axioms: [propext, Classical.choice, Quot.sound]
'Probe.two_contractions' depends on axioms: [propext, Classical.choice, Quot.sound]
'Probe.one_contraction' depends on axioms: [propext, Classical.choice, Quot.sound]
'Probe.normalization' does not depend on any axioms
'Probe.rest_identity' depends on axioms: [propext, Quot.sound]
'Probe.rest_projector' does not depend on any axioms
'Probe.pairs' depends on axioms: [propext, Quot.sound]
'Probe.profile_weights' does not depend on any axioms
~~~

**Verbatim · intermediate `final.log`**

~~~text
'Probe.face_table' depends on axioms: [propext, Classical.choice, Quot.sound]
'Probe.two_contractions' depends on axioms: [propext, Classical.choice, Quot.sound]
'Probe.one_contraction' depends on axioms: [propext, Classical.choice, Quot.sound]
'Probe.normalization' does not depend on any axioms
'Probe.rest_identity' depends on axioms: [propext, Quot.sound]
'Probe.rest_projector' does not depend on any axioms
'Probe.stress_difference' depends on axioms: [propext, Classical.choice, Quot.sound]
'Probe.profile_weights' does not depend on any axioms
'Probe.lower_comparison' depends on axioms: [propext, Classical.choice, Quot.sound]
'Probe.window_exponents' does not depend on any axioms
'Probe.shell_exponents' does not depend on any axioms
'Probe.projection_constants' depends on axioms: [propext, Classical.choice, Quot.sound]
~~~

**CHECKED by this author · files.** The output is `next-plan-2514.md`. The scratch directory `ym4d-plan-2514/` holds the six dispatch bodies, `extract.py` and `packet.log` for their exact text and hashes, `verify.py` and `verification.log` for packet checks, the checkpoint, guide, Lean source, toolchain selection, launch script and logs. The two public PDFs in `clay/` and `anomaly-source/` are source data only. The initially tried Clay May path failed. The linked June copy was available. I skipped base verification, construction replay and full physical simulation. I sent nothing, made no change to the record, and did not commit, push or post. Check 0 is the lead’s next action.

RESULT: PROVED conditionally the angular trace-pair identity and finite-window bounds (1), (7), (8), the spectral implication (9) under the extra stated inputs, and the ultraviolet coefficient (13). An all-scales lower sign fails under those inputs, and positivity alone gives no infrared lower sign. The first unproved physical step is R on one matched vacuum. T, the applicability of the full charge and locality hypotheses to that vacuum, the continued comparison (14) of row 2506 and then (21), and the Yang–Mills mass gap remain open. No strict weakening or endpoint move is claimed. One different-model check is due before use.
