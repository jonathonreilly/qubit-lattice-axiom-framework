# 2583 · What to run next

**Kenneth G. Wilson · the prompt I imagine he would give, in my words**

> Win by making two resolutions of the actual theory answer the same quantitative question. Build the comparison if it is missing.
>
> A late response can lose the states it needs to detect. Perturbation theory loses control at the crossover. A strong-coupling proof starts on the far side.
>
> Find a change the system must traverse, price every loss on the way to physical units, and try to break each estimate on a competing phase. Tell the team which calculation is worth doing even if the other one fails.

**Owner action required — none.** No purchase, new access or external action. I would keep the Clay problem. I would change the question for this decision. Asking first for a lower bound on a response conditioned on arbitrarily late occupied shells risks asking for the infrared conclusion as an input. Where, *before* requiring that conclusion, can we prove a change in the law of the actual fields that an ungapped theory need not share?

**ARGUED · Decision.** Commission a comparison between **two different cutoffs** and a measurement of the speed at which **thermally occupied Wilson levels** change with bare coupling. Keep the two budgets separate. Use the full thermal pressure as the common destination. Give each budget one focused attempt even if the other is open. Give the many-level tail a separate attack only if the results would join. Check this packet first. I would spend the reset on these questions, with actual calculations carried forward, and leave the late scalar lower bound alone.

## 1. What to run and why

### 1.1 What would count

**CITED.** Jaffe and Witten, [*Quantum Yang–Mills Theory*, §4, p. 6 including footnote 1](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6), describe the fields and short-distance tests as well as the gap. In the staged lane, denoted by LANE, see GOAL.md:12–26, library/cmtev-contract-r8.md:32–103 and library/cmtev-skeleton-r1.md:85–122. Below, file names without paths for lane notes are relative to LANE/library. The operational contract is **r8**, superseding the skeleton's §0. The later owner rule in FINISH.md:71,2599 applies to checks. The historical T0 inventory in assembly-status.md:3–15 is not the current endpoint ledger.

**ARGUED.** The Clay question is sound. The compressed version “OS or Wightman plus a gap” leaves the identification of the theory underspecified. Use one pure theory per compact connected group with simple nonabelian Lie algebra, including central quotients. Require the full gauge-invariant curvature and covariant-derivative family up to renormalization, its joint ultraviolet behavior including stress and OPE, and the positive-metric local relativistic theory with a unique cyclic vacuum. Require \(0<\inf\operatorname{spec}(H|_{\Omega^\perp})<\infty\) in that same theory. Retain r8's all-finite-orders sufficient reading and its deferral of borderline cases. A scalar sector, a fixed cutoff, a vanishing temperature times an unbounded physical side with no conversion, or an area law alone does not settle that question. Neither confinement nor an isolated one-particle pole is an extra target.

**CITED · Current position.** FINISH.md:73 is the yardstick. Its strong bare signed SU(2) figure is \(816009490/10^9\) on the stated even tori of minimum period 26. The effective-action classes have no certified weak handover. The weak endpoint is existential \(y_F>2^{2800}\). Neither moves here. The exact numbers hereafter define a test or occur in deductions, never an estimate of the physical gap.

**CHECKED by Claude Opus 5.6 at the stated scopes.** FINISH.md:2687–2690, next-plan-2579-astra63.md:56–75, next-plan-2579-astra63-check.md:13–28, plan-2579-L-astra63-check.md:8–16,211–280. L and U together are equivalent to the gap on that witness. The late occupied-shell lower bound after all losses is zero. A sufficiently thin trace spectrum would defeat L in a gapless phase. No one has shown that thinning or its negation there. Section 12 of that check supplies no premise here. U remains held.

**ARGUED.** I see a selection problem in the brief. A phase that has already become massive can satisfy a test on arbitrarily late occupied shells vacuously. I would ask for a bound in a window that the finite system must **actually traverse** when it loses a cold spectrum, and separately for the accuracy needed to move that information between resolutions.

### 1.2 The two numbers to beat

**DEFINITIONS · 2583.1.** Take pure, periodic, isotropic four-dimensional SU(2), defining representation, Haar probability on each link and one factor
\[
 \exp[-\beta(1-\operatorname{ReTr} U_p/2)]
\]
per geometric plaquette. Use all the states of the untwisted gauge-invariant Wilson transfer, with multiplicities. Put \(\kappa=11/(3\pi^2)\) in this normalization, or use the supplied positive calendar slope directly. Start at SU(2) because we have a common set of observations, couplings and a conditional full-space consumer there. No step in the numerical budget requires a center. The estimates themselves must be obtained group by group or uniformly with group-dependent constants.

The test has two scales. A reference lattice with inverse mesh \(d\) may need as many as \(d^{1+\eta+o(1)}\) links in a direction before it is cold. Its physical length can therefore grow like \(d^\eta\). If one can still compare its readings to the continuum on cylinders of time \(t\) with \(d\le t^{1/\alpha}\), **\(\eta<\alpha\)** is enough. A comparison at fixed geometry with no rate does not give that overlap.

#### The speed and the number of levels

Use even \(D=D_0 2^k\), \(D_0\ge 6\) even. Time is \(D\), space is \((2D)^3\) in lattice units. On that spatial section write
\[
 A=T/\lambda_0,\quad r_i=\lambda_i/\lambda_0,\quad
 M(v)=\operatorname{Tr} A^v,\quad S_D=M(D)-1,\qquad
 x_i=-D\log r_i .
\]
Index 0 is the simple Perron level. Only positive eigenvalues enter logarithms. Use the compressed derivative of \(T\) within each repeated eigenspace, diagonalized there, to define
\[
 k_i=D\langle i,T'i\rangle/\lambda_i,\qquad
 w=-\log S_D,\qquad
 V_D^2(h)=\sum_{0<x_i\le h}e^{-x_i}(k_i-k_0)^2 .
\]
Here \(i\) in a matrix element denotes a unit eigenvector. The prime differentiates in \(\beta\) at fixed lattice. The subtraction removes an arbitrary bulk normalization. Use the genuinely occupied window
\[
                    u\le w\le\gamma u,\qquad 1<\gamma<2 .
\]
Take \(u\) large, fixed before \(k\), so that \(C_*e^{-2u}\le e^{-\gamma u}\), \(C_*=(64e^{64})^2\). This very loose constant is free to improve with proof. The window is small in total excitation weight. It is fixed, never sent to zero with \(D\).

**GUESSED · R.** For some finite \(K\), on every sufficiently large such box in this window, for all real \(\beta>0\) there,
\[
                  V_D(h) \le K w\sqrt{S_D}.                       \tag{R}
\]
Aim for every fixed \(h=b\log D\), \(b>0\), with one \(K\) and starting sizes allowed to depend on \(b\). A single specified \(b\) also works if the tail fits. The important part is an upper bound on \(K\). No estimate on the motion of individual unoccupied levels is requested. A bound on the whole sum up to infinity works without H. Section 5 gives a positive finite-period measurement and variants which can be used to state results without following eigenvectors. An averaged bound (10) suffices on the stated traversals. The bounded strips (27) and the density-adjusted budget (28) are also admissible, with their full starting and compatibility conditions.

**GUESSED · H.** On precisely those windows, obtain
\[
                    \log M(D/2)\le B\log D                          \tag{H}
\]
for some fixed finite \(B\), with the **same** spatial sides and coupling. It suffices that \(b>4(B+8)\) in R. Or for a different \(h=h(D)\), it suffices that \(D^8 e^{-h/4}M(D/2)\to0\) uniformly and R cover that \(h\). Even more directly it suffices to bound the omitted **positive** first moment by \(o(w S_D)\). This is the part that a huge number of very faint states can spoil. H allows a polynomial in the side in place of closeness to one. If R works with a smaller \(K\) the unused margin can pay a nonvanishing tail, as specified in §5.

#### Matching through two observed bands

