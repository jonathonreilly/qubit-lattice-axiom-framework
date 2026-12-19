# Phase C cross-review (Fable)

Date: 2026-12-05. Model: Fable 5.2, max effort. Status: FINAL for Phase C (sections 0 to 8 complete).

## 0. Provenance and method

- I read the two blind answers, `committee-C/answer-P.md` and `committee-C/answer-R.md`, in full, once each. My context was reset once during this session. After the reset I re-read, by line number, each passage that I quote below, so the quotes are exact.
- I re-read my own Phase B answer, `committee/B-fable.md`, in full.
- I did not try to identify who wrote Answer P or Answer R, and I do not guess.
- I opened no other file in `~/ym4d-lead/committee` or `~/ym4d-lead/committee-C`. I did not list those folders.
- I checked claims against the research record: the working clone at `~/ym4d-lead/clone` (HEAD `6f31175a5`, 2026-12-05 09:18 -0500) and, for one cited file, `~/Projects/Physics`.
- I edited no repository. I committed, pushed and posted nothing. The only file I wrote is this one.
- Labels. VERIFIED: I opened the cited source in this session and the claim matches; I give the file and line. WRONG, INCOMPLETE, OUT OF DATE or CONFLICTS: the source says something else, or more, or something later; I quote it. NOT FOUND: I searched the record and found nothing. ARGUED: my own reasoning in this session; nobody has checked it. RECALLED: a fact from my memory that I did not re-read. NOT CHECKED: I did not open the source.
- A match between an answer and the record shows that the answer reports the record faithfully. It does not show that the record is right. I replayed no Lean and re-derived no record proof unless I say so.
- My knowledge ends in June 2026. Every statement about later work (the two existence releases, the 2D O(N) proofs, the committee statements) is a record claim or an answer's claim, not something I can confirm from memory.
- Paths. `LANE` means `~/ym4d-lead/clone/.claude/science/physics-loops/ym4d-hard-route-20261030`. "Row n" means table row n of `LANE/FINISH.md`. "The skeleton" means `LANE/library/gap-crux-skeleton-combined.md` (row 2048, Claude Opus 5.5, author only; corrected by the cross-provider check of row 2059, gpt-6.2-astra; frozen by the lead on 2026-12-01).
- Names. Three naming systems collide, so I use plain names.
  - **The lossy form**: one lossy lattice estimate at weak bare coupling plus an ultraviolet carry. This is the skeleton's form A (IR-LOSSY with UV-RATE). Answer R calls it "Form B-approx".
  - **The cutoff-free crossing**: the band crossed by a fixed number of scale steps, with no rate. This is the skeleton's form B (BAND). Answer R calls its explicit version "Form A" and its class-uniform version "Form B-exact".
  - **The mixed-action twin**: the first-order line of the mixed fundamental-adjoint SU(2) action. Answer R calls it "K7". The skeleton's checklist also has an item K7 (it means something else), and the lane's kill kinds are K1 to K4. I avoid all three labels.

## 1. Summary

1. **One tree, three branches.** The skeleton holds the crux as an OR-node with five sufficient forms. Answer P works on the cutoff-free crossing. Answer R works on the lossy form. My Phase B answer works on the lossy form with a stiffness engine. None of the three answers cites the skeleton. Neither Answer P nor Answer R cites the rows that ran the skeleton's first steps (rows 2060 to 2082). So each answer rebuilds a part of what is on file. Section 5 gives the map.
2. **Answer P.** Every record citation that I opened matches its source (section 2.1). It is the best of the three on what the Clay target demands and on exact controls. Its main attack is the sharp form of the crux with no reduction: the smallness that it needs is the conclusion, and Answer P says so ("the central conjecture"). Its first calculation has an outcome that check 2197 and its own hand control make predictable. Its first analytic effort goes to an ultraviolet leaf that the record parks. It gives go rules and no kill rule.
3. **Answer R.** It picks the architecture that the skeleton also ranks first. It gives the clearest account of why the 2D proofs do not port: a flux half and a zero-flux half. It says plainly that nobody has a mechanism. Its record reporting has errors in one direction: it reports six results as unchecked, or as checked only by the same provider, when a cross-provider check is on file. Three of those checks change the content. Its sentence "The composition is not written anywhere" is wrong. Its twin rule has a form that the record ruled out, and its first screen would misfire for that reason. Five of its six first steps are on file, in whole or in part. The sixth, a rebuild of the 2D proofs by two providers, is new and carries weight.
4. **No band lemma.** Neither answer has a first lemma inside the band. My answer has none. The skeleton says the same of its five source drafts: "None of the five has a proved first lemma for any form" (lines 416 to 417).
5. **What I take.** From Answer P: the wide target as a small standing lane (a second field now), six controls as standing falsifiers, and the cross-ratio test for terminal classes. From Answer R: the neutral (zero-flux) half as a lane equal in rank to the engine, the exact carry as a fallback, a lower value for my 3D rung, and the test "must fail for 2D O(2)". Section 6 lists eight corrections to my own Phase B answer.

## 2. What I checked

### 2.1 Answer P against the record

Result: every citation that I opened matches. Two sources were not opened and one item was not found.

