# Row 2545 · What to run for the four-dimensional Yang–Mills gap

**Tadeusz Balaban · the prompt I would give in his place** (my choice and my words, not a quotation)

> Build a proof around a quantity that survives removal of the cutoff and controls the physical spectrum. Fixed-lattice decay can lose its scale, perturbation theory can miss the gap, and another equivalent test leaves the same burden. Find the first estimate where the actual Yang–Mills measure can beat those failures. Give it a falsifiable test, an independent check, and a stop rule that protects the next run.

**Owner action required for this decision — none.** No purchases, accounts or public action.

**ARGUED · question audit.** Keep the Clay target. Axioms and a positive number alone would leave out the identification as pure Yang–Mills. Keep the ultraviolet identification, nontrivial local observables, a vacuum sector and a single positive lower edge on its entire excited spectrum. Do not require uniqueness of every continuum limit or a bound on every cutoff state to prove existence. The planning question I would replace is “which piece of the latest equivalence next?” Ask instead “which missing *implication* can the actual dynamics supply that the spectral axioms cannot, and what would that buy on one continuum theory?” A decomposition can be exact and still give no reason for any of its hard pieces to be true.


## 1 · Decision and order

**ARGUED · Change the experiment.** Spend the next author time on the spatial law of a *prepared* stress fluctuation. Ask whether it can sit at nearly zero cost in the spatial variables for an arbitrarily long physical time. There is a budget for how much information can be lost as a time boundary recedes. On the exact Wilson measure one can charge that budget for spatial variations, including changes of many links at once. The opportunity is to price the individual links locally, isolate the signed contribution of different links and test just the part of the static spectrum occupied by the physical preparation. No transfer gap on cutoff states enters the proposed inputs.

**PROVED below, author only.** P in §5 gives the finite-volume inequality (5), including a local metric, the price of coherent changes, and an integrated test. It applies on the weak trajectory without replacing a finite periodic system by its ground-state chain. **OPEN** are the three physical estimates in (7). In particular the price of a coherent change has not been shown small. I would put the direct attack on the static lower bound first, ahead of both supporting investigations. I would give no time this round to deriving further criteria for entry, M or H.

### 1.1 What the result would buy

**CITED.** [Jaffe and Witten, §4 and footnote 1](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6). LANE means the staged hard-route directory. Bare note names refer to its library. LANE/GOAL.md:12–24 selects cmtev-contract-r8.md:32–231 over the older section 0. See especially r8:38,50,61–116 and cmtev-skeleton-r1.md:89–99. Use compact connected groups with nonabelian simple Lie algebra, including central quotients. The theory must have a unique vacuum and cyclic joint gauge-invariant local fields identified with curvature and covariant-derivative polynomials, with justified mixing, renormalization and short-distance Yang–Mills behavior including stress and operator products. Require Wightman properties or reconstruction to them. Keep the lane's working bar of matching at every finite perturbative order and the deferral at r8:88. Clay does not fix a particular order. The gap is positive and finite, per group, on the orthogonal complement of the vacuum. An isolated lightest particle is unnecessary.

**ARGUED.** Use defining SU(2) first. Unit quaternions give an exact local Hessian bound in the variables of the physical construction. The time argument uses no rank limit. It would extend to other compact connected matrix groups with the corresponding bounds on second derivatives of single-link insertions in their action. Those bounds exist at fixed representation on a compact group. This statement gives no transfer of a dynamical estimate, of a matched construction or of field identification to another group. A positive answer for SU(2) would leave the other groups outstanding.

**CITED as hypotheses only.** N denotes the staged November release, lean/YangMills, extension .lean. Use N/Geometry:16–45, WilsonLattice:20–57, LatticeFields:49–83, PerturbativeMatching:17–53, Existence:18–37, CorrelationHierarchy:24–49,117–152,177–197, Phases:13–48, StressTensor:57–91, VacuumReconstruction:35–104. Hold fixed one Wilson.Construction and MatchedRun, one strictly increasing sequence of physical periods, its returned refinement and the selected character of that very hierarchy. One successful compatible choice would suffice. All uses of the November statements remain conditional. No verification of that construction is commissioned.

**CHECKED · Opus 5.5, rows 2525, 2529 and 2542.** See next-plan-2524-astra63.md:398–453 and its check:253–312, plan-2524-D-astra63.md:13–29,226–268 and its check:249–264,458, plan-2533-H-astra63.md:326–363 and its check:635. Use the three curls
\[
 W_{ij}=\partial_i T_{0j}-\partial_j T_{0i},\qquad
 C(t)=\int e^{-tE}\,d\nu(E),\quad t>0 .
\]
Here 0 is time, last in N. Sum their vacuum energy measures at one spatial point at positive imaginary separation. Equivalently use the **negative** Euclidean mixed-stress curl sum. Use the real and imaginary parts as real components for all spatial probability calculations. Under the same implementation, locality, spectrum, covariance, cyclicity and field assumptions as in H, the edge \(m_W=\inf\operatorname{supp}\nu\) satisfies
\[
                 m_W/2\le m_{\rm phys}\le m_W .
\]
This uses the rotation charge on all compact words and boosts. There is no assumption that the three curls generate all states. Use the nonzero reading, as supplied under the stress normalization and short-distance premises of next-plan-2533-astra63.md:29–50 and its Opus 5.6 check:25–35,54–75. If the reading vanishes identically, invoke the hole argument at every finite threshold before forming ratios. That alternative conflicts with nontriviality under these premises.

### 1.2 The experiment in the briefs

**DEFINITIONS · P, revision 2545.1.** Use the matched weight \(\exp[-\beta\sum_p(1-\operatorname{Re\,tr}U_p/2)]\) against product Haar probability, each geometric plaquette once. Let \(a\) be mesh and the circle have \(2L\) steps. Fix a physical initial separation \(t>0\) and a physical duration \(T>0\). Write \(n=\lfloor T/a\rfloor\). Use the positive-half vector Q of plan-2524-D-astra63.md:230–249. In detail use centered spatial differences at fixed physical displacement of the tokens for \(i\mathcal T.{\tt stress}_{0j}\) to form the curls at \(t/2\). Include the separated train for a normalized polynomial in phase signatures and their conjugates, reflected adjoints for conjugates, with empty stations as needed. Keep the train fixed throughout the finite sum. Use integer mirrors and a fine enough, large enough torus that Q fits strictly between rows 0 and \(L-n\). This support condition is eventual for each fixed train. Choose the microscopic representatives, differences and normalized polynomial sequence consistently for all the estimates. No bound uniform in the mesh on the raw norm of Q is presumed.

Write \(X_j\) for the spatial links at time \(-j\), \(R\) for the spatial links at \(L\), and set
\[
 f_j= {\bf E}[Q\mid X_j,R],\quad S_j=\|f_j\|_2^2,\quad
 Y_j=\|{\bf E}[Q\mid X_j,\ \mathrm{row}\ L-j]\|_2^2 .
 \tag{1}
\]
The symbol \(Y_j\) here is a squared norm, distinct from the earlier \(t^{10} C(t)\). The star on a limit means mesh at fixed period, refined period, train spacing, localization by polynomial squared weights at that character, then spatial difference limit. Use nested limsup or liminf in the same order where needed. Only afterwards change t or T. The normalizations \(S_0=Y_0\to_* C(t)\), \(Y_n\to_* C(t+2T)\) follow from the cited two-diameter argument with the shift T in place of \(t/2\). In the latter train all offsets from the center change by a common fixed amount on each side. Phase translation invariance leaves the same weight. No uniform convergence in j is required. In general \(S_n\le Y_n\), with a positive difference possible. Equating them by reflection would be wrong.