**CITED, conditional on the following named inputs.** BUILD means LANE/ym4d-fresh-attack-astra63/build.md. Use the [OpenAI November construction](https://github.com/yang-mills-group/OpenAI-YM-20261104/tree/c1bb5a5566b2bad9d593980d470439f815895317/lean) as in BUILD:8087–8114,8412–8425,8900–8917,8990–9019,16157–16174,52501–52507. Take one published matched run, its reselected family with the fixed auxiliary \(Q\), the common refinement for its full thermal lists, local fields and supported characters used by (3459), (3615). Use the specified \(Q\)-history kernels as readings on aligned rectangles in that construction. A rectangle used for measurement need not be a new selected history. Hold its bare coupling fixed in every change of side at that cutoff. First take the matched fine limits at fixed physical dimensions (mesh before the tuning-period limit), then open space in (3459). Do not identify an October or Sussman–Alpöge cutoff with one of these. The inputs of plan-A-astra63.md:540–624, checked as deductions by Claude Opus 5.5 in plan-A-astra63-check.md:89–94,160–177,238, include the unverified posterior locality (1126), the log bound from (546), schedule and scope hypotheses. We need only the **unrounded** version. We are assuming the inputs for gap research, with no verification or replay of the construction.

**DEFINITIONS.** Use a sufficiently large aligned multiple of four \(t_*\), then \(t=2^j t_*\). Use spatial side \(L(t)=2t(1+j)\), or any aligned \(L(t)\ge2t\) for which the stated bounds hold. One finite spatial torus for each \(t\) suffices. Fix a sufficiently high but finite common observation level \(m\), and the two lists of **all** level-\(m\) bonds based within physical time \(A_0\log t\) of 0 and \(t/2\), with \(A_0\) sufficient for (28) at \(a=1\) there. Include all spatial sites. Write \(P_{N,t}\) for their joint law on the fine experiment, \(N\) standing for the ordered fine indices. Write \(\mathcal L\) for the ordered upper limits in those indices at each fixed \(t,L(t)\). The available recovery bound has constants independent of these sides.

For each \(j\) take a **finite reference**, an ordinary Wilson lattice of the same physical dimensions with integer \(d=d_j\to\infty\), positive \(\beta_j\), and \(\limsup \beta_j/\log d_j\le\kappa\). A natural allowed choice is an earlier member of the matched family, with its own tuning period and readings. Do not infer matching from the slope. The two reference lists must be outputs of separate probability kernels on disjoint time slabs of the reference lattice with gaps of at least \(td/4\) on both arcs, conditionally independent given the reference, each reading its own slab only. For the physics experiment use the corresponding local block readings to level \(m\), or give an explicit law for the two local calibrations. They may each use private noise. No shared auxiliary sample, opposite-band data, or choice of kernel after seeing the other slab. Call the joint output law \(Q_{j,t}\). List shapes agree. A reference is fixed before the fine upper limits. A deterministic calibration using known parameters of the target is allowed. For alternative calibrations, specify the local reading rule on the graph at the stated fixed resolution, common under translation within the measured regions, before the comparison. A device that simply draws each entire target marginal from its supplied distribution is outside this job.

**GUESSED · X.** Prove a positive range of \(\alpha\) for which these actual data can be compared at
\[
 d_j\le t^{1/\alpha},\qquad
       \mathcal L\,\frac{t^3}{L^3}D_{\rm KL}(P_{N,t}\Vert Q_{j,t})\ \longrightarrow 0 .
                                                                    \tag{X}
\]
The limit outside \(\mathcal L\) is \(j\to\infty\). This direction matters. The KL is between normalized **observed** laws. To keep this question distinct from deciding the final correlations, the primary target for X is a quantitative **joint** comparison of the actual two-resolution readings *before* the final independent link noises, as in (X1) below, or a quantitative bound on the change of the actual fixed-resolution law delivering (X). Taking the output independent by fiat or setting it to the target pair is not a two-resolution comparison.

A useful scale for judging answers is a squared discrepancy \(O(d^{-p+o(1)})\) per observed bond when \(d=t^{1/\alpha+o(1)}\) with the admissible upper bound. With the fixed final noise this has room for **any \(3\alpha<p\)**. The surface power is three. A fourth power occurs if the loss is paid throughout the four-dimensional cylinder. Include the \(O(\log t)\) band width in the error estimate. A fixed alphabet agreement on finitely many bounded tests with no rate is insufficient.

#### Decision inequality

**PROVED in §5, conditional on the listed inputs and subject to the first check.** A sufficient overlap is
\[
              \boxed{\qquad
                    \kappa K\,\frac{\log 2}{\log\gamma}<1+\alpha .
                    \qquad}                                          \tag{O}
\]
With this strict inequality and R, H and X, \(\Pi(t)=t^4p_1(t)\to0\) and the full supported-phase gap consumer applies. If the omitted positive slope costs \(K_{\rm tail} w S_D\), add \(K_{\rm tail}\) to \(K\). If \(K\) or \(\alpha\) is only a limit of admissible bounds, exhibit **one compatible choice** with strict slack. For example, an error of order \(d^{-2+o(1)}\) in root mean square before local noise would allow the factor \(1+4/3\) in the limit of the budget, subject to uniform comparison and \(\gamma\) approaching 2. That error, that limit of speed bounds and any such rate of running are **guesses**. No universal \(\beta\)-function estimate is being imported.

For decisions using only a lower density \(q>0\) of usable sizes, replace the right side of (O) by \(q(1+\alpha)\). Require the common sequence, coupling intervals and initial coverage of §5.10. With left side strictly below \(q\) the direct fine-limit argument in §5.8 can dispense with X. In these provisions use the total rate including any tail.


### 1.3 Why this bet

**ARGUED.** Pick the *pair* of exponents, even if neither component looks sharp in isolation. On the physical guess \(m_{\rm lat}\sim e^{-\beta/\kappa}\) times powers, a single level has \(|k_i-k_0|\) of order \(x_i/\kappa\). That puts the speed of the cold box right at the cost of removing the cutoff. Demanding a strict win there can even demand the wrong scale. Conversely, a small positive power of resolution accuracy has a real use if the speed is near this value. A gapless continuum could be approximated by massive lattices whose physical correlation lengths diverge slowly. This is why the strict inequality in (O) and the ordering of the limits matter. Do not take \(1/\kappa\) from perturbation theory as a bound. For conventions see BUILD:6532,6874,8094. Treat the upper calendar slope of the references as part of X even for a matched choice. An interval between half and twice a calendar value does not establish this asymptotic.

**CITED and ARGUED · comparisons which changed my choice.**

* The closest earlier *architecture* is row 1332, gap-shrink-box-fable.md:150–187 and the gpt-6.2-astra check gap-shrink-box-check-astra.md:9–39. Keep the idea of paying for slow growth with cutoff accuracy. Its A1 pays a four-volume error on differences of full log masses, uniformly on first-passage predecessors, with a common vacuum term. Its A2 asks directly for cold boxes. X pays only for a normalized, noisy pair of lists on a chosen sequence of rectangles. R ignores all but a specified range of occupied levels and needs H or an explicit tail payment. There is no implication of X from proximity of two coupling constants. I would not resume an unrestricted A1 or A2. This is a different expenditure of the same possible slack. **No strict weakening of Theorem T as a whole is claimed.**
* The closest *measurements* are gap-thermdi-astra.md:154–171, gap-vir-down-e1band-astra62.md:13–38 and row 2572, opus56-angle-bound.md:8–64 with opus56-angle-bound-check.md:8–17,36–122. The possibility of cancelling off-block entries is already explicit there. No additional argument of that checker is needed as a premise. A signed energy-weighted mean, a visible-subspace slope at every cold point along a characteristic, and an unfiltered half-period covariance across four shapes are different bills. Large changes of eigenvectors and an arbitrary number of thermally negligible levels can dominate proposed upper bounds. Ask which **changes of energies in a specified interval** really contribute. Section 5 shows how to separate them, even in finite thermal measurements. R is deliberately quadratic and can overcharge a signed derivative. A proof which pays a smaller signed bill with the same ranges is welcome. Re-asking for the whole derivative transport or the old action bound would lose the reason to return.
* For the **ten decisions** see FINISH.md:2606–2690. I would keep the actual observation theorem of the 2498 effort, whose error survives opening space. I would pass over another terminal test of correlations of those observations. The 2514, 2524 and 2533 work on detection and normalized short-distance information does not supply a lower response in the low-energy states. The 2545, 2553, 2558 and 2564 variants still need control over long scale changes or the slow part left over after cancellations. The 2569 and 2579 returns make the cost of those gaps concrete. See the comparison in next-plan-2553-astra63.md:28–47, the actual residual in plan-2564-S-astra63.md:420–448, next-plan-2579-astra63.md:77–86, and the dispositions in FINISH.md:2675–2690. This is an allocation judgment. No impossibility for continuum methods follows. For this round I prefer a problem with a compulsory crossing in the bare coupling and a separate error one can measure at finite resolution.
* A large-rank answer would still need estimates at **every fixed group**. An approximate decimation would need a signed, controlled comparison for the original law. Changing the action, matter, dimension or compactification would require a return to the same theory across a possible phase change. A center test does not even address all the groups. For two unchecked explorations see opus56-attempt.md:5–12,125–143 and FINISH.md:2640–2643. No negative verdict relies on either. The nearby computational literature, e.g. [Endres, Brower, Detmold, Orginos and Pochinsky, *Multiscale Monte Carlo equilibration: Pure Yang–Mills theory*](https://arxiv.org/abs/1510.04675), motivates comparing actual distributions between lattices. Equilibration of sampled observables supplies neither a uniform entropy rate nor a proof of its sign. I would spend no initial slot on simulation, an improved bare endpoint, another method survey, or verifying the supplied base.
* I used the **December 23** outside snapshot. See _astra-thread/LOG.txt:1–16, then _astra-thread/research/mass-gap/ym4d-20261215/followup/sources182i.md:1–24 and the file blocking143i.md there, lines 1–20,35–54. The last three log entries follow the handoff. Read this as a lead on adjacent-period strip costs at a single cutoff and on blocking to a still weak regime. I did not infer a bound on R or X from the log or the handoff. No verdict here on that work. Keep the outside thread in its existing lane (FINISH.md:2596). Do not duplicate its strip task. The three other free returns named by the owner are absent (FINISH.md:2678,2691). No result is inferred from their absence.

**ARGUED · main risks.** R is a serious nonperturbative demand. Even the first-order coexistence comparator can move too fast. H might fail by multiplicity, and a cutoff-dependent phase change could spoil X even when every local one-band test agrees. X may need an accurate tuning of the renormalized coupling. An uncontrolled inverse logarithm at a low fixed level can eat the entire power budget. No gauge-group discrimination has yet been proved by this packet. The reason to try R first is that it forces the author to account for the actual size of the effect in the dangerous levels. The reason to do X even after an open R is that a rate could materially change how good a lattice theorem is needed, including on other approaches.

### 1.4 Order and staffing

**ARGUED · dispatch table.** All physics work on the mini. All model choices below mean the highest available effort, max for Astra and Opus. The residual weekly capacity is the owner's estimate before this job. I have no live quota reading.

|Order|Job and author|Decision purchased|Check before use|
|---|---|---|---|
|Already started here|W, planning author, gpt-6.3-astra allocation|Do the separate measurements and the overlap actually work? Can we pay any part of them?|0, Claude Opus 5.6, on the **whole** packet|
|Now|0|Audit the decision, mathematics, sources, adverse tests and charges. Give exact releases.|No routine check of a check. Quarantine additions.|
|First author after 0, preferably from Dec 26|R, gpt-6.3-astra|Bound \(K\) on the low range or locate an actual reason it fails.|C on R, Opus 5.6|
|Next independent author after that verdict|X, gpt-6.3-astra|Find an admissible \(\alpha\) or the exact loss in the joint comparison.|C on X, Opus 5.6|
|Only for a possible join|H, gpt-6.3-astra|Pay the omitted levels inside the surviving slack.|C on H, Opus 5.6|
|Exceptional, at most one each|Repair, Opus 5.6 on an Astra failure. N, Astra on an Opus or Google addition, Opus on an Astra addition.|Restore a named step or test a genuinely new checker result required for the decision.|C on Repair by gpt-6.3-astra. N itself is the single check of the addition.|

One current-model proof job at a time. Keep the remaining pre-reset Astra capacity for an interruption or an essential check. Use Opus now for 0. If a safeguard or platform ends a check without a verdict, keep the interruption and give the **unfinished check** to Gemini 4 Carbon at highest effort, one Google session at a time, provided it is not the author. Preserve any completed verdict. No second opinion shopping. For a failed-to-start Opus repair, use Carbon with Astra checking, subject to the same different-author condition. No substitute for a completed but disappointing return.


## 2. Complete sendable bodies

PLAN is this packet, next-plan-2583.md or its filed copy next-plan-2583-astra63.md. Give the named files and versions in the logistics footer. RETURN means the one return being checked or repaired. ADDITION means the single checker addition under review. Include the original job and checkpoint with a continuation, the applicable checks and compatible returns with a dependent job. Each block is one entire body. Add only the owner's frame, process appendix and logistics. W records the job begun below. Do not send it again. Resume is an instruction for a continuation of the original brief. C is used unchanged for each completed author job.

### W

~~~text
G1′ · Test the separation of energy motion from changes of eigenspaces in the cold Wilson window, with a separate count of faint levels and a joint two-resolution observation cost. A rotating vacuum, many faint modes and a common latent sign are cheap challenges.
G2 · Obtain actual estimates on the component inputs. A transfer identity, gap criterion or assumption of small seed does not pay them.
G3 · Use all sufficiently large dyadic lattice sizes and calibrated growing physical times. No fixed uncalibrated physical size.

Start the first calculation of 2583 on the mini. Work to prove the occupied-level speed bound R of PLAN §1.2 and the power comparison X at compatible rates. Pay the omitted tail wherever possible. The reason is (O). An affordable cost on the joint observations would make even a lattice correlation length growing too fast in physical units useful. Account for every Wilson state and keep the fine limit distinct from the reference.

First try to falsify the proposed measurements on an exact small case. Separate failure of a suggested upper bound from failure of R or X. Then get the strongest estimates you can for the actual Wilson law. Derive the whole consumer, identify each assumption and check the overlap. Trace the first lost term through to its cost in (O). Stop for a literal refutation, a proof, or an explicit residual with a surviving case and the next independent obligation. This is the initial author work attached to the decision. Put it after the complete plan. It will be checked with that decision. No replay of the construction.
~~~

### 0

~~~text
Make the one independent top-effort check of PLAN, the complete 2583 packet including W, its exact files, decision tests and release rule. Read the staged primary definitions and derive your verdict before taking guidance from prior opinions. Give line references. Pin which claims are unconditional, which are consequences of named inputs and which remain unsupported. No replay of the construction.

In particular check the normalization and timing of the Wilson measurements, degeneracies, signs, constants, finite-period filters and counterexamples. Test the finite-period average through arbitrarily close eigenvalues, the SU(2) large-action estimate, the local hard-constraint models, the sparse version with its initial coverage, the tail, compulsory window traversal, nonmonotone excursions, box growth and conversion from lattice to physical length. Check the joint law, two separate reference kernels, direction of comparison, ordered limits, loss of information, conditional prediction and every rate claim. Test that the named downstream theorem really covers all the claimed phases on those same data. Verify the exact kernel statements and outputs against the files. Identify the first erroneous line or say none found. Do not treat a finite calculation as a proof of a uniform estimate.

Independently test the strategic comparison. In particular distinguish R from the old virial, level, angle and action bills, X from old first-passage and single-cutoff comparisons, H from a direct trace seed. Check prior charges, rules 13 and 14 as amended, G1′, G2, G3, comparator behavior, triggers and every proposed adverse use. Challenge any conflation with a known exhausted line, any claim of strict weakening, and the exhaustion report. Pin the scope and revision of each test you would apply. Say exactly which jobs can run, which claims must be removed first, K1–K4 at their actual scopes and any eligible repair with its single changed liability. Keep your own new arguments in a separate section. They have no independent verdict yet. No novelty assessment.
~~~

### R

~~~text
G1′ · Measure the quadratic change of thermally occupied energies on the finite Wilson crossing, restricted to x at most b log D. Maxwell lacks the cold start. A rapidly closing occupied mass at a finite U(1) transition or a coexistence crossing should break R. A bath of faint spectators can escape R and break the tail payment.
G2 · Target the restricted positive second moment R. No cold-box conclusion, action covariance for an entire cylinder, or blanket bound on each energy slope is an input.
G3 · The test uses growing lattice boxes and a window calibrated by the doubling inequality. No fixed physical side.

Prove R of PLAN §1.2, as admitted by check 0, for the actual periodic SU(2) Wilson transfer, or find where it is false. This is the first priority for the reset. In the specified occupied window, is the root of the excitation-weighted sum of the squared changes of the log Boltzmann factors relative to the vacuum, through b log D, at most K times w times the square root of the total excitation weight, with K independent of the side? Obtain the smallest justified K and the range of b, u and γ it covers. A sufficient bound with explicitly paid exceptions is welcome. Include multiplicities, degeneracies, tunings and constants. The reason is the strict budget (O). The averaged and restricted domains in PLAN §§5.4 and 5.10 are acceptable with all their coverage conditions. A finite rate can matter even if it exceeds the expected rate of dimensional transmutation.

First run an exact small falsifier or a preregistered guide for the estimate you mean to use. State which direction it tests. Locate the first step that would have to change for coexistence, free radiation, weak compact U(1) and a hidden spectator. They are diagnostics. Refutation of R requires the actual quantifiers. Focus on the missing size estimate in the Wilson measure. State what the calculation proves at the moving band coupling and where the nonabelian law enters. A generic bound growing with the volume or an equivalent derivative condition is insufficient.

Use PLAN §3 for the work boundary. Carry the unresolved calculation into a fresh working session under the same job if required there. Finish with the strongest justified cost, including every loss, and its effect on (O). Stop the literal target on a checked-scope counterexample, the job on proof or the documented remaining obstruction. No work on the base. No dependence on a future X or H result.
~~~

### X

~~~text
G1′ · Close the missing quantitative comparison of the two actual noisy observation bands between different matched resolutions, including their joint fluctuations. A shared signal can defeat a comparison that sees only the two separate marginals.
G2 · Give a rate for a change of cutoff. Do not assume decorrelation, replace the joint by a freely chosen product, or assume that either cylinder is cold.
G3 · Use aligned growing times and sides with the rate and order of limits of X. No fixed physical size.

Prove X of PLAN §1.2, within the scope admitted by check 0. Find a positive α, as large as can be justified, and actual finite reference data with inverse mesh at most t to the power 1/α whose two separate local readings reproduce the fine joint law to the required accuracy. The primary question is the power of accuracy of the actual paired readings across resolutions. A sufficient quantitative comparison before the final noises, or directly of the observed laws, is welcome. Specify the calibration, bare slope, tuning periods, law of all randomness, side and uniformity. Show what happens to the direction of relative entropy and the spatial power. The reason is that even a small power can pay for too rapid a growth of a lattice length. This job has value even if R is open.

First try an exact small falsifier or a preregistered guide against the proposed estimate. Make a common hidden signal visible to the test. Account for the same histories and the same versions of the construction throughout. The reference must be fixed before the ordered fine limits. Explain what prevents costs from piling up over the growing observations. A diagonal subsequence without the power, a formal irrelevant exponent, or a successful one-band comparison leaves the question open. No verification or replay of the base.

Use PLAN §3 for the work boundary, including continuation. Deliver the strongest proved rate, or the first actual error term still exceeding the budget with all earlier errors paid or listed. Give the effect on (O). Stop on proof, literal refutation at the scope claimed, or the documented surviving obstruction. Do not assume any result of R or H.
~~~

### H

~~~text
G1′ · Bound the total weight or positive motion carried by very many individually faint Wilson levels on the occupied crossing. A large multiplicity of weakly occupied modes should defeat an argument using only the lowest energy.
G2 · Target the polynomial half-time count H or exactly the omitted payment of R. Neither input asks for a small full heat sum at a physical size.
G3 · Use the checked moving window, sides and compatible parameters. No fixed physical side.

Use the compatible checked R return and the checked comparison supplied with this job, either X or the no-rate case of PLAN §5.8. On those data, settle the remaining inequality H in PLAN §1.2 on the actual Wilson boxes. The question is whether the many omitted levels can collectively use up the margin in (O). Give a count that fits the checked cutoff (the first-moment threshold in PLAN §5.2 can suffice), or a direct bound on the omitted positive contribution to the derivative of S_D divided by w S_D that fits the remaining strict slack. Retain all multiplicities and the very same choices of coupling, scale and window. Determine the margin after all costs, including any common density loss under PLAN §5.10. A separate smallness assumption on the full trace would defeat the purpose.

First run a cheap exact multiplicity challenge or a preregistered guide testing the direction you use. Distinguish arbitrary positive spectra from realizable Wilson spectra. Explain what happens to a hidden spectator, weak U(1), free radiation and coexistence. No base replay. Use PLAN §3 for continuation and stopping. Report proof, a refutation with its precise quantifiers, or the strongest surviving bound and the exact uncovered contribution. If the estimates meet, trace the whole conditional implication for the same witness and list every remaining Clay obligation.
~~~

### C

~~~text
Make the one independent top-effort check of the author return marked RETURN and its files. PLAN is the 2583 packet. Use the actual release after 0 and the checked scope of every prerequisite. Work from the primary sources before considering previous verdicts. No replay of the construction. Check the entire return including negative results, the guide, claimed partial estimates, exact kernel obligations, stop report and every test that could steer or reject work.

Reconstruct the most consequential step by a different derivation, data path or implementation where possible. Pin the first erroneous or unpaid line. Check the quantifiers, the moving window, normalization and multiplicity, actual versus auxiliary laws, all losses in the rate and the order of the limits. Treat only the components relevant to this return as its liabilities. Try a competing phase or hidden sector. Determine what breaks, at what scope, and whether the new input is proved, strictly weaker on the retained class, equivalent, stronger or still unrelated. Recompute the admissible range in (O) including all tails and any density loss. Say whether a common choice genuinely works. Do not turn a result at one group or cutoff into Clay.

Apply PLAN §3 and the owner's current rules. Give exact tests with revisions, admissible imports, K1–K4 with scope and prior charges, remaining rounds, any single eligible changed obligation for repair, and the release or hold of the next job. Keep any new checker argument separate. State what is proved, what failed and what is first unpaid. No novelty verdict.
~~~

### Resume

~~~text
Continue the unfinished 2583 author job identified by the footer. Use its original body, PLAN, the authorized check scopes, all earlier scratch work and the one live checkpoint. This is the same calculation and the same return. First recover the strongest inequality with the actual losses from the sources. Work on the named outstanding term and the case that defeats it. Try to settle that case from the original Wilson law or falsify the step meant to settle it. If the handoff says the cost is unavoidable, test that assertion as well. Carry every useful result back to the original quantitative target. Follow PLAN §3. Update the same output and checkpoint. Stop on its mathematical or resource rule. A resource stop is an interruption.
~~~

### Repair

~~~text
G1′ · The sole target is the specific corrected inequality or changed comparison designated for repair in the supplied independent check. Its surviving case is the first falsifier. The original gate and comparator obligations still apply.
G2 · Retain the original component target and every loss. No direct cold seed or unfiltered long-distance covariance as an assumption.
G3 · Keep the calibrated scale and window of the authorized job. No hardcoded physical side.

Make the one different-author repair authorized by PLAN §3. The exact step is the first eligible single repair designated by the check of RETURN in dependency order. Quote that step with its quantifiers and corrected scope before working. The purpose is to make the surviving proved estimate reach its intended bill in (O). If there is no such unique designated step or the check refuted the literal target, return a scope conflict without attempting another line.

Start with the surviving countercase as an exact small test or preregister a guide that could defeat the changed step. Resolve it, account for the original comparator phases and show whether the corrected estimate really pays the outstanding cost. Use only cleared imports. Apply the same work and continuation rule as the original job. Stop on proof, precise refutation or failure of this repair. Name the first unproved line, all remaining losses and the mathematical scope of any failure. No further repair. No replay of the base.
~~~

### N

~~~text
Check only the distinct new result in the checker-addition section marked ADDITION in the footer, at top effort, independently of its author. Give its exact primary-source formulation, hypotheses and scope. Re-derive the result before using commentary on it. Check any finite proof calculations in the kernel and the adversarial use proposed for this result. Does it actually support the named decision on the same witness, including every loss? Report holds, fails at a specified line, or unverified, and the precise consequence. Keep new arguments of your own separate. No general recheck, base replay or novelty assessment.
~~~

## 3. What to do with the answers

**ARGUED · proposed rules for the one check at 0.** Sources are FINISH.md:69–73,2426,2431,2599, cmteq-owner-decisions-neon.md:65–69 and test-registry.md:25–30,46,54–56, subject to the later owner instructions. The registry's historical two-check wording is superseded.

1. **Release.** Have 0 pin the operative statements, assumptions, antecedents and tests. Require a valid common consumer, distinct unspent targets, a meaningful falsifier and compatible data. A disposable optional estimate can be removed with every reliance on it if the check says what survives. Do not use a new obstruction, even for steering, until checked. If the check finds a direct G2 surrogate, an already spent target, a missing essential premise or a real counterexample to the proposed implication, hold the affected work. A mere similar title is insufficient. Have the lead register checked adverse uses with their scope and revision. A wrong or replaced test reopens its rejections in registry order for redo before new work of that kind. No record edits by these jobs.
2. **Run a calculation across sessions.** The habit I would change is letting an author's first plausible exhaustion narrative end a difficult calculation. For R and X, and H or Repair if used, reserve one fresh continuation of the same author job when the first pass would end open without a decisive obstruction. The handoff is a single updated checkpoint giving source revisions, exact data, best inequality with constants, a case that defeats it, failed ways of paying for that case, and the next discriminating calculation. The continuation gets that case as its first assignment, including testing whether it can occur in the real measure. No new problem, independent result, review of the previous essay, or reset of the count. Do this even if the first pass thinks the case is hopeless, unless a proof, literal counterexample or specific exhausted method with no remaining admissible calculation is documented. Carry on past that handoff while a named calculation can change the answer. Stop on proof, literal refutation, or a surviving case after the outstanding calculations with no new discriminating step identified. Apply each partial bound to that case. A single author can develop a proof within a return. Once a result is returned, freeze it and get C before any use. A quota, process or memory stop is an interruption, with no mathematical verdict. No minimum hours or maximum sessions. Keep most of the work on the estimate.
3. **Count the liability.** Charge W conservatively as the first ordinary calculation on the restricted slope, the omitted cost and the joint two-resolution price. Allow at most one more ordinary job on each here. Before dispatch audit for earlier charges to the *same* inequalities. A generic finite identity, a new name, a change of author or a session boundary buys no round. Two ordinary rounds without a proved lemma at a named coupling in the band end ordinary work on that liability. Even a genuine such lemma requires a new decision for more slots. No ordinary L, U, E, P, unrestricted virial, direct seed or old A1 run is allocated.
4. **Score two things separately.** Record any proved input at its precise scope. To score a replacement as progress require its proof or a checked old-to-new implication, sufficiency, and failure of the converse **on the retained class with all extra bills charged**. An arbitrary matrix example can falsify an abstract inference. It cannot demonstrate strictness on the Wilson family. A finite measurement, equivalent criterion, attractive scaling exponent or checked exhaustion alone earns no movement through the crux. Report the yardstick separately. Require the same support, phase, histories, cutoffs, windows, exponents and constants wherever estimates join.
5. **Branch.** After a pass at 0 take R, then C. Send X even if R just remains open. If the checked speed fits the no-rate comparison of §5 with strict slack and only the tail is missing, take H before X. If both then suffice, skip X. If H fails, still take X for a possible looser budget provided the check permits it. Do not repeat H. Use the adjusted test (28) wherever the proof covers only a fraction of the sizes. If X or R fails only for a stronger optional version use the surviving version. After C on X, take any unused H only if the checked ranges intersect strictly in (O) and the only remaining issue in that implication is payment outside the retained range. If already paid, skip H. If there is no intersection or R is still open, spend no H slot. A better direct checked path preempts the queue. Do not infer a full proof from a gap conditional on a supplied construction.
6. **Verdicts.** K1 contradicts the literal statement at the exhibited scope. K2 locates an error in a step. K3 defeats a specified method. K4 ends ordinary rounds. Only a checked K1 or an unsuccessful authorized repair closes its corresponding line at its scope. A K2, K3, or K4 ending in one of those two failures retains eligibility for one repair by a different model. Allocate at most one in total, to the earliest dependency for which C has named a single changed falsifiable step and a surviving estimate that would pay the required bill after that repair. Record eligible but unallocated cases. No repair for bare openness. One check for every completed result including repairs and adverse conclusions. Use N at most once for a distinct new checker result needed for action. Leave other additions unused.
7. **Return for decision** on a checked path, a changed test, a consequential refutation, an essential failed dependency without an authorized response, exhaustion of this queue, or a checked competitive mechanism. Apply the existing new-model, daily-scan hit, new qualifying row and owner-change triggers. Specifically screen the three free 2570 returns as they arrive, with a check before relying on one. A scope-changing result takes priority over the next launch. No recurring planning meeting. For a claimed path list the group and global form covered, remaining groups, existence, nontriviality, compatible fields, identification, ultraviolet and phase obligations. No base verification is authorized here.

## 4. What the owner needs to supply

**ARGUED.** Nothing. Use the existing access, queue and reset. No spending, accounts, publication, posting, new machines or extra permissions. The most valuable resource is a protected continuation on the same unsolved term. The separate one-Lean-job and one-heavy-numerical-job limits stand.

**End of decision and dispatch texts.** The rest is research by the planning author, pending 0.

## 5. First run started here · W



### 5.1 Cheap falsifiers, before the attack

**Test fixed in advance.** Try to break three assertions. Does the usual midpoint score have to be paid if only energies move the heat sum? Can a small \(S_D\) pay for the omitted states by itself? Is closeness on individual output links sufficient? A counterexample invalidates only that inference on its stated data. Small values on these tests give no upper bound in the Wilson problem.

**PROVED · two levels.** In the orthonormal basis proportional to \((1,1),(1,-1)\) put eigenvalues \(1,r\), \(0<r<1\). The original two-site kernel has strictly positive entries. If \(r=\exp(-m(\beta))\) and \(Dm=w\le h\), then
\[
             V_D/(w\sqrt{S_D})=|m'/m|.
\]
For \(m=e^{-v\beta}\) this is exactly \(v>0\), including in a box losing its cold spectrum. For \(m=(\beta_c-\beta)^2\) approaching \(\beta_c>0\) from below it diverges at any prescribed \(w\) as \(D\) increases. H holds in both examples. A critical closing can break R at a real occupied level. With \(r\) fixed instead, rotate the two eigenvectors through angle \(a(\beta-\beta_*)\). At \(\beta_*\) the derivative in that basis has zero diagonal and off-diagonal \(a(1-r)\). Entries of the original kernel stay positive on some neighborhood. The contribution to \(D^2 C_D(D/2)\) is
\[
                 2D^2 r^{D/2-1} a^2(1-r)^2/(1+r^D)
\]
by inserting the derivative at opposite times. It is arbitrarily large at fixed \(D,r\) while \(V_D=0\). A stronger midpoint estimate may fail for a reason irrelevant to the desired motion.

**PROVED · many levels.** Use a positive stochastic matrix with constant projection \(P\) on \(n\) points and transfer \(P+r(I-P)\). Take \(r=(e^{-w}/(n-1))^{1/D}\). Then \(S_D=e^{-w}\), every excited \(x=w+\log(n-1)\) and
\[
                  M(D/2)=1+\sqrt{(n-1)e^{-w}} .
\]
Choose \(n-1\ge e^D\). R is empty for every fixed logarithmic cutoff eventually. H fails for every fixed power. By varying \(r\) smoothly near the point one can put positive motion entirely in the omitted levels. Even \(|r'/r|=1\) at the point suffices for unbounded relative speed. These matrices supply no spatial isotropy or Wilson realizability. In particular this is **not** a K1 on H. They do explain why R and H get separate prices.

**PROVED · two observations.** Let each list output one binary sign. In one experiment they are the same fair sign, in the other independent fair signs. The single-list laws agree exactly, while the joint KL is \(\log 2\) in this order. Independent nontrivial symmetric flips on both readings preserve the discrepancy since the first experiment still has a positive product expectation. A shared variable that is absent from the reference is dangerous even after local noise. Conversely a faithful reference may share the physical long-distance signal and pass X in a gapless example. Equal laws give zero cost regardless of their internal correlations.

**ARGUED · scope.** The tests separated all three bills. A genuine Coulomb phase reached at finite bare coupling from a cold phase would violate the joint R plus tail conclusion below since it forces finite cold boxes at each finite coupling. For a gapless continuum approached only at infinite coupling the possible failure locations include X and insufficient exponent overlap. A free Maxwell field without the strong starting point is not covered by the crossing proof. A decoupled spectator unseen by the readings would also challenge the assumed information recovery on the *full* transfer. These are logical alternatives. No assertion about the phase diagram of compact U(1), or a particular nonabelian theory, is used.

### 5.2 What can be paid at every positive Wilson coupling

**PROVED · hand argument.** Use the usual Wilson transfer of Osterwalder–Seiler and Lüscher, in the normalization of BUILD:1630–1638. Here are the needed facts directly. On spatial links \(x\), let \(V(x)=\exp(-\beta E_{\rm sp}(x)/2)\), where \(E_{\rm sp}\) sums the spatial plaquette costs. Then
\[
 T(x,y)=V(x)V(y)\int\prod_{e=(v,z)}
       \exp[-\beta(1-\operatorname{ReTr}(x_e g_z y_e^{-1}g_v^{-1})/2)]
       \prod_v dg_v .
\]
Continuation in time and trace give the periodic law by integrating the time links. For each link before the gauge average the trace term is an inner product of normalized real matrix entries. The exponential is positive definite by its tensor series with nonnegative coefficients. The product commutes with simultaneous gauge action. Averaging on one side composes with a commuting orthogonal projection. Multiplication on the two sides by \(V\) preserves nonnegativity. Thus the spectrum is nonnegative. The kernel is continuous, strictly positive pointwise and symmetric on a compact probability space. A top eigenvector can be taken strictly positive by the absolute-value inequality in the Rayleigh quotient and the eigen-equation. Any real top vector changing sign would have strict improvement under absolute value. Orthogonality now gives simplicity. Nonzero spectrum lies in the invariant subspace.

In the integral the one-step score \(B\) is minus the time plaquette cost and the half-sum of the two spatial costs, including their full spatial sums. It satisfies \(|B|\le C D^3\), uniformly in \(\beta\). Hence \(|T' f|\le C D^3 T|f|\) pointwise and \(\|T'\|\le C D^3\lambda_0\). Differentiation is valid in Hilbert–Schmidt norm by boundedness at each finite size. Differentiate the trace product using two Hilbert–Schmidt factors, and the simple isolated top eigenvalue using its Rayleigh quotient (top unit vectors converge up to sign by isolation). With the definitions of §1.2 this gives
\[
    S_D'=\sum_{i>0} r_i^D(k_i-k_0),\qquad
    |k_i-k_0|\le C D^4/r_i .                                      \tag{1}
\]
Zero eigenvalues are omitted. No termwise analytic labeling across a collision was used. The squared bound is summable against \(r_i^D\) for the times in use. An orthonormal diagonalization of each finite-dimensional compression gives precisely the squared Hilbert–Schmidt norm of that compression after centering and scaling. This fixes the repeated-eigenvalue convention.

**PROVED · omitted levels.** For \(D\ge8\) put \(M_-=M(D/2)\). Then
\[
\begin{split}
 \sum_{x_i>h}r_i^D(k_i-k_0)^2
    &\le C D^8 e^{-h/4}(M_--1),\\
 \sum_{x_i>h}r_i^D |k_i-k_0|
    &\le C D^4 e^{-(1/2-1/D)h}(M_--1).                         \tag{2}
\end{split}
\]
Remove two or one powers of \(r_i\) in (1), reserve \(D/2\) powers for the sum and bound the rest at \(x_i=h\). In particular the stated H rule suffices, since \(w S_D\) has a positive lower bound in the fixed window. For **first moment only**, \(b>2(B+4)\) suffices. A usable unconditional, variable cutoff is
\[
                h=4\big(\log M_-+10\log D\big) .
\]
The first row then costs at most \(C D^{-2}\). This does not assure a logarithmic cutoff. A different useful reading of the second row is that one needs to exclude a large half-time count only to the extent that the offending levels move **up** in Boltzmann weight. A stationary multiplicity costs nothing in (1). The rest of this calculation tries to measure that motion without paying for changes of eigenvectors.


### 5.3 A measurement with three periods

**PROVED.** Use \(m_0=D/2\) and, on one spatial box and at one coupling, put
\[
 Z_v=\operatorname{Tr}T^v,\quad B_*=T/Z_D^{1/D},\quad P=B_*^D,\quad
 c_v=\operatorname{Tr}(T^{v-1}T')/Z_v,\quad J_c=(T'-cT)/Z_D^{1/D}.
\]
Here \(B_*\) is a transfer operator, \(B_l\) below is the real slab score at time \(l\). Write \(q_i\) for the eigenvalues of \(B_*\), \(p_i=q_i^D\), \(s=S_D\), \(p_0=(1+s)^{-1}\). Define
\[
 U_v(l;c)=\mathbb E_v[(B_0-c)(B_l-c)] .
\]
The expectation uses the actual periodic Wilson law of length \(v\). For distinct slabs replace the two transfer factors in the trace by \(T'-cT\), by differentiation of the two weights independently. In particular \(c_v=\mathbb E_v B_0\). Consider the following **signed** observable with **one common centering** \(c=c_D\).
\[
\begin{split}
 F^2
 &=D^2\left[U_D(m_0;c)-2\frac{Z_{2D}}{Z_D^2}U_{2D}(m_0;c)
         +\frac{Z_{3D}}{Z_D^3}U_{3D}(3m_0;c)\right]\\
 &=D^2\operatorname{Tr}\big[B_*^{m_0-1}(I-P)J_c B_*^{m_0-1}(I-P)J_c\big]\\
 &=D^2\sum_{i,j}(q_iq_j)^{m_0-1}(1-p_i)(1-p_j)|(J_c)_{ij}|^2 .   \tag{3}
\end{split}
\]
Expanding the two factors \(I-P\) adds either zero, one, or two arcs of length \(D\). The mixed terms agree by cyclicity. This proves both equalities and positivity. A change to separate means at the longer periods would generally be wrong. The unfiltered version is the midpoint measurement in opus56-angle-bound.md:8–40. Here every term with one vacuum leg has acquired at least a factor of suppression \(1-p_0=s/(1+s)\). The coefficients involve true partition ratios. Nothing bounds an error from estimating those ratios numerically here.

Let \(\bar k=\sum p_i k_i=Dc_D\), and \(W^2=\sum_{i>0}p_i(k_i-\bar k)^2\). Since \(1-p_i\ge p_0\) on excited levels, keeping just these diagonal terms gives \(W\le(1+s)F\). Now
\[
 \bar k-k_0=(1+s)\sum_{i>0}p_i(k_i-\bar k),
 \qquad |\bar k-k_0|\le\sqrt{s(1+s)}W .
\]
The triangle inequality in weighted square norm gives
\[
 V_D(\infty)\le (1+s)^{3/2} W\le (1+s)^{5/2} F,\qquad
               |S_D'|\le\sqrt{s}(1+s)^{5/2} F .                    \tag{4}
\]
In fact the constant part of the first triangle in the \(p_i\) norm costs at most \(sW\), and the change of weights costs \(\sqrt{1+s}\). This calculation has no vacuum estimate at an infinite auxiliary time.

**Failure in (3).** In the rotating example the factor on the off-diagonal term is \(s/(1+s)^2\). At fixed window that is a constant. An arbitrarily rapid rotation is still fatal to this particular sufficient bound. I next remove this problem in an integrated test with **finite polynomially many time steps**, without a spacing assumption. This also separates displacements of faint levels from the desired quantity.

### 5.4 Paying for arbitrarily close crossings on average

**PROVED · precise claim.** Fix \(b>0\), \(u,\gamma\) in the indicated range, and \(a>0\). Take any interval \(I\) of \(\beta\) contained in the window, including very short intervals. There is a nonnegative number \(G_D^2(\beta)\) given by a finite signed combination of Wilson two-slab measurements, partition ratios and one-slab means at that \(\beta\) on the same space. Its longest time is bounded by a power of \(D\) depending on \(a,b\). It satisfies
\[
 \begin{split}
 V_D^2(b\log D)&\le G_D^2+C D^{-a},\\
 \int_I G_D^2\,d\beta
     &\le \int_I V_D^2(b\log D+\log 4)\,d\beta
                        + C(1+|I|) D^{-a}.                         \tag{5}
 \end{split}
\]
Constants can depend on the fixed data. The integration is over the **bare coupling**, never a change of lattice at a point of measurement. The second inequality is additive, not relative on arbitrarily short intervals. This is an estimate of the excess price of using finite-period data. It supplies no bound of the needed size on the diagonal scores themselves.

**Construction.** Write \(\delta=D^{-b}/4\). The window choice ensures \(s\le e^{-u}<1/4\) (increase \(u\) if necessary). Let \(f\) be piecewise linear in \(p\in[0,1]\), zero up to \(\delta\), one from \(2\delta\) through \(1/2\), zero from \(3/4\) on, with linear transitions. For all large \(D\) it is one on the selected excited levels, since \(p_i=e^{-x_i}/(1+s)\), and is zero at the vacuum. If nonzero on any excited level then \(x_i<b\log D+\log 4\). Choose its Bernstein polynomial \(f_l(p)=\mathbb E f(Y/l)\), \(Y\) binomial with parameters \(l,p\). It belongs to \([0,1]\) and its uniform error is at most \(C/(\delta\sqrt l)\) by the variance inequality. Set
\[
 G_D^2=\frac{D^2}{p_0^{\rm app}}\sum_{i,j}(q_iq_j)^{m_0-1}
      |(J_c)_{ij}|^2 f_l(p_i)f_l(p_j)
                          [1-(p_i-p_j)^2]^n,                       \tag{6}
\]
where \(c=c_{kD}\) and \(p_0^{\rm app}= Z_{(k+1)D}/(Z_{kD} Z_D)\). No estimated Perron data are needed. Use \(k\ge 2\). In fact
\[
 p_0^{\rm app}=p_0\frac{1+\sum_{i>0}r_i^{(k+1)D}}
                              {1+\sum_{i>0}r_i^{kD}},
 \qquad |D(c_{kD}-c_\infty)|\le C D^4 s^{k-1},
 \quad c_\infty=\lambda'_0/\lambda_0 .
\]
For the last inequality use (1) and sum \(r_i^{kD-1}\le r_i^D s^{k-2}\) for \(i>0\). Also \(\sum_{i>0}r_i^{kD}\le s^k\). Thus \(k\) of order \(\log D\) suffices for arbitrarily high inverse-power accuracy. Each monomial \(p_i^v p_j^z\) in (6) gives the corresponding term
\[
                 \frac{Z_{(1+v+z)D}}{Z_D^{1+v+z}}\,
                  U_{(1+v+z)D}(m_0+vD;c)
\]
before the external factor. This proves the finite representation by cyclicity. Enormous alternating coefficients can make it a poor numerical estimator.

The unfiltered sum including \(D^2\) with either centering costs at most \(C D^8\), by the two-slab formula and the pointwise score bound. The corresponding square norm of the change in centering is \(D^2(c_{kD}-c_\infty)^2\), since \(\sum q_i^D=1\). Therefore one may replace \(c,p_0^{\rm app},f_l\) by \(c_\infty,p_0,f\) with pointwise absolute error at most
\[
                   C D^8(s^{k-1}+1/(\delta\sqrt l)).
\]
Take \(l\) polynomially large and \(k\) as above to make this \(O(D^{-a})\). In the ideal sum, pairs with equal positive eigenvalues give exactly the compressed diagonal bill with weights \(f(p_i)^2\). This uses the diagonalization in §1.2 even when eigenvalues coalesce. Positivity proves the lower side of (5). The upper side now needs only the **unequal** pairs with both \(p_i,p_j\ge\delta\).

**Bound for those pairs.** The normalized operator \(P=T^D/Z_D\) has trace one. At each \(\beta\),
\[
                    \|P'\|\le C D^4,\qquad \|P''\|\le C D^8 .        \tag{7}
\]
Indeed for the unnormalized product each differentiated step contributes a bounded score. Equivalently the absolute kernels of its first two derivatives are bounded by \(C D^4\) and \(C D^8\) times the positive product kernel. The same bounds apply to \(Z_D\) after division by \(Z_D\). Use \(\|P\|\le1\) and the quotient rule. For \(i\ne j\) of distinct eigenvalues,
\[
 |P'_{ij}|=|(J_c)_{ij}|\sum_{\nu=0}^{D-1}q_i^\nu q_j^{D-1-\nu}
       \ge D(q_iq_j)^{(D-1)/2}|(J_c)_{ij}|.
\]
This is pairing or arithmetic-geometric mean. Thus the price before damping and the external \(1/p_0\) is at most \(|P'_{ij}|^2/\sqrt{p_i p_j}\).

Order \(p_i\) decreasingly and let \(H_r\) be the sum of the first \(r\), starting with the vacuum. On a compact interval it is the supremum of traces against fixed rank-\(r\) orthogonal projections. This follows by writing their diagonal entries in the eigenbasis, each at most one with sum \(r\). Hence \(H_r\) is \(C r D^4\)-Lipschitz and \(H_r(\beta)+C r D^8\beta^2/2\) is convex, by (7). Its nonnegative second derivative measure on the interior of \(I\) has total mass at most \(C r D^8(1+|I|)\), using the one-sided slopes. Wherever the \(r\)-th level is separated from the next, the absolutely continuous part there dominates
\[
                  2\sum_{i<r,\ j\ge r}
                        \frac{|P'_{ij}|^2}{p_i-p_j}\,d\beta .        \tag{8}
\]
To see this, at such a point take the top spectral projection \(E\) by a contour integral of the resolvent around that finite cluster. It is locally twice differentiable by the inverse rule. Differentiating \(E^2=E\) makes \(E'\) off-block, and \([P,E]=0\) gives \(E'_{ji}=P'_{ji}/(p_i-p_j)\) across the split. Thus \(H_r'=\operatorname{Tr}EP'\) and \(H_r''=\operatorname{Tr}EP''\) plus the displayed density. The first term is bounded below by \(-C r D^8\). The sum converges by the positive split and finite rank. Integration over the union of separated intervals costs at most the total measure above, with no charge per avoided crossing.

For each ordered pair \(p_i>p_j\ge\delta\) choose the split just after the whole \(p_i\) cluster. It is separated and has \(r\le1/\delta\). Counting all these splits can only overcharge. For \(0<t\le1\) one has \(t(1-t^2)^n\le C/\sqrt n\) by the exponential bound. Use this with \(t=p_i-p_j\), the previous matrix-element inequality, (8), and sum \(r\le1/\delta\). Including both orders and \(1/p_0\), the total integrated excess is at most
\[
                C D^8(1+|I|)\delta^{-3}/\sqrt n .                   \tag{9}
\]
A power of \(D\) for \(n\) pays the desired \(D^{-a}\). This proves (5). Measurability also follows from local isolated clusters or limits of continuous weighted sums. There is no uniform lower bound on a level spacing anywhere in the proof.

**Application and failed step.** Equations (5)–(9) remove the rotation countercase at an additive integrated cost tending to zero on every bounded traversal. They give a sufficient measurement for R's use even without proving pointwise R. It suffices on each full fast traversal \(I\) below to prove
\[
       \int_I \frac{G_D^2}{w^2 S_D}\,d\beta \le K^2|I|+o(1) .         \tag{10}
\]
The denominator is bounded above and below at the fixed window. The price for all unequal levels in this test is proved small. The two-level model with \(m=(\beta_c-\beta)^2\) still defeats (10) by the diagonal part, since the speed grows like \(\sqrt D\) throughout a crossing of length of order \(D^{-1/2}\). Using only (7) loses powers of \(D\). The finite-temperature Wilson correlations remaining in (6) have no sign estimate of the required size after cancellation.


### 5.5 From a rate to a length, without monotonicity in the coupling

**PROVED · propagation.** I use the geometry in BUILD:1639–1669, in turn citing gap-crux-restate.md:170–219. Here are details to keep the direction of every inequality visible. Fix two spectator sides and vary integer sides \(i,j\ge3\) at the same coupling. Let \(W(i,j)=W(j,i)\) be the unnormalized partition function and write
\[
 \log W(i,j)=i e(j)+g(i,j),\quad e(j)=\log\lambda_0(j),\quad
 \ell=\inf_{i,j}\log W(i,j)/(ij),\quad d(j)=e(j)-\ell j .
\]
Thus \(g(i,j)\) is the log normalized heat sum, nonnegative. Bounded costs give finite \(\ell\). By the spectral sum, \(e(j)=\lim_{i\to\infty}i^{-1}\log W(i,j)=\inf_i i^{-1}\log W(i,j)\). Consequently \(d\ge0\) and \(\inf_j d(j)/j=0\). Convexity in \(j\) of \(\log W(i,j)\) follows from Cauchy–Schwarz in the other trace. Passing to the limit gives convexity of \(d\). Also \(d(lj)\le l d(j)\) for positive integers \(l\) by the decrease of power norms in that trace. A positive increment would force linear growth of positive lower slope thereafter, impossible along multiples of a near minimizer of \(d(j)/j\). Thus \(d\) is nonincreasing. By symmetry,
\[
 g(i,j)=j d(i)-i d(j)+g(j,i)\ge(j-i)d(j)\quad(j>i).
\]
For \(H\ge j\), the power norm bound \(\log W(i,H)\le (H/j)\log W(i,j)\), followed by dropping the nonpositive term \(-i d(H)\), gives
\[
              g(i,H)\le \frac{H}{j}\,[g(i,j)+i d(j)]
                          \le \frac{H}{j-i}g(i,j).                  \tag{11}
\]
Apply (11) along three spatial directions, time \(D\) fixed, from \(2D\) to \(4D\). Then double time, using the square of the sum to bound the sum of squares on excited levels. For \(S_D\le1\),
\[
                  S_{2D}\le(\exp(64 S_D)-1)^2\le C_* S_D^2 .         \tag{12}
\]
The notation \(S_{2D}\) now includes the doubled spatial sides. The bound follows from \(\log(1+s)\le s\) and the mean value theorem.

**PROVED · cost of a crossing.** Start at \(\beta=0\) with rank one, at a dyadic size large enough for all estimates. Write \(K_e=K+K_{\rm tail}\), taking \(K_{\rm tail}=0\) if (2) pays the tail. Allow a uniform additional \(o(1)\) in both rates. On a window, (1) and Cauchy–Schwarz give
\[
        -\frac{d\log w}{d\beta}
                =\frac{S_D'}{w S_D}
           \le\frac{V_D(h)}{w\sqrt{S_D}}+K_{\rm tail}+o(1).          \tag{13}
\]
In particular \(w\) need not be monotone. For any fixed \(\varepsilon>0\), a traversal from \(\gamma u\) to \(u\) inside the window costs at least
\[
                         \ell_*=\log\gamma/(K_e+\varepsilon)
\]
in coupling for all large sizes. With pointwise R this follows by integration. For the alternative (10) only test traversals of length \(l\le\ell_*\). By (5) and Cauchy–Schwarz the integral of the first term is at most \(\sqrt{l(K^2l+o(1))}\le Kl+o(1)\) uniformly. A shorter traversal would contradict \(\log\gamma\le K_e l+o(1)\). This also works for \(K_e=0\).

At the starting coupling \(S_D\le e^{-\gamma u}\). Follow that size to the first hit of \(e^{-u}\) before the desired \(\beta\). If there is no hit, keep the box. If there is a hit, take the last hit of \(e^{-\gamma u}\) before it. This full crossing costs at least \(\ell_*\). Double the entire box at the hit. By (12) the new box starts at \(S_{2D}\le e^{-\gamma u}\). These paid intervals have disjoint interiors, so there are only finitely many up to any prescribed coupling. If the target is itself a hit one may simply retain that box. For **each** \(\beta\ge0\) we have obtained a size with
\[
            S_D\le e^{-u},\qquad
            D\le C_\varepsilon e^{\rho\beta},\qquad
            \rho=(K_e+\varepsilon)\frac{\log 2}{\log\gamma}.         \tag{14}
\]
Pointwise R and H on boxes which never enter a window are unnecessary. Even the integral version need cover only the actual fast intervals of this construction. It would be circular to postulate the cost of each crossing itself and claim progress.

**PROVED · the reference.** For the references of X write \(F=td/4\) and \(W=Ld\) in links. With strict slack in (O), choose \(\varepsilon\) so that \(\kappa\rho<1+\alpha\). Then
\[
          \frac D F\le C t^{-1}d^{\kappa\rho-1+o(1)}
                      =O(t^{-\xi})\quad\text{for some }\xi>0.       \tag{15}
\]
Use \(d\le t^{1/\alpha}\) only on a positive power. The upper slope is sufficient. With \(\kappa\rho<1\) one can drop the upper cutoff constraint completely. More generally **\(D/F\to0\)** is the property needed below. For example an actual \(D=O(d)\) estimate along the reference sequence would suffice without a power. Equality of exponents with an unspecified \(o(1)\) does not imply this.

Double until \(D'=2^l D\in(F/2,F]\). Thus \(l\to\infty\), and (12) gives \(S_{D'}\le C_*^{-1}(C_*e^{-u})^{2^l}\). Only now enlarge all sides to \(W\) using (11) and increase time to \(F\) using monotonicity of \(M\). Therefore
\[
       \frac{t^3}{L^3}\log M_{\rm ref}(F;W^3)
             \le (td/D')^3 S_{D'}\longrightarrow 0 .               \tag{16}
\]
This order of enlargement avoids exponentiating a large spatial-volume error.


### 5.6 Why the direction of X works

**PROVED · conditional on the recovery and common-list hypotheses in §1.2.** Use physical arguments for the fine \(M\) and link counts for the reference \(M\). Let \(X_0,Y_0\) be the two antipodal fine slices. If \(K\) is the normalized half-time kernel, their joint density is \(p(x,y)=K(x,y)^2/M_{\rm fine}(t)\). For \(f=p/(p_Xp_Y)\) we have the direct bound
\[
 e^{-I(X_0:Y_0)/2}\le \mathbb E_p f^{-1/2}
   =\frac{\langle\sqrt{p_X}, K\sqrt{p_Y}\rangle}{\sqrt{M_{\rm fine}(t)}}
   \le M_{\rm fine}(t)^{-1/2}.
\]
Use Jensen, pointwise positivity and \(\|K\|=1\). In particular \(\log M_{\rm fine}(t)\le I(X_0:Y_0)\). The unrounded first half of (28) of plan-A-astra63.md:540–604 bounds the latter by \(I(P_{N,t})+C L^3t^{-4}\), with \(I(P)\) denoting mutual information between its two lists. This is the only information recovery input.

For the reference adapt the slab calculation there at lines 606–624. Write \(K_v\) for its normalized transfer kernel, with positive integer gaps \(g_1,g_2\ge F\). Before the separate readings, use as base measure on each slab its unnormalized transfer path measure of width \(v_i\), with end marginal \(K_{v_i}(x_i,y_i)\). Include the time links if needed. Relative to this product the joint density is
\[
                 K_{g_1}(y_1,x_2)K_{g_2}(y_2,x_1)/M_{\rm ref}(td).
\]
By positivity as operators, \(|K_g(x,y)|^2\le K_g(x,x)K_g(y,y)\), using continuous kernels and approximations to point masses. Separate the factors on each slab. Their integrals are at most \(\sqrt{M_{\rm ref}(g_1)M_{\rm ref}(g_2)}\) apiece, by the operator norm one bound between the two square roots of the kernel diagonals. Width zero uses the identity operator. Normalize the factors to probabilities and apply the two separate probability kernels. This gives a product \(R_1\otimes R_2\) dominating the reference outputs in the sense
\[
              Q_{j,t}\le M_{\rm ref}(F;W^3)^2\, R_1\otimes R_2 .
\]
No lower comparison is needed. Hence for the **fine** pair \(P=P_{N,t}\),
\[
 I(P)\le D_{\rm KL}(P\Vert R_1\otimes R_2)
        \le D_{\rm KL}(P\Vert Q_{j,t})+2\log M_{\rm ref}(F;W^3).      \tag{17}
\]
The first inequality discards marginal divergences. The second integrates the pointwise upper bound on the log density ratio under \(P\). It would not follow from small reverse KL or from a triangle inequality for KL.

At a fixed physical \(t\) and \(L>t\), (11) from \(L\) to any larger aligned spatial cube, at each fine cutoff separately, gives after the matched limits and opening space
\[
  0\le\Pi(t)\le\left(\frac{t}{L-t}\right)^3
                        \mathcal L\log M_{\rm fine}(t;L^3).          \tag{18}
\]
Indeed the factor for a larger side \(H\) is at most \((H/(L-t))^3\), which cancels in (3459). Take the same representative for all required sides. This is also the companion bound checked in check-november-pressure-carbon.md:194–218. Equations (16)–(18) and X now give \(\Pi(t)\to0\) at the dyadic times. The recovery remainder after multiplying by \((t/L)^3\) is \(O(1/t)\). The factor \(L/(L-t)\) is bounded. Between successive times the full heat trace is nonincreasing in time at fixed space, so the next interval costs at most the fixed factor \(2^3\) by (3459). Equivalently use (1689) on the common limit.

**CITED · exact extent of the consumer.** BUILD:52501–52507,53119–53127,55119–55155, and Gemini 4 Carbon's check check-november-pressure-carbon.md:112–194. With the matched heat lists, supported simple-vacuum characters, locality, stress, normalization, ultraviolet, point and other construction hypotheses used there, \(\Pi\to0\) plus its asserted local bounds gives bounded \(F(s)=\Pi(2^s)\) on the past range. Its integral over the preceding length \(h\) is at most \(C h\), extending by zero below the starting point. Thus the past hypothesis of Theorem 1731 holds and one sufficiently late small value gives the common strictly positive lower bound (3615) on the full gap in **every supported simple-vacuum character**. In using that theorem I am taking its construction hypotheses as supplied, with no replay. This completes the conditional proof of (O). It does not prove the required theory, the hypotheses in (O), nor a conclusion about the unreduced mixture or a different regulator.

### 5.7 A bill for X that can be computed before the last noise

**PROVED · conditional on the final local noise law of BUILD:8108–8114,16214–16226 as used in plan-A-astra63.md:606–614.** Identify SU(2) with unit quaternions, with inner product \(\langle X,Y\rangle=\operatorname{ReTr}(XY^{-1})/2\). At the fixed output resolution, the two lists together have \(n\le C_m L^3(1+\log t)\) coordinates. Their last noises are independent given a joint list of natural parameters \(z=(z_e)\), where each \(z_e\) is the predicted unit quaternion **times the actual noise coefficient**. Write
\[
    k(y|z)=\exp(\langle y,z\rangle-A(z)),\qquad
    A(z)=\log\int\exp(\langle y,z\rangle)\,dy
\]
for Haar probability. This incorporates different coefficients at the two cutoffs. They are bounded by a fixed constant at the common level. Suppose the reference uses this type of final noise as well. Let \(\mu,\nu\) be the two laws of **all** natural parameters. Any coupling \(\pi\) of them gives
\[
 D_{\rm KL}(P_{N,t}\Vert Q_{j,t})
       \le \tfrac12\int\sum_e |z_e-z'_e|^2\,d\pi(z,z').                \tag{X1}
\]
Indeed the Hessian of \(A\) is a covariance with operator norm at most one. Taylor's formula bounds the one-link divergence by half the squared displacement. Compare the two output laws with the *same* coupled latent pair attached on both sides, use conditional independence, then forget the latent pair. This construction of a proof coupling does not allow the reference to use shared noise to generate its two bands. Both latent marginals must be correct first.

**Consequence.** Take the infimum over couplings to obtain the squared Wasserstein cost for the product Euclidean metric. If its mean per link is \(O(d^{-p+o(1)})\) uniformly in the ordered upper limits, at a sequence \(d=t^{1/\alpha+o(1)}\) from below, the total scaled cost is at most \(C t^3(1+\log t)d^{-p+o(1)}\), which tends to zero when \(3\alpha<p\). This uses no independence of the predictors. A calibration which spends \(d^{-p}\) *per four-dimensional site* before restriction would instead have a factor of \(t^4\) if paid on the whole cylinder.

**PROVED · quadratic cancellation can be used twice.** Fix an order of the links. Under \(\pi\), sample the actual fine readings with the fine noises. For each \(e\) let \(\mathcal H_e\) contain the whole reference predictor vector and the **earlier fine noisy outputs**, and no other variables. Put \(\Delta_e=z_e-z'_e\). Then another upper bound on the left of (X1) is
\[
 C_m\sum_e\mathbb E\left[
        |\mathbb E(\Delta_e\mid\mathcal H_e)|^2+
                 \big(\mathbb E(|\Delta_e|^2\mid\mathcal H_e)\big)^2
                                \right].                            \tag{19}
\]
To prove it attach only \(z'\) to both laws. Its marginal is \(\nu\) on either side. In the divergence chain rule the fine conditional density of \(y_e\) given this history is \(\mathbb E[k(y_e|z_e)\mid\mathcal H_e]\) as a function of \(y_e\), while the reference uses \(k(y_e|z'_e)\). At bounded parameters the density is bounded below by a positive constant, and its first two parameter derivatives have bounded norms uniformly in \(y_e\), by differentiation of the compact integral. Expand about \(z'_e\) before taking the conditional mean. Bound divergence by the integral of squared difference divided by the reference density, by \(\log x\le x-1\), and forget \(z'\). This proves (19). Thus a displacement with second moment of order \(d^{-2}\) can cost \(d^{-4}\) if the conditional first moment is of order \(d^{-2}\) and both claims hold in the indicated square norms. Conditioning on the earlier observations is essential. A common random sign can be learned from them.

**PROVED · remove the unknown coupling from one sufficient test.** Work instead with each law's own posterior for \(z_e\) at the *same numerical earlier history*, integrated at the end under the fine history. Densities are strictly positive. For each \(r\) let \(T_{e,r}\) be the difference between those conditional expectations of \(e^{-A(z_e)} z_e^{\otimes r}\), with the scalar interpretation at \(r=0\). Let \(C_0\) bound \(|z_e|\). Then for integer \(l\ge0\),
\[
 D_{\rm KL}(P_{N,t}\Vert Q_{j,t})\le
 C_m \sum_e \mathbb E_P\!\left[
 \left(\sum_{r=0}^{l}\frac{\|T_{e,r}\|}{r!}\right)^2
             +\left(\frac{C_0^{l+1}}{(l+1)!}\right)^2\right].        \tag{20}
\]
Indeed expand the conditional densities in \(\langle y,z_e\rangle\). Tensor contraction costs at most the Euclidean tensor norm, and the uniform remainder follows from the exponential Taylor bound, absorbing fixed exponentials into \(C_m\). Apply the same divergence bound to the conditional densities and sum. Taking \(l\) a sufficiently large multiple of \(\log t/\log\log t\) pays every prescribed inverse power of \(t\) in the remainder, since at least the upper half of the factors in a factorial are at least half its argument. The retained moments, including variation of their conditioning laws, are unpaid. No claim is based on an expansion of the Wilson action at large field.


### 5.8 Matching at fixed geometry and the missing power

**PROVED · no rate, conditional on the specified matched data, common refinement and forward locality.** Take an additional common refinement if necessary. At each fixed \(j\), the vectors of natural parameters for the two lists lie in a fixed compact ball product. Their laws have a weakly convergent subsequence. One can do this in the stated order, first for the inner limit at each fixed tuning period and then on the resulting outer sequence, simultaneously for the countable set of rectangles by diagonal extraction. Keep the original convergent thermal and field data. Weak convergence on this compact space implies convergence in the squared transport cost. For instance partition into sets of diameter below \(\epsilon\) with limit-null boundaries, match the common mass in each set and pay at most the squared diameter of the space for the leftover mass, which tends to zero. Such partitions follow by a finite ball cover with radii avoiding the countably many boundaries of positive measure. The triangle inequality for root cost follows by conditioning two couplings on their common marginal and using the square-norm triangle inequality.

On this refinement choose, for each fixed \(j\), an actual finite period and then a sufficiently fine member of its inner sequence within any required error of the double limit. Use its own Wilson parameter and its own readings as reference. This is a choice of parameters before the fine limits. Forward scopes at fixed sufficiently high \(m\) fit two separate slabs with gaps at least \(td/4\) eventually by the summable ranges (BUILD:16157–16174). All downward tags and noises used on one side can be sampled there independently of the other side conditional on the reference. The only random input common to the two experiments within this reference is its physical Wilson field. Require the asymptotic bare slope of the selected family, as in BUILD:939 and §1.2, and enforce its upper bound to within \(o(1)\) by taking the member sufficiently fine. No rate of approach to the limiting law is needed at this step.

In particular, one can have root transport distance of the reference to the limiting predictors below \(1/t\), with \(d_j\to\infty\), and then (X1) bounds the ordered upper KL by \(1/(2t^2)\). This proves **all of X except the upper bound on \(d_j\)** for this choice of common refinement. It is not an assertion of convergence along every unrefined schedule. If the outcome of R with paid tail gives \(\kappa K_e\log 2/\log\gamma<1\), (15)–(18) already suffice with this comparison. One can then even take the fine lattice itself in (14) at fixed large \(t\) and pass to the fine limit directly using (11)–(12). In that special case an X job would be redundant.

**PROVED · quantitative version if an adjacent comparison is found.** Here is the cost of passing through many resolutions. For a given rectangle suppose available laws of all predictors \(\mu_i\) at increasing inverse meshes \(d_i\), with \(d_{i+1}\ge3d_i\), converge to the very same ordered limiting law and meet the calibration requirements. If, from the chosen reference index \(i_0\) on, the adjacent squared transport cost divided by the number \(n\) of observed links satisfies
\[
 n^{-1}W_2^2(\mu_i,\mu_{i+1})\le C_\epsilon d_i^{-p+\epsilon}
                        \quad(0<\epsilon<p) ,                       \tag{21}
\]
uniformly on the required rectangles, then the cost to the limit per link is at most \(C'_\epsilon d_{i_0}^{-p+\epsilon}\). Sum the geometric series of the square roots and square. It suffices to have the estimates for each fixed arbitrarily small positive \(\epsilon\). To choose the last \(d_{i_0}\le t^{1/\alpha}\) with \(d_{i_0}=t^{1/\alpha+o(1)}\), one needs logarithmic spacings tending to one, \(\log d_{i+1}/\log d_i\to1\), on that usable sequence. This does **not** follow for a sparse extraction from the single-history block schedule. Nor is a telescoping chain to a different tuning-period limit admissible. Equation (21) is a sufficient unpaid input.

**PROVED · joint versus gauge redundancy.** When the two predictor laws are invariant under the same compact group of vertex gauges on the observed graph, squared transport in (X1) may use the minimum squared distance over *one gauge transformation of the entire list*. Indeed for a coupling of the original data, rotate its second entry to within \(\epsilon\) of the orbit minimum, then apply one fresh common Haar rotation to both. A measurable choice within \(\epsilon\) is obtained by the first successful entry of a countable dense subset. The laws after Haar averaging are the two original invariant laws, because a fixed rotation before the Haar integral is immaterial even conditional on the original pair. The cost is preserved by the common isometry. Send \(\epsilon\) to zero and take infima. This does not permit independent alignments on overlapping link neighborhoods. Invariance is required at the latent level for this use. One can always symmetrize a latent representation of an invariant output law by the compatible Haar action since the last noises are equivariant. On disjoint observed graphs the gauge rotations used for symmetrization can be independent on the two sides.

**Failure of the no-rate argument.** For illustration take two coordinates with unit quaternion predictors \(z,z\) with \(z\) equal to one of two opposite unit vectors. At a fine limit let their common sign be fair. At mesh \(d\) give the positive sign probability \(1/2+\epsilon_d\), where \(\epsilon_d\downarrow0\) arbitrarily slowly. Weak convergence and full-support last noises hold. The two-point latent cost per coordinate is \(4\epsilon_d\) because probability mass \(\epsilon_d\) must switch between points at distance two and the remainder can stay put. Even after noise the first-coordinate mean along the axis changes by a fixed positive multiple of \(\epsilon_d\), since pairing opposite hemispheres gives a strictly positive mean for the positive predictor. Repeating independent copies gives divergence growing at least as their number times \(c\epsilon_d^2\). Indeed for a bounded reading the variational inequality \(D(P\Vert Q)\ge a\mathbb E_P Y-\log\mathbb E_Q e^{aY}\) follows by taking the divergence to the tilted law. The second derivative of the log moment is bounded by one for \(|Y|\le1\), so optimize the quadratic. Divergence adds on products. Thus compactness alone is compatible with failure of every power budget, for example with \(\epsilon_d\) of inverse-logarithmic size. This example does not meet the Wilson hypotheses. Its role is to locate the missing uniformity.


### 5.9 Returning to the actual unpaid Wilson score

**PROVED · a uniform cutoff on the total slab cost.** I tried to pay R by bounding first the large-action contribution. Unlike a bound on the whole thermal covariance, this estimate is in operator norm before thermal weighting. It removes that contribution at every positive coupling on the growing Wilson boxes. It also improves (1) at weak coupling. It leaves the typical-action response.

Let \(E\) be the number of spatial links on the box, of order \(D^3\). Write \(H=-B\ge0\) for the slab cost inside the transfer integral of §5.2, including the halves of the spatial costs. Denote by \(T^{[H;R]}\) the positive-kernel integral with the extra factor \(H{\bf1}_{H>R}\) inside. Here positive-kernel means positivity preserving, with no assertion about the signs of its eigenvalues. For a sufficiently large absolute \(A\) and \(R=A E/(1+\beta)\),
\[
  \boxed{\quad
   \frac{\|T^{[H;R]}\|}{\lambda_0}\le
      \frac{C}{1+\beta}e^{-c E},\qquad
   \frac{\|T'\|}{\lambda_0}\le \frac{C E}{1+\beta} .
                 \quad}                                             \tag{22}
\]
Increasing \(A\) can make \(c\) arbitrarily large, with a corresponding change of constants. These are estimates for the isotropic SU(2) Wilson integral, independent of \(s\) and all cutoffs.

*Proof.* With \(a(\beta)=\int e^{-\beta(1-\operatorname{ReTr}g/2)}\,dg\), one has for \(\beta\ge1\)
\[
        (c_1\beta^{-3/2})^E\le\lambda_0(\beta)
                      \le a(\beta)^E\le(C_1\beta^{-3/2})^E .          \tag{23}
\]
The normalized unit-sphere measure in \(\mathbb R^4\) on quaternions is Haar by left and right orthogonality. The price is half the squared Euclidean chord to identity. In a fixed small cap the three imaginary components parametrize the sphere with surface density bounded above and below by positive constants, and the chord is comparable to their length. The remaining compact set has cost bounded away from zero. Comparison with the three-dimensional Gaussian integral gives the upper bound on \(a\) and a cap of chord at most \(c_2/\sqrt\beta\) has mass at least \(c_3\beta^{-3/2}\) for a fixed small \(c_2>0\). Dropping spatial costs and integrating the row of the time kernel gives \(a^E\). Symmetry gives the same column bound, hence the operator bound by Cauchy–Schwarz.

For the lower estimate remove the time-link projection temporarily. The unprojected operator with the two spatial factors commutes with the simultaneous action of vertex gauges and has a unique normalized strictly positive top vector. Every gauge transform of that vector is the same vector by uniqueness. The projection therefore retains the norm. Use the normalized indicator of the product of the small caps on all spatial links in the **unprojected** Rayleigh quotient. Bi-invariance of chord and its triangle inequality put each plaquette within a fixed multiple of \(1/\sqrt\beta\) of identity, since the unprojected time links are identities. The weight is at least \(e^{-C E}\). The squared normalization cancels one of the two cap volumes and gives the left side of (23). This avoids paying the volume of a cap of time gauges as an extra power of \(\beta\).

Thus \(\lambda_0(\beta/2)/\lambda_0(\beta)\le C_2^E\) for \(\beta\ge2\). For such \(\beta\) use
\[
 H{\bf1}_{H>R}e^{-\beta H}
       \le (C/\beta)e^{-\beta R/4}e^{-\beta H/2}
\]
by maximizing \(H e^{-\beta H/4}\). Integrate the kernel, dominate on absolute values as for (1), and choose \(A\) to overpower \(C_2^E\). On \(0\le\beta<2\) increase \(A\) so the bad set is empty by the bounded cost per plaquette. On the remaining slabs \(H\le R\), proving the second bound of (22).

**PROVED · apply it to the live cases.** Define the truncated relative score by substituting the insertion \(-H{\bf1}_{H\le R}\) for the derivative, in the **same** transfer and compressed eigenspaces, with its own vacuum subtraction. Measure the square norm of each compressed matrix, without assuming that it commutes with the true compressed derivative. By the triangle inequality for the direct sum of these weighted Hilbert–Schmidt spaces, the change of \(V_D(h)\) is at most
\[
             \frac{CD}{1+\beta} e^{-cE} e^{h/D}\sqrt{S_D} .         \tag{24}
\]
Indeed on each retained space the norm of the error as an operator is at most \(CD e^{-cE}/((1+\beta)r_i)\) by (22). Squaring and multiplying by the dimension bounds its squared Hilbert–Schmidt norm. Thus for every fixed \(b\) the change at \(h=b\log D\) costs less than any inverse power of the side times \(\sqrt{S_D}\). The same suppression holds for a first moment on that retained range. The powers \(D^8,D^4\) in (2) can also be divided respectively by \((1+\beta)^2,1+\beta\) by the second part of (22).

For omitted levels without H one still has the crude unconditional count
\[
        \log M(D/2)\le C E(1+\log(1+\beta)) .                       \tag{25}
\]
Indeed \(M(D/2)\le\operatorname{Tr}T^2/\lambda_0^2\), the kernel of \(T\) is bounded by one, and (23) or the uniform lower weight at \(\beta\le1\) suffices. If a size was just reached by doubling in §5.5, the half-time count is much better **at the entry coupling**. It has log at most \(64 e^{-u}\) there by (11) at the previous time. At distance \(\Delta\beta\) forward, the log can rise by at most
\[
 C D^4\log\big(1+\Delta\beta/(1+\beta_{\rm entry})\big).
\]
For this **one-sided** bound, write \(v=D/2\). Taking absolute values in the spectral derivative would introduce \(M(v-1)/M(v)\), which need not be bounded by the window. Keep the sign instead. The unnormalized partition function \(Z_v\) is nonincreasing by its defining integral of nonnegative costs. Thus
\[
         (\log M(v))'=(\log Z_v)'-v\lambda_0'/\lambda_0
                   \le v\|T'\|/\lambda_0\le C D^4/(1+\beta).
\]
Integrate. In particular a logarithmic count is automatic in an initial interval of length of order \((1+\beta_{\rm entry})D^{-4}\log D\). It is not automatic throughout a traversal of order one. No lower bound on the time spent cold before reaching the window was assumed.

**Where this fails.** On the remaining retained spectrum (22) gives only
\[
  \frac{V_D(b\log D)}{w\sqrt{S_D}}
        \le \frac{C D^4}{(1+\beta)u}\exp(b\log D/D).                \tag{26}
\]
This is still a volume cost at couplings of order \(\log D\). The two-level critical speed of §5.1 can fit inside it. Rare *total slab* cost is paid, but (24) says nothing of a single large plaquette surrounded by normal ones. The argument uses the compact three-dimensional group geometry. Similar small-cap estimates persist for abelian groups with the corresponding dimension. It has not found long-distance nonabelian discrimination.


### 5.10 A smaller target inside R and H

**PROVED · sparse and moving tests.** It is possible to state the first unpaid Wilson estimate on a prescribed coupling strip of **bounded width per size** and even to throw away a positive fraction of sizes. This is useful if there are exceptional tunings. The price is explicit.

Fix an even starting side \(D_0\) and \(D_j=D_0 2^j\). Choose a set of usable indices, and let \(g_j\) count those strictly before \(j\). Fix \(\ell>0\) with
\[
               (K+K_{\rm tail})\ell<\log\gamma .
\]
At each usable \(j\), ask for R and the tail payment **only in the intersection** of the occupied window with
\[
                       g_j\ell\le\beta\le(g_j+1)\ell .               \tag{27}
\]
Use a common set for the two payments. Equivalently one can require the integrated sufficient estimates (5), (10) and an integrated upper cost \(K_{\rm tail}|I|+o(1)\) for the omitted positive first moment divided by \(wS_D\) on each such traversal \(I\). The errors must be small enough for the strict traversal margin at every credited step. Include the finite initial portion, start sufficiently far out with estimates valid **from the first credited step**, or provide a proved entry at the chosen starting size and shift the clock by that entry coupling. An asymptotic statement with a preassigned strip intercept and an unpaid initial segment is not sufficient. A convenient sufficient uniform alternative is the entire cone \(0\le\beta\le(j+1)\ell\) from a sufficiently large starting side.

In the doubling procedure let \(\beta_j\) be the coupling at entry to box \(j\) if reached. Then \(\beta_j\ge g_j\ell\). For induction, the next entry is never earlier. If step \(j\) is credited and the next entry were before \((g_j+1)\ell\), the entire last traversal from \(\gamma u\) to \(u\) would lie in (27), contradicting (13) with the strict margin. A step without a next entry leaves a cold box. Thus the claim is true from the rank-one start, without knowing any of the entry times when specifying the tests.

If \(\liminf_j g_j/j\ge q>0\), choose any \(q'<q\). At a current box of index \(j\), \(j\le C+\beta/(q'\ell)\), hence in (14) we may use \(\rho=\log 2/(q'\ell)\). There can be no infinite sequence of entries at bounded \(\beta\). The overlap becomes
\[
              \kappa(K+K_{\rm tail})\frac{\log 2}{\log\gamma}
                                  < q(1+\alpha) .                 \tag{28}
\]
More precisely choose \(\ell,q'\) so that \(\kappa\log 2/(q'\ell)<1+\alpha\) as well as the traversal margin. All estimates must hold for **that** choice. One cannot choose a new strip after proving a bound on a different strip. The same argument with \(\kappa\log 2/(q'\ell)<1\) works without a power in X. For \(q=1\) this permits a zero-density exceptional set at arbitrarily small fixed loss of slack.

**ARGUED · value and limitation.** These are alternative sufficient targets for the very same R and H jobs. In particular on a claimed counterexample to a finite-exponent growth bound there would have to be too many failed payments, not just one rare degeneracy. Different good sets in R and H must be intersected and the resulting density recomputed with the same clock. No bound on the density of failures in the Wilson integral is asserted. The sparse test carries an induction, so the failure of an isolated input at a particular side has no automatic adverse consequence for the unsparsified mathematical problem.


### 5.11 Strengthening the countertest to a local model

**PROVED · separation on local symmetric hard-constraint models only.** One might object to the arbitrary number of levels in §5.1 because the spatial size there is just a label. Here is the same failure in a single finite-state nearest-neighbor model in four dimensions, with permutation symmetry of axes, nonnegative transfers and the same law for every side length. It explains why the separate R and H author briefs have genuinely different countertests. It is not a Yang–Mills model.

Take a site to be either blank, of weight one, or occupied with four binary marks, of weight \(z=\beta/\beta_c\) where \(\beta_c>0\). Neighbors must have the same occupation. On an occupied bond along axis \(\mu\), require equality of mark \(\mu\) only. Each bond compatibility matrix is a sum of positive blocks of ones. Multiplying copies along the time direction and conjugating by the square root of the slice weight gives a nonnegative transfer as an operator, in any direction. Equivalently the symmetry and transfers follow from the enumeration below. Hard zero weights and possible degeneracies outside the window are allowed in this test.

On a spatial cube of side \(L=2D\) an occupied slice has \(2^{L^3}\) choices of time marks. The three spatial marks have jointly \(2^{3L^2}\) choices, one binary choice per line in the corresponding direction. For each fixed set of time marks the next occupied slice can take every allowed configuration of spatial marks, with transfer entry \(z^{L^3}\). Thus, besides the blank eigenvalue one, the positive spectrum for \(z>0\) consists of
\[
               r=2^{3L^2}z^{L^3},\qquad n=2^{L^3}
                  \quad\text{copies}.
\]
The full torus partition function is one plus \(z^{\rm volume}\) times two to the total number of coordinate lines, also manifestly symmetric. The start is rank one. When \(r\ge1\) the normalized excited sum is at least \(n-1\). Hence the window occurs only for \(r<1\), with a simple blank top, at
\[
      S_D=n r^D=e^{-w},\qquad
      \log z=-3\log 2/L-\log 2/D-w/(DL^3).
\]
For every fixed \(b\), eventually **R holds with zero** throughout every such window, since \(x=w+L^3\log2\). H fails there by \(M(D/2)=1+\sqrt{n e^{-w}}\). The relative positive first moment divided by \(wS_D\) is \(DL^3/(\beta w)\), unbounded. At \(\beta=\beta_c\) no cold box exists. All the failures arise in a single fixed local family. Positivity of the transfer as an operator and crossing alone cannot fill the tail bill.

Delete all four marks, keeping the occupation constraint. Now there are just two nonzero levels \(1,z^{L^3}\) at \(z>0\). At \(\beta_c\) they coincide. Approaching from below in the window, \(S_D=z^{DL^3}\). H holds uniformly since \(M(D/2)=1+\sqrt{S_D}\) on either side, and R fails since its ratio is \(DL^3/(\beta w)\). Thus H too permits loss of every cold box at a fixed coupling. The proof uses the full trace with multiplicity when the top is degenerate and uses the derivative only at a simple top in the window. The examples do not have the everywhere strictly positive finite-coupling kernel of Wilson theory. They disprove neither target for that theory and do not earn a strict-weakening verdict on r8.

**ARGUED · implications for the dispatch.** A test demanding a bound on the full action curvature or the whole first derivative in the first example would reject a perfectly accurate answer to the restricted question R. In the second example the tail job could succeed without touching the hard physics at all. This is why I would spend a continuation on the actual diagonal matrix elements behind (10), permit the smaller domain (27) subject to its start, and reserve H for the case of a numerical overlap of proved rates.


### 5.12 Kernel record and scope

**CHECKED by the Lean 4.36.0 kernel, finite algebra and induction only.** All files here are relative to ym4d-plan-2583/. Window.lean covers the two-state cancellation, polynomial pair in (3), change of center, nonnegative damping on a common integer grid, integer exponent clearance in (2), the three spatial factors, a natural-number squaring induction and the surface budget arithmetic. Crossing.lean proves the entry induction on an arbitrary finite prefix from the two stated order implications, the intersection count, and an integer density inequality. Local.lean proves the cleared line-count identity, the multiplicity identity at half time and the constant-block trace recursion. These are the precise kernel scopes. The transfer, analytic, probabilistic and limiting arguments, including the analytic hypotheses of the induction, are written proofs for review. Nothing here formalizes the Yang–Mills estimates in Lean. No finite numerical trial, fitted rate or Monte Carlo observation is a proof input.

The initial pgrep, ps and top process checks failed in the sandbox. A direct Activity Monitor query was also unavailable. I used a full lsof name inventory validated against the running shell and the listing process, with matched process/name counts and no diagnostics. An empty filtered list alone was not used as clearance. The invocations from this directory used the requested ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0 and ~/.elan/bin/lean -j1 -M 4000 with the indicated file. The scripts are run.zsh, crossing.zsh and local.zsh. All five preflights in preflight.log reported no other Lean or Lake job, with free memory 75%, 76%, 76%, 76%, 76% respectively. Scripts retain source snapshots, complete logs and exit codes. W01 passed. W02 passed with deprecated simplifier names, corrected for W03. W04 failed from rewriting the wrong nested power in line_count. Its axiom output is invalid as proof evidence. I specified the two powers explicitly and replaced an extraneous test by the block recursion. W05 passed. The three final invocations W01, W03, W05 exited zero. Each theorem is followed by its own axiom command.

**Verbatim final output in file order.**

~~~text
'Window.rotating_pair' depends on axioms: [propext, Classical.choice, Quot.sound]
'Window.three_period_pair' depends on axioms: [propext, Classical.choice, Quot.sound]
'Window.change_of_center' depends on axioms: [propext, Classical.choice, Quot.sound]
'Window.dephase_factor' depends on axioms: [propext, Quot.sound]
'Window.half_tail' depends on axioms: [propext, Quot.sound]
'Window.log_tail' depends on axioms: [propext, Classical.choice, Quot.sound]
'Window.three_axes' depends on axioms: [propext, Quot.sound]
'Window.dyadic' depends on axioms: [propext, Quot.sound]
'Window.surface_power' depends on axioms: [propext, Quot.sound]
'Crossing.entry_marks' depends on axioms: [propext, Quot.sound]
'Crossing.joint_count' depends on axioms: [propext, Quot.sound]
'Crossing.cost' does not depend on any axioms
'Local.line_count' depends on axioms: [propext]
'Local.half_time' depends on axioms: [propext]
'Local.trace_block' depends on axioms: [propext]
~~~

**Record of scope.** The standalone bodies in briefs/ duplicate §2. The source-data/ directory contains public reading extracts as data. The initial Clay URL with a different month failed, and the linked June copy was available. An initial attempt to read the paper service response as a structured object failed, then the text response was retrieved. No base replay, certification of the outside thread or attached scans, independent check 0, dependent dispatch or edit of a standing record was done. No paid operation, account, publication, remote message, commit or push.

### 5.13 Handoff

**PROVED here, awaiting 0.** The close-level excess is paid on bounded traversals by (9). The high total slab cost is paid by (24). The omitted levels can be paid by (2) at a data-dependent cutoff, and the count is controlled just after a doubling. The last observation noise and the diagonal comparison without a cutoff ceiling are paid under the stated data. These are subsidiary estimates. No strict comparison of the entire new premise to the old one is established on the actual retained theory.

**OPEN.** The live R case is motion of excited eigenvalues *within* the retained subspace on ordinary slabs. Even after all the subtractions in (6), the rigorous upper scale in (26) still admits the fast crossing. The live X case is slow variation of the full predictive law across nearby matched resolutions, including the earlier observations in (19)–(20). It can exhaust every positive power while satisfying compact convergence. The live H case is an exponential number of faint modes before the end of the relevant interval. The initial count and (25) leave it possible. These are concrete remaining liabilities for the next authors. I have no physical bound forcing their costs to fit together. The next job is 0.

RESULT: Proved conditional overlap and finite Wilson estimates for level mixing, large slab costs and noisy observations, with finite algebra and induction kernel-checked. Failed to bound the diagonal speed, the growing-box cutoff error or the full omitted contribution at compatible rates. The first unpaid step is R on the ordinary occupied Wilson levels. No gap, checked path or endpoint change.
