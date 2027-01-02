# Check 0 of row 2583 (FINISH row 2584): PLAN and packet W

Checker: Claude Opus 5.6, maximum effort, fresh session, not the author (author gpt-6.3-astra).
Status: complete. Section 0 gives the verdict. The RESULT line is at the end.

Short names. PLAN is `library/next-plan-2583-astra63.md` (706 lines, SHA-256 beginning 2e5d5a95, equal to the manifest entry for `next-plan-2583.md`). BUILD is `ym4d-fresh-attack-astra63/build.md`. FINISH is `FINISH.md`. Paths without a folder are under LANE or LANE/library. "PLAN:n" is a line number of PLAN. Labels: PROVED, CHECKED, ARGUED, GUESSED, CITED as in the process appendix. "Re-derived" below means that I derived the statement by hand before I read any earlier opinion on it.

## 0. Verdict

1. **PLAN passes check 0.** I found no erroneous line in its mathematics (section 2). Its kernel record replays (section 6).
2. **R, X, H and the gap are OPEN.** (O) is a correct implication from the three estimates and the named November inputs. PLAN proves none of the three at the size it needs, and it says so. The first unpaid step is R on the ordinary occupied Wilson levels (PLAN:615–620, 704).
3. **Jobs.** R can run now with its text unchanged and the footer of 8.2. X can run after C on R, also if R stays open, with its text unchanged and the footer of 8.3. H, Repair and N are held (8.1).
4. **Nothing has to be removed** before R or X runs. Six small corrections go to the ledger (8.4).
5. **No progress credit.** No strict weakening of an older open statement is shown, and PLAN claims none (4.6).
6. **None of K1–K4 applies today.** No repair is eligible. Neither PLAN nor this check rejects any work (5.4, 5.5, 8.6).
7. **My own arguments are in section 9.** Nobody has checked them, and the verdict does not use them. One of them, U1, argues that the branch "H before X" at PLAN:240 can never arise if the base holds. If that branch ever becomes live, have U1 checked before H is sent (8.5).

## 1. Files and record

**CHECKED (by me, mechanically).**

- Every file named in `ym4d-plan-2583/manifest.tsv` that is present has the recorded SHA-256 (38 files). The three public reading extracts `source-data/{clay,endres,search}.txt` are absent, as the footer says.
- `W01.source` = `Window.lean`, `W03.source` = `Crossing.lean`, `W05.source` = `Local.lean`, byte for byte. W02 to W03 changes only `if_true/if_false` to the `ite_` names. W04 exits 1 in `line_count`, and its axiom output contains `sorryAx`. PLAN:676 reports the failure and does not use that output.
- Exit codes are W01 0, W02 0 with warnings, W03 0, W04 1, W05 0. This agrees with PLAN:676.
- The 15 axiom lines at PLAN:681–695 agree with the logs of W01, W03 and W05.
- The nine files in `briefs/` have the same text as the nine bodies in PLAN §2.

My own replay of the three Lean files is reported in section 6.

## 2. The mathematics of PLAN §§1.2 and 5, line by line

I re-derived each displayed statement by hand. **I found no erroneous line in the displayed mathematics.** The table gives the status of each. "Unconditional" means a theorem about the finite periodic SU(2) Wilson transfer, or about the finite model named there, with no assumption on Yang–Mills beyond the definition. "Conditional" names the input.