Use the density \(p_j(x\mid R)\) of \(X_j\) relative to product Haar, with the far row fixed. Write \(Z_j\) for **all** links other than \(X_j\), including time bonds. All derivatives below act only on x with its product of unit round metrics. Let \(q_j(x\mid Z_j)\) be its one-row Wilson conditional density. Put
\[
 s=\nabla\log q_j-\nabla\log p_j,\quad M={\bf E}[s\otimes s\mid X_j,R],
 \qquad D_i=(1+6\beta)I+(\nabla^2\log p_j)_{ii},\quad D=\bigoplus_i D_i .
 \tag{2}
\]
Indices i label links of the near row. At fixed cut these are ordinary finite-dimensional objects. \(M\) is the covariance of the two temporal staple forces with the row pair fixed. In §5 the inequality \(D_i\succeq I+M_{ii}\) pays the diagonal exactly up to slack, including exceptional configurations. The mean of \(D_i\) in any unit left-invariant direction is at most \(1+6\beta\). Only the first inequality is used as an operator comparison.

Fix any positive inverse physical length \(\rho\) as a unit, used throughout. In the conditional law at R take the positive spatial operator, potential and response
\[
 A=\nabla^*_{p_j}D^{-1}\nabla,\qquad
 u=(A+\rho a)^{-1} f_j,\quad h=Au,\quad v=D^{-1}\nabla u,\quad
 r_j=\langle f_j,h\rangle .
 \tag{3}
\]
Integrate scalar products over R as well. Sum over components. Equivalently \(r_j\) integrates \(\lambda/(\lambda+\rho a)\) against the spatial spectral weight of \(f_j\). It discounts modes that are slow even on the scale \(a\), and kills the part predicted by R alone. It asks for no bound on a worst eigenfunction. Changing \(\rho\) by a fixed factor changes the response by at most fixed factors. Keep it fixed also for the following cost, which uses the associated v.
\[
 k_j={\bf E}\sum_{i\ne l} v_i^\top M_{il}v_l,\quad
 F=\frac{\sum_{j<n} S_j}{n S_0},\quad
 B=\frac{\sum_{j<n} r_j}{n S_0},\quad
 K=\frac{a}{n S_0}\left[\sum_{j<n} k_j\right]_+ .
 \tag{4}
\]
Use positive part **after** the signed sum, including expectation. Work on the eventual positive denominators, \(n\ge1\). All three quantities depend on the finite stages and on \(t,T\). In particular there is no unproved continuum conditional density in (2).

**PROVED in §5, pending check 0.** The cost of following the preparation over a whole interval satisfies
\[
                   na B^2\ \le\ (1-S_n/S_0)\big[(a+1/\rho) B + K\big] .
 \tag{5}
\]
This is one-sided. Its left side and its signed cost use a spatial calculation. Even the off-diagonal covariance can be read from the marginal and the spatial action, as shown below. The right side has a universal budget \(1-S_n/S_0\le1\). The proposed experiment does not need to identify that difference as a physical correlation loss.


### 1.3 What to pay for

**PROVED, pending 0.** Write \(P_R Q={\bf E}[Q\mid R]\). For **any** fixed physical \(U>0\), use \(m=\lfloor U/a\rfloor\) and the same Q. Projection gives
\[
 \|P_R Q\|^2\le S_m\le Y_m,\qquad
 \limsup_*\|P_R Q\|^2\le C(t+2U).
 \tag{6}
\]
Indeed the diametric pair \((-m,L-m)\) shields Q from R, by the nearest plaquette factorization. Project its predictor onto \((-m,L)\) to get \(f_m\). The right side tends to zero as U increases by absence of a vacuum atom and exponential integrability at positive t. Thus the spatial kernel of (3) already costs zero in the ordered limit, uniformly in j for a given Q. This does **not** control near-zero eigenvalues or the joint information lost on moving the far row.

**GUESSED · three specific targets.** All are on the same tuple and with the same preparation choices. Write \(\mathcal L=\liminf_{T\to\infty}\liminf_{t\to\infty}\liminf_*\), in that order from outside in. No joint limit. Define
\[
 \boxed{\quad
 {\rm V}:\ \mathcal L\frac{\sum_{j<n} r_j}{\sum_{j<n}S_j}>0,\qquad
 {\rm K}:\ \mathcal L(K/T)=0,\qquad
 {\rm S}:\ \mathcal L(S_n/Y_n)>0 .
 \quad}                                                        \tag{7}
\]
V is the physics bet. Which slow *spatial* modes of a row are actually occupied by a long preparation of a local stress fluctuation? K prices correlations of different temporal forces in exactly the directions used to read those modes. S asks if some of the norm is still observable with the original remote boundary. K needs small cost on a subsequence only. S needs neither equality nor factorization in total variation. In S a single positive fraction throughout the indicated tails suffices. On V the coefficient \(\rho a\) matters. A lower bound shrinking by a power of the bare coupling could be useless.

**PROVED, conditional on (5) and the cited premises.** If \(m_W=0\), at each fixed T we have \(C(t+2T)/C(t)\to1\). Under the \(e^{-tE}\) tilt, mass above each \(\epsilon>0\) tends to zero by comparison with positive mass below \(\epsilon/2\), using a fixed positive time for the integrable tail. Integrate \(e^{-2TE}\). Now \(S_j\) is nonincreasing by the shielding argument of (6) with the remote end fixed. Consequently \(F\ge S_n/S_0\). S gives a positive iterated lower bound on F, since \(Y_n/S_0\to_* C(t+2T)/C(t)\). V gives a positive iterated lower bound on B. But (5), \(0\le B\le1\), \(na\to T\) give
\[
  \liminf_*(K/T)\ \ge\ (\liminf_* B)^2 -1/(\rho T).
 \tag{8}
\]
The lower bound persists after the next two limits, contradicting K. This works however slowly energies approach zero and however little spectral weight lies there. It needs no control of the onset of the short-time sign. The comparison in §1.1 gives a physical gap conditionally. The tail formulation alone supplies no numerical value.

**ARGUED · slack worth using.** More generally a joint lower bound on \(B^2\) larger than the whole price in (5) under \(m_W=0\) works. For example, one can allow decaying fractions in V and S if on common tails their product times \(\sqrt T\) diverges and along a compatible subsequence \(K/T\) is little-oh of the squared product. This follows directly from (8) with the estimates retained before the T limit. A gain at separate optimizers cannot be multiplied. I make **no strict-weakening claim** about (7), separately or together. Even the two implications “gapless forces B small if K holds” and “gapless forces B large if V and S hold” would by themselves be a change of question only. What can earn a result here is an actual paid estimate on this law.

**PROVED below in §5.5, pending 0 · an optional shorter target.** For a common fixed T, take the same inner lower limits in (7) without sending T to infinity. Lower bounds \(v_*,s_*>0\) for V and S and a finite upper bound \(k_*\) on the lower limit in K suffice if
\[
             v_*^2 s_*^2>(1-s_*)\big[k_*+v_* s_*/(\rho T)\big].
\]
This would even give a mass bound. In particular full retention at that duration permits any finite price. It remains essential to get the estimates as t goes to infinity. The jobs can use this option or keep their independent tail targets. Nobody should choose a numerical duration without a scale argument.

### 1.4 Order, model and cost

**ARGUED.** P is the first research run, begun in §5 of this return. Its body is included for a record of the assignment. Do not launch a duplicate. Job 0 is the first dispatch. Give every author and checker maximum effort and a fresh session. In the table, C is one complete common check text, used once against each indicated source. The logistics footer identifies the source and its support directory. No discretionary scientific sentence is needed from the lead.

| Order | Session | What the decision buys | Independent control |
|---|---|---|---|
| P here | gpt-6.3-astra, Mini | Pay the spatial-to-time estimate and deal with the far-only kernel on the periodic measure. A stationary-chain estimate would leave a change of state unpaid. | 0 covers P and the plan together. |
| 0 | Claude Opus 5.6 | Check this packet before dispatch, including every screen used to steer and all of §5. | Reconstruct the projection, integration and limit arguments from the Wilson density and originals. |
| 1 · V | gpt-6.3-astra, Mini | Test the source of a positive inverse length first. This is preferable to spending a campaign on two interfaces which can both hold in a free massless field. | 1c · Claude Fable 5.2, C. Check metric, spectral weight and rate at the soft end. |
| 2 · K | gpt-6.3-astra, Mini | Test if different-link contributions undo the paid local estimate. A largest eigenvalue over arbitrary exteriors pays for directions unused by the source. | 2c · Claude Opus 5.6, C. Reconstruct signed products independently, including conditional means. |
| 3 · S | gpt-6.3-astra, Mini | Resolve the finite-period interface with a fraction of one norm. This costs less as a demand than proving independence of entire distant slices. | 3c · Claude Fable 5.2, C. Test a genuinely joint signal, the two cuts, selection and order of limits. |
| R only if earned | Claude Fable 5.2 if Opus diagnosed, otherwise Claude Opus 5.6, on the Mini | Salvage one specific damaged estimate retaining a proved part. | Rc · gpt-6.3-astra max on the Mini, C. Rebuild the repaired implication by a different computation or argument. |