| # | Claim in Answer P | Source that I opened | Result |
|---|---|---|---|
| P1 | Cubic test $\Phi_q(N)=q^4\log Z_N-\log Z_{qN}\le(q-1)/81$, $q\ge256$, frequent along the chosen witness sequence | `LANE/ym4d-term/GapChain/CubicSeed.lean` lines 144-146, 170-172, 205-226; `LANE/ym4d-term/RECEIPT-CubicSeed.md` | VERIFIED as a statement. The receipt is an author run plus a lead rerun on the same machine. It says "not an independent derivation". |
| P2 | Purity target 457/625; the offset theorem picks its witnesses inside an infinite passing set | `LANE/lean/gapchain/GapChain/Offset.lean` lines 701-707 | VERIFIED |
| P3 | Rows 1930 and 1932 connect the inequality to a neutral transfer estimate and a scalar-sector gap | rows 1930, 1932; `LANE/library/gap-term-repair-fable-check-astra62.md` | VERIFIED. Check 1932 (gpt-6.2-astra, cross-provider) says HOLDS WITH CORRECTION. It leaves open: common terminal data, WRAP, EB-cub. |
| P4 | Strong endpoint 0.816009490 on even tori | `FINISH.md` line 72 | VERIFIED |
| P5 | Row 2194 class; example $\frac12e^{-2632n}$ at $4/5$ | `LANE/library/gap-effkp-astra62.md` line 27 and its table | VERIFIED |
| P6 | Row 2197: single-cell tolerance about $10^{-1122}$ at $4/5$ | `LANE/library/gap-effkp-check-opus.md` lines 117-120 | VERIFIED. My recomputation gives $10^{-1121.9}$. |
| P7 | Row 2195's narrower class excludes extended loops | `LANE/library/gap-effkp-fable.md` line 122 | VERIFIED |
| P8 | Weak threshold $y_F>2^{2800}$, existential | rows 1464, 1467; `FINISH.md` line 72 | VERIFIED |
| P9 | Row 2189 kernel: weights 13/25 and 2/25, norm at least 1/25; (2189.12) open | `LANE/library/gap-wpar-astra62.md` lines 469, 577-581, 605 | VERIFIED |
| P10 | Row 2192: with the cubic error set to zero, the scaled stiffness lies in $[1,3]$ | `LANE/library/gap-weak-construct-fable.md` line 105 | VERIFIED |
| P11 | At most $128^{2(n-1)}$ connected sets of $n$ cells; seven cells read a link | `gap-effkp-check-opus.md` section 4; my own count | VERIFIED and ARGUED |
| P12 | Rows 1932 and 1935 on lifting and vacuum constants | the row 1932 file; row 1935 by its `FINISH.md` row only | VERIFIED for 1932 ("an omitted common density ... contributes exactly zero to the two-volume defect"). The row 1935 file: NOT CHECKED. |
| P13 | Row 1939: the first unpriced case is a quiet merger or a waiting nested component | row 1939; `LANE/library/gap-wraph-fable-check-astra62.md` lines 16-17, 106 | VERIFIED |
| P14 | Pinning the spatial links on both sides of one time layer leaves an O(4) spin system | `LANE/library/gap-obscheck-strong-astra62.md` line 32 | VERIFIED |
| P15 | `Stage0.lean` line 228: the clustering hypothesis lets the constant depend on the cutoff and the vector | `LANE/lean/gapchain/GapChain/Stage0.lean` lines 222-236 | VERIFIED |
| P16 | `Stage3b.lean` lines 27 and 567: word families; separated periodic covariance | `LANE/lean/gapchain/GapChain/Stage3b.lean` lines 20-40, 560-580 | VERIFIED. The tensor extension is a proposal. It is not on file. |
| P17 | The Sussman-Alpoge release: volume-first states, a calibrated sequence | `LANE/library/sa-ym4-lean-trajectory-check-astra62.md`; row 1455 | VERIFIED as record claims |
| P18 | The OpenAI release: mesh limit at fixed volume, then a volume subsequence; a selected phase; an operator product expansion; no gap | `LANE/library/prior/oai-release-2026-11-11.md` | VERIFIED as record claims |
| P19 | A November submission claims perturbative matching | the same note; `LANE/library/gap-oaimath-screen-luna.md` line 824 | VERIFIED as a record claim |
| P20 | "Committee's 25 November statement" | `FINISH.md` line 740 has a third statement dated 2026-11-09. A search of `FINISH.md`, `library/` and `parts/` for three spellings of "fourth statement" finds nothing. | NOT FOUND in the record. I did not open the external link. |
| P21 | The fixed-Planck-spacing note changes the continuum question | `~/Projects/Physics/archive_unlanded/historic_intake_originals/branch07/2137_YANG_MILLS_MASS_GAP_FIXED_PLANCK_LATTICE_BOUNDED_NOTE_2026-06-09.md` lines 1-60 | VERIFIED |
| P22 | Hand control $D_{ef}=2\log B(8/5)\ge2\log(33/25)$ | my computation | ARGUED: $B(8/5)=1.35601$, $D_{ef}=0.6091$, lower bound $0.5553$ |
| P23 | Necessary bound $28\epsilon e^{-\kappa}/(1-16384e^{-\kappa})$ | my derivation | ARGUED: valid. It is loose by one factor $16384e^{-\kappa}$, because two links on no common plaquette force $n\ge2$. |
| P24 | History threshold $3.66\times10^{-10}$ at $q=256$ | my computation | ARGUED: $1-\exp(-B_q/(2q^4))=3.665\times10^{-10}$ with $B_q=255/81$ |
| P25 | $h=\frac12\lVert PQ-QP\rVert^2$; the $d\Phi_q/d\beta$ identity; the adjoint one-link value $8\gamma$; the $45^\circ$ rotation gives $2T_{12}$; the spectral-measure argument | my computation | ARGUED. I checked $h$ numerically to $10^{-15}$ on 1000 samples and the rest by hand. |
| P26 | Bałaban, effective action (2.23) | `~/ym4d-lead/papers/cmp119.txt` | NOT CHECKED (outside the two record roots) |
| P27 | `gap-band-ledger-opus.md` section 3.4 | not opened | NOT CHECKED. The fact that it supports (P8) is verified from `FINISH.md`. |

### 2.2 Answer R against the record

Result: most claims match. Ten do not (R7 to R10, R15 to R17, R19 to R21), and one more (R18) rests on a recalled result. The line numbers are those of `answer-R.md`.

| # | Claim in Answer R | Source that I opened | Result |
|---|---|---|---|
| R1 | Endpoints 0.816 and $2^{2800}$; no lemma strictly inside the band | `FINISH.md` line 72 | VERIFIED |
| R2 | The consumer and its order of quantifiers | `Offset.lean` lines 701-707; rows 1679, 1691 | VERIFIED |
| R3 | Row 1455: the lead replayed the Sussman-Alpoge release in the kernel | row 1455 | VERIFIED |
| R4 | The exact carry, row 1751, author only; check row 1752 | rows 1751, 1752 | VERIFIED. Check 1752 also says: "the claimed lower bound of more than 2^2803 weak steps from the release floor alone FAILS". Answer R says in its section 9 that it did not read the check's hypotheses. |
| R5 | Row 2197: a strong-coupling sup-norm class needs a pure Wilson action to about $10^{-137}$ | `gap-effkp-check-opus.md` lines 117-120 | VERIFIED ($10^{-136.8}$ at $7/10$) |
| R6 | The 2D facts of rows 1007, 1009, 1010; "checked by no one" | rows 1007, 1009, 1010; `LANE/library/prior/gap-o3-continuum-rg-read-opus.md` | VERIFIED as readings |
| R7 | The budget $3/2$ is "row 1010's own arithmetic, unchecked" (lines 180-181, 572) | skeleton lines 468-472; rows 1332, 1335 | INCOMPLETE. Row 1010's note does call it unchecked arithmetic. But Theorem T of row 1332 gives the same window, and check 1335 (gpt-6.2-astra max, cross-provider) says "Theorem T holds". The skeleton reads it as $c<\frac32\kappa_1$ with the $L^{-2}$ carry. |
| R8 | "The only link symmetries are central ... (Lemma CEN, Corollary CEN2, row 1011 ...; same-provider check row 1014: correct)" (lines 277-279) | row 1011, the cross-provider check in the row (gpt-6-astra xhigh, 2026-11-16) | WRONG. "CEN and CEN2 FAIL at 266 and 279–281". A gauge transformation is the counterexample. The lead note adds: "The check also corrects row 1014, which passed CEN." The corrected statement is Lemma CEN+ of row 1016 (a trace-preserving family of single-link maps is a gauge transformation times a closed $Z_2$ field). Its check holds it with scope corrections. Theorem LS of row 1947 holds in check 1950 (gpt-6.2-astra, cross-provider). |
| R9 | Lemma TWIST, row 1013, "unchecked" (lines 280-281); "Row 1013 is unchecked" (section 9) | row 1013, the cross-provider check in the row (gpt-6-astra xhigh, 2026-11-16) | WRONG on status. TWIST HOLDS in that check. The same check says that the exclusions of candidates C1 and C2 and "the broad no-survivor conclusion are not established". The lead note says: "C1 and C2 are open again, with no mechanism". |
| R10 | Proposition B' is proved only with zero interior coupling; the homogeneous case is "still OPEN" (lines 282-285) | row 1016 with its cross-provider check; row 2078 with check 2082 | OUT OF DATE. Theorem BH of row 1016 "closes the homogeneous-strength door that check 1014 left ARGUED" (lead note). Its cross-provider check says BH HOLDS AFTER CORRECTION. Theorem 2.2 of row 2078 gives a rough-pin blow-up at homogeneous coupling, and check 2082 holds it. |
| R11 | Row 1380's "dressed moves only" is a judgement; check 1381 holds Lemma H' and the closure of C1 after correction | rows 1380, 1381 | VERIFIED. The labels are exact. |
| R12 | Rows 720 and 727: twist ratios and step-scaling couplings hold the flux half at most; 727 is a same-provider check | rows 720, 727, 730 | VERIFIED. Row 730 (gpt-6-astra, cross-provider), which Answer R did not read, holds ZD and ZD-c conditionally. |
| R13 | Row 1378: 29 results equivalent to earlier work | row 1378 | VERIFIED |
| R14 | Rows 1586 and 1596: the record stopped the ultraviolet carry (A1) | rows 1586, 1596 | VERIFIED |
| R15 | Rows 1953 and 1959: "both rows author only, unchecked" (line 192) | rows 1958, 1960 | WRONG. Both have cross-provider checks by Claude Opus 5.5: HOLDS WITH CORRECTION. Check 1958 confirms the two-Wilson coexistence example. Check 1960 narrows the scope: budgets $o(y)$ are excluded on every torus, budgets $\epsilon y$ are not, and "counterexample" should read "obstruction". |
| R16 | "Row 2160 (one author, unchecked) refutes the absolute CPS sum for every beta >= 7/10" (lines 552-554) | row 2162 | WRONG on status, and too wide. Check 2162 (Claude Opus 5.5, cross-provider) says "K1 CONFIRMED for individual CPS map moduli" and "Scope narrowed: grouped sums are not refuted". |
| R17 | "The composition is not written anywhere" (line 200); "Nobody has written the composition" (section 9) | rows 1332, 1335; rows 2078, 2082; skeleton lines 760-770 | WRONG. See R-W2 in section 4. |
| R18 | The mixed-action twin has two confining phases | `FINISH.md` line 792 | The record marks it "RECALLED, Bhanot and Creutz; not read". It is a recalled numerical result. Answer R's section 9 says that its own argument from this twin "needs a check". |
| R19 | "A lemma that holds verbatim for a twin is dead" (lines 502-503) | row 712 (check 716, same provider); check 1950 (cross-provider); skeleton lines 494-496 | CONFLICTS with the record's rule. See R-W3 in section 4. |
| R20 | The open cells of M-b: the homogeneous form of B', the Schrödinger-functional bound at the trivial pin, the items (N1) to (N3) (lines 386-388) | rows 1014, 1016, 2078, 2082; `LANE/library/gap-pinned-cell-gauge-max.md` lines 488-498, 603 | PARTLY OUT OF DATE. The first cell is closed (R10). The second and third are listed open in the files of 2026-11-15. I did not check whether Theorem 3.1 of row 2078 covers the second. |
| R21 | "Several of these kills were never checked by another provider" (rows 720, 1011, 1013, 1380; lines 474-478) | rows 730, 1381; the checks in rows 1011 and 1013 | WRONG. All four rows have a cross-provider check on file. |
| R22 | The strong endpoint moved from 0.782 to 0.816 over rows 2165-2187 | `FINISH.md` line 72 | VERIFIED |
| R23 | Row 2192 | `gap-weak-construct-fable.md` lines 100, 105 | VERIFIED |

