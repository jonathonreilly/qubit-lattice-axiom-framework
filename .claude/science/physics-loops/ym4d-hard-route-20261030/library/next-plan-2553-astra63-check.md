# Check 0 of PLAN 2553.1 (row 2554)

Checker: Claude Opus 5.6, maximum effort, fresh session, not the author. Author of the plan: gpt-6.3-astra.

Object: LANE/library/next-plan-2553-astra63.md, revision 2553.1, 565 lines, SHA-256 8fd7a24a016d4dc13b9e97acf774d0d80a3301b200d0269757dfef72aca5432d, with its folder LANE/ym4d-plan-2553/.

Notation: PLAN:n is line n of that file. LANE, N and Y are used as in PLAN. Bare file names are in LANE/library/. The symbol * is PLAN's order of limits, mesh first and then period.

Labels: PROVED (a complete written proof), CHECKED (with the checker's name), ARGUED, GUESSED, CITED. Verdicts: HOLD means that I re-derived the statement at the scope given and found no failing step, so it is CHECKED by Claude Opus 5.6. For rows about imports or about PLAN's own wording it means that I compared the text with its source. FAIL means a wrong statement or step. OPEN means that no proof is offered.

## 1. Verdict

- **No claim of PLAN 2553.1 fails.** The finite probability statements (3)–(11) and (23)–(24) hold on the periodic Wilson law. (12)–(21), the step about characters and the full physical gap hold as implications from the premises listed in section 5. The comparison laws hold in their own class, outside Wilson.
- **OPEN:** (A), (B), the local sum and maximum of §5.8, and (T). PLAN says the same.
- **One reason needs correcting, with no effect on any statement:** the orientation of the copied cell at PLAN:350 (end of section 3).
- **Dispatch: no blocker on checked evidence.** Text A can go out unchanged now, and Ac unchanged after A. B, Bc, R and Rc stay back under PLAN's own return rule.
- **No eligible repair, no mass gap, no endpoint change.** The yardstick (FINISH.md:73) stays as it is.
- **One decision for the lead.** Section 11 contains an argument of mine, checked by nobody, that a comparison law with a uniform transfer gap can violate (A) and (B) taken together (U1). If it survives its own check, the last clause of gate G2, "stronger than target in a comparator" (cmteq-owner-decisions-neon.md:67), would read onto A and B. The argument says nothing about Wilson, and it has no force before it is checked (rule 14(b); PLAN:210). Rule 12(g) keeps A running in the meantime. I suggest sending A now and giving the argument its own targeted check at the same time, so that the answer is there before B is considered.

## 2. What was read and what was run

- PLAN in full, the eight run texts in LANE/ym4d-plan-2553/briefs/, and the author's excerpts in jw/ and refs/ (as data).
- Every line that PLAN §§1–3 cites in LANE and in the outside thread. Each says what PLAN says it says. Also FINISH.md rules 12–14 and rows 2326, 2328, 2329, 2337, 2340, 2491, 2545, 2546 and 2553, contract revision 8, the gate decisions, and test-registry.md.
- The statements of the November release cited at PLAN:26 and in §§5.5–5.7. They are used as hypotheses. I did not read or replay any construction proof.
- The statements and check verdicts of the three imported results at the cited lines.
- Two web searches with generic mathematical terms, one for a named source and one for section 11. The record [arXiv:1602.01210](https://arxiv.org/abs/1602.01210) has the title and authors that PLAN gives. I did not open the paper; (5) is proved afresh and does not depend on it. The Clay page and the bisection page were read only in the author's excerpts.
- Exact finite tests, floating-point guides and two small Lean files (section 10). None of them is a proof step.

## 3. Load-bearing assertions

There is no FAIL, so no failure type is assigned. "First unpaid step" names what a user of the row still has to supply.

| # | Assertion | PLAN | Verdict | Reason | First unpaid step |
|---|---|---|---|---|---|
| 1 | Shell split and (3) | 230–239 | HOLD | Maximum-norm distance changes by at most one along a link and inside a plaquette. So no plaquette joins the strict inside to the strict outside, and given the surface links the two integrations factor. The outside records are nested, so (3) is Pythagoras. | none |
| 2 | Propagation through a colour, degree, number of colours, spacing b | 67–79, 241 | HOLD | P_B h lives on its old support outside B and on the outer links of plaquettes meeting B. Boxes of one colour share no plaquette, so they commute and none of them meets the links that another one adds. One colour moves the support by at most 201ℓ, all d+1 colours by 201(d+1)ℓ, and the choice of b leaves more than 201ℓ spare. Starts of two conflicting boxes differ by at most w cells per coordinate, so d = 131⁴ = 294,499,921 is enough. | none |
| 3 | (4) | 243–248 | HOLD | Every box that acts misses X(j+1), so the product of the active projections and its adjoint both fix f_{j+1}. This is true for this input only, as PLAN:248 says. | none |
| 4 | (5), one sweep | 250–259 | HOLD | The residual of a box is zero after its own step, does not grow at a later commuting step, and grows by at most e_k at a later neighbour. Cauchy–Schwarz costs d and the count costs d again. Noncommuting projections enter only through this count. No factor for the number of boxes, the area, the mesh or the coupling appears. | none |
| 5 | (6), (7), zero variance | 263–278 | HOLD | U and V are projections of z. Own proof of (7) without square roots in section 4. If v = 0, both child costs vanish. Always c ≤ v, so r ≤ 1. | none |
| 6 | (8): average over origins, signs, both seams | 67–73, 280–285 | HOLD | Adding a child's offset permutes the m⁴ origins, so each child costs v_{s+1} on average. No shift invariance of the law is used. On the first split of a circle each seam overlaps in exactly ⌈√m⌉ cells. Later guards have at least 2⌈√n⌉ cells. A negative average agreement costs nothing. | none |
| 7 | Γ and (2), D_0 = Γd² | 111–113, 287–299 | HOLD | The start is ‖h_j‖²/m⁴ because the full torus has an empty exterior and h_j is centred. The end is m⁻⁴ΣV_B(h_j)/w⁴. The number of boxes cancels. A torus with m ≤ 64, where nothing is split, does not occur, because the period must surround the surfaces. | none for the implication; (A) and (B) to use it |
| 8 | (9), (10), levels above the support | 304–325 | HOLD | If a child misses the support, U·V equals V_D−V_A−V_B and is nonnegative. Otherwise the error is at most 2H (PLAN uses 4H). The exceptional origins number at most (2l−n+2R)∏(t_i+R). The sum telescopes from W_0 = H. One may take K = 1879. The unweighted form needs W_s ≥ δH, as stated. | none for the weighted form; the lower bound on W_s for the other |
| 9 | Margin on the same levels | 327 | HOLD | From 2c ≤ S one gets 1−r ≥ v_{s+1}/v_s, and W_s ≤ 2⁴H. | the lower bounds on W_s, W_{s+1} |
| 10 | (11) and the limit of its use | 329–335 | HOLD | P_I h_j = f_k since all active integrations lie inside I. A side of at least 2R_k leaves half the offsets on each axis. PLAN:335 correctly leaves OPEN the radii with nearly persistent prediction and all levels below the support scale. | a bound on the frequency of those radii |
| 11 | Premise L from the release, (12)–(13) | 54–59, 338–358 | HOLD, conditional | On the cited release statements, with the corrected reason for PLAN:350 below. The Gram form at centres 1/2+3n/2 and 1/2+5n/2 has entries K(3n), K(4n), K(5n). | the cited release statements |
| 12 | (14): bounded approximants, common support, countable sum before the sign | 60–65, 360–369 | HOLD | The weights are fixed first and Σd_iM_i is finite, so finite truncations converge in norm and (3)–(11) pass to the vector. A component is zero before its own tail, which changes no fixed component's limit. The sum over i is inside every inner product before the positive part. | none |
| 13 | (15), (16): rate common to all components | 371–387 | HOLD | Strict slack in three nested lower limits gives θ′N/2 good radii. The rate is γ = κθ′/(16b). The index i enters only the prefactor L_i = d_i⁻²M²e^{κθ′/4}. | (A) and (B) |
| 14 | Reflected adjoint, parities, (17), (18) | 57–59, 389–409 | HOLD | The pairing is with the conjugate reflected vector. At an even separation an integer plane gives a Gram form. Log-convexity is used between u_a and P−u_a. For fixed k the far end has weight (k−1)u_a/(P−2u_a), which tends to zero. Taking k to infinity before the accuracy to zero removes L_i. | L, and the bound at the reversed end from separated raw pairs |
| 15 | No loss at a character of measure zero | 411–418 | HOLD, conditional | An exceptional character would give an open set of characters with a larger ratio. Log-convexity keeps that ratio at all later times, and full support then contradicts (18). This needs time translation covariance in every character (Y/VacuumReconstruction:92–96, 139–142), not only in the selected one (Y/CorrelationHierarchy:137–138). | the cited phase premises |
| 16 | m_W ≥ γ and m_phys ≥ γ/2 | 115, 420 | HOLD, conditional | The displacement tends to zero at fixed j. Weight below γ would then violate the inequality for large j. No uniform gap on the finite tori is claimed, and none follows. | the detector premises, including nontriviality |
| 17 | Imported detector | 32–37 | HOLD at imported scope | R: plan-2514-R-astra63.md:43–68, CHECKED by Claude Fable 5.2 (check:437). D: plan-2524-D-astra63.md:226–249, CHECKED by Claude Opus 5.5 (check:249–264, 458). H: plan-2533-H-astra63.md:327–363, CHECKED by Claude Opus 5.5 (check:635). PLAN uses them inside those scopes. I did not repeat those checks. | their own premises |
| 18 | (19)–(21), local version | 423–447 | HOLD, conditional | On local success. 2R_* ≤ n_* < 4R_*. The same q_{3N} is subtracted throughout. The windows overlap because 2(n+1) ≤ 3n. | the local sum and maximum |
| 19 | (T) is enough for the local version | 449–453 | HOLD | The raw reading has a true limit and all other factors have finite upper limits, so a lower limit on the last factor is legitimate at each of the nested limits. | (T) |
| 20 | Gaussian control | 226–228 | HOLD, outside Wilson | tanh is 1-Lipschitz, and conditional centring gives agreement zero for independent private parts. | none |
| 21 | One severe level; accumulation without a severe level | 458–489 | HOLD, outside Wilson | (22) re-derived in both directions. With it, v_{s+1}/v_s is bounded below while the last cost is O(1/m), so the sum must diverge. | none |
| 22 | Both distinctions with positive densities | 494–526 | HOLD, outside Wilson | The coefficient sum is at most one. The end-to-end correlation is (ρ(x)+ρ(P−x))/(1+ρ(P)). The density-ratio error (U/L)²−1 is summable over levels because the guard grows like √n. | none |
| 23 | (23), (24) | 531–552 | HOLD | A representation only. Two independent pairs give the factor 1/2, and exchanging the right variables gives the second 1/2. | none; it pays nothing |
| 24 | **(A)** | 99–103 | **OPEN** | No Wilson bound on the sum is offered. | **first unpaid step of the plan** |
| 25 | (B) | 104–109 | OPEN | No Wilson bound on the maximum is offered. | (A), then the margin on its radii |
| 26 | Local sum and maximum, (T) | 455 | OPEN | As stated by PLAN. | each of them |
| 27 | No strict weakening, no progress and no endpoint change claimed | 16, 115, 211, 455, 561 | HOLD | The text claims sufficiency only. | none |
| 28 | Lean | 563 | HOLD | PLAN claims no Lean result and the packet contains none. My own receipts are in section 10. | none |

**Correction at PLAN:350.** PLAN puts the error D at the origin and its copy at cell +p in time, and says that the moment equals K_D(ph) by translation. The copy at +p is the reflected and conjugated D moved forward by ph (N/YM/Cells/Tiling:58–70, 222–224). The moment is therefore E[D·τ_{ph}Θ₀D] = K_{Θ₀D}(ph) = K_D(−ph). For a D that is not symmetric in time this differs from K_D(ph). PLAN:397 itself does not assume that the two agree. Use cell −p instead. Its index is also odd, because the number of cells is even (Tiling:23), and translation then gives exactly K_D(ph). The product bound holds for any cell, so |K_D(3h)| and |K_D(5h)| are at most e², and (13) and L stand. This is a slip in a reason. No obligation changes and no repair run is needed.

## 4. My derivations where they differ from PLAN's

All PROVED here by hand, at the scope of the matching row.

**(7) without square roots.** Let v > 0, let u be the mean child sum divided by v, and r = c₊/v. By (6), 2−u = S/v, and S² ≤ v(S+2c) becomes (1−u)(2−u) ≤ 2r. The left side decreases in u for u ≤ 1. If u < (1−r)², it would exceed its value at (1−r)², which is 2r + r²(1−r)(3−r) ≥ 2r. That is a contradiction, so u ≥ (1−r)². The integer form is checked by the Lean kernel (`split_margin`).

**(5).** The ordering idea is the same as PLAN's, so this is not a second method. Let ρ_i(k) be the norm of (1−P_i)x_k for k ≥ i. Then ρ_i(i) = 0. If P_k commutes with P_i, ρ_i(k) ≤ ρ_i(k−1). Otherwise ρ_i(k) ≤ ρ_i(k−1) + e_k. So the final residual of box i is at most the sum of e_k over its later neighbours, and (5) follows by Cauchy–Schwarz and by counting each k at most d times. The second data path is exact rational arithmetic on small laws (section 10).

**(10) at one origin.** Both U·V and V_D−V_A−V_B lie between −V_D and V_D, so they differ by at most 2H. When a child misses the support they are equal.

**From density to rate.** At a good radius q_{j+1} ≤ q_j/(1+1/D_*). With θ′N/2 good radii, q_{2N} ≤ M²e^{−κθ′N/2}. The pairing carries √q_{2N}, and N ≥ t/(4b)−1. This gives the rate κθ′/(16b).

**Why the prefactor disappears, and why (T) needs only a lower limit.** Fix i and 1 < j < k. On each torus of the tail, with w = (j−1)/(k−1),
√K_X(ju_a) ≤ √K_{X−F}(ju_a) + √( K_F(u_a)^{1−w} K_F(ku_a)^{w} ), and K_F(ku_a) ≤ d_i⁻²M√q_{2N}.
The left side has a limit. The first term and the first factor have finite upper limits. So the lower limit of the right side can be taken along the last factor alone, first at fixed period and then in the period. The prefactor enters to the power w, which tends to zero as k grows. Only then does the accuracy go to zero.

**(24).** Given the exterior both forecasts are centred, so (23) is a covariance. Two independent pairs give (2Z²)⁻¹∫(u−u′)(v−v′)K(l,r)K(l′,r′). Exchanging r and r′ changes the sign of v−v′ and turns the kernel product into K(l,r′)K(l′,r). The average of the two forms is (24), with 1/(4Z²).

## 5. Premises assumed and consequences proved

**Assumed (CITED, not verified here).**
1. One published construction witness with the matched run, limits at separated points, reflection and seam positivity, approximation of the fixed stress tokens by bounded interior readings (`inTime`, `Origin`), and time translation covariance in every character.
2. For the detector: nontriviality, normalization, a vacuum cyclic for all words, implementation of rotations on all words, locality and boosts.
3. The SU(2) family only. The finite probability part uses only finite range and positivity. Nothing dynamical is carried to other groups.

**Proved by hand in PLAN and checked here.**
1. For every positive finite-range law with this geometry, at finite cutoff: (3)–(11), and for Wilson (23)–(24).
2. L follows from item 1 of the premises.
3. (A), (B), L and all premises together imply m_phys ≥ γ/2 > 0 for the selected vacuum. The local success of §5.8 with (T) does the same with another constant.
4. The comparison laws of §§5.1, 5.9 and 5.10 separate the two jobs in their own class.

**Not proved by anyone here:** (A), (B), the local sum and maximum, (T).

## 6. The comparison laws, and what the guides add

The proofs in §§5.9–5.10 stand by themselves. The guides below are floating-point runs without the sweep, with criteria fixed before the runs.

- Intensity 1/P (accumulation): the sum over the time splits is 0.91, 1.26, 1.66, 2.12, 2.57, 3.02 for m = 128, 256, …, 4096. The largest agreement stays below 0.75. This is the claimed failure of A with a margin.
- Intensities 1/P² and 0.05 (severe level): seen through shells at 10, 20 and 40, the sum stays near 0.82, 0.98 and 1.01 for m = 512 to 2048. The largest agreement rises to 0.808, 0.965 and 0.9993. This is the claimed success of A with failure of B.
- One system of fixed intensity 0.05 or 0.005 (a gapped law): the sums stay at or below 1.22 and the largest agreements at or below 0.35, without growth. So the simplest gapped law of this type passes both requests at guide level.

PLAN draws no conclusion about Wilson from these laws, and none follows.

## 7. Test of the dispatch

### 7.1 Is the request a spent restatement, an excluded filter or an uncalibrated comparator?

I found no earlier text with the identical obligation. My search was by keyword over the staged lane and the outside thread, and the registry calls itself incomplete (test-registry.md:67–69), so this is "none found", not "none exists".

| Nearest earlier text | Its obligation | Why it is not the same |
|---|---|---|
| cmteo-collar-wilson.md:222–232; cmten-pinned-cuts.md:190–228, 250–252 | A signed slow-band covariance of functions filtered by polynomials in link or slab resampling, for the seed | This is the excluded resampling filter. There the slow band of the filter is the unpaid term. Here one fixed sweep is fully paid by (5), and the unpaid term is the agreement of two conditional means of one fixed stress vector. |
| (BI), (BI-chi), cmtep-boundary-influence.md:304–305 | Norms of conditional means in tilted laws, or a chi-square distance between two torus laws, at a fixed collar | Other laws and other objects. No implication in either direction is on file. |
| Low block (3.7), cmtep-check-crux-carbon.md:220; H4, cmtep-periodic-return-tail.md | Trace and return bounds for the thermal seed | No trace or multiplicity enters (1). |
| gap-squeeze-opus.md:341–366, Lemma QF (check gap-squeeze-check-astra.md:118); gap-glue-max.md:222, 239–243 | The algebra of (6)–(7) with an operator norm over all functions | That norm is the worst exterior. QF's own scope note leaves out averaged scalar estimates, and (A) is one. |
| gap-purity-strategy-mine-fable.md:109, 127, 148 | Block inequalities for all functions | (A) concerns one vector and an average over the exterior law. |
| ym4d-fresh-attack-astra63/build.md:20589–20660 (Theorem 613, Corollary 614), 23821–23828 (Theorem 711), 24074 (Theorem 718) | The same nested surfaces and the same sweep argument, but an infimum over events or a bound for all functions on a patch | A different quantifier. PLAN:50 says that it does not take the infimum over shell events. |
| Outside thread: kinetic28.md:83, period127.md:49–79, shell137.md:100 | A sweep over single links, rare shell events, contraction at short distance | Different objects. That thread is unchecked and I used it for nothing. |
| V, K, S of row 2545 | A relative displacement, a slow force, joint row information | Other terms. PLAN requeues none of them. |

- **Excluded filter:** no, for the reason in the first line of the table. The clause at PLAN:210 ("a fresh name for an excluded resampling filter would fail") is not triggered.
- **Physical-separation covariance:** (23) is a covariance across a guard of physical width, so I looked at this most closely. It is conditional on the actual exterior, it concerns two predictions of one fixed vector, and it is asked with its sign, summed over scales. None of the listed restatements in G2 has this form. No text on file shows that (A) or (B) is equivalent to decay of a covariance, and PLAN claims one direction only. PLAN:554 says that (24) by itself is not progress, and I agree.
- **Uncalibrated comparator:** no. The physical sizes ℓ and b are free. The numbers 64 and 131⁴ count cells and conflicts.
- **"Stronger than target in a comparator":** nothing checked triggers this clause. PLAN:561 names the risk and gives no model. Section 11 gives a candidate, unchecked.

### 7.2 The rules

| Rule | Finding |
|---|---|
| Gate lines of row 2337 (cmteq-owner-decisions-neon.md:65–69) | G1′, G2 and G3 are present in A and B. G1′ names where radiation, a coexistence label and a hidden spectator should make the step fail. |
| Row 2340 pause | The plan runs under the owner's later standing go-ahead recorded in row 2553. |
| 12(e) | The separate guide row is replaced by a cheap test inside each run, as in row 2546, point 1. The lead should record this for the new allocation. |
| 12(f) | The cap of one fifth on obstruction work is kept (PLAN:210). |
| 12(g), 14(b), 14(c) | Adverse uses are pinned and need one check, as amended by row 2491. That row replaces the two-provider clause of cmtev-contract-r8.md:55. PLAN:22 and PLAN:210–214 follow the new rule. |
| 13(a), (b), (c) | A and B each name one inequality, a test inside the run, and a stopping rule. |
| 13(d) and contract r8 | (2) is a consumer and is not credited as progress. Strict weakening is asked for in the contract's sense (cmtev-contract-r8.md:48–54). |
| 13(g) | One repair per packet, by a model other than the author. This is an allocation limit and does not close a second line that is eligible, as noted in row 2546, point 2. |
| One author per wave | Kept (PLAN:132). |

### 7.3 The texts

| Text | Can it run unchanged? |
|---|---|
| P | Already done in PLAN §5. Do not send it again. |
| 0 | Used by this check. |
| **A** | **Yes, now.** |
| Ac | Yes, after A returns. |
| B, Bc | Valid as texts. Not released: PLAN §3(3) requires a checked A or the certified partial success. |
| R, Rc | Not earned. No checked K2 or K3 exists. |

A script compared the packet with PLAN: the eight texts agree with PLAN §2 word for word, their hashes match the manifest, and the text sent to me begins with text 0 unchanged.

## 8. Explicit answers

- **Dispatch blocker:** none on checked evidence.
- **Single eligible repair:** none. Nothing failed, so rule 13(g) and PLAN §3(4) give no repair.
- **Gap:** none found in the written proofs at their stated scope. The mass gap is not proved. The missing input is (A), then (B).
- **Endpoint change:** none.

## 9. Points for the record

1. Correct the reason at PLAN:350: cell −p instead of +p.
2. Record that PLAN §3(1) replaces the separate guide row of rule 12(e) for this allocation.
3. The default constants are finite but very large: d = 294,499,921, b above 59,194,484,523 ℓ, and log₁₀ D_0 about 68.8. This is harmless for the implication because ℓ is free. A lattice guide would need sharper constants, which PLAN:79 allows.
4. Useful reading for A's author that PLAN does not name: Lemma QF, Proposition FIB, and Theorem 711 with Proposition 612 of the build file (lines in 7.1; Proposition 612 is at build.md:20550–20584). These are pointers, not findings against A.
5. The planned author of R, Claude Fable 5.2, is also the planned checker of A. Rule 13(g) asks only for a model other than the author, so this is allowed.
6. If this file is staged with A, section 11 travels as unchecked material. It should not steer A's author before its own check.

## 10. Computation receipts

Environment: Lean 4.36.0 core, one thread, 4000 MB limit, 67 percent free memory, no other lean process at the start of each job. Python 3 standard library, one thread, low priority.

**Lean.** Two files, exit 0, no `sorry`, no `native_decide`. They cover integer geometry and integer algebra only, not the analytic proofs.
- `Check2554.lean`: the length rule l(n) (4l ≤ 3n and l < n for n > 64), guard and seam widths, 2l−n ≤ 2⌈√n⌉+1, the offset counts behind (10) and (11) (exhaustive for even circles up to 10 cells, 220 cases), the conflict range of boxes (exhaustive up to 12 cells, side up to 4), 131⁴, 2(n+1) ≤ 3n, (7) over the integers, the identity below (7), and the two-letter form of (24).
- `Negative2554.lean`: the number of cases is 220, and in some case the count in (10) comes within two of its bound, so the exhaustive test is not empty.

Output of `#print axioms`, verbatim:

```
'Check2554.sqrt_ge_nine' depends on axioms: [propext, Quot.sound]
'Check2554.len_contract' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2554.guard_width' depends on axioms: [propext, Quot.sound]
'Check2554.seam_overlap' depends on axioms: [propext, Quot.sound]
'Check2554.excess' depends on axioms: [propext, Quot.sound]
'Check2554.cover_half' depends on axioms: [propext, Quot.sound]
'Check2554.stop_length' depends on axioms: [propext, Quot.sound]
'Check2554.windows' depends on axioms: [propext, Quot.sound]
'Check2554.degree_value' does not depend on any axioms
'Check2554.exceptional_offsets' does not depend on any axioms
'Check2554.conflict_starts' does not depend on any axioms
'Check2554.split_margin' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2554.split_identity' depends on axioms: [propext, Quot.sound]
'Check2554.margin' depends on axioms: [propext, Quot.sound]
'Check2554.trace_identity' depends on axioms: [propext, Classical.choice, Quot.sound]
'Neg.case_count' does not depend on any axioms
'Neg.sharp' does not depend on any axioms
```

**Python.**

| Script | Kind | Result |
|---|---|---|
| `packet.py` | text comparison | hash, eight texts, manifest and dispatched text agree |
| `ring_exact.py` | exact rationals | (5) on a ring of 10 and a 3×4 torus with random couplings; (6)–(8) and (10) over all origins on rings of 12; (23)–(24) on 20 random chains: all pass |
| `sweep_stress.py` | exact rationals | (5) on strongly coupled rings of 8 with slow signals: ΣV_B divided by the loss is between 0.013 and 0.764, and the bound is d² = 16 |
| `controls_guide.py`, `gapped_guide.py` | guide | section 6 |
| `tree_guide.py`, `graph_guide.py`, `tree_split_guide.py` | guide | section 11 only |

Failures of my own on the way: the first build of `Negative2554.lean` stopped because I had guessed 505 cases, and the kernel says 220. The first `tree_guide.py` called a library that is not installed, and I rewrote it.

SHA-256:

```
21cb98d961b1b64b77cc5cf619dde4714847331783c31d03536543dc43a55400  Check2554.lean
bf22533c620349c40c9a6d2bfc8a92ee7d33743fba1c1dd84d6baf82dcffd6a5  Negative2554.lean
4d448abbf692db88c85fb1393a088c45a7b722b086ec84d587c68ea2154ad88b  packet.py
c67380aaececc005326fc7f166896734cb3070a20f1403edf45eb1160371cf6d  ring_exact.py
67c44b60f0bd6bdd685fecb6e29f7a2943cd81a4e41ec5086d206a835dd94e62  sweep_stress.py
8c1b916dcef07ba80c029f7d90228f3064b20ea065c88e7246c21445fd66645a  controls_guide.py
f3d82306cb38f25c674121c7b05e9579d6946b426f0b1fb14d06007f65bbd03c  gapped_guide.py
f087602275ed1a84d522345a5933f3bcf1a25b9aee39a748efc2c9057f231651  tree_guide.py
834ca92d7625c5a437227af7b8a120b259c4ac86677507fd315b932c43dc62c0  graph_guide.py
69a51cd45417692d410ce52cf644d86fbdf45b9d709207c0f7be9928e1a644dd  tree_split_guide.py
```

## 11. Own arguments, UNCHECKED

Nobody has checked this section. Sections 2–10 do not use it. Section 1 only asks the lead what to do about U1.

### U1. A uniform transfer gap does not imply (A) together with (B)

ARGUED, with a full written proof.

**Statement.** In the column geometry of §5.9, with a larger finite spin space, there are strictly positive, reflection positive nearest-neighbour laws with these two properties.
(i) The transfer of a whole row has a gap of at least λ > 0 in physical units, uniformly in the mesh, the period and the number of columns.
(ii) For a bounded centred mark F = f(x¹₀) − f(x²₀) at time zero, on two columns a fixed distance apart, liminf_* q_j ≥ c/(jb+1) for every fixed j, with c > 0 independent of j.
Hence no choice of ℓ, b, C, η, θ, θ′ satisfies both (A) and (B) for this mark.

**The law.** Fix k ≥ 3. Let G_n be connected k-regular graphs on n vertices with girth tending to infinity, such that every nonzero eigenvalue of L = k − (adjacency matrix) is at least λ. The [Ramanujan graphs of Lubotzky, Phillips and Sarnak](https://cris.huji.ac.il/en/publications/ramanujan-graphs/) are an example, with λ = k − 2√(k−1) (CITED from a search summary; I did not open the paper). Put p_t = e^{−tL}. Each column is a chain of P/a sites on the time circle, with values in the vertex set and weight ∏p_a(x_i, x_{i+1}) divided by Tr p_P. Columns are independent. All entries of p_a are positive and p_a = p_{a/2}², so the law is strictly positive and reflection positive. The transfer of a row is a tensor product, so its gap is at least λ. Let n = n(P) tend to infinity with n e^{−λP/2} → 0. The covariance of f(x_0) and f(x_t) is then at most e^{−λt} + e^{−λ(P−t)} + O(n e^{−λP}).

**Step 1, the prediction.** Put T = jb. The surface meets each marked column only at the times ±T. So f_j = m(x¹_{−T}, x¹_T) − m(x²_{−T}, x²_T), where m(y,z) = Σ_v w(v)f(v) and w(v) = p_T(y,v)p_T(v,z)/p_{2T}(y,z) is the conditional law of x_0. Therefore q_j = 2(E m² − (E f(x_0))²).

**Step 2, the choice of f.** Let the values of f be independent fair signs. Averaged over f, E m² equals s_T = E Σ_v w(v)². It is a quadratic form in f with nonnegative coefficients E[w(v)w(v′)], which add up to one and are each at most P(x_0 = v). So its variance over f is at most 2 max_v P(x_0 = v). The average of (E f(x_0))² is at most max_v P(x_0 = v) as well. That maximum is at most 1/n + e^{−λP}, which tends to zero. By Chebyshev's inequality one function f_n gives E m² ≥ s_T − o(1) and (E f(x_0))² = o(1) for all integer times T ≤ J(P), with J(P) tending slowly to infinity. E m² does not increase with T, because the prediction from ±T′ with T′ > T is a conditional expectation of the prediction from ±T. So the same f_n serves every spacing b, with jb rounded up to an integer.

**Step 3, a lower bound for s_T.** Take first the k-regular tree and infinite period. Let S be the set of vertices at distance at most one from the geodesic between x_{−T} and x_T. Given x_0, the two halves of the path are independent walks from x_0 with total jump rate k. The distance from x_0 to the geodesic is the length of the common first part of the geodesics from x_0 to x_{−T} and to x_T. By symmetry the first two edges of each are uniform among k(k−1) possibilities when they exist. So the distance is two or more with probability at most 1/(k(k−1)) ≤ 1/6. The number of jumps in [−T,T] is Poisson with mean 2kT, so it exceeds 12kT with probability at most 1/6. Otherwise |S| ≤ B := (k+1)(12kT+1). Hence P(x_0 ∈ S and |S| ≤ B) ≥ 2/3. By Cauchy–Schwarz Σ_v w(v)² ≥ w(S)²/|S|, and therefore s_T ≥ (4/9)/B.
For fixed T this passes to G_n on the circle up to o(1). Relative to the stationary line process, the path on [−T,T] has density n p_{P−2T}(x_T, x_{−T})/Tr p_P = 1 + O(n e^{−λ(P−2T)}). The number of jumps is bounded in probability and the girth tends to infinity, so the path stays in a ball that is a tree with probability tending to one.
Together, liminf_* q_j ≥ (8/9)/((k+1)(12k(jb+1)+1)).

**Step 4, the contradiction.** (3)–(8), and with them (2) and (15), hold for this law with sites in place of links, as PLAN itself uses them in §5.9. If (A) and (B) both held, (15) would give q_{2N} ≤ M²e^{−κθ′N/2} on the tails for all large N. Step 3 gives a lower bound of order 1/N. ∎

**A sharper form.** Put S_j = Σ_s −log(1−r_{js}). By (5) and (8), log(q_j/q_{j+1}) ≥ log(1 + e^{−2S_j}/D_0). Over N ≤ j < 2N the left sides add up to at most log(const·N). So for every K the fraction of radii with S_j ≤ K tends to zero.

**The dependence of the law on P is not essential** (sketch, not written out). Let each column be a product of independent chains on graphs with very rapidly growing sizes n_1, n_2, …, cut off at an index that grows with P, and give the i-th mark the weight 2^{−i}. The local laws then converge to one fixed law with gap λ, and q_j still decays more slowly than every exponential.

**Which half fails is known only from a guide.** In `tree_split_guide.py` (k = 3, sweep omitted, a small Monte Carlo sample) the ratios v_{s+1}/v_s at the time splits stay between 0.27 and 0.47 for T = 8, 16 and 32. The lower bound that (8) gives for S_j grows as 0.45, 0.78, 1.18. That points to (A), by accumulation with a margin.

**Other guides.** `tree_guide.py`, k = 3: q·√T levels off near 0.23, while the two-point function at 2T falls from 0.15 at T = 1 to 6·10⁻⁸ at T = 32. `graph_guide.py`, one random cubic graph with 8192 vertices and one fixed f: E m² and s_T agree within the errors at T = 1, 2, 4 and 6 (0.196 and 0.196, 0.108 and 0.112, 0.041 and 0.039, 0.011 and 0.012). From T = 4 on, this graph falls below the tree value because its cycles are too short.

**What U1 would mean.** It confirms the risk named at PLAN:561. It refutes nothing in PLAN, which claims sufficiency only (PLAN:115). It does not say that (A) or (B) fails for Wilson. If it is right, a proof of (A) and (B) has to use something about the Wilson law beyond positivity, shielding, reflection positivity and a transfer gap.

**How it could be used.** Rows 2328 and 2329 are the precedent: a failure in a gapped comparison theory did not establish K1 for the Wilson statement (FINISH.md:2415, verdict on L4). So U1, even when confirmed, would not be a kill of (A). Its only bearing on dispatch is the wording of the last clause of G2. Whether that clause is meant for a sufficient condition of this kind is for the lead to decide.

**What its check should test:** the concentration in step 2, the tree estimate and the passage to the circle in step 3, and whether the law meets PLAN's definitions of columns, surfaces and limits.

Nearest texts on file: Proposition 612 (LANE/ym4d-fresh-attack-astra63/build.md:20550–20584) has gapped transfers that fail an event test. Argument N1 of the row 2546 check (next-plan-2545-astra63-check.md:489, unchecked) makes a similar point about V.

### U2. One condition in place of two

ARGUED. (A) and (B) hold together for some constants exactly when S_j ≤ C′ on a positive lower density of radii for some C′. On a joint good radius S_j ≤ C/η. Conversely, S_j ≤ C′ gives a_j ≤ C′ and p_j ≤ 1 − e^{−C′}. This changes the notation and pays nothing.

### U3. The size of growth that matters

ARGUED. By (5) and (8), q_{j+1} ≤ D_0e^{2S_j}(q_j − q_{j+1}). If q_j is an exact power of j, this forces S_j ≥ ½ log j − const. Conversely, if S_j ≤ (½−ε) log j on a positive lower density of radii, then q_j already decays faster than every power. So a sum of size ½ log j separates power decay from faster decay. The lower bound for S_j in the guide of U1 grows by 0.34 and 0.40 per doubling of T, and ½ log 2 is 0.35.

## 12. Not verified

- The November construction and its proofs, and the three imported results beyond their statements and check verdicts at the cited lines.
- Whether (A), (B) or (T) is true for Wilson.
- Whether the search for earlier attempts is complete. It was a keyword search, and the registry is incomplete.
- The papers by Jaffe and Witten, by Anshu, Arad and Vidick, by Toninelli, and by Lubotzky, Phillips and Sarnak. I saw only the author's excerpts or a search summary.
- Section 11, by anyone.

RESULT: Check 0 of PLAN 2553.1 is complete and no claim of the plan FAILS. HOLD, re-derived by hand: the finite-cutoff statements (3)–(11) and (23)–(24) and the implication (2); conditional on the named release, approximation and detector premises, (12)–(21), the step for characters of measure zero, the sufficiency of (T), and the full physical gap from (A) and (B) together; the controls of §§5.1, 5.9 and 5.10 outside Wilson. One reason, at PLAN:350, is corrected (cell −p instead of +p) with no effect on any statement. OPEN: (A), (B), the local sum and maximum, and (T). Dispatch: no blocker on checked evidence; A can be sent unchanged now and Ac after it; B, Bc, R and Rc are not released; no eligible repair, no endpoint change, no mass gap proved. My own argument U1 (a uniform gap does not imply (A) and (B) together) is unchecked, bears on the last clause of G2, and needs its own check before any use. First unproved step: (A), a bound on the accumulated signed agreement on a positive density of radii for the single vector (14) on the matched Wilson family.