| PLAN | Statement | Verdict | What I used, and the point that needed care |
|---|---|---|---|
| 35 | \(\kappa=11/(3\pi^2)\) for \(\beta=4/g^2\) | HOLDS as a normalization | \(1/g^2=2b_0\log d\), \(b_0=11/(24\pi^2)\) for SU(2), so \(\beta=8b_0\log d\). It is a calendar slope, not a bound (PLAN:104 says this). |
| 57 | \(C_*e^{-2u}\le e^{-\gamma u}\), \(C_*=(64e^{64})^2\) | HOLDS | Means \((2-\gamma)u\ge 2(\log 64+64)\approx136.3\). It also gives \(C_*e^{-u}<1\), which (16) needs. |
| 254–276 | the three cheap countermodels | HOLD, unconditional | Two levels; many levels; common sign. |
| 278–293 | positivity, simple top, (1) | HOLDS, unconditional | \(\lvert T'f\rvert\le CD^3T\lvert f\rvert\); differentiated power sums converge in trace norm; for a repeated eigenvalue the trace over the block is used, so no branch labels are needed. |
| 295–309 | (2), the \(h\) rule, first-moment rule | HOLDS for \(D\ge8\), unconditional | Remove two powers (one power) of \(r_i\), keep \(D/2\), bound the rest at \(x_i=h\). \(b>4(B+8)\) and \(b>2(B+4)\) follow. \(h=4(\log M_-+10\log D)\) gives \(CD^{-2}\). |
| 311–344 | (3), \(W\le(1+s)F\), centering, (4) | HOLDS, unconditional | The mixed arcs have lengths \(D/2\) and \(3D/2\) and agree by cyclicity. The **one common** centering \(c_D\) is essential, as PLAN says. |
| 346 | rotation leaves the factor \(s/(1+s)^2\) | HOLDS | |
| 348–409 | the averaged measurement (5)–(9) | HOLDS, unconditional | See 2.1. |
| 411–416 | (10) suffices; the critical two-level model defeats it | HOLDS | See 2.2 for the traversal lengths. |
| 418–437 | (11), (12) | HOLDS, unconditional | See 2.3. |
| 440–458 | (13), (14), with no monotonicity | HOLDS, conditional on R (or (10)) and the paid tail | See 2.3. |
| 460–473 | (15), (16) | HOLDS, conditional on (14) and \(\limsup\beta_j/\log d_j\le\kappa\) | \(td/D'<8\), so the last factor is at most 512. \(Ld\ge 2D'\) holds since \(L\ge2t\). |
| 475–498 | recovery step, domination, (17) | HOLDS, conditional on the recovery bound (28) of plan-A | See 2.4. |
| 500–505 | (18) and the step between dyadic times | HOLDS, conditional on the common limit | Factor at most \(2^3\) between \(t\) and \(2t\). |
| 507 | the consumer | HOLDS at the stated conditional scope | See 2.5. |
| 511–523 | (X1), exponent rule \(3\alpha<p\) | HOLDS, conditional on the final noise law | \(\operatorname{Cov}\le \mathbb E yy^{T}\), norm at most one. |
| 525–532 | (19) | HOLDS, same condition | The history must hold the reference predictors and **earlier fine outputs only**. PLAN says this. |
| 534–542 | (20) | HOLDS, same condition | |
| 546–550 | X without a rate | HOLDS, conditional on the matched data, a further common refinement and forward locality | It gives no upper bound on \(d_j\). PLAN says this. |
| 552–557 | (21) and the spacing remark | HOLDS as stated | U7 in section 9 is a small improvement, unchecked. |
| 559 | gauge-orbit cost | HOLDS | One rotation of the whole list; invariance of both latent laws. |
| 561 | the slow common sign | HOLDS | Cost per coordinate \(4\epsilon_d\); divergence at least \(c\epsilon_d^2\) per copy. |
| 564–592 | (22), (23) | HOLDS, unconditional, SU(2) | See 2.7. |
| 594–598 | (24) | HOLDS, unconditional | Error on each retained eigenspace at most \(CDe^{-cE}/((1+\beta)r_i)\). |
| 600–613 | (25) and the one-sided growth after a doubling | HOLDS, unconditional | \((\log Z_v)'\le0\) is what makes the one-sided form work. |
| 615–620 | (26) | HOLDS, unconditional | |
| 623–645 | (27), (28) and the induction | HOLDS, conditional on the estimates from the first credited step | See 2.6. |
| 649–668 | the two local models | HOLD, unconditional | \(\operatorname{Tr}=1+z^{DL^3}2^{L^3+3L^2D}\); \(r=2^{3L^2}z^{L^3}\), multiplicity \(2^{L^3}\). |

### 2.1 The finite-period average (5)–(9)

**CHECKED, HOLDS.** The steps that could have failed are these.

- The filter. \(1-p_i\) and \(f\) act on \(p_i=e^{-x_i}/(1+s)\). With \(s<1/4\), \(f=1\) on every excited level with \(x_i\le b\log D\), \(f=0\) at the vacuum (\(p_0>4/5\)), and \(f\ne0\) forces \(x_i<b\log D+\log4\).
- Finite periods. The monomial \(p_i^vp_j^z\) is the two-slab quantity at period \((1+v+z)D\) and lag \(D/2+vD\). The powers of \(Z_D\) match.
- Centering. \(\lvert D(c_{kD}-c_\infty)\rvert\le CD^4s^{k-1}\), and the change of the quadratic form is at most \(CD^8s^{k-1}\).
- Matrix elements. For distinct eigenvalues \(D^2(q_iq_j)^{D/2-1}\lvert J_{ij}\rvert^2\le\lvert P'_{ij}\rvert^2/\sqrt{p_ip_j}\) by the arithmetic–geometric mean.
- Close eigenvalues. \(H_r\) is a supremum over **fixed** projections, so \(H_r+CrD^8\beta^2/2\) is convex on the interval, and its second-derivative measure has mass at most \(CrD^8(1+\lvert I\rvert)\) even through infinitely many crossings. At a point where the split after the whole cluster is open, the absolutely continuous part is at least (8). The factor \(t(1-t^2)^n\le C/\sqrt n\) then removes the denominator. **No lower bound on a spacing is used anywhere**, and equal eigenvalues go to the diagonal bill.
- The number of splits is at most \(1/\delta\), because the split sits after a level with \(p_i\ge\delta\) and the trace is one. This gives \(\delta^{-3}\) in (9).

Scope: (5) is additive. On an interval \(I\) much shorter than \(D^{-a}\) it says nothing, as PLAN:359 states.

### 2.2 Use of (10) on traversals

**CHECKED, HOLDS.** For a traversal of length \(l\le\ell_*\) the first term is at most \(\sqrt{l(K^2l+o(1))}\le Kl+o(1)\), because the denominator \(w^2S_D\) is bounded above and below at fixed \(u,\gamma\). The \(o(1)\) must be uniform over the traversals, and PLAN:450 says so.

### 2.3 Window, excursions, box growth

**CHECKED, HOLDS.** \(w\) need not be monotone. Take the first hit of \(S_D=e^{-u}\) and the last earlier hit of \(e^{-\gamma u}\); between them \(w\) stays in the window, so (13) integrates over that interval. After the doubling (12) gives \(S_{2D}\le e^{-\gamma u}\) at the same coupling, so the next paid interval starts later and the intervals are disjoint. The start is \(\beta=0\), where the transfer has rank one. In (11) the time is the short side: \(i=D\), \(j=2D\to4D\), factor 4 on each axis, one axis at a time with the other two fixed. The product is 64. Time is doubled last. PLAN's \(C_*\) is far from the best constant on file. Theorem S (`gap-crux-restate.md:192–203`, checked in rows 698 and 699) has 5041 in its place for \(S_D\le1/640\). The window then needs only \((2-\gamma)u\ge\log5041\approx8.53\), for example \(u=18\) at \(\gamma=3/2\).

### 2.4 Joint law, two kernels, direction

**CHECKED, HOLDS.** \(\lvert K_g(x,y)\rvert^2\le K_g(x,x)K_g(y,y)\) splits the two bridge kernels over the two slabs, and each slab integral is at most \(\sqrt{M(g_1)M(g_2)}\). Two **separate** probability kernels keep the domination \(Q\le M_{\rm ref}(F)^2R_1\otimes R_2\). The law that is integrated is the fine pair \(P\), so only \(D_{\rm KL}(P\Vert Q)\) works. The reverse divergence or total variation would not give (17). The information lost between the full slices and the two lists enters once, as \(CL^3t^{-4}\). After scaling it is \(O(1/t)\).

### 2.5 The consumer

**CHECKED at the text level; conditional.** BUILD:55119–55155 (Theorem 1731) asks for a bound on the past of \(F(s)=\Pi(2^s)\) and one late small value. (16)–(18) and X give \(\Pi\to0\) along dyadic times, the factor \(2^3\) fills the gaps, and local bounds cover the finite start. The conclusion (3615) is one common lower bound in **every supported simple-vacuum character** of the same matched limit. It is not a statement about the mixture, about another regulator, or about existence. PLAN:507 states exactly this. The matched data, the recovery bound and the locality (1126) are inputs. Nobody replayed them here.

### 2.6 The sparse version (27)–(28) and its start

**CHECKED, HOLDS.** The claim is \(\beta_j\ge g_j\ell\), where \(\beta_j\) is the coupling at which box \(j\) is entered. At the start both sides are zero. A step without credit needs only \(\beta_{j+1}\ge\beta_j\). At a credited step, a next entry before \((g_j+1)\ell\) would put a whole traversal inside a strip of width \(\ell\), although a traversal costs more than \(\ell\). So the strips can be fixed before any entry coupling is known. The estimates must hold **from the first credited step**, and PLAN:635 requires this. A lower density \(q\) of good sizes gives \(\rho=\log2/(q'\ell)\) for every \(q'<q\), which is (28). If R and the tail hold on different sets of sizes, only the common set counts (PLAN:635, 646).

### 2.7 The large-action estimate (22)–(24)

**CHECKED, HOLDS.** The exponent \(3/2\) per spatial link in (23) is the same on both sides. The lower side needs the trial vector in the **unprojected** operator, and PLAN does this correctly: the unique positive top vector is gauge invariant, so the projection keeps the norm. This is what keeps \(\lambda_0(\beta/2)/\lambda_0(\beta)\le C_2^E\) free of a power of \(\beta\) from the time links, so \(A\) can be absolute. (24) pays the event that the **total** slab cost exceeds \(AE/(1+\beta)\). It says nothing about one large plaquette, as PLAN:620 states.

### 2.8 Timing and units

**CHECKED, HOLDS.** The two scored slabs lie \(D/2\) steps apart on a period of \(D\) steps. Each arc has \(D/2-1\) free steps, and two more steps carry the scores, so \(2(D/2-1)+2=D\). The score is differentiated inside the integral over the time links, as it must be. Physical length enters only once, in (15): a link of the reference has physical length \(1/d\), so the gap \(t/4\) between the bands is \(td/4\) links, and this is compared with the \(D\) links of the box.

### 2.9 Prediction, rates and order of limits

**CHECKED, HOLDS.**

- Prediction. In (19) both laws carry the same reference predictors, so the chain rule compares only the conditional law of each output. On the fine side this is the mean of \(k(y_e|z_e)\) given the history. In (20) each law uses its own posterior at the same numerical history, and the average runs over the fine history.
- Rates. The cost is \(n\,d^{-p}\) with \(n\le C_mL^3(1+\log t)\), so (X) needs \(3\alpha<p\). A loss paid on the whole cylinder would need \(4\alpha<p\). The size budget needs \(\kappa\rho<1+\alpha\). Equality is not enough in any of these.
- Order. For each \(j\) the reference is fixed first, then the fine limits are taken, and \(j\to\infty\) comes last. (16) concerns the reference alone, so it fits this order.

## 3. What is unconditional, what is conditional, what is unsupported

### 3.1 Unconditional

These hold for the finite periodic SU(2) Wilson transfer at every \(\beta\ge0\) and at the sizes stated, or for the finite model named. They are written proofs that I re-derived. The kernel contains none of them (section 6).

- (1), (2): slopes of the levels and the bill for omitted levels, \(D\ge8\) for (2).
- (3), (4): one signed three-period measurement bounds the quadratic speed.
- (5)–(9): finite periods remove all pairs of unequal levels at an additive integrated cost \(D^{-a}\), with no spacing assumption.
- (11), (12): enlargement of a side, and doubling of the box.
- (22)–(26): the cost of slabs with large total action, and an upper bound on the speed that still grows like the volume.
- The half-time count just after a doubling, on the short coupling interval of PLAN:604–613.
- The domination of the reference by a product of two laws, PLAN:485–491, for any two separate kernels on disjoint slabs.
- The examples of PLAN:258–274 and 651–667. They are models, not statements about Wilson.

### 3.2 Consequences of named inputs

| Statement | Input | State of the input |
|---|---|---|
| (13), (14): a cold box at every coupling, of size at most \(Ce^{\rho\beta}\) | R or (10), and a paid tail, at all large sizes | OPEN |
| (27), (28): the same from a density \(q\) of sizes | the same estimates on the credited strips, from the first credited step | OPEN |
| (15), (16): the reference is cold at \(td/4\) | (14), and \(\limsup\beta_j/\log d_j\le\kappa\) | (14) is OPEN; the slope is part of X (PLAN:104) |
| (17): the fine heat sum is bounded by the divergence and the reference | first inequality of (28), `plan-A-astra63.md:540–603` | checked as a deduction (`plan-A-astra63-check.md:90`). Its upstream estimates are recorded there as unexamined ((1126) at :169, the bound in the proof of (546) at :170, the ranges of §212 at :173) or unreplayed (schedule S at :171) |
| (18): \(\Pi(t)\to0\) | common limit lists, (3459), (1689) | taken from BUILD |
| one lower bound on the gap in every supported simple-vacuum character | Theorem 1731 (BUILD:55119–55155) with its hypotheses | the deduction is checked (`check-november-pressure-carbon.md:112–194`); the base is not replayed |
| (X1), (19), (20) | the last independent link noise, BUILD:8108–8114, 16214–16226 | taken from BUILD |
| X without a rate, PLAN:546–550 | matched data, one more common refinement, forward locality | taken from BUILD |

So (O) is a correct implication: R with a paid tail, X with an admissible \(\alpha\), strict slack and the base give a full gap in the supported phases of that one matched SU(2) limit.

### 3.3 Unsupported at present

- R for any finite \(K\) in any admissible \((u,\gamma,b)\). The same holds for (10) and for the strips (27).
- X for any \(\alpha>0\), and any \(p>0\) in (21).
- H for any \(B\), except on the short interval after an entry.
- A positive density of good sizes (PLAN:646 says so).
- An overlap in (O), so any bound on a physical gap.
- Any use of a nonabelian property. PLAN:114 and PLAN:620 say so.
- Any strict weakening. PLAN:108 and PLAN:702 say so.
- Every group other than SU(2).
- The values \(K\approx1/\kappa\) and \(p=4\). PLAN:97 and PLAN:104 call them guesses.

## 4. The strategic comparison

### 4.1 R against the older bills

| Older line | What it asks | Relation to R |
|---|---|---|
| Virial. (VIR_K) and Theorem TR, `gap-mid-max.md:118–134`. Band forms BAND, ABS and ABS-band, `gap-r11-thermal-solve-fable.md:108–146, 278–286`, with `gap-r11-thermal-solve-fable-check-astra62.md:29–43, 111–131`. Energy average (THERM-DI), `gap-thermdi-astra.md:154–171` | the *signed* first moment of the slopes, relative to the thermal energy, at real times along a characteristic, on one large cube, with \(K\) up to \(C\log L\) | R is quadratic, stops at \(x\le b\log D\), and is asked at the one time \(D\) on \((2D)^3\), only inside the window, with a constant \(K\). At the same box and coupling R with a paid tail is the **stronger** statement (section 9, U3). It is asked at fewer places. |
| Level. (LEV_K), `gap-mid-max.md:136–140`; (DEF_K), `:160–170` | every ordered level falls no faster than rate \(K\) | Neither implies the other with the same constant. One fast faint level breaks (LEV_K) and costs R little. Many levels at \(x\sim c\log D\) can break R although each moves at rate \(K\) (U5). |
| VIR-DOWN, `gap-vir-down-e1band-astra62.md:13–38`, `open-registry.md:1028` | a *lower* bound on the thermal slope | opposite direction |
| Angle and action. `opus56-angle-bound.md:20–63`, `opus56-angle-bound-check.md:159–178, 232–260` | the full half-period covariance on four shapes, with all levels and all changes of eigenvectors, below a constant in a window | On one box a covariance bound gives R with some \(K\) (U4). The converse fails for abstract matrices by the rotation of PLAN:258–266. The old constant is not calibrated against (O). |

The step "window, restart after a doubling, exponential size", which is (13)–(14), is on file twice. It is a remark with an open hypothesis at `gap-shrink-box-fable.md:148` (check `gap-shrink-box-check-astra.md:57`), and it is Theorem 4 at `opus56-angle-bound.md:55–59` (row 2573: HOLDS given its hypothesis). PLAN:109 cites the second range without saying that it contains this step. PLAN:108 does not cite line 148. What (13) uses is the signed inequality \(S_D'\le(K_e+o(1))\,w\,S_D\). This is, up to constants, the open hypothesis of line 148, written for \(S_D\) instead of the doubling defect \(\Phi\). R with a paid tail is a sufficient condition for it.

U3, U4 and U5 in the table are my own arguments from section 9, and nobody has checked them. The result below does not need them. It rests on the definitions and on the rotation of PLAN:258–266: slopes of opposite sign cancel in the signed bill and add up in R, one fast faint level breaks (LEV_K) and costs R little, and a rotation breaks the covariance bound and costs R nothing.

**Result.** R is not one of the older bills under a new name. The missing fact is of the same kind: a bound, uniform in the volume, on how fast the occupied Wilson levels move.

### 4.2 X against the older comparisons

| Older line | What it compares | Difference |
|---|---|---|
| (A1) of Theorem T, `gap-shrink-box-fable.md:155`, check `gap-shrink-box-check-astra.md:11–20`; (UNIV-K), rows 916, 917, 924, 925 | full log masses on two tori with one volume counterterm, for *every* first-passage predecessor, error \(\ell^4q^K\) | X compares one normalized law of two noisy lists on a chosen sequence. It pays per \(t^3\), and quadratically in a small displacement. |
| October anchor, rows 2313, 2320, 2323, 2324 | \(16\log W_l-\log W_{2l}\) at one coupling | no second cutoff |
| Outside thread, `sources182i.md:1–24`, `blocking143i.md:1–20` | adjacent periods at one cutoff; blocking to a weak scale | not a comparison of two cutoffs. PLAN uses it as information only (PLAN:112). |
| Row 2573's comparison, `opus56-angle-bound-check.md:262–284` | partition ratios and arc variances against a reference box | closest in idea. It is an unchecked addition. PLAN does not use it, and I do not. |

(O) is the same budget law as (A3) of Theorem T (`gap-shrink-box-fable.md:157`, guide at `:181`): the size may grow by a power that the accuracy can pay. The price changes from four powers to three, and from a linear to a squared discrepancy. PLAN:108 is right that closeness of two couplings gives nothing here, and that Theorem T is not weakened.

X alone gives no gap. A faithful reference can share a long-distance signal and pass X in a gapless example (PLAN:274). X would be empty if the reference were a product by construction, and PLAN:77 and PLAN:85 forbid that.

### 4.3 H against a direct trace seed

H asks for \(\log M(D/2)\le B\log D\) on boxes where the full-time sum \(S_D\) is already small, because the window says so. A seed asks for a small heat sum at a chosen physical size. H holds in the unmarked model of PLAN:667, which loses every cold box at \(\beta_c\). So H does not imply a seed. The older half-time condition in Proposition HI (`gap-r11-thermal-solve-fable.md:168–185`) is \(S(t/2)\le1\), which is far more than H.

### 4.4 Comparators

| | R | tail, H | X |
|---|---|---|---|
| Free Maxwell | no rank-one start, so the crossing argument is not entered (PLAN:276) | the same | can pass |
| Compact U(1) | if a Coulomb phase starts at a finite coupling, R and the paid tail cannot both hold below it, by (14) | may be the part that fails | can pass |
| Coexistence | fails: two levels cross with \(\lvert k_1-k_0\rvert\) of order \(DL^3\) | not needed | may fail if the transition moves with the cutoff (PLAN:114) |
| Many faint levels, hidden spectator | can hold with zero (PLAN:268–272, 665) | fails | a spectator that the readings miss breaks the recovery step, not X (PLAN:276) |

These rows agree with PLAN and with (14). They place the discrimination: a proof of R with its tail must use something that U(1) and coexistence models lack. No step of W does (PLAN:620).

### 4.5 No exhausted line is reopened

The registry's closed or ended lines are F (row 2498 plan), R and T (2514), M (2533), E and P (2569) and L (2579). Each has another exact target. None bounds the speed of Wilson levels in the coupling or compares two cutoffs.

**Name clash.** "Line R" in `test-registry.md` is line R of the row 2514 plan, which ended by K4. PLAN's R is a different inequality. The ledger should write R-2583, X-2583 and H-2583.

### 4.6 Strict weakening

PLAN claims none (PLAN:108, 702) and I can certify none. R alone and H alone are not shown to imply a gap, but the models that show this are not Wilson (PLAN:667 says so). R with a paid tail implies a cold box at every coupling, which is (NOCRIT) of row 708 (`gap-mid-max.md:205`) with a rate. So neither the pair nor any component earns progress under rule 13(d). A proof of one of them would be credited at its own scope.

### 4.7 The exhaustion report

W's report (PLAN:615–620, 700–706) HOLDS at its scope. It does not claim that a method is exhausted.

- (26) is an upper bound of volume size. It shows neither that R fails nor that (22) cannot be sharpened.
- The surviving case, a level closing like \((\beta_c-\beta)^2\), is an abstract family. PLAN does not claim that the Wilson law contains it.
- W has no estimate of the diagonal part behind (10) that is specific to Wilson, beyond (22)–(26), and no guide on Wilson data. The R body assigns both.

So no K3 should be recorded from W.


## 5. Gates, rules, charges and kill labels

### 5.1 The tests I apply, with their revisions

| Test | Text and revision | Applied to |
|---|---|---|
| T-05, rule 13(d), with T-13 | FINISH.md:70 (2026-12-02, reapplied in row 2363); FINISH.md:359 (2026-11-22) | progress credit for R, X, H and the pair |
| T-06, rules 13(c) and 13(g) | FINISH.md:70 (2026-12-02) | charges, K1–K4, repair |
| T-07, G1′, G2, G3 | `cmteq-owner-decisions-neon.md:65–69`; rows 2337 and 2340 as amended by row 2345; G3 wording of 2026-12-21 (after row 2525) | the three author bodies |
| T-10, rule 14(b) | FINISH.md:71 as amended by row 2491 (FINISH.md:2599) | this check, and any later adverse use |
| T-12, exact computation | GOAL.md:10–19 (2026-11-20) | kernel record and guides |
| Rules 12(e), (f), (g), (h) | FINISH.md:69 | guides and obstructions |
| Contract r8 | `cmtev-contract-r8.md`, SHA-256 beginning 4a527a76 | PLAN §1.1 |

PLAN:19–21 reads the Clay text and r8 correctly. I compared it with page 6 of the public Jaffe–Witten text, including footnote 1. PLAN:234 names the right rule sources. The registry's own wording of T-10 still asks for two checks. Row 2491 replaced that by one.

### 5.2 Gates

| | R | X | H |
|---|---|---|---|
| G1′ | PASS. All four comparators are named. The header names a measurement and a restriction. It does not say what in the SU(2) weight should give the bound. | PASS as an interface brief. It names the gap: a joint comparison between two resolutions. | PASS for the mechanical test. The header names only faint levels. The body asks about the other comparators. |
| G2 | PASS | PASS | PASS |
| G3 | PASS | PASS | PASS |

- **Force of the gates.** No rule 14(b) check of them is on file, so they can defer a run but not reject one (`next-plan-2514-astra63-check.md:205`).
- **G2.** None of the three is a blocked item ((3.7)/L_low, (BI)/(BI-chi), H4/cylinder tail). R alone is no restatement of a seed. In the local model of PLAN:651–665 R holds with \(K=0\) while no cold box exists at \(\beta_c\). X assumes neither decorrelation nor coldness. H is a polynomial count.
- **"Stronger than target in a comparator"** means a comparator where the gap holds and the inequality fails (`next-plan-2514-astra63-check.md:205`). For the SU(2) defining Wilson action I know of none. For SU(\(N\ge5\)) with the literal Wilson action there is published numerical evidence of a first-order bulk transition (`prior/gap-tests-lit.md:29–45`, GUIDE). There R with its tail would fail at the transition, although the continuum gap is expected. So the pass is for the SU(2) defining Wilson action, which is the scope of the R body.
- **G3.** Sizes grow, and the window is fixed by (12), not by a physical length.
- **Rule 13(a), (b), (c).** Each body names one inequality, asks for a falsifier first, and has a stopping rule.
- **Rule 12(e).** The in-run test replaces the separate guide row. Row 2554 accepted this for the row 2553 plan, and I accept it here.
- **One proof brief per wave.** Only R goes now.

### 5.3 Charges

W counts as round one on R, on the omitted cost (H) and on X (PLAN:238). That is right, and it is conservative, because W proves nothing toward X with a rate. **One ordinary round is left on each.**

The continuation of PLAN:237 belongs to the same round if nothing is returned for checking in between. I read it as one continuation after an open end. Interruptions by quota or machine do not count.

I searched FINISH.md, the registries and `library/` for earlier charges to the same inequalities and found none. The search is not a proof that there are none.

- **R.** The neighbouring slope attempts are rows 708, 710, 978, 1517, 1520, 1522, 1888, 1928 and 2572, with checks 709, 715, 1519, 1521, 1523, 1890, 1931 and 2573. They aim at (VIR_K), (VIR-log), (R11′), ABS-band, (VIR-band), (\*) or (ACT). None has a K1 or a K4 in the ledger, and trigger R11 is open (`open-registry.md:1018`). Charges are counted by exact target (row 2571), so they are not charges on R. The author must still be told about them.
- **X.** Rows 916, 917, 924, 925, 1332 and 1335 concern (UNIV-K) or (A1). They are not charges on X.
- **H.** Proposition HI (row 1522) is the nearest text. It is not a charge.

Whether a lemma proved at *every* coupling, such as (9) or (24), counts as "a proved lemma at a named coupling in the band" is an open question in the registry (line R of the row 2514 plan). It does not matter here, because PLAN:238 requires a new decision for more slots in any case.

### 5.4 Adverse uses and triggers

PLAN gives no slot to A1, A2, L, U, E, P, the unrestricted virial bound, a direct seed, large rank, decimation or a simulation (PLAN:108–111, 238). It calls these allocation judgments and rejects nothing. They need no registry entry. U keeps its one round (PLAN:25). The examples of PLAN §§5.1, 5.8 and 5.11 are used against inferences only. I found no adverse use that needs a rule 14(b) verdict.

The dispatch rests on the owner's standing go-ahead (row 2553). PLAN:242 lists the right triggers, including the free runs of row 2570.

This check makes no adverse use either.

### 5.5 What K1 to K4 would mean here

- **K1 on pointwise R.** At the stated \(u,\gamma,b\), for *every* \(K\) there are arbitrarily large sizes, with couplings in the window, where the SU(2) Wilson transfer has \(V_D(h)>Kw\sqrt{S_D}\). One size, one \(K\) or an abstract model is no K1.
- **K1 on the line R.** The same against the averaged form (10) and against the strips (27) at every density \(q>0\). A proof that the SU(2) Wilson theory loses all cold boxes at some finite coupling would refute R together with the paid tail.
- **K1 on X.** For *every* \(\alpha>0\) and *every* admissible reference, the scaled divergence fails to tend to zero. One reference, one calibration or one \(\alpha\) is no K1. A rate that is too small for a given \(K_e\) is a missing overlap, not a K1.
- **K1 on H.** For *every* \(B\) there are arbitrarily large sizes in the window with \(\log M(D/2)>B\log D\). To close the line, the two other payments of PLAN:69 must fail too.
- **K2.** A wrong step in a return, with the target open.
- **K3.** One named method, on a named class.
- **K4.** The second ordinary round on R, X or H ends without a proved lemma at a named coupling in the band, with W counted as the first. K4 is a test itself, so C has to confirm its use (rule 14(b)).

**None of these applies today.**


## 6. Kernel record

**CHECKED by my own replay.** Lean 4.36.0, `-j1 -M 4000`, 78 percent free memory, no other Lean process. `Window.lean`, `Crossing.lean` and `Local.lean` each exit 0. The 15 axiom lines are identical to PLAN:681–695. They contain only `propext`, `Classical.choice` and `Quot.sound`. There is no `sorryAx`, no `native_decide` and no axiom declaration. Copies and logs are in `check-2584/lean/`. The SHA-256 values begin e4c5b78c (Window), 18388ba8 (Crossing) and 4f62c2dc (Local).

| Theorem | What the kernel checked | Where PLAN uses it |
|---|---|---|
| `Window.rotating_pair` | three integer sums in \(z\) | the zero diagonal in PLAN:258–266 |
| `three_period_pair` | \((q-a)(q-b)w+aqw+bqw=q^2w+abw\) | the three terms of (3) |
| `change_of_center` | \(n(v-2zm+nz^2)=nv-m^2+(m-nz)^2\) | centering, PLAN:334–344 |
| `dephase_factor` | \(\lvert a-b\rvert^2\le q^2\) for naturals \(a,b\le q\) | the factor in (6) lies in \([0,1]\) |
| `half_tail` | \(3D\le4(D-2)\) for \(D\ge8\) | (2) |
| `log_tail` | \(4(B+8)<b\) gives \(4B+33\le b\) and \(2(B+4)<b\) | the rule for \(b\) |
| `three_axes` | three factors 4 give 64 | (12) |
| `dyadic` | \(v_{k+1}\le v_k^2\) gives \(v_j\le v_0^{2^j}\), for naturals | (16) |
| `surface_power` | \(3A<4B\) and \(G<A+B\) give \(3G<7B\) | the factor \(1+4/3\) in PLAN:97 |
| `Crossing.entry_marks` | the induction on a finite prefix, from its hypotheses `later` and `strip` | PLAN:637 |
| `joint_count` | counts of two sets and of their intersection | PLAN:646 |
| `cost` | one integer inequality from two hypotheses | PLAN:639 |
| `Local.line_count` | \(2^{L^3}(2^{3L^2}a^{L^3})^D=2^{L^3+3L^2D}a^{L^3D}\) | PLAN:655–660 |
| `half_time` | \((na^m)^2=n\,(na^{2m})\) | PLAN:665 |
| `trace_block` | the trace recursion of a constant block | PLAN:655–660 |

`entry_marks` takes the analytic step as the hypothesis `strip`. That step is (13) with a strict margin, so it depends on R. PLAN:674 states these scopes correctly. The kernel has no analytic, probabilistic or limiting statement and nothing about Yang–Mills.


## 7. Guides

These runs are guides in the sense of T-12. No statement above rests on them. Scripts and logs are in `check-2584/guide/`. They were not preregistered as a test of R, so they do not replace the guide that the R body asks for.

| Run | What I tested | Outcome |
|---|---|---|
| `guide1b` | (4) and the three-period form (3) on 4,775 random positive matrix families, exact derivatives | 0 violations of (4), 0 mismatches of (3), largest ratio 0.9999998 |
| `guide1` | the damping of (6)–(9) at an avoided crossing of width \(\epsilon\) from \(10^{-1}\) to \(3\cdot10^{-4}\) | The integrated excess stays bounded as \(\epsilon\to0\) and falls with \(n\), as (9) says. At \(\epsilon=10^{-3}\) it is 0.0070 for \(n=0\) and 0.00008 for \(n=10^6\). |
| `guide2` | (11) on the two-dimensional Ising model, and the domination before (17) | 504 and 300 tests, 0 violations, largest ratios 0.667 and 1.0 |
| `guide3` | the ratio \(\kappa V_D/(w\sqrt{S_D})\) for one free massive particle on \((2D)^3\) with \(d\log m/d\beta=-1/\kappa\) | 1.42 at \(mD=3\), 1.040 at \(w\approx133\), 1.022 at \(w\approx292\). It approaches 1 slowly from above. |

**One artefact, reported in full.** The first run of `guide1` flagged 377 failures in 400 draws: 255 on the identity (3) and 122 on (4). They came from my code. It did not normalise the matrices, so some powers overflowed. It computed \(1-p_0\) by subtraction, which loses all digits when \(S_D<10^{-14}\), and 355 of the 400 draws are that cold. It also used finite differences. `guide1e` replays the same 400 draws in normalised form with exact derivatives. It finds 0 failures of (3), 0 of (4) and no non-finite value. The largest ratio in (4) is 0.9999999. In two of my logs I shortened the script path in Python's warnings to the file name.

`guide3` says that, if ordinary scaling holds, the best \(K\) at a cold window is a few percent above \(1/\kappa\approx2.69\). It says nothing about whether R is true.


## 8. Release

### 8.1 Which jobs can run

| Job | Decision | Condition |
|---|---|---|
| R | **CLEARED now, body unchanged** (`briefs/R.txt`, SHA-256 beginning 14c2fb7d) | footer 8.2 |
| C on R | runs when R returns, body unchanged | not the author's model |
| X | **CLEARED, body unchanged** (`briefs/X.txt`, 90ebdb3d), after C on R, also if R stays open | footer 8.3. If C confirms a K1 on R, return for a decision first (PLAN:242) |
| C on X | runs when X returns | not the author's model |
| Resume | only to continue R or X under PLAN:237 | same round, same output |
| H | **HELD** | PLAN:240: after C on X, if the checked ranges overlap strictly in (O) and only the tail is missing. The other branch of PLAN:240, H before X, stays open (8.5) |
| Repair | not released; nothing is eligible (8.6) | |
| N | not released now (8.5) | |
| W | done; not to be sent again | |

One author job runs at a time. No claim has to be removed before R or X runs.

### 8.2 Footer for R

~~~text
Scope admitted by check 0 of row 2583, for R.
1. Target: (R) at PLAN:59-63, for the periodic SU(2) defining Wilson transfer, one admissible choice of
   u, gamma, b, and one finite K for all large sizes D = D_0 2^k. The averaged form (10) and the strips (27),
   with the coverage of PLAN:635, are admitted too.
2. This is the second and last ordinary round on R. W was the first. One continuation under PLAN:237 is allowed.
3. You may use (1)-(9), (11), (12) and (22)-(26), and (13)-(16) and (28) as implications from their inputs, at
   the scopes in section 2 of check 0. (10) and (27) are inputs, not results. Not premises: section 9 of
   check 0, the additions in the row 2573 check, section 12 of the row 2582 check.
4. Before you calculate, write down the estimate you test, the criterion, and which way the test can decide
   (rule 12(h)). With PLAN's C_* the window has S_D < e^-136. With the checked constant 5041 of Theorem S
   (gap-crux-restate.md:192-203) you may take u = 18, gamma = 3/2. A run on a warmer box tests a different
   statement.
5. Checked, must avoid: K2-TWIN (gap-middle-solve-fable.md:118-120, 134-139; its check
   gap-middle-solve-fable-check-astra62.md:30-52). For the TWIN weights the transport bound (VIR_K) fails for
   every fixed budget once the range of couplings reaches their transition. So a proof of (VIR_K) over such a
   range that uses only properties those weights share is wrong.
6. Earlier attempts on neighbouring slope bounds, for information: rows 708, 710, 978, 1517, 1520, 1522, 1888,
   1928, 2572. The three failed ways at gap-mid-max.md:160-176 are unchecked; you may challenge them.
7. Name the property of the SU(2) Wilson weight that enters your estimate. Name the line that fails at a
   finite-coupling Coulomb transition and the line that fails at coexistence.
8. A return that only restates (VIR_K), ABS-band, (ACT) or (NOCRIT) pays nothing.
9. Report every bound K(D) that you can prove, also one that grows with D.
10. Unchecked, you may challenge them: U1, U2, U5, U6 and U8 in section 9 of check 0. U8 carries item 5 over
    to R with its tail.
11. Keep obstruction work to about a fifth of the run (rule 12(f)).
~~~

### 8.3 Footer for X

~~~text
Scope admitted by check 0 of row 2583, for X.
1. Target: (X) at PLAN:79-87, on the data of PLAN:75-77. (X1), (19), (20), the consequence of (21) at PLAN:557
   and the gauge reduction of PLAN:559 are admitted as implications at the scopes in section 2 of check 0.
   (21) itself is unpaid. The comparison without a rate (PLAN:546-550) is admitted and does not pay X.
2. This is the second and last ordinary round on X. W was the first. One continuation under PLAN:237 is allowed.
3. Fix the reference, its calibration and its reading rule before the fine limits. Each band reads its own slab
   with its own noise. Prove limsup beta_j/log d_j <= kappa for your choice.
4. Use one construction, one family of histories and one witness throughout. No replay of the base.
5. Your test must see a common hidden sign (PLAN:561) and the earlier outputs in the history of (19).
6. State the power p per observed bond, the spacing of your references and the resulting alpha.
7. A rate slower than every power of d pays nothing in (O). Say so if that is where you stop.
8. Do not assume R or H. Rows 2313, 2320, 2323, 2324 and the outside thread are not premises.
9. Unchecked, you may challenge them: U1 and U7 in section 9 of check 0.
10. Keep obstruction work to about a fifth of the run (rule 12(f)).
~~~

### 8.4 Corrections to carry in the ledger

None of these blocks R or X. PLAN's text can stay as it is.

1. PLAN:35, "group by group". For some other groups the literal Wilson path from \(\beta=0\) is expected to meet a bulk transition (section 5.2). Such a group needs another action path, or a proved start beyond the transition.
2. PLAN:108. Add `gap-shrink-box-fable.md:148` and its check at `gap-shrink-box-check-astra.md:57`. They hold the step (13)–(14) in other variables.
3. PLAN:109. Add that `opus56-angle-bound.md:55–59` holds the same restart step. Add the band forms of row 1522 and their check (section 4.1).
4. PLAN:193 and PLAN:240. The branch "H before X in the no-rate case" is a correct implication. U1 argues that its hypothesis cannot occur. U1 has no verdict, so the branch stays open (rule 12(g)). See 8.5 for the order.
5. PLAN:189, the header of H. G1′ asks the brief to say which step fails on each of the four comparators. H's header does so only for faint levels. If H is ever released, its footer should add this, or say that H does not discriminate.
6. Names. Use R-2583, X-2583 and H-2583 (section 4.5).

### 8.5 N

R and X do not need N. **U1 is the only addition that could change a decision.** It matters only if C on R accepts a speed with \(\kappa K\log2/\log\gamma<1\). Then I recommend N on U1, by gpt-6.3-astra, before H, because its verdict decides whether H can succeed there. Otherwise leave all additions unused.

### 8.6 Repair

No repair is eligible, so there is no changed liability to name. No author return has failed. W ended with open estimates, and PLAN:241 excludes a repair for bare openness.


## 9. My own arguments, unchecked

Nobody has checked this section. The clearances in section 8 do not depend on it. Sections 0, 2, 4.1 and 8 refer to it, each time as unchecked.

**U1. The no-rate case cannot occur if the base holds.** *Claim.* On the data of PLAN:75, if R, (10) or (27) holds with a paid tail, then \(\kappa K_e\log2/\log\gamma\ge1\), and in (28) the left side is at least \(q\).

*Proof.* Suppose the rate is smaller. Then (14) or its sparse form holds with \(\kappa\rho<1\). Fix a tuning period, a time \(t\) and a side \(L\ge2t\), above the minimum periods of the base. Let \(d_N\to\infty\) be the fine inverse meshes, with \(\beta_N\le(\kappa+o(1))\log d_N\) (BUILD:939). There are ladder sizes \(D_N\le Cd_N^{\kappa\rho+o(1)}\) with \(S_{D_N}\le e^{-u}\) at \(\beta_N\), so \(D_N/(td_N)\to0\). Double until \(D'\in(td_N/2,td_N]\). The number of doublings tends to infinity, so \(S_{D'}\to0\) by (12). By (11) on three axes and monotonicity in time,
\[
 \log M_N(t;L^3)\le(Ld_N/D')^3S_{D'}\le(2L/t)^3S_{D'}\to0 .
\]
So on this section every excited energy tends to infinity with \(N\). Now take the reading of two marks, (2022) at BUILD:31587–31592. It is a sum over pairs of levels, one on each arc. The marked layer has a uniformly bounded norm by (1941), BUILD:30275–30279. So the terms with an excited level on an arc of length \(a\) or \(b\) add up to at most \(C(M_N(a)-1)+C(M_N(b)-1)\to0\). In the limit the reading does not depend on the separation, on any rectangle with a cubic section, and so also in the limits \(S_{\rm r}\). A two-point function that is constant in the separation has no spectral weight at positive energy. But BUILD Theorem 953 (31549–31566) gives almost every resulting theory a nonempty positive spectrum, by the short-distance growth (1965) of the centred trace (30647–30652). This is a contradiction. \(\square\)

In words: a cold box smaller than every fixed physical size would leave no state of finite energy.

*Consequences.* (i) Every success through (O) needs a true power \(\alpha>\kappa K_e\log2/\log\gamma-1\ge0\) in X. (ii) The remarks without a rate at PLAN:99, 193, 240, 465 (\(\kappa\rho<1\)), 550 and 644 are correct implications, but their hypothesis cannot hold. The other remark at PLAN:465, \(D=O(d)\) along the references, is not affected. It is a direct cold box at a physical size. (iii) If R held on the retained range with \(\kappa K\log2/\log\gamma<1\), the tail would cost at least \(\log\gamma/(\kappa\log2)-K\), and H with \(b>4(B+8)\) would be false. (iv) A return that claims a paid total rate below \(\log\gamma/(\kappa\log2)\) contains an error or contradicts the base. U1 is no objection to R or to X.

**U2. On a bounded range of couplings the pair is an old statement.** *Claim.* Fix \(B_0<\infty\). On \([0,B_0]\) the following are equivalent: (a) R and the paid tail hold at all large ladder sizes, for some \(K\); (b) every coupling has a ladder box with \(S_D\le e^{-u}\).

*Proof.* (a) gives (b) by (14). Assume (b). \(S_D\) is continuous in \(\beta\) and \(C_*e^{-u}<1\). So near each coupling its box has \(C_*S_D\le q_1<1\) with one \(q_1\). By (12) all later ladder boxes there have \(S<e^{-\gamma u}\) from a common index on. Finitely many such neighbourhoods cover \([0,B_0]\). So the window is empty on \([0,B_0]\) for all large sizes, and (a) holds vacuously. \(\square\)

So on bounded ranges the pair restates (NOCRIT) of row 708, up to the change of shape that (11) and (12) allow. What it adds is one \(K\) for all large \(\beta\), that is, the exponential size. Row 2573 found the same for (ACT). Conversely, exponential sizes do not give R back in the abstract class: for two levels with \(m(\beta)=e^{-\beta}(2+\sin e^{3\beta})\) there are cold boxes of size \(Ce^{\beta}\), but \(\lvert m'/m\rvert\) is unbounded in the windows.

**U3. R with a paid tail gives the virial bound on the same box.** Each excited level has \(e^{-x_i}\le S_D\), so \(x_i\ge w\). Hence \(S_D'\le(K_e+o(1))wS_D\le(K_e+o(1))\sum_{i>0}x_ie^{-x_i}\). This is (VIR_K) at \(t=D\) on \((2D)^3\) with \(K=K_e+o(1)\).

**U4. A covariance bound gives R with some \(K\).** Let \(C_D(D/2)\) be the covariance of two slab scores half a period apart. Its diagonal part gives \(D^2C_D(D/2)\ge\sum_ip_i(k_i-\bar k)^2\ge p_0\sum_{i>0}p_i(k_i-k_0)^2=V_D(\infty)^2/(1+S_D)^2\). In a fixed window \(w\sqrt{S_D}\) is bounded below, so a constant bound on \(D^2C_D(D/2)\) gives R for \(h=\infty\) with some, very large, \(K\).

**U5. R also says where the occupied levels sit.** If every retained level moved by a pure dilation, \(k_i-k_0=K_0x_i\), then R would read \(\sum_{0<x_i\le h}x_i^2e^{-x_i}\le(K/K_0)^2w^2S_D\). Take \(n\approx D^c\) equal levels, \(0<c<b\), at \(x=w+\log n\). Each moves at rate \(K_0\), and H holds for every \(B>c/2\). But \(V_D/(w\sqrt{S_D})=K_0(1+\log n/w)\to\infty\). The loss is real, because here \(-(\log w)'\) has the same value and a crossing takes only an interval of order \(1/\log D\). So a proof of R must bound the number of occupied levels as well as their speed.

**U6. A slower bound still gives cold boxes.** Suppose the right side of (13) is at most \(K_k\) on the windows of size \(D_02^k\), with \(\sum_k1/K_k=\infty\). Then the argument of PLAN:452–458 gives a cold box at every coupling, because infinitely many crossings would use up an infinite length of coupling. The exponential size is lost, so (O) gets nothing. A return with \(K(D)=O(\log D)\) is therefore still worth reporting. This is the pattern of Theorem 4 at `opus56-angle-bound.md:55–59`.

**U7. Sparse references cost a factor, not the argument.** PLAN:557 asks for \(\log d_{i+1}/\log d_i\to1\). If the ratio is only bounded by \(R_0\), take the largest usable \(d_{i_0}\le t^{1/\alpha}\). Then \(d_{i_0}\ge t^{1/(\alpha R_0)}\), and the scaled cost tends to zero when \(3\alpha R_0<p\).

**U8. The pair fails for the TWIN weights.** For the weight \(\exp(J\phi_q)\), \(q\ge10^{280}\), Corollary V′ (`gap-middle-fable.md:74`, checked in row 1917) gives a coupling \(J_t\) with \(S(a;(2a)^3)\ge1/5041\) for every \(a\ge3\). If R with a paid tail held for this family, (14) would give a box with \(S_D\le e^{-u}<1/5041\) at \(J_t\). So a proof of the pair for Wilson must use a property that these weights lack.


## 10. Limits of this check

- I did not replay the November construction. I read Theorem 1731, (1126), the bound in the proof of (546), (1689), (1941), (1965), (2022) and Theorem 953 at the cited lines, and I rely on them as named inputs. I did not re-derive them.
- I re-read the proof of (28) in plan-A. I did not check its upstream estimates.
- I went through all of PLAN §5 three times by hand. All passes are mine, so they are not independent of each other.
- The kernel covers only the finite statements of section 6.
- The guides use small random families, small Ising boxes and one free particle.
- The search for earlier charges was by words and could miss a row.
- The numerical evidence on bulk transitions is taken from the lane's reading notes. I did not open those papers.
- Of the public pages that PLAN cites I read page 6 of the Clay text and the arXiv record 1510.04675, not the body of that paper. I deleted my copies. In the outside thread I read only the lines that PLAN cites.
- For the doubling step I also read `gap-crux-restate.md:170–219`. Its Lemmas K, X and E′ give (11) by the same argument, so they are not an independent route.
- I made no novelty assessment. I wrote nothing outside this folder and posted nothing.

RESULT: PLAN passes check 0. I found no erroneous line. Proved in PLAN and re-derived here by hand: (1)-(9), (11), (12) and (22)-(26) for the finite SU(2) Wilson transfer, and (13)-(20), (28), (X1) and (O) as implications from named inputs, among them the unproved R, X and H. The 15 finite Lean theorems replay with identical axiom lines. Nothing in PLAN failed. R, X, H and the gap stay OPEN, with no K-label, no eligible repair, no progress credit and no endpoint change. The first unproved step is R, a volume-uniform bound on the speed of the ordinary occupied Wilson levels; X with a positive power is unproved as well. R is cleared to run now with its text unchanged, X after the check of R, and H, Repair and N are held.