Answer R's reading log does not list rows 1016, 1332, 1335, 1958, 1960, 2048, 2059 to 2082 or 2162, and it does not list the skeleton. I confirmed by search that none of these numbers occurs in `answer-R.md`.

### 2.3 My own computations

- Script: `<tmp> It is in a scratch folder that a reboot can clear. It uses floating point. Its numbers are guides and checks of arithmetic. They are not proof steps.
- Outputs that I use below: $B(8/5)=1.35601$; $D_{ef}=0.60910$; Answer P's necessary bound at the example point $(4/5,\ \epsilon=\frac12,\ \kappa=2632)$ is $10^{-1141.9}$; $\kappa_{\min}=277.7,\ 2541.7,\ 24017.7$; $g_1=11/(3\pi^2)=0.37151$, so one doubling is worth $0.25751$ in $\beta$; the budgets $1+2/d$ are $2,\ 5/3,\ 3/2$ for $d=2,3,4$; the 2D O(3) engine of row 1009 has loss factor $2$ before its blind saving, and the O(4) engine has loss factor $1$.
- Nobody checked these computations. The same model that wrote them ran them.

## 3. Answer P

### 3.1 What it proposes

- Keep SU(2) and the team's two-torus test $\Phi_q(N)\le(q-1)/81$. Bound only the contributions that detect the period.
- Main attack: exact blocking on both periodic boxes at once, with unnormalized integrals. The block size $R$ is a physical length that does not depend on the cutoff. Cancel local free energies before any estimate. At the crossover, integrate inside a four-dimensional cell and expand the interaction between cells.
- First calculation: a log cross-ratio $D_{ef}$ of the blocked density, as a necessary test for the class of row 2194, with a pilot on the kernel of row 2189.
- Fallback: correlations of local insertions, split by conditioning on a coarse field.
- From the scalar to the full problem: a second field, $T_{11}-T_{22}$, from the first calculation; mixed products; a rotation test; a proof of transfer between the two existence constructions.

### 3.2 Where it is wrong or weak

**P-W1. The main attack is the sharp form of the crux, and it has no reduction.** (ARGUED, with record support.)

- Claim. The sufficient condition of Answer P is the conclusion in another form.
- Evidence. Its estimate needs connected weights that decay per coarse cell of physical size $R$, with constants that do not depend on the cutoff: "A decay exponent per coarse cell becomes a physical exponent after division by $R$, which is why $R$ must stay bounded as $a_K$ tends to zero." That is exponential clustering at a fixed physical scale, uniform in the cutoff. Answer P says so: "Whether these connected amplitudes decrease fast enough in the interacting Wilson measure is the central conjecture."
- The record. Row 1930 names the same statement (EB-cub) and calls it "the crux in K-free form". The skeleton ranks this form second and says that "its legs have checked trouble" (lines 426 to 429). Row 1940 (Claude Fable 5.2, author only) reports for this lane: "Twelve candidate first lemmas were each matched to a row on file with its stopping step; none is new."
- What Answer P does not weigh. In the lossy form the lattice estimate may reach the seed on a box whose side is the one-loop length raised to a power below $3/2$, and it concerns one lattice system at weak bare coupling (Theorem T of row 1332; check 1335). Answer P does not say why it prefers the form with no slack.
- Limit of this point. The lossy form has no engine either. The point is about slack. It is not about a known proof.

**P-W2. The crossing tool is an expansion, and an expansion bounds in the wrong direction.** (ARGUED.)

- Claim. An expansion of the interaction between cells proves decay only when the cells are already nearly independent. In the band they are not.
- Reason. An expansion turns small amplitudes between neighbouring cells into decay over long distances. It does not make the amplitudes small. At the scale where the running coupling is of order one, they are of order one. They are small only when $R$ is beyond the correlation length, and that is the claim. What is missing is the reason for disorder at that scale: a lower bound on the fluctuations of the field. An expansion can pass such a bound on. It cannot create it.
- The hope of Answer P is a signed sum over the singlet couplings at a junction: "Avoiding the absolute-value loss at one junction is a first test of it." It writes no inequality for this.
- Record guide. The lane tested junction-level singlet ideas at fixed bare coupling. Row 2096 at $\beta=4/5$ (gpt-6.2-astra; check 2099 by Claude Opus 5.5 holds all six items): "the singlet-bypass bound FAILS (0.933 > 0.25)". Row 2103 at $\beta=1$ (gpt-6.2-astra): three neutral-sector candidates are refuted on their stated finite families; "two squares sharing a vertex carry a second singlet". These tests are at bare coupling and on small families. They do not refute the cell version of Answer P. They show that the first forms of the idea gave no gain. Answer P cites none of them.

**P-W3. "Finitely many additional blockings" hides the band.** (ARGUED, with record support.)

- Quote: "From a fixed weak physical scale to $R$ there are finitely many additional blockings, but their errors can be large. The one-loop error estimates have to be replaced or extended there."
- That stretch is the whole band: the weak window and the crossover. The count of steps is finite, but no proof can use a bound on it, because the release gives no explicit weak scale. Row 1754 says "no finite certified y_a for row 1751's class". Row 2094 says that an explicit $y_F$ "is blocked by the existential eventual-floor witnesses". The only bound on file is $y_F>2^{2800}$ (rows 1464, 1467).
- Answer P gives no method for these steps. Its cell expansion is a tool for the last step only. So the answer has no plan for the weak window. That is the stretch where a loss per step matters, and where the budget of the lossy form lives.

**P-W4. The first calculation has a predictable outcome.** (ARGUED from the numbers of Answer P and from check 2197.)

- Claim. I expect the pilot to return a miss by more than a thousand orders of magnitude. It would decide nothing that check 2197 has not already assessed.
- Evidence 1. The hand control of Answer P gives $D_{ef}\ge0.555$ after one link integral at $\beta=4/5$. Its necessary bound at the example point of row 2194 is $10^{-1141.9}$ (my evaluation, section 2.3).
- Evidence 2. Check 2197 (Claude Opus 5.5 on a gpt-6.2-astra row) says: "Blocking maps generically produce such terms" and "Entry therefore contains the whole weak-to-strong crossover. It is not a technical entry lemma."
- Evidence 3. The pilot sits at a bare coefficient ("Use the bare plaquette coefficient as the noise strength for this first test") with a kernel from a weak-coupling row. The continuum chain does not visit a bare coupling of $4/5$.
- A remark (ARGUED). In the class, a term on $n$ cells must be below about $10^{-1122-1104(n-1)}$. A blocked measure carries generated terms whose size is a power of its plaquette coupling. Such terms are that small only when the coupling is far below order one. So a blocked measure can enter the class only well after the crossover.
- Limit. The hand control integrates one fine link. Answer P says so: "The terminal marginal after many blockings requires its own calculation." My expectation for the pilot is an argument, not a computation.
- What survives. The test itself is good (P-S2, item 4). A short hand computation on one blocked cell would be the certificate. Two machines are not needed for it.

**P-W5. The first analytic effort goes to a leaf that the record parks.** (Record facts, then my judgement.)

- The weak-side start of Answer P is the quiet merger and the joint normalized weight of chains of collars. This is the gap that check 1939 names, and Answer P reads that check correctly (P13).
- Row 1934 calls the statement (WRAP-H) "an ultraviolet port obligation at the last scale, not the crux (ARGUED)". Row 1936 (a reading row) reports that it rests on two items that the source account marks as outstanding: CA-II Proposition 8.6 and CA-I Proposition 4.32. Check 1932 records the application of the account's representation to the Lean release as a gap. The skeleton ranks this leaf ninth of ten and parks it (line 1045; decision D6, lines 979 to 984).
- Answer P states what success would give: "It would still leave the finite number of crossover integrations and the terminal free energy to pay for."
- My judgement. The first milestone of Answer P ("one cutoff-uniform bound on a period-sensitive contribution of the calibrated measure") can be reached with the band untouched. On the lane's yardstick it would report no change.

**P-W6. Go rules, no kill rule, no loss accounting.** (From the text.)

- Answer P says when to scale up: "Scale up if summing these amplitudes over paths **and junctions** gives a decreasing bound with length." It does not say what result ends the main attack. Its tests reject a class "at the tested kernel, scale and cutoff". That scope is exact. But no test rejects the route.
- Its U(1) control is the right kind of falsifier. But the instruction is: "Locate the estimate that uses non-Abelian running or singlet recoupling". No such estimate exists yet. The control has nothing to act on until P-W2 has an answer.
- It states no gain or loss against the one-loop rate. The cutoff-free crossing needs no rate, so this follows from the choice in P-W1.

**P-W7. The list of what not to do is thin.** (From the text and a search.)

- The list is right as far as it goes: more replays, more digits on the bare endpoint, glueball fits, a finite-volume gap at fixed spacing, an area law, compactified or Higgs-deformed theories, the fixed-spacing proposal.
- It uses none of the record's own kills. A search of `answer-P.md` finds no mention of rows 1940, 1944, 1948, 1950, 1953, 1958, 2048, 2059 to 2091 or 2104. So the answer does not say what the team should stop inside the lane.

**P-W8. Two small items.** "Committee's 25 November statement" is not in the record (P20). The necessary bound can be made sharper by one factor (P23). Neither changes a conclusion.

### 3.3 Where it is strongest

**P-S1. It is the one answer that holds the team to the Jaffe-Witten target.**

- The spectator example decides the point. Tensor a massive scalar theory with an independent massless scalar. Every Schwinger function of the massive field is unchanged. The full Hamiltonian has spectrum down to zero. So a gap for the fields that one observable generates is not the Clay gap.
- The record agrees, and it has left the matter open. Correction C16 of the skeleton says "A scalar gap gives no mixed bound" (lines 141 to 142). Node O holds the wide field content. Decision O0 (the narrow or the wide reading of "exists") waits for the owner (line 638).
- Answer P turns this into work at named places: the field $T_{11}-T_{22}$ from oriented plaquette energies; an extension of the word families of `Stage3b.lean`; mixed products with the scalar; a rotation test through $45^\circ$; growth bounds of the form $C^{n+1}(n!)^p$.
- It sees the problem of the order of limits. The Sussman-Alpoge release takes the volume first. The OpenAI release takes the mesh limit at fixed volume and then a volume subsequence. A transfer needs equal limiting moments or an exchange of limits, and "Sharing the name “Wilson SU(2)” and the leading beta function supplies neither."
- It names one more trap: "A nonzero fourth cumulant of a composite scalar alone would also be possible for a polynomial of a Gaussian field."

**P-S2. Six exact controls that would catch a false proof early.** I checked the algebra of each (ARGUED; rows P22 to P25).

1. The Haar kernel $k(U,V)=1$. The coarse density is the constant $Z_N$. "It passes both interaction tests identically and leaves the **entire** pressure defect in that constant." So a test of generated interactions says nothing about $\Phi_q$ by itself.
2. Haar noise for the coarse field in the covariance split: "A coarse field replaced by independent Haar noise passes every test of its own mixing even for a massless fine theory."
3. Cancel before any estimate. An error per site that does not decay in the side $b$ costs order $b^4$. "A fitted extensive free energy, even a very accurate one, loses the quantity of interest."
4. The cross-ratio $D_{ef}$. It does not depend on the decomposition into potentials, and every plaquette term and normalization cancels. With it, the one-link test at $I,-I,J,-J$ for a nonlinear function of one plaquette.
5. The spectral-measure remark. A constant that depends on the cutoff is harmless. "A time range bounded in physical units cannot yield the spectral-support step."
6. The history split with an explicit threshold, $p_N\le3.66\times10^{-10}$ at $q=256$, with the positivity of the split and the kept estimate listed as separate hypotheses.

**P-S3. The exact scope of every test.** "A certified miss rejects this class at the tested kernel, scale and cutoff. For the infinitely-many-cutoff target, a single miss still leaves other cutoffs and scales open." For U(1): "A failed upper bound in SU(2) is inconclusive. A proof of a gap in the massless comparison theory from the same hypotheses identifies a false implication." This is the valid form of a twin test (row 712; check 1950; skeleton lines 494 to 496). Answer R has it wrong (R-W3).

**P-S4. A careful reading of the two consumers.** The offset theorem picks its witnesses inside an infinite passing set. The cubic theorem tests along the sequence already chosen. Two infinite subsequences can be disjoint. Check 1932 says the same: "A change of subsequence after choosing the boxes would change the statement."

**P-S5. Team practice.** Two derivations (character sums against quaternion integration) on one kernel and one normalization. And: "Agreement between providers using the same derivation adds no independent evidence."

**P-S6. It works on the neutral quantity from the start.** (ARGUED, with record support.)

- The two-torus defect $\Phi_q$ counts neutral and charged states together. Row 2080 says of the same quantity: "the defect includes neutral and charged states".
- So Answer P has no separate exit step. That step is the hard one for a stiffness engine: check 2076 shows that a stiffness bounds the nonsinglet part only, and Answer R shows that the zero-flux half has no handle.
- The price. No engine is known for the defect. Row 2080 (gpt-6.2-astra, author only) proves a contraction only when the scaled defect $\Phi_q/q^4$ is already below $1/1600$, and it leaves the band estimate open.
- This is the real merit of the choice in P-W1. It does not remove P-W1 to P-W3.

### 3.4 What I would take

- **P-T1. A small standing lane for the wide target.** Put the second field into the Lean chain now: the word-family extension for $T_{11}-T_{22}$ and the mixed products. Take decision O0 to the owner with the spectator example as the reason. One caution of mine (ARGUED): keep the electric plaquettes in the lattice field, with the same weight as the magnetic ones. The magnetic-only difference $F_{13}^2-F_{23}^2$ equals $\frac12(T_{11}-T_{22})$ plus a component of the other dimension-four tensor in $F\otimes F$ (the one with the symmetries of a Weyl tensor). The symmetry of the isotropic lattice that exchanges the time axis with the third space axis separates the two: $T_{11}-T_{22}$ is even under it and the other component is odd. A magnetic-only field breaks that symmetry and mixes them.
- **P-T2. The six controls as standing falsifiers** for any statement about blocking. They apply to the class-uniform fallback of Answer R and to the closing step of my own ladder.
- **P-T3. The cross-ratio as a falsifier-first test for terminal classes** (rule 13 (b)). For the class of row 2194, the hand control and check 2197 already indicate that it is not an entry class (P-W4).
- **P-T4. The order-of-limits question** as a reading row: on which construction must the gap estimate live, and what would transfer it?
- **P-T5. A correction to my answer.** My summary said that the whole problem is one statement. Answer P shows that this holds for the narrow reading only (section 6, item 1).

## 4. Answer R

### 4.1 What it proposes

- Shape: one lattice theorem plus one carry. The primary form is the lossy form ("Form B-approx"). Its lattice statement is (P4-W): at every $b$ up to a weak reference coupling, mixing on every box larger than $X(b)\le\exp(\lambda\frac{3\pi^2}{11}b)$, uniform in the couplings in $[0,b]$, with $\lambda<3/2$. Its carry is (CARRY-A). The fallback is a class-uniform statement with the exact carry of row 1751 ("Form B-exact").
- Essential difficulty: a disorder mechanism that uses the bracket, uses $d=4$, excludes phase coexistence and needs no centre. It has two halves, flux and zero-flux.
- Lanes: I (a Lean conditional), T (rebuild the two 2D proofs and the carry; derive the budget), M (the mechanism: M-a a handle on the zero-flux half, M-b dressed moves for the flux half, M-c crossings by 2-cells).
- First steps: six, with time boxes in weeks.
- Tests: twins, carry, dressing, flux half, equivalence, 2D, dimension and centre.

### 4.2 Where it is wrong or weak

**R-W1. It under-reports checks, always in the same direction.** (Record facts; rows R7, R8, R9, R15, R16, R21 of section 2.2.)

- Six results are reported as unchecked, or as checked by the same provider only. Each has a cross-provider check on file: Lemma CEN (row 1011), Lemma TWIST with row 1013, row 1953, row 1959, row 2160, and the $3/2$ threshold (Theorem T).
- Three of the missed checks change the content.
  - Lemma CEN and Corollary CEN2 fail. Answer R states the failed lemma as a fact: "The only link symmetries are central, for every gauge group". A gauge transformation is a link symmetry and is not central. The corrected statements keep the practical point on their stated domains: there is no link-wise symmetry beyond gauge transformations and closed sign fields (CEN+ of row 1016; Theorem LS of row 1947, check 1950). But the check of row 1016 says that the broad no-go for exact reformulations is not proved (skeleton lines 482 to 485).
  - The exclusions of candidates C1 and C2 in row 1013 are "not established". The two are "open again, with no mechanism".
  - Row 2160 is confirmed for individual CPS map moduli only: "grouped sums are not refuted". Stop item 8 of Answer R ("Absolute (unsigned) polymer or surface sums inside the band") is wider than the checked result. That is the scope inflation that rule 12 (g) names. A second sign of it (ARGUED): the Kotecký-Preiss bounds that reached $0.816$ are absolute sums of grouped objects (rows 2165 to 2187), and $0.816$ is above $7/10$.
- Two of the missed checks make the case of Answer R firmer. Checks 1958 and 1960 hold the class obstructions of rows 1953 and 1959, with exact scopes.
- A likely cause. Several of these checks are written inside the row of the checked result, at the end of a long line. Answer R says that it read "about a hundred rows" of more than 2000, and that "A truncated reading proves nothing about the rest." The sentence is right. It also applies to the negative claims of Answer R.

**R-W2. "The composition is not written anywhere" is wrong.** (Record facts.)

- Theorem T of row 1332 (Claude Fable 5.2, author) composes a finite lattice bound, an ultraviolet carry and an infrared carry into the first-passage seed. Its infrared carry is a lossy statement of the kind that Answer R asks for: a seed at every larger coupling on a box of side at most $C\exp(c\beta)$, with $c$ below a stated window. Check 1335 (gpt-6.2-astra max, cross-provider) says "Theorem T holds", conditional on the account's flow and on the inputs A1, A2 and A3.
- Theorem 5.2 of row 2078 (Carbon, author): "Anchor-free P4 + M4 + M2b imply CubicSeedAlong, HasMassGap, and HasUniqueVacuum" (`LANE/library/gap-p4-band-carbon.md` line 273). Check 2082 (gpt-6.2-astra, cross-provider) holds it with correction "as a conditional bridge with matched witnesses, rounded exit and either carry".
- The skeleton states the lossy leaf with its consumer (lines 760 to 770): with the ultraviolet rate and $\delta=(q-1)/81$ it "gives (CUB-SEED) at every late cutoff". It also holds the hypothesis of Answer R almost word for word, as the equivalent target of one source draft: covariance decay with $X(\beta)=C\exp(r\alpha_1\beta)$, $r<3/2$, "plus a torus comparison of plaquette means".
- Row 2079 then replaced the carry's rate by a weaker input (gpt-6.2-astra, author only; "Not checked by a second provider").
- Consequences for the plan of Answer R. The paper half of step 1 is done. Only a Lean form of the bridge would be new, and it should formalize the checked bridge with the corrections of check 2082. Step 2 (the budget) is done: $3/2$ with the $L^{-2}$ carry and $2$ with an $L^{-4}$ carry (skeleton lines 468 to 472). The go rule of step 2 ("a budget above 1") is met.
- Limit. The composition on file ends at the cubic seed. The composition of Answer R ends at (PUR-io). The two pairs of hypotheses are not the same letter for letter. That does not rescue "not written anywhere".

**R-W3. The twin rule has a form that the record ruled out, and the first screen would misfire.** (Record facts, then ARGUED.)

- Quotes. "A lemma that holds verbatim for a twin is dead." For the zero-flux screen: "Each one that holds on the K7 line is useless for M-a; a property that fails there is a candidate."
- The record's rule. Row 712 (Claude Fable 5.2; check 716 by Claude Opus 5.5, same provider): "The worded U(1) and K7 tests are false (Propositions T1 to T3): a tool is refuted only by a model in its class where its hypothesis holds and the seed fails". Check 1950 (gpt-6.2-astra, cross-provider): "A counterexample to a list of hypotheses forces some premise of a working argument to fail on that model, but not which premise or how". The skeleton: "a proved counterexample rejects exactly the implication it violates; a measurement only suggests a comparison".
- A counterexample from the template of Answer R itself (ARGUED, from standard facts). The 2D proofs contain lemmas that hold verbatim for 2D O(2), and 2D O(2) has no gap at low temperature. The sign-cluster embedding is one such lemma: for every $n$, the first spin component is a sign times a modulus, and the signs form an Ising model with ferromagnetic couplings. The crossing identity for that Ising model is another. By the wording of Answer R these lemmas would be dead. They are not. The proof separates O(3) from O(2) only where it uses the non-abelian twist gain. So the object of a twin test must be a complete implication, from all its hypotheses to its conclusion.
- The misfire. The screen would mark reflection positivity and chessboard bounds as "useless", because they hold for every reflection-positive action, the mixed-action point included. The team's own gap chain uses reflection positivity.
- Two more defects of the screen. First, the mixed-action twin is a recalled numerical result ("RECALLED, Bhanot and Creutz; not read", `FINISH.md` line 792). By the skeleton's rule it "only suggests a comparison". Second, the record holds proved coexistence examples that Answer R does not use: Proposition V of row 712 (check 716, same provider, holds it after correction); the fourth twin of row 1948 (check 1952, cross-provider: a correct variant of the first); the two-Wilson example of row 1953 (check 1958, cross-provider).
- What is right in it. A bridge from the charged sector to the neutral sector must fail at a point where two confining phases coexist. For a complete implication and a proved twin, this is a good test. Answer R says that its own argument here "needs a check".

**R-W4. (P4-W) asks for more than the chain reads.** (ARGUED.)

- (P4-W) is stated "For the SU(2) Wilson class (every plaquette coupling in [0, b])", "uniform in the couplings in [0, b]". That is a class of inhomogeneous actions.
- The chain reads the homogeneous family only. The skeleton's version says "every coupling s in [0, beta] and every periodic Wilson state at s" (lines 763 to 764).
- In 2D the class comes with the method: conditioning on spins gives inhomogeneous ferromagnetic couplings, and ferromagnetic inequalities compare them. For SU(2) gauge measures I know of no monotonicity in the plaquette couplings. So the class form is stronger than the homogeneous form, and nothing on file says that the worst member of the class is the homogeneous one.
- This is not fatal. State the homogeneous form as the target. Add a class only if an engine needs it, and then test the class against item K2 of the skeleton's checklist (a class must exclude the two-Wilson examples).

**R-W5. The rule "any loss below it is usable" hides how tight the budget is.** (Record facts and my arithmetic.)

- The go rule of step 2 is: "a budget above 1 (any loss below it is usable)". That is true. But the margin decides which engines can qualify.
- The 2D O(3) engine, the template of Answer R, lowers the class bound by $(\log l)/(4\pi)$ per step (row 1009's reading). One loop is $(\log l)/(2\pi)$. So its loss factor is $2$ before its blind saving $\eta$, against a 2D budget of $2$. It qualifies by $\eta$ alone. The O(4) engine is sharp, with loss factor $1$.
- In 4D the budget is $3/2$ with the $L^{-2}$ carry. An engine with the O(3) loss fails it. The engine must keep more than $2/3$ of the one-loop rate.
- The record screened this at Gaussian order. Row 2060 (gpt-6.2-astra, GUIDE): one move design reaches $2/11$ of $g_1$ and fails; another reaches $8/11$ and passes $2/3$ by $2/33$. The lead adds: "the pass does NOT show an engine gain". Row 2064 (gpt-6.2-astra, GUIDE): a dressed slab class has a net fraction in $(35/44,\,1)$ with pinned outer walls; "No order-one estimate follows." Each row says "Not checked by a second provider".
- So the question of Lane T2 is answered on file. The next question is on file too: which dressed moves keep more than $2/3$? Lane M-b should start there.

**R-W6. Most of the first steps are on file, and the time boxes use the wrong unit.** (Record facts.)

| Step of Answer R | Status in the record |
|---|---|
| 1. A Lean conditional; the composition on paper | The paper composition is on file with cross-provider checks (R-W2). A Lean form of the whole bridge is not on file, as far as I saw. |
| 2. The 4D loss budget, checked by a second provider | On file: Theorem T, check 1335. |
| 3. The 2D rebuild by two providers | Not on file as a check. Rows 1007, 1009 and 1010 are readings, "checked by no one". Check 1381 read one proposition of the OpenAI paper in the primary text. |
| 4. A repair round on rows 720, 1011, 1013, 1380 | Each row has a cross-provider check (R21). Row 1021 re-judged the discard verdicts after fourteen such checks. A repair attempt by another model (rule 13 (g)) is a different thing. I saw none on file for these rows, and I did not search for one. |
| 5. Mechanism sub-lanes | Partly on file: rows 2060 to 2083 (dressed moves; the one-wall stiffness) and rows 2095 to 2108 (tests at fixed bare coupling). |
| 6. An interface reading for the carry | On file, beyond a reading. Row 2065 reduces the ultraviolet rate to one signed one-cell estimate. Row 2079 replaces the rate by a weaker input. Both are author only. |

- Step 3 is the one first step that is new and that carries weight. The rank of the lossy form rests on the 2D readings, and nobody has checked them.
- Time boxes: "1-3 weeks", "1 week", "rounds of 3-4 weeks". Record rows of these kinds ran for minutes. Check 1335 took 16 minutes, check 1381 took 35 minutes and check 1958 took about 12 minutes. Answer R marks its boxes GUESSED. The unit matters because the kill rule counts rounds.

**R-W7. No lane for the wide field content.** The consumer of Answer R ends at the gap for the fields of one observable. The answer has no item for a second field, for the stress tensor, or for a transfer between the two existence constructions. Answer P covers this (P-S1). Answer R does ask for a mechanism for every compact simple $G$, which is the other half of "the full problem".

**R-W8. The mechanism sub-lanes start from stale cells.** (Record facts, then ARGUED.)

- M-b places its first lemmas "at the record's open cells". The first cell is closed (R10). M-b does not mention the dressed-move rows of 2026-12-01 and 12-02: the screens (rows 2060, 2064); the one-wall stiffness, with $H_{1w}=2H_{2w}$ exactly at every coupling (Theorem 3.1 of row 2078; check 2082: HOLDS) and with zero wall loss at Gaussian order (Theorem 4.1; check 2082: HOLDS WITH CORRECTION, and "it gives no estimate at the first lattice step on a finite Wilson cube"); partial iteration results (rows 2071, 2077; I read the first lines of their results only); the kill of one variational attempt at $\beta=2$ (row 2090). These rows are the present state of M-b.
- The named inequality of M-a is the difference of the mean plaquette energies on a torus and on its doubled torus, at every $s\in[0,b]$. It is on file three times: as identity (9) of row 1941, as the form (SIGN) of the skeleton (lines 430 to 431), and as the $d\Phi_q/d\beta$ identity of Answer P. Row 2080 (gpt-6.2-astra, author only) proves that a scaled cubic defect $\Phi_q/q^4$ below $1/1600$ contracts when the side doubles, and it leaves the band estimate open. Answer R calls its inequality "a target, not a reduction". That is accurate. The target is not new.
- One candidate in the screen of M-a fails an earlier test (ARGUED; the fact is classical and RECALLED). Write a link as $U=\sigma V$ with a sign $\sigma$. Given $V$, the signs form a $Z_2$ gauge model with plaquette couplings $\frac{\beta}{2}\operatorname{tr}V_p$. These couplings have both signs. The product of $\operatorname{sign}\operatorname{tr}U_p$ over the six faces of a cube does not depend on $\sigma$. Where that product is $-1$, at least one face of the cube has a negative coupling for every choice of $V$. Ginibre's inequality and the random-cluster representation need couplings that are not negative. In the 2D spin case the couplings are $\beta\lvert S^1_x\rvert\lvert S^1_y\rvert\ge0$, so the problem does not arise. So the centre embedding gives a positive cluster measure only on configurations with no such cube. This is the monopole obstruction of Mack and Petkova and of Tomboulis (RECALLED, not re-read). It bears on M-c too.
- The literature of M-c is "RECALLED, not checked here", as Answer R says.

**R-W9. Names.** "Form A" in Answer R is form B of the skeleton, and "Form B-approx" in Answer R is form A of the skeleton. A committee text that merges the answers must fix one set of names.

### 4.3 Where it is strongest

**R-S1. The architecture.**

- It makes the central structural point clearly. Without a carry, the lattice estimate needs the exact one-loop exponent. With a carry, it needs only a loss below a budget.
- It gives both carries and their trade-off, and it says when the fallback becomes critical.
- It demotes the explicit crossing with a reason: "Form A adds a constants problem on top: practical UV constants over the whole weak side, then an interface to a strong-coupling class that row 2197 shows needs Wilson purity to about 10^-137." The plan of Answer P is that form, and the first calculation of Answer P confirms the interface problem (P-W4).
- The skeleton recommends the same choice (item D7, lines 986 to 988: "A primary ... Revisit after P-b and M2a").
- Limit. Answer R read the reading rows 1007, 1009 and 1010, and the skeleton's rank rests on the same rows. So the agreement of the two is not an independent confirmation.

**R-S2. The two halves.**

- "The 2D proofs need two things that pure 4D gauge theory lacks on gauge-invariant data: a continuous global non-abelian symmetry to twist, and a correlation inequality that lets one channel (the spin) control all others."
- "The flux half (centre sectors, twists, running couplings) has candidate handles, all open at order-one coupling. The zero-flux half (the glueball sector, phase uniqueness) has no handle at all. For G2 the zero-flux half is everything."
- The record reached the same wall by computation. Check 2076: a slab stiffness bounds the nonsinglet wall fraction only, and a neutral spectator factor raises the cubic defect at zero stiffness. Check 2091: a composite monotone that claims to bypass the exit "already contains the all-sector seed".
- Answer R states this more clearly than the record does, and it makes a design rule of it: say which half a statement controls before you call it a seed.

**R-S3. Tests that cut early, and the best stop list.**

- The carry test: "A lattice statement is on the Clay path only if its loss lambda is below the checked budget (B-approx), or it is uniform over a class that contains the blocked measures (B-exact). Check this before proving anything."
- The flux-half test and the equivalence test.
- The 2D test: "A transcribed mechanism, run in 2D, must give the 2D O(3) gap and fail for 2D O(2)." This test was new to me, and I adopt it.
- The stop list has twelve items, and each names its record evidence. It is the best of the three lists. Item 8 is the one that is too wide (R-W1).

**R-S4. Candour.** Section 9 lists what the answer did not verify. It flags its own argument about the mixed-action twin. It marks its time boxes and its odds as guesses. It says: "(P4-W) at every coupling is the 4D analogue of a problem that stood for over forty years in 2D. I do not expect it on a schedule." Where its labels are right they are exact (R11).

**R-S5. The caveat about 3D.** "3D U(1) is gapped (Goepfert-Mack), so the bracket test does not discriminate in 3D; and d = 3 is neither the scale-invariant nor the self-dual dimension for gauge fields." This lowers the value of the 3D rung in my own answer (section 6, item 6).

### 4.4 What I would take

- **R-T1. The neutral half as a lane of equal rank.** My answer put the neutral exit at the end of a ladder. Answer R is right that it is half of the difficulty and that it has no handle. I would start it at once, with its own first inequality and with proved twins (R-W3).
- **R-T2. The exact carry as the fallback** for the rate form of the ultraviolet leg (row 1751; check 1752, with its failed item noted). The weaker input of row 2079 belongs in the same list.
- **R-T3. Less weight on 3D.** Use 3D SU(2) only to debug machinery, and only after the weak-coupling step exists in 4D.
- **R-T4. The O(2) control** for the averaged form of the 2D long step.
- **R-T5. The conditional in Lean as a cheap formalization** of the checked bridge. It fixes the hypotheses and it shows proxies. It is not a research step.
- **R-T6. A literature row on crossings by 2-cells**, with the sign obstruction of R-W8 as its first question.

## 5. The three answers against the record's skeleton

### 5.1 The map

| Node of the skeleton | Answer P | Answer R | My Phase B answer |
|---|---|---|---|
| The lossy form (form A: IR-LOSSY with UV-RATE). Recommended as primary (item D7). | Not weighed. | Primary, as "Form B-approx", stated as a mixing theorem. | Primary, as P4 + M4 + M2b. |
| The cutoff-free crossing (form B: BAND; legs M2a + M2d, or M2c). Ranked second: "its legs have checked trouble". | The main attack: the weak step with (WRAP-H), then a cell expansion. | The explicit version is demoted ("Form A"). The class-uniform version is the fallback ("Form B-exact"). | Not used. |
| The engine (M5): a dressed stiffness with a gain above $2/3$ of the one-loop rate. | None. An expansion between cells. | None named: "Nobody has such a mechanism." Sub-lanes M-a, M-b, M-c. | The one-wall stiffness ladder. No rung is proved. |
| The exit (M4) and the neutral half (steering item S2; check 2076). | No separate exit: the defect is neutral by construction (P-S6). | M-a, the zero-flux half. | An exit rung with twins, placed last. |
| The wide field content (node O; decision O0, owner). | A second field from the first calculation. | Absent. | Flagged as a decision. |
| The gain threshold (Theorem T; check 1335). | Not used. | Taken from row 1010 and called unchecked. | Re-derived and labelled ARGUED. |
| The twin rule (section 3.9: a proved counterexample "rejects exactly the implication it violates"). | Kept. | Broken (R-W3). | Kept. |

### 5.2 Work that an answer proposes and that is on file

| Proposed work | Where it is on file | Who proposes it again |
|---|---|---|
| The tree of the problem and a rank of its forms | The skeleton (rows 2048, 2059) | All three answers, each in part |
| The $3/2$ threshold with a cross-provider check | Theorem T (rows 1332, 1335) | Answer R, step 2; my section 3.2 |
| The conditional bridge from a lattice statement and a carry to the gap | Theorem 5.2 of row 2078 (check 2082) | Answer R, step 1 (paper half) |
| A screen of dressed moves against the threshold, at Gaussian order | Rows 2060, 2064 (one author, GUIDE) | Answer R, M-b; the first rung of my ladder |
| The obstruction at the neutral exit | Checks 2076, 2091 | Answer R, the two halves |
| The entry problem of the effective-action class | Check 2197 | Answer P, the first calculation |
| The comparison of one plaquette mean on two tori | Row 1941, identity (9); the form (SIGN) | Answer R, M-a; Answer P, the normalization check |
| The reduction of the ultraviolet rate to one lemma | Rows 2065, 2079 (one author) | Answer R, step 6 |

The strategy consult of 2026-12-02 went another way. Row 2089 reports that four of its five answers put the main effort on the certified strong endpoint. None of the three committee answers does.

### 5.3 One twin rule

- The record has one rule: test a complete implication on a model where the hypothesis holds and the conclusion fails. A proved twin rejects that implication and nothing more. A recalled or measured twin is a guide.
- Answer P and my answer follow it. Answer R does not (R-W3).
- The skeleton lists a twin that none of the three answers names: "an asymptotically free theory with an infrared fixed point (same sign, no gap)" (lines 464 to 466; checklist item K5). An engine that reads only the sign of the one-loop coefficient must fail on it.

### 5.4 Points on which the three answers agree

1. SU(2) first, with statements that make sense for every compact simple group.
2. Stop the rows that move the bare strong endpoint.
3. The class of row 2194 cannot receive a blocked measure from the weak side before the crossover is done. The yardstick's strong-side target since 2026-12-05 is "KP for effective actions (row 2194)" (`FINISH.md` line 72). Three blind answers and check 2197 say that this class is not an entry class as it stands. I flag the agreement. The decision belongs to the owner and the committee.
4. Nobody has a mechanism for the band at a coupling of order one.
5. Two runs of one derivation are not two pieces of evidence.

## 6. Corrections to my own Phase B answer

The line numbers are those of `committee/B-fable.md`.

1. **The summary overstates (line 13).** I wrote: "for us the whole problem is one statement about the Wilson measure at very weak bare coupling". That holds for the narrow reading only. The spectator example of Answer P and correction C16 of the skeleton show it.
2. **A failed lemma, cited through the wrong checks (lines 43 and 120).** I cited row 1011 and Lemma CEN2 with "checked rows 1014 and 1020". CEN and CEN2 fail in the cross-provider check that is written in row 1011. Row 1014 is a same-provider check that passed them. Row 1020 checks row 1016, not row 1011. The standing statements are CEN+ (row 1016, with scope corrections) and Theorem LS (row 1947; check 1950). I made the same reading miss as Answer R (R8).
3. **A threshold labelled ARGUED that is on file (line 72).** Theorem T (row 1332; check 1335) gives the window with a cross-provider check. The skeleton reads it as a gain above $2/3$ of the one-loop rate with the $L^{-2}$ carry, and above $1/2$ with an $L^{-4}$ carry (lines 468 to 472).
4. **I did not read the skeleton or rows 2060, 2064 and 2067.** My first route is the engine that the skeleton recommends (lines 67 to 70). Its first rung, a long step at weak coupling, must start from the Gaussian screens of rows 2060 and 2064 and from the partial result of row 2067 (I have read only the first lines of that result). My answer presents the route as newer than it is.
5. **The exit twins are incomplete (lines 178 and 242).** I named the spectator product and 3D U(1). Add the proved coexistence examples (Proposition V of row 712; the fourth twin of row 1948; the two-Wilson example of row 1953) and the infrared-fixed-point twin of section 5.3.
6. **Too much weight on 3D (line 151).** I gave the 3D rung about 20 percent. After R-S5 I would give it a small share, and only after the 4D weak-coupling step exists.
7. **A stop item wider than its check (line 256).** I wrote: "Exact reformulations and bridges. Ten families failed in row 1016." The cross-provider check of row 1016 says that the "broader reformulation no-go claims are not proved". Keep "bridges" (rule 13 (d)). Narrow the rest to the ten tested families.
8. **Two carries missing.** I named M2b only. The exact carry (row 1751; check 1752) and the weaker input of row 2079 are alternatives on file.

One change that is not a correction: the neutral exit moves from the last rung of my ladder to a lane of equal rank (R-T1).

## 7. What follows for the committee (my view, ARGUED)

1. **Start from the skeleton and the rows after it.** Three blind answers each rebuilt a part of it, and none cites it. The rows from 2060 to 2109 hold the first results of the lossy form: the screens, the one-wall stiffness, the obstruction at the neutral exit, and a series of kills at fixed bare coupling.
2. **Three decisions on which the answers differ.**
   - The primary form of the band. Answer R and my answer take the lossy form. Answer P takes the cutoff-free crossing. The skeleton recommends the lossy form. My view after this review is unchanged: the lossy form, because it has slack ($3/2$) and concerns one lattice system. The controls of Answer P apply to both forms. The merit of Answer P's choice (P-S6) is a reason to keep the defect itself as a candidate monotone inside the lossy form.
   - The first analytic effort. Answer P puts it on the wrap leaf of the ultraviolet side. Answer R puts it on mechanism screens, after interface work. My answer puts it on a proved long step for a dressed stiffness at weak coupling. My view: the engine and the neutral half in parallel, because each one alone can end the route. The wrap leaf waits until the cutoff-free crossing is chosen.
   - The narrow or the wide target. Answer P: wide, from the first calculation. Answer R: silent. My answer: a decision for the committee. My view: take the position of Answer P at low cost (one Lean extension and one reading row), and bring decision O0 to the owner.
3. **Two unchecked inputs carry the rank of the lossy form.** The 2D readings (rows 1007, 1009, 1010) are "checked by no one". The Gaussian screens (rows 2060, 2064) are "Not checked by a second provider". A cross-provider check of each is the cheapest test of the choice in item 2.
4. **Fix the twin rule in writing** (section 5.3), with proved twins and guides in separate lists.
5. **Fix one set of names** for the forms before the answers are merged (R-W9).

## 8. What I did not check

- Lean. I replayed nothing. I compared statements with their uses.
- Proofs in the record. I compared claims with the verdict lines of rows and check files. I re-derived only the small items of section 2.3.
- External links in the two answers: the committee statements, the arXiv numbers, the two release repositories, the Springer and Clay links.
- Files not opened: `~/ym4d-lead/papers/cmp119.txt`; `LANE/library/gap-band-ledger-opus.md`; the file of row 1935; the file of row 730; the three check files of rows 1011, 1013 and 1016 (I read the verdicts that are written in those rows); the files of rows 2060 to 2109 (I read the results in `FINISH.md`: in full for rows 2060, 2064, 2065, 2079, 2080, 2096, 2103, 2104 and 2105, and the first lines for the others).
- Whether Theorem 3.1 of row 2078 covers the Schrödinger-functional bound at the trivial pin (R20).
- Whether a repair round under rule 13 (g) exists for rows 720, 1011, 1013 or 1380 (R-W6).
- Whether the Lean files hold the whole bridge of Theorem 5.2 of row 2078. I saw `CubicSeed.lean` and `Offset.lean`. I did not search for more.
- Facts that I recalled and did not re-read: Ginibre's inequality for the plane rotator; the sign-cluster embedding of O(n) models; the phase diagram of the mixed action; the monopole decomposition of Mack and Petkova and of Tomboulis; the result of Göpfert and Mack.
- My own arguments. Nobody checked P-W2, the class remark in P-W4, the counterexample in R-W3, R-W4, the sign obstruction in R-W8, the caution in P-T1 or the judgements in section 7.
- This review is one reading by one model in one session. It is not an audit, and it is not an independent check of either answer's mathematics beyond the items listed.