One author per wave. After 0, let 1c overlap 2 and 2c overlap 3 **only** on the independent original briefs, with no unchecked returns staged for the next author. Reserve checks before each start. Stop new dispatches on a live contradiction or the interrupts in §3. Cap the allocation at these three outside ordinary authors, their checks, 0 and at most one repair with its check. Each ordinary author gets one uninterrupted max session, one main estimate, a cheap first test, and at most one narrower attempt in that session after the first route stalls. Use the remaining week through the December 26 reset for proof attempts and their checks, including time for the independent thread. No extrapolation from the reported 29 percent to a guaranteed number of hours. No concurrent Lean jobs and no concurrent heavy numerical jobs across the Mini. No need for a Google slot.

### 1.5 Why this bet over the alternatives

**CHECKED record.** LANE/FINISH.md:2644,2647–2652, rows 2536 and 2539–2544. Opus 5.6 at 2536 confirmed that entry, M and H together are equivalent to the gap under the stated premises. The conditional \(10/33\) in J and the strict short-time signs have no effective onset or continuation through crossover. Keep the November, (W), (P), literal lift and PLAN (5)–(12) hypotheses of plan-2533-J-astra63-check.md:600, Fable 5.2. H has no stopping level. M's displaced gain still needs a margin above \(1/4\) with bounded waits on every window. Its unused constant-gauge assertion at line 229 failed in part. See the Opus checks plan-2533-H-astra63-check.md:635 and plan-2533-M-astra63-check.md:355. Do not use any new argument of a checker. No repair of those lines is earned.

**ARGUED · ranking and reversal evidence.**

* A late soft tail defeats arguments based on observed intermediate decay. In the positive example at plan-2533-M-astra63.md:11–26 a radiative remainder can take over after an arbitrarily good-looking run. Its check at row 2544 is about the stated results, and there is no assertion of a Wilson realization. By contrast the fixed-duration ratio in (8) detects every zero edge. I would reopen the former experiment for a checked dynamical sign extending through actual occupied windows or a paid stopping level with a reachable crossing.
* The nearest predecessors are the stationary three-row divergence bound and inverse covariance test at gap-solve34-astra62.md:19–63,425–456. See Opus at gap-solve34-check-opus.md:37–38,73 on the divergence and curvature identities. The divergence bound there costs derivatives of the testing field or restricts its dependence on other links. The global inverse covariance constant there would control the entire invariant excited space. The check of row 1315, gap-solve35-check-opus.md:297, concerns a specific cap/base chain and a separate residual equivalent to a uniform lattice gap. Here there is no comparison chain, link reveal order, application to the entire transfer band, or replacement by iid stationary neighbors. The preparation, ordered limits, curvature of its actual marginal, and signed different-link price are essential. The suggestion to preserve signed cross terms in prior/arxiv-scan-2026-12-21-astra63.md:413–441 is useful. Its box resampling criterion is not an input. See also gap-direction-check-astra.md:60–88 on the older supremum approach. The difference that would matter is **a lower bound on the occupied spatial weight**. Neither the earlier argument nor §5 supplies it.
* A Bałaban flow with a certified handover to a strongly mixing action could win more directly. LANE/FINISH.md:73,2603–2604 still separates the weak existential \(y_F>2^{2800}\), effective-action examples without the handover, the rectangular bare \(0.816009490\) bound, the later bare full \(|\Phi_2|<1/1000\) through \(0.8165\) on even cubes \(D\ge10^9\) conditional on the walk inputs, and electric and loop estimates through \(19/20\) leaving the neutral problem. Do not splice them. The bond-moving sign and ultraviolet carry in opus56-attempt.md:25–68,123–143 are **unchecked** proposals. A compatible effective measure with a rigorous physical scale, sign and remainder would change my decision. Incrementing a bare endpoint would not.
* Pressure, noise, soft triples and blocking all face a cost that a gap on the retained variables alone cannot pay. See plan-A-astra63-check.md:251, plan-B-astra63-check.md:756, plan-F-reopened-astra63-check.md:444, plan-2514-repair-T-fable-check.md:207–225, plan-2524-I-astra63-check.md:592 and prior/openai-dec-methods-astra63-check.md:474. The retained and discarded sectors in [Shabir, Gunara and Faizal](https://arxiv.org/abs/2612.30552) have separate conditions. Here the charge-implementation argument already gives the whole-space consumer under the stated premises. I would switch for a proved pressure exit with normalization, or a block estimate with a uniform discarded edge and full field identification.
* Starting at large rank, in a small twisted volume, in a deformed or fermionic theory, or with a scalar gap on a different trajectory would require passage back to the finite-rank pure theory with all fields. The **unchecked** opus56-largen-attack.md:1–23,51–58 leaves the fluctuation estimate open. The outside thread at e5d08cf22, _astra-thread/research/mass-gap/ym4d-20261215/followup/sources150i.md:7–26, is **unchecked**. Its quoted counts have a strong growth condition on the bare coefficient and do not assert survival in a normalized local field. Leave that independent work running. A controlled passage, or a scale-matched estimate retaining overlap, would change the ranking. These observations allocate effort and have no rejection force against those approaches. See gap-obstruction-inventory.md:125–140 on overbroad exclusions.



## 2 · Full run texts

Each fenced body is complete with the owner's frame, process appendix and logistics footer. Stage this packet as PLAN, its check once available, the cited primary files and the assigned source with supporting files. Names V, K, S, P and R in these bodies are local to this decision. The dispatch texts give targets and tests. Authors choose the proof method and may supersede the target with a stronger advance toward Clay.

### P · assignment taken here

~~~text
G1′ — Close the interface between spatial variations of a prepared Wilson fluctuation and a finite physical-time loss on the original torus. An independent thermal product should allow a volume-free bound. A coherent latent force should expose any missing joint cost.
G2 — The target is a one-sided inequality on a specified preparation. There is no uniform low-block, trace, covariance-decay, resampling-gap or seed target.
G3 — The mesh is on the matched trajectory. The initial separation, duration and physical unit are free.

For the pure four-dimensional theory, establish (5) of PLAN §1.2 or a stronger estimate with a usable spatial left side on the same finite periodic law. Include the entire collective cost and determine whether a prediction by the remote row alone can obstruct the physical limit. This would let the next authors test a spatial fluctuation at the physical rate without assuming a time-infinite ground-state chain. If possible pay one of the remaining physical estimates as well.

State a cheap falsifier and its failure criterion first. Check a genuinely collective fluctuation before claiming volume independence. Keep the two distinct cuts and the order of limits. No base replay. Stop at a false inequality or an unpaid term that consumes the gain, with the surviving exact statement and first missing estimate. Do not exchange it for an equivalent description of the desired decay.
~~~

### 0 · first dispatch

~~~text
Give the one top-effort nonauthor check of the row 2545 packet PLAN, including its first research return, support files, every proposed dispatch and every test or stop decision it would use. Start from primary sources and derive an independent answer. Do not check the base construction. Treat its declarations as hypotheses. Do not use a fresh argument of an earlier checker as an input.

Check the target against LANE/GOAL.md and the contract it selects, the precise premises of the whole-space detector, and the two diametric readings with the fixed train. Check all new proofs line by line. In particular check the selective price (17)–(22), the periodic control (23), the one-duration option (24)–(25) and decide which variables are fixed in each differentiation, which conditional projections are nested, the sign and scope of each force term, volume and mesh dependence, inverses, component sums, the three tails in (7), (8), and any refinements in §5. Try a product law, a collective force and a preparation whose information is available jointly at two boundaries. Rederive key claims by a different representation or data path. Independently verify any exact finite work in the specified kernel and delimit what it checked.

Decide whether these really are fresh assignments at their exact scope under rows 2337, 2340, 2491, 2544 and 2545 and the owner's current brief. Check the specific differences from earlier divergence, seed, resampling, cut and stress attempts. Test all applications of the gates, the counting and release rules and the strict-weakening standard. Give HOLD, FAIL or OPEN with locations for every material claim. Give a separate dispatch verdict for V, K, S, C and the conditional R. If only a narrower use is supported, identify it precisely. A new proof in your check is a separate unchecked result. Do not certify it yourself or silently use it to clear a job. Do not adjudicate novelty or priority. End with the shortest safe order and the first unpaid physical inequality.
~~~

### V · spatial spectral weight

~~~text
G1′ — The proposed source of an inverse length is the occupied spatial spectrum of the prepared curl in the actual link metric (2). In a free soft wave the weight should sink below the physical scale. Pure dynamics must distinguish that case. Maxwell, weak four-dimensional U(1) and a five-dimensional Coulomb phase should lose the occupied fraction if the interfaces hold. Coexistence challenges selection, and a hidden spectator or omitted slab challenges the whole-space inference.
G2 — Test only the specified spatial spectral weight. No general spatial gap, physical covariance-decay bound, trace comparison, low transfer block, resampling filter, BI, H4 or seed estimate is asked for.
G3 — One fixed matched trajectory. No assigned physical box size. The positive inverse length in (3) is a unit, not a claimed mass.

Prove or refute V of PLAN (7) for one matched defining SU(2) Wilson witness of §1, or go further toward the full Yang–Mills gap. The target is a strictly positive iterated lower limit of the sum of r_j divided by the sum of S_j, in the exact cut law and with the preparation and order of §1.2. A lower bound that tends to zero at late times does not by itself give V. A bound at one physical duration is useful with the exact compatibility threshold of PLAN §1.3 and (24)–(25). This is the physics question of the allocation. Can the stress signal that would see any soft physical sector hide entirely in unusually cheap spatial fluctuations? The proved price of testing the spatial law would make a positive answer to the inequality usable with K and S. Neither K nor S is given.

First state and run a cheap test that could invalidate the intended inference. Identify exactly where it would fail for radiation, weak four-dimensional U(1), a weak five-dimensional nonabelian Coulomb phase, a mixture, a spectator, and an unobserved slab mode. Separate model controls from actual Wilson counterexamples. A tiny massless remainder counts. Do not assume a fixed fraction of the signal in a preferred family of tests without proving it. Use the November statements as hypotheses only. Stop after one main attack and at most one narrower attack on the first unpaid estimate. State the strongest proved lower bound on the actual law, its scale and consumer, what could still exhaust it and the first unproved step. An equivalent time test cannot earn continuation.
~~~

### K · cost of different links

~~~text
G1′ — Close the interface from the diagonal conditional force budget to simultaneous changes in all links for the prepared Wilson signal. An independent product has no different-link cost. Aligned latent forces can add coherently even if each link separately passes.
G2 — Price only the specified spatial directions. No general mixing, resampling gap, transfer comparison, trace, physical covariance decay or seed is requested.
G3 — Keep the matched mesh and free physical time variables of PLAN. No calibrated side or mass is assumed.

Prove or refute K of PLAN (7) on the matched defining SU(2) law of §1. The required iterated lower limit of K/T is zero. K is the positive part after summation in (4), with the actual conditional centering, the directions in (3) and the same train at all rows. A compatible price meeting (22) or the one-duration test (24)–(25) would also serve. In the latter test even a finite price can suffice if S gives full retention. The issue is that measuring thermal response one link at a time can overprice the observable when many links carry the same information. A bound that grows like the number of links does not settle the physical question. Neither V nor S is given. No uniform estimate on every direction or exterior is required.

State and run a cheap falsifier first. Distinguish an independent law and a coherently correlated law at comparable diagonal cost. Say what happens to your inference in a free field, across coexisting phases and with a hidden slow variable. This interface alone need not exclude radiation. Test the actual Wilson law at the physical rate. Keep the signed and absolute prices distinct and the three limit orders explicit. Do not replay the base. Stop after one main attack and at most one narrower attempt at the unpaid contribution. Identify the proved price on the actual law, its consumer, the surviving range of correlations and the first term still capable of consuming the gain. A change of variables in the same unknown covariance is insufficient.
~~~

### S · two time boundaries

~~~text
G1′ — Close the normalization gap between the expanding arc and the shifted diameter on the same periodic preparation. A signal encoded jointly by two ends can defeat any inference from small prediction by the far row alone.
G2 — A lower fraction of two predictions of one mark is at issue. No upper decay rate, low block, trace, seed, BI, H4, uniform mixing or independence of the whole boundary law is asked for.
G3 — The loss is over free physical duration T with the original order of limits. No numerical box or physical onset is presumed.

Prove or refute S of PLAN (7) for the matched defining SU(2) preparation. With the definitions in (1), does the squared norm S_n retain a positive fraction of Y_n throughout the indicated tails? At stake is the ability to read the same physical stress signal when a remote row stays put while the near row moves. The term predicted by the remote row alone has a separate estimate. It leaves mixed information open. A fraction suffices in the tail version. Full retention at a single physical duration would allow any finite price at that duration with a positive V by (24)–(25). Neither V nor K is given.

Preregister and run a cheap falsifier for the proposed inference first. Test a joint signal invisible at either end separately. Explain the status of a massless wave, a phase label and an unobserved slab mode. A bound in a vacuum chain, a different period or a mixture needs its own passage to the selected witness. The unsmeared finite raw norm need not stay bounded. No base replay. After one main attack and at most one narrower attempt, return the sharpest proved fraction or controlled loss on the actual law, what it buys in (5), and the first missing bound. Do not identify a nondiametric projection with a reflected two-point function by assumption.
~~~

### C · one check per outside return, including R

~~~text
Check the single assigned return at maximum effort as the nonauthor. Read the actual brief, source, computations and primary references. Use only cleared dependencies of the packet and earlier results. No verification or replay of the base construction. Reconstruct an independent proof, disproof or limit test of the load-bearing step, using a different derivation, implementation or data path. Check the whole written argument line by line, including negative conclusions, claimed failures and any dispatch or rejection they would authorize. Recheck exact finite claims in the specified Lean kernel, reporting its scope and axioms. A rerun alone is not independence.

For V check the spatial operator, the occupied modes, normalization by the same signal, rate and every soft tail. For K reconstruct the conditional covariance and summation signs, including mixed components, adaptive directions, scale and volume dependence. For S distinguish the two cuts, the train, joint information, and every use of a limit of a quotient. For R check both the changed step and the original consumer with the proved remainder. Apply the parts appropriate to this source. Verify the common witness, physical scale and order of limits. Try to break any inference on a control where it should fail. State whether a counterexample is in the claimed class.

Return HOLD, FAIL or OPEN with locations for each material claim, the strongest usable result with all premises, the first failure or outstanding step and the exact change to the decision under PLAN §3. If strict weakening is claimed, test the forward implication, separation in the very same admissible class with background fixed and the restored consumer. Otherwise call an equivalent reformulation what it is. Check each proposed adverse use at pinned scope. Give no novelty, priority or credit verdict. Isolate all new arguments of your own as unchecked and do not build the verdict on a new unreviewed replacement theorem. No review of a mere confirmation is needed.
~~~

### R · one contingent repair, only on the rule in §3

~~~text
G1′ — This assignment inherits the exact interface or physical mechanism and controls of the one original brief paired with this check. Repair only the uniquely identified eligible step in the assigned verdict. A repeated use of the failed implication fails the brief.
G2 — Keep the original named inequality, law and consumer. No proxy, trace sandwich, low block, seed, general resampling gap or equivalent time reformulation.
G3 — Retain the original physical quantifiers and unit. No new hardcoded side or assumed onset.

The attached original assignment, return and one check identify the defect and surviving proved estimate under PLAN §3. State the exact damaged implication, proposed change and retained input at the outset. Restore that assignment's inequality or a strictly justified sufficient result at the same scale for the same consumer. Choose the method. First state and try a cheap falsifier including the original failure. Do not rely on a new argument of the checker, an assumed base replay or an unproved claim from another session. Report the repaired proof, or stop at the first remaining cost with its exact scope. No second repair, relabeling of the target or enlargement of the allocation.
~~~


## 3 · What to do with the returns

**ARGUED · decision rules 2545.1, subject to 0.** LANE/FINISH.md:69–71,2426,2431,2599,2652–2653, cmteq-owner-decisions-neon.md:65–71 and test-registry.md:23–33,52–53 locate rules 12–14, the earlier gates, standing check changes and specific dispositions. Follow the owner's current frame where it changes a practice. This decision is a response to exhaustion and the new finite-cut interface. It grants no general exemption from the gates.

1. **Release.** Wait for the single Opus 5.6 verdict on this exact revision, proofs, gates and use of tests. Dispatch only briefs it clears and only with cleared mathematical dependencies. A correctable clerical change can be taken at the narrower expressly checked scope. If the shared implication fails, suspend its consumers. If P has only one eligible local defect, take R first if 0 cleared that assignment and the remaining logic. Otherwise call for a new decision. Apply the same release test to P as to any other proof.
2. **Progress.** Credit an actual proved input with a named consumer, assumptions, scale, error and direction, or a checked strict weakening as in r8:50. For the latter require the old condition implies the new, separation with the same admissible class and background, and a proof that the replacement still suffices with the stated companions. A toy separation, a renamed equivalent criterion, a sign on unoccupied configurations, a finite-box guide, or a gain lost on sending \(a\) to zero earns no physical advance. Record a finite inequality such as (5) at its exact scope. It cannot itself change the gap status or move a band endpoint. Distinguish an input to an interface from a dynamical gain at a physical scale.
3. **Count by unpaid estimate.** Charge every attempt at the same missing inequality with the same consumer to the same line, even in a different notation, group presentation or time parametrization. Do not reset J, H, M, D, R or T from the previous allocations. Here P spends its own slot. V concerns the *occupied spectrum in the diagonal metric*, K the *different-link price at the selected resolvent*, S the *survival fraction for displaced far data*. None asks for the displaced spatial link order of M or the cap/base chain. Charge one ordinary session each. For this allocation use an exact cheap falsifier or a numerical guide with predeclared direction inside the run. This replaces the automatic separate numerical GUIDE of old rule 12(e). Keep obstruction work near one fifth unless an exact counterexample ends the problem at the assigned scope. If a check finds an already exhausted identical attempt, withhold that slot pending a new decision. Two successive attempts at the same estimate without a checked usable lemma remain a hard ceiling. A negative result gets the same check as a positive one.
4. **After each check.** If a compatible estimate holds, freeze it at that scope and drop any remaining job it actually settles. A checked partial bound with a named residual changes the input list, not the target. On a plain open return keep the other independent jobs. If an exact-scope counterexample removes a required premise, stop that proposed use and decide again before more dependent work. If the claim is about all witnesses and the counterexample is about one, remove only that universal claim. Independently successful bounds on different phases or different train approximations do not assemble. A paid direct gap, a checked path around an unpaid estimate, a changed adverse test, a genuinely new top-model crux return, or a concrete competing dynamical estimate that changes the ranking triggers immediate reconsideration.
5. **Kills and repairs.** K1 means the exact assertion refuted in its class. K2 means a wrong proof step. K3 means a method ruled out only in its proved scope. K4 means the attempt budget spent. A simple open result warrants no repair. Award R at most once across this entire packet, for the first checked K2 or K3 (including such a last failure at exhaustion) with a single identified defective implication, a proved surviving estimate and a precise altered claim or proof obligation that would restore the consumer. Require that the original assignment, source and verdict uniquely identify it. Ties go to P, V, K, S in that order. Use the different author in §1.4 and then Rc. A K1 counterexample needs no repair of the false assertion. A failed repair ends that approach. No claim that the underlying physical question has thereby closed.
6. **Adverse use.** Pin each adverse test to exact source, revision and scope. Use only after the one independent top-effort other-model check. The lead records any rejection under rule 14, reopens and redoes in registry order everything rejected by a test found wrong, before fresh work of that kind. A fresh theorem, numerical exclusion or replacement argument invented by a checker stays quarantined until its own one such check. No extra check on mere confirmation. Do not promote an unchecked idea into a stop condition. The selection of jobs here does not declare other research directions false.
7. **Exhaustion.** Once V, K, S and any earned repair have their verdicts, or at an interrupt, make a fresh decision. If (7) holds on one common tuple with the stated imports, first record the conditional gap by (8) and the detector. That would be a path through this crux. Then decide which existence, matching, group-extension and verification obligations remain. No base replay in this allocation. Otherwise name the exact unpaid input and what was actually bought. No automatic second round of equivalent experiments, unused-slot filler or return to bare-coupling increments. No posts, account creation or purchases.

## 4 · Owner and logistics

**ARGUED.** Nothing further is required from the owner. Use the existing Mini allocation for the authors and the already authorized other-model checks. The lead supplies only the frame, appendix and logistics. The files under ym4d-plan-2545/briefs are literal extracts of §2. The one check of this return includes the following work. It has no checked status yet.


## 5 · First run P, started here after the decision

**Status.** Written proofs by the author, pending check 0. The conditional physical imports are exactly those of §1. This section works in finite volume before taking any of those limits.

### 5.1 Preregistered cheap test

**ARGUED · failure criteria before calculation.** Test the one-step estimate on a product of arbitrarily many independent Haar links with a signal depending multiplicatively on every link. A factor growing with their number would invalidate the proposed volume-free local accounting. Next take a symmetric latent sign, conditionally independent unit-strength tilts on each sphere and a vector pointing along all the tilts at once at the equators. If the joint force exceeds the diagonal allowance, discard any argument dropping the signed term on the strength of single-link estimates. A violation of the **full** bound on a Wilson law would stop P. The sign experiment is a test of an inference, with no claim of a matched gauge realization.


**PROVED · product.** On the product of \(d\) independent unit three-spheres take the product of one real coordinate from each, with zero prediction after erasing the row. Here \(\beta=0,\ D=I,\ M=0\). A coordinate restricted from the ambient space has Hessian equal to minus that coordinate times the round metric, as follows along every great circle. The positive product Laplacian therefore gives eigenvalue \(\lambda=3d\). For \(c=\rho a\), the scalar factors in \(\|h\|^2+c\|\nabla u\|^2\) sum to \((\lambda^2+c\lambda)/(\lambda+c)^2=\lambda/(\lambda+c)\) times the squared signal norm. This is exactly r. The squared divergence costs only \(\|h\|^2\), no factor d multiplying r. This tests the spatial inequality for a supplied signal. At zero coupling a separated future mark need not produce that signal.

**PROVED · common force.** Given \(z=\pm1\) equally likely, use the density proportional to \(\exp(z\sum_i x_i^1)\). Its normalizers agree by inversion of all coordinates through the origin. The marginal is proportional to \(\cosh(\sum_i x_i^1)\). When all \(x_i^1=0\), the posterior sign is fair. In the unit directions of the first coordinate, the matrix M has every entry one. The marginal Hessian has the same entries. Even with the Wilson allowance at \(\beta=1\) the diagonal D in these directions is eight. With nine such links and all coefficients one, the full cost strictly exceeds the D cost. The missing different-link sum restores the bound. See Price.lean, diagAtEquator and signTest. The strict discrepancy persists in a neighborhood by continuity. This is a pointwise counterexample to dropping joint terms from this local information. The example gives no verdict on an integrated price for the specified Wilson v.

### 5.2 A charge against the loss at one row

**PROVED.** Work first with real scalar components. All products in the argument can be taken in their Hilbert direct sum for a vector. The finite conditional densities are positive and smooth since the action is smooth on a compact product and we integrate with Haar probability. Each finite Q is square integrable at its own cutoff. The argument below requires no derivative of Q.

Given \(X_j,R\), the interior \((-j,L)\) and complementary open arc are independent, allocating the time bonds at each endpoint to their own arc. Each plaquette touching links of both closed arcs uses only cut links on at least one side. Thus for \(j<n\)
\[
 {\bf E}[f_j\mid X_{j+1},R]=f_{j+1},\qquad
 \|f_j-f_{j+1}\|^2=S_j-S_{j+1}.
 \tag{9}
\]
Indeed conditioning Q additionally on \(X_{j+1}\) given \(X_j,R\) leaves its prediction unchanged. This argument does not assert that the sigma algebras generated by successive row pairs are nested. In particular \(f_{j+1}\) is measurable with respect to \(Z_j\). The same shielding with the shifted diameter establishes (6).

For the rest of the one-row argument suppress j. Conditional on R let the density of all remaining variables be \(w(x,z)\), with z denoting the non-R part of the exterior. Differentiating its integral and using \(q=w/\int w(x',z)\,dx'\) gives
\[
 {\bf E}[s\mid x,R]=0,\qquad
 \nabla^2\log p={\bf E}[\nabla^2\log q\mid x,R]+M .
 \tag{10}
\]
For example the derivative of the normalized conditional density of z given x in direction v is that density times \(s\cdot v\). This supplies the covariance with the **plus** sign, also in covariant derivatives, as is seen by using a normal frame at the point. The force from plaquettes internal to x is deterministic given x. Subtracting the mean leaves just the two temporal staple forces for each link. No independence between the two forces is needed.

For each link i there are four spatial plaquettes and two temporal ones incident, on the eventual torus with distinct edges in a plaquette. In unit quaternion coordinates each normalized trace, with the other links fixed, is the scalar product with a unit vector, also when the link occurs inverted. Its absolute value is at most one and its Hessian in that variable is minus its value times the metric. Thus
\[
 -6\beta I\preceq(\nabla^2\log q)_{ii}\preceq6\beta I,\quad
 D_i\succeq I+M_{ii}.
 \tag{11}
\]
This proves the lower inequality even if a marginal has several competing conditional states. In any fixed unit left-invariant direction e in that factor, the integral against p of the Hessian of \(\log p\) on e is \(-\int |e\log p|^2 p\). The flow is geodesic and preserves Haar, so this follows by integration by parts. Hence the mean assertion in §1.2 holds conditionally on R. For \(i\ne l\) the only mixed derivatives of \(\log q\) are those of the spatial plaquette sum \(U(x)=\beta\sum_{p\ {\rm spatial\ in\ } x}\operatorname{Re\,tr}U_p/2\). Therefore
\[
              M_{il}=(\nabla^2(\log p-U))_{il},\quad i\ne l.
 \tag{12}
\]
In particular (4) does not need a second temporal sample or an identification of stationary neighbors.

For a vector field v depending just on \(x,R\), take its conditional divergence adjoint
\[
 W_v=-\operatorname{div}_x v-v\cdot\nabla\log q
      =\nabla_p^*v-s\cdot v .
\]
It has zero conditional mean given the **whole exterior** by integration over x. Its conditional mean given the row pair is \(\nabla_p^*v\). Consequently
\[
 \begin{split}
 \langle f,\nabla_p^*v\rangle
   &= {\bf E}[(f_j-f_{j+1})W_v],\\
 \|W_v\|^2
   &=\|\nabla_p^*v\|^2+{\bf E}\,v^\top M v .
 \end{split}                                                     \tag{13}
\]
The second formula has no mixed mean term by (10). In the first, \(f=f_j\). In particular v may depend on the entire observed configuration and the remote row. We have not bounded the norm of every derivative of v.

Here are domain details also used below. At each finite stage the density and D and their inverses are bounded on the compact pair space, with constants allowed to depend on the stage. Close the gradient in x from smooth functions in the indicated weighted spaces. Its adjoint is the distributional weighted divergence with square-integrable value, by testing against smooth functions. The nonnegative self-adjoint operator \(A\) is the one associated to \(\|D^{-1/2}\nabla u\|^2\). Equivalently solve the coercive form equation with additional term \(c\|u\|^2,\ c=\rho a>0\), by Hilbert space representation. This gives (3) with \(v\) square integrable and \(\nabla_p^*v=f-cu\) square integrable. These statements hold on the pair space without derivatives in R. Its spatial nullspace consists of functions of R, since the product row is connected and the weights are everywhere positive. For any such divergence-domain v, (13) continues to hold. In fact the distributional identity in x for almost every R may be tested against \(q/p\) for fixed exterior, which is smooth and bounded at fixed cutoff. A countable dense family of smooth tests gives the same exceptional R set, then smooth approximation gives the identity for all such tests. The resulting conditional integral of \(W_v\) is zero. All score coefficients are bounded at that cutoff. This also proves (13) without a regularity assumption on f.

For (3) we have the exact price
\[
 r_j=\|h\|^2+c\,{\bf E}\,v^\top D v,\qquad 0\le r_j\le S_j .
 \tag{14}
\]
Use \(f=h+cu\) and the adjoint for the identity, and the scalar spectral multiplier in (3) for the bound. Apply (11), (13) and (14). Sum over vector components. We find
\[
 \|W_v\|^2\le\|h\|^2+{\bf E}\,v^\top Dv+k_j
             \le (1+1/c)r_j+k_j .
 \tag{15}
\]
One can use \(\max(1,1/c)\) in place of \(1+1/c\). The direct sum over j in (13) now gives by Cauchy–Schwarz
\[
 (\sum r_j)^2\le
 (S_0-S_n)\left[(1+1/c)\sum r_j+\sum k_j\right] .
 \tag{16}
\]
The telescoping uses (9). This does not require orthogonality between different \(W_v\)'s. Increase the signed total to its positive part, multiply by \(a/(n S_0^2)\) and obtain (5). The argument covers zero response without division by it. Thus a bound using the full set of spatial coordinates and all the marks fits into a single normalized budget.

**PROVED · a range of K already paid.** Let an arbitrary symmetric set of distinct ordered link pairs have maximum degree d, possibly chosen from \(x,R\). Conditional positivity gives \(2|v_i^\top M_{il}v_l|\le v_i^\top M_{ii}v_i+v_l^\top M_{ll}v_l\). Consequently the contribution of this set to K in absolute cost, even putting absolute values inside the sum, is at most \(dB/\rho\) by (11),(14). Removing any such set with \(d=o(\rho T)\) uniformly on the inner tails leaves (7) K unchanged, since positive part is 1-Lipschitz. This includes all pairs within any fixed number of lattice steps and increasingly large sparse sets. A ball at fixed positive **physical** radius need not qualify. No summability of the remaining pairs is asserted.


### 5.3 What the inner time neighbor can actually see

**PROVED · second estimate.** There is a more selective price than K. This is useful if the signed mean still charges directions of enormous cost with very little signal. No extra regularity or probabilistic mixing hypothesis is needed for the following bounds.

Use \(1\le j<n\). The omitted \(r_0/(nS_0)\) is at most \(1/n\). Put
\[
 b={\bf E}[s\mid X_{j-1},X_j,R],\quad
 M^\circ={\bf E}[b\otimes b\mid X_j,R],\qquad
 0\preceq M^\circ\preceq M .
\]
This b is the x score of the conditional law of \(X_{j-1}\) given \(x,R\), by differentiating the marginal over the rest of the exterior in (10). In particular all time bonds have been integrated. The conditional density of that inner row is invariant under a gauge transformation supported at time \(-j\) acting on x. Indeed the transformations of the incident time bonds are Haar changes of integration variables and the inner and far spatial rows do not change. Thus b annihilates all infinitesimal gauge directions at x. No assertion that a constant vertex gauge preserves an arbitrary history is needed.

By (9) for the previous step, \(f_j\) is the conditional mean of \(f_{j-1}(X_{j-1},R)\). Differentiate this integral in x and subtract \(f_j\) inside the pairing with b. This gives
\[
 \nabla f_j={\bf E}[(f_{j-1}-f_j)b\mid X_j,R],\qquad
 |\langle \nabla f_j,v\rangle|^2
    \le (S_{j-1}-S_j)\,{\bf E}\,v^\top M^\circ v .
 \tag{17}
\]
Smooth bounded kernels at the finite stage justify differentiation, including for square-integrable predictions by approximation. The time index of the loss is now **one earlier** than in (13). Neither the divergence cost nor the part of the conditional force invisible to the inner row is charged. In particular the squared sum of responses from \(j=1\) to \(n-1\) is at most
\((S_0-S_{n-1})\sum_{1\le j<n}{\bf E}\,v^\top M^\circ v\).
This is a finite periodic version of the score projection principle. Compare the stationary calculation in gap-solve34-astra62.md:425–456, especially (34)–(35). That source considers an inverse covariance Poincaré constant over an entire invariant space. No such estimate is used here.

**PROVED · spectral form of the price.** Work in the row-pair scalar and vector \(L^2\) spaces, separately for each j, with componentwise copies for Q. In the following display \(J\) is the closed densely defined weighted gradient and \(H\) acts on vector fields. Neither denotes a physical Hamiltonian or a prior run.
\[
 J=D^{-1/2}\nabla,\quad A=J^*J,\quad H=JJ^*+cI,\quad
 y=H^{-1/2}J f_j,\qquad
 G=cH^{-1/2}D^{-1/2}M^\circ D^{-1/2}H^{-1/2}.
 \tag{18}
\]
Here \(c=\rho a\), and G is positive and bounded at each finite stage. For a vector test z use \(v_z=D^{-1/2}H^{-1/2}z\) in (17). Then
\[
 \|y\|^2=r_j,\qquad v_y=v\text{ of (3)},\qquad
 |\langle y,z\rangle|^2\le (S_{j-1}-S_j)\langle z,Gz\rangle/c .
 \tag{19}
\]
To see the identities write \(J=U A^{1/2}\) by polar decomposition. On the closure of its range \(H\) is \(U(A+cI)U^*\) restricted to the corresponding support, and on the orthogonal complement it is \(cI\). Hence \(y=U(A/(A+cI))^{1/2}f_j\) and \(H^{-1/2}y=J(A+cI)^{-1}f_j\). This also explains why the spatial smoothing on either side of the force matrix matters. Taking \(z=1_{[0,\Lambda]}(G)y\) and canceling its squared norm when nonzero proves
\[
 \boxed{\quad
 \frac{\sum_{1\le j<n}\|1_{[0,\Lambda]}(G_j)y_j\|^2}{n S_0}
      \le\frac{\Lambda}{\rho na} .
 \quad}                                                         \tag{20}
\]
There is no term growing with the number of links, or with the size of the larger eigenvalues. In the other direction, by (11), (14), (18) and \(M^\circ\preceq M\),
\[
 \frac{\sum_{1\le j<n}\langle y_j,G_jy_j\rangle}{nS_0}
 \le B+\rho K+\frac1n .
 \tag{21}
\]
For detail, one can add the nonnegative \(c\,{\bf E} v_0^\top M_0v_0\) to the upper sum, then bound all diagonal terms by \(\sum r_j\) and use the signed total in (4). This proves even (21) without \(1/n\).

**PROVED · an alternative consumer for the K brief.** Take a fixed \(\eta>0\), set \(\Lambda=\eta\rho T\), and let \(P_\eta\) be the numerator in (20) divided by \(\sum_{j<n}r_j\), set to zero at zero denominator. The following suffices in place of K with V and S:
\[
 \lim_{\eta\downarrow0}\ \limsup_{T\to\infty}\limsup_{t\to\infty}
                        \limsup_* P_\eta>0 .
 \tag{22}
\]
Indeed if the edge is zero, V and S force \(\mathcal L B>0\). But (20) gives \(B P_\eta\le\eta T/(na)\), so the left side of (22) vanishes. For comparison, if \(\mathcal L B>0\), K would force the limit in (22) to be one. The omitted term contributes at most \(1/(n B)\), and by (21) the fraction strictly above the threshold is bounded by \((B+\rho K+1/n)/(\eta\rho T B)\). Take the small-price subsequences in the stated order for each fixed \(\eta\). Thus one can try to retain a **fraction** below a small multiple of the duration, while allowing an arbitrarily expensive remainder. There is no claim of strict separation on the Wilson class. In particular (20) warns against an unconditional demand for a macroscopic fraction of \(n S_0\) at bounded G. Such a demand would fail independently of the gap.

**OPEN.** I do not have (22), K, V or S. Conditional localization of the individual forces is insufficient to bound their coherent contribution on y. The paid terms are all diagonals, all bounded-degree sets as quantified after (16), every component of the force invisible to the adjacent inner row for (17)–(20), and the part predicted by R alone. No argument above bounds the occupation of the remaining directions on the selected Wilson phase.


### 5.4 Control with arbitrarily light excitations

**PROVED · analytical control, outside the Wilson class.** It is important to see whether requiring V merely detects ultraviolet roughness of a mark. Here is a periodic model in which the two supporting estimates succeed, the occupied spectrum chooses the right obstruction, and a tiny soft component is decisive.

Use physical circumference \(P=2La\), first fixed and then increasing, in fixed units. Take independent real modes \(1\le i\le\lfloor P\rfloor\), \(E_i=1/i\), \(z_i=e^{-aE_i}\). Each has periodic density proportional to
\[
 \exp\left[-\tfrac12\sum_k (x_{k+1}-z_i x_k)^2\right].
\]
Use \(w_{ki}=\sqrt{1-z_i^2}\,x_{ki}\). The mark at the rounded time \(t/2\) is the sum of these w's with positive square-summable coefficients \(\gamma_i\). This control needs no train. It is a test of the mathematics of the cuts and the soft modes only. Use the literal analogue of (2) with \(1+6\beta\) replaced per coordinate by one plus its conditional precision \(1+z_i^2\), retaining x as the differentiation variable.

Here are the details. Suppress i and let d be the distance in steps around the circle in one direction. The covariance of the w's is
\[
       V(d)=(z^d+z^{2L-d})/(1-z^{2L}) .
\]
Indeed the precision on x has diagonal \(1+z^2\) and adjacent entries \(-z\). Applying it to the displayed column gives zero off the origin by the geometric recurrence, and \(1-z^2\) there. The operator is invertible since the cyclic shift has no eigenvalue z. At a given j let \(\sigma^2=\operatorname{Var}(x_{-j}\mid x_L)\). Then
\[
 \sigma^2=\frac{V(0)-V(L-j)^2/V(0)}{1-z^2},\qquad
 D_i=2+z^2-\sigma^{-2},\qquad
 \lambda_i=1/(D_i\sigma^2).
\]
The first identity follows by subtracting the linear prediction by the far variable. The second uses the Gaussian log Hessian. The centered conditional linear coordinate has eigenvalue \(\lambda_i\) for A by differentiating the Gaussian density. The part depending only on R has eigenvalue zero. Different coordinates have independent exterior laws given the cuts, so K is identically zero.

At fixed P the mesh limit gives ordinary continuous functions of the physical shift \(s=ja\) on \([0,T]\), for \(P>2(t+2T)\) with extra room for rounding. In particular all covariances above converge by substituting physical distances in the exponentials. The predictor is the linear regression on the two boundary w's, since its centered Gaussian residual is uncorrelated with them. Their covariance matrix has diagonal \(V(0)\) and off-diagonal \(V(L-j)\), with positive determinant for distinct points. Thus prediction norms, and the decompositions into the remote term and a conditional centered linear term, converge uniformly on that compact interval for each of the finitely many modes. The multiplier also converges uniformly since \((1-z^2)/a\to 2E_i\), \(D_i\to3\), and the conditional variance of w stays strictly positive there. The mesh averages become Riemann averages.

As P tends to infinity the covariance of any fixed mode with the distant row vanishes uniformly on this interval, while \(V(0)\to1\). Its near prediction has squared norm tending to \(\gamma_i^2 e^{-(t+2s)E_i}\) and \(\lambda_i/a\to 2E_i/3\) after the mesh limit. Both shifted and unshifted remote choices have this property. The contribution to every squared prediction and every response from mode i is bounded by \(\gamma_i^2 V(0)\), uniformly summable because \(PE_i\ge1\) on the retained modes. Orthogonality and dominated convergence therefore give \(S_n/Y_n\to_*1\) and
\[
 \frac{\sum_{j<n}r_j}{\sum_{j<n}S_j}
 \ \longrightarrow_*\
 \frac{\sum_i \gamma_i^2 e^{-tE_i}
       \left(\int_0^T e^{-2sE_i}\,ds\right)\,2E_i/(2E_i+3\rho)}
      {\sum_i \gamma_i^2 e^{-tE_i}\int_0^T e^{-2sE_i}\,ds}.
 \tag{23}
\]
Here the star has just the two applicable limits. For every fixed T the right side goes to zero as t increases, by the same tilted-measure argument used in (8). V fails for any nonzero coefficients extending to arbitrarily small energy, no matter how small the tail is. With just a finite nonempty set of modes of positive energy the ratio is bounded below by their smallest multiplier. Neither computation relies on a finite numerical experiment.

**ARGUED · scope of the other controls.** A free radiative branch poses the same occupied-weight question. One expects V to be the point of failure if weak four-dimensional abelian or five-dimensional Coulomb dynamics admits the relevant soft channel and the other two estimates. These are expectations, not theorems for those theories. Gauge symmetry alone has no mechanism here for forcing V. A mixture can leave a phase label cheap in the spatial variables. The explicit train and selection order are indispensable. A tensor spectator with its stress and rotation action omitted defeats the inference to the whole space by violating the detector's implementation hypothesis. A cutoff mode never surviving in the physical Hilbert space is harmless to this particular objective. A surviving slab sector outside the stated cyclic representation would instead require proving that representation is the one asked for. No control excludes a matched Wilson theory.


### 5.5 A single duration can suffice

**PROVED, conditional on the physical imports.** There is a useful improvement to the requested thresholds. Retain the last factor \(1-S_n/S_0\) in (5). At **one common** fixed physical duration T and fixed \(\rho\), let \(v_*>0,s_*>0\) be lower bounds on the first and third quantities of (7) with only \(\liminf_t\liminf_*\) taken, and \(k_*<\infty\) a nonnegative upper bound on the corresponding \(\liminf_t\liminf_*(K/T)\). There is no limit in T in these definitions. Put
\[
 \mathcal P(x)=v_*^2 x^2-(1-x)\big[k_*+v_* x/(\rho T)\big],
 \qquad x_*\ \text{the unique positive root in }(0,1).
 \tag{24}
\]
The root exists because the quadratic coefficient is positive, the value at one is positive and the constant is nonpositive. When the constant is zero the linear coefficient is strictly negative. Then
\[
     \mathcal P(s_*)>0\quad\Longrightarrow\quad
     m_{\rm phys}\ge \frac{1}{4T}\log\frac{s_*}{x_*}>0 .
 \tag{25}
\]

Indeed \(C(t+2T)/C(t)\to e^{-2Tm_W}\) by applying the tilt argument to energy minus the infimum. Set \(x=s_* e^{-2Tm_W}\). The iterated lower limits of \(S_n/S_0\) and B are at least \(x\) and \(v_*x\) respectively. On the small-price subsequences, (5) gives for a limiting B value \(b\ge v_* x\)
\[
             b^2\le(1-x)\left(k_*+b/(\rho T)\right).
\]
For rigor, at each level of a nested lower limit the variables \(B,S_n/S_0\) are in a compact square. Approach the lower price from above with arbitrarily small error while enforcing the eventual lower bounds with that error. Repeat at the next inner level with the outer parameters fixed, including \(na/T\to1\) at the mesh step. This gives the displayed inequality by compactness as the errors go to zero. It uses only one-sided bounds on the other variables and no diagonal replacement for the prescribed limits. The nonnegative b satisfying this quadratic inequality form an interval starting at zero. Substitute \(v_*x\), obtaining \(\mathcal P(x)\le0\) and hence \(x\le x_*\). The detector yields (25).

In particular, if S can be strengthened at that duration to \(s_*=1\), **any finite** \(k_*\) and any positive \(v_*\) suffice. If \(k_*=0\), the root is \(1/(1+\rho T v_*)\). The test at one duration is still a late-time statement in t. Proofs of unsynchronized finite-duration estimates do not meet it. This option changes the price the team needs to beat without asserting that any of the three numbers is now known. The assignments in §2 accept bounds meeting (24)–(25) on a common tuple.


### 5.6 What the kernel checked

**CHECKED · Lean 4.36.0 kernel, author run only.** The two final sources in ym4d-plan-2545 are Price.lean and Circle.lean. The former checks the incidence arithmetic, the sign-test comparisons and rational polynomial identities for the product, square and normalization calculations. The latter checks the two rational recurrence identities for the Gaussian column, the limiting allowance arithmetic, and a finite list theorem. In that theorem each row is summarized by rational response r, cost w and successive squared norms. The input for every rational t is \(2tr\le S_j-S_{j+1}+t^2 w\), the scalar square inequality corresponding to (13). The kernel proves summation and, for positive total cost, the optimized rational bound of the form (16). Zero total actual squared cost gives zero response directly by (13). The kernel does **not** check continuum analysis, differentiation, the Hilbert space constructions, the measure identities, the geometry behind a count, the real-variable applications, the November imports or any gap claim.

The command in that directory was

~~~sh
ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0 ~/.elan/bin/lean -j1 -M 4000 Price.lean
ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0 ~/.elan/bin/lean -j1 -M 4000 Circle.lean
~~~

Before **each** invocation I checked memory and checked the process condition with lsof using a live shell as positive control. The normal ps and pgrep listings were unavailable. See preflight-01.log through preflight-04.log and process-01.log through process-04.log. The latter are empty on no Lean match. The first two Circle attempts failed, first on a base case and a missing namespace, then on automatic cancellation. See lean-02.log and lean-03.log for failed diagnostics, including the incomplete declarations. I supplied the missing proof steps and regrouped before cancellation. Neither failed run is used. Both final invocations exited successfully. The complete final axiom outputs follow verbatim, from lean-01.log and lean-04.log respectively.

~~~text
'Price.incidence' does not depend on any axioms
'Price.diagAtEquator' does not depend on any axioms
'Price.signTest' does not depend on any axioms
'Price.productBalance' depends on axioms: [propext, Classical.choice, Quot.sound]
'Price.twoDirections' depends on axioms: [propext, Classical.choice, Quot.sound]
'Price.scaleFactor' depends on axioms: [propext, Classical.choice, Quot.sound]
'Price.splitPrice' depends on axioms: [propext, Classical.choice, Quot.sound]
'Price.squareSlack' depends on axioms: [propext, Classical.choice, Quot.sound]
~~~

~~~text
'Circle.away' depends on axioms: [propext, Classical.choice, Quot.sound]
'Circle.source' depends on axioms: [propext, Classical.choice, Quot.sound]
'Circle.limitingAllowance' does not depend on any axioms
'Circle.telescope' depends on axioms: [propext, Classical.choice, Quot.sound]
'Circle.aggregate' depends on axioms: [propext, Classical.choice, Quot.sound]
~~~

**ARGUED · handoff.** First dispatch 0 only. If it clears the packet, launch V. Nothing about the band or the construction changes on the strength of P. The unresolved lower bound is on a particular stress preparation of the interacting Wilson measure, with the exact spatial metric and physical normalization. The Gaussian test explains why that is where the physical difficulty can remain even after both interfaces work.

RESULT: PROVED in writing, pending the one nonauthor check, the finite Wilson bound (5), the remote-only estimate (6) under the stated imports, the signed and selective costs (11)–(21), sufficiency of (22) with V and S, the Gaussian control (23), and the conditional one-duration implication (24)–(25). Lean checked only the stated finite arithmetic and rational algebra. FAILED to prove V, K, S or (22) for the matched Wilson phase. The first unproved physical step in dispatch order is a positive occupied spatial fraction V in (7), or a compatible one-duration lower bound. No strict weakening claimed, no endpoint moved, no mass gap proved.
