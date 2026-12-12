Provenance (lead): grok-4.7 --reasoning-effort xhigh, laptop grok CLI, 2026-12-10, FINISH row 2415; copied unchanged from ~/ym4d-lead/grok-check-r8/check.md (home and tmp paths masked); not an audit.

Grok 4.7, reasoning-effort xhigh, commit 747eddd26567119ab8a8d0855ace235d064e1a45, not an audit.

Check of `library/redo-2022-8.md` (FINISH row 2396, author gpt-6.2-astra max), rule 14 (d) redo run (8) of `library/test-registry-2022-check.md` (row 2388). Independent of the author. No earlier check of this redo was read. Verdicts below are from the redo text, item (8), and the primary files those claims cite.

Rule 14, FINISH.md line 71, owner: a test is any text used to reject, discard, kill, park or deny credit. A result used to stop a line is a test. A test below the two-provider bar may defer work and may not reject it.

## What item (8) asked

CITED, `test-registry-2022-check.md` line 92. Exact redo: decide the open Wilson rank estimate of rows 1712 and 1735 on its Wilson premises. Bearing: PUR-io selectivity. It moves no yardstick endpoint by itself, and it is not E(r).

CITED, row 1707 lines 39–44 and row 1712 line 185. The estimate (1) is Q ≤ log(5/4) on the central 15/16 of the split rank law π_S, on every allowed cube, for an unbounded set of original cutoffs. The redo's display (1), F_J(q_S(r) + c/β) ≥ r for every r in I, with c = log(5/4) and I the 1/32 and 31/32 quantiles of π_S, is the same statement when F_J is continuous. Row 1712, Fact 1.1, gives continuity for the Wilson action. The redo attacks that statement. It does not decide it.

## PROVED claims

**Fourier tail (2), lines 33–83. HOLDS.** For either period, β ≥ 1, and all periods even and at least 4, the tilted characteristic function obeys σ ∫_{|t|>t_0/σ} |χ_i(t)| dt ≤ η once m = V/16 is large, with σ = √m/β and with t_0, m_0 independent of β, the twists and the cube.

Re-derived. Even sites have index 16, so there are m pairs. A face has at most one all-even vertex, so distinct pairs do not share a face. The two links of a pair share one plaquette. Each link meets 2(4−1) = 6 faces, hence at most 5 faces besides the common one, and |b|, |d| ≤ 5. Haar is preserved by left and right unit multiplication, inversion and the centre sign, which gives the normal form (3). The coordinate density on S^3 is proportional to √(1−X^2). The change of variables z = h(1−X) gives the density shape (4). The family h ≥ d_* has a common floor on a fixed compact subinterval of (0, 2d_*), so each such law dominates one positive multiple of one uniform law, and |φ_h(s)| ≤ 1 − k min(s^2, 1). Log-concavity gives the total-variation bound and |φ_h(s)| ≤ C(1+1/h)/|s|. The maximizer of f cannot have a = |b+y| = 0: the tangential move gains 2 sin(t/2) in the norm and O(t^2) in d·y. Compactness gives a uniform positive gap, a common Haar ball under the maximizers, and a finite uniform E[1/a]. Markov at d_* = 1/(2D) gives Pr(a ≥ d_*) ≥ 1/2. Averaging produces k(s), and conditional independence multiplies to |χ_i(t)| ≤ k(t/β)^m. The split at |t|/β ∈ (t_0/√m, 1], [1, R] and (R, ∞) reproduces the three displayed integrals. The smoothing factor in row 1712 (H3), line 137, has modulus at most 1, and centering changes only a phase, so (2) implies (H3) at this same σ. The text already says that σ is a chosen scale. Identifying it with an upper bound on the standard deviation is further evidence, and the redo does not claim that identification.

**Absolute exterior approximation (5)–(7), lines 87–139. HOLDS.** The conditional laws are the product of the laws (4). Chebyshev uses conditional mean at least m/2 and variance at most m/4, so the complement of G_i has tilted mass at most 4/m. On G_i the conditional variance of βA is between two positive multiples of m, because each good coordinate dominates one fixed uniform component and the third moments are uniform in h. The smoothed density is within O(1/m) of the conditional Gaussian in supremum norm: the characteristic-function expansion is uniform, the low-frequency integral is O(1/m) after s = √m t, and the high-frequency product of at least m/4 factors is exponentially small. Integrating gives (5). The untilting identity e^{−z} F_i(z/β) = ∫ W_i f_E dν_i holds by cancellation of the pair weights. With e^{−c} = 4/5 and p ≤ 1, the two errors contribute at most (5/4)p + 1 ≤ 9/4, which is (7). A margin past that error would prove (1); a value strictly below the negative error would refute (1) on that cube. Inside the error bar the sign of Δ_K + R_K is the sign of (1).

**Conditional density floor, lines 141–141. HOLDS, as a conditional statement.** If Var(β A_S) ≤ C_3 m, the law of total variance bounds Var(b_E) by the same constant. Chebyshev then puts the 1/32 and 31/32 quantiles of the tilted action inside a window of width O(√m). At least half the tilted exterior mass is good and centred in that window for large m, so G_S/Z_S has a positive floor there. Row 1712, Lemma 2.1, identifies β e^{−z} F_S(z/β)/Z_S with g_S. Equation (5) therefore gives g_S ≥ κ/σ on that window, which is (H4) at this σ. The variance hypothesis is stated as open. That is correct.

**Retained window and pointwise gluing, lines 145–175. HOLDS.** For large β the retained action levels satisfy 0 < x < 6m. The good set restricts all 4V = 64m links to a neighbourhood of mass v and both cuts to the trivial triple, an event of Haar mass at least v^{64m}/64, with total action at most 6V/32 = 3m. The Gibbs tail obeys Pr(A_S ≥ 6m) ≤ 64 v^{−64m} e^{−3β m}, which is below 1/32 once 3β > 64|log v| + log 2048. There is no atom at 0, so the lower endpoint is positive. The late-cutoff supply β_K ≥ H + λK − c_r, λ > 0, is CITED from `sa-ym4-lean-trajectory-check-astra62.md` lines 32–35, which state that bound.

The explicit sheet with H = diag(i, −i) on one copy makes every split plaquette flat and shifts the plain joined action by 2n^2. After any periodic gauges and any seam links, the fixed joined faces that carry the holonomy still cost B_0 ≥ 2n. Each winding line has products at chordal square 2, Cauchy–Schwarz gives ∑ |B_j − C̃_j|^2 ≥ 2/n, and each temporal plaquette costs half that square, hence at least 1/n. There are n^2 lines and two joins. The conditional joined tail is at most the split tail at a strictly higher threshold, and the density of 6 ∑ X_j is positive on (−6m, 6m), so L_E(x) < 0. The matched identity exterior gives L_E(x) > 0. Both inequalities persist on positive-measure sets. This holds at every retained level, so in particular at the π_S-median. The masses of those neighbourhoods are not claimed to be uniform in the cutoff.

**Limit of (2) and (5), lines 185–185. HOLDS.** The rate p = O_{n,u}(β^{−3/2}) is CITED from `gap-purity-y4-solve-fable-check-astra62.md` lines 46–48. The exponent gap there is 3/2: the Schur numerator is O(β^{−3hS/2}) and the tube denominator is at least c β^{−(3hS−3)/2}. Along n = ℓ L^K the pair count m → ∞, so for large K one may choose β̃_K after the box with β̃_K ≥ 1 and p < 3/4. Then (2) and (5) hold while (1) fails, because (1) forces p ≥ 3/4. The text says this choice is not the release coupling β_K.

## CHECKED claims

**Forward margin, line 23. HOLDS.** On I, (1) gives e^{−β(q_J−q_S)} ≥ 4/5, and π_S(I) = 15/16, so p ≥ (15/16)(4/5) = 3/4. The surplus over 457/625 is 47/2500. An extra displacement ε/β multiplies by e^{−ε}. The consumer p ≥ 457/625 still holds for 0 ≤ ε ≤ log(1875/1828), including equality. The redo's own estimate uses ε = 0.

**Spectral seed, line 25. HOLDS.** With nonnegative neutral weights normalized by the largest, p ≤ 1/(1+s) and p ≤ (1+s^2)/(1+s)^2. The second bound decreases on [0, 1] and equals 457/625 at s = 4/21. Thus p ≥ 3/4 forces s < 4/21, which is inside Fact PUR's seed s ≤ 4/21 (`gap-k2-tool-design-fable.md` lines 111–117). Also p ≤ 1. An infinite set of cutoffs on which (1) holds for every cube of the prescribed side lies in `PurIo.passingCutoffs`. `Offset.lean` lines 699–713 then gives witnesses along a subsequence, a mass gap and a unique vacuum. The axioms of that existing development were not replayed; the quantifiers were read.

**Bearing, lines 187–187. HOLDS.** FINISH.md line 73 records the strong endpoint 816009490/10^9 and the weak endpoint y_F > 2^{2800}. The redo moves neither, and it supplies none of E(r)/SeedSA, the October entrance or N(r).

## Finite constants, Lean 4.36.0

CHECKED by this reviewer. Free memory before the successful run was 71 percent. The kernel was `~/.elan/bin/lean -j1 -M 4000 Rank.lean` in `/Volumes/SANDISK SSD/lean-replay/r2415`, Lean 4.36.0, plain `decide` or a proof term, no `native_decide`, no `sorry`. Exit 0.

Kernel arithmetic, all of which matches the hand identities above: (31−1)/32 = 15/16; (15/16)(4/5) = 3/4; 3/4 − 457/625 = 47/2500; 457/625 < 3/4; (3/4)(1828/1875) = 457/625; (21^2+4^2)/(21+4)^2 = 457/625; 1/(1+1/3) = 3/4; 625−457 = 168 < 457; 2^4 = 16; 2(4−1) = 6; 6−1 = 5; 4·16 = 64; 6·16 = 3·32; 8^2 = 64; 64·32 = 2048; 6·16/32 = 3; sheet costs 0 or 1; |1−i|^2 = 2 and the plaquette cost of that square is 1; n^2+n^2 = 2n^2. The Chebyshev cross-multiplication 16k(4k) = 4(4k)(4k) is the identity (m/4)/(m^2/16) = 4/m at m = 4k.

Axiom output, verbatim:

```text
'Redo2415.rankBudget' does not depend on any axioms
'Redo2415.transferBudget' does not depend on any axioms
'Redo2415.cellCounts' does not depend on any axioms
'Redo2415.sheetFaces' does not depend on any axioms
'Redo2415.seamCounts' depends on axioms: [propext]
'Redo2415.paymentAndChordal' does not depend on any axioms
'Redo2415.chebyshevBound' depends on axioms: [propext]
```

The author's five theorems have the same axiom lines the redo prints, including `propext` on the seam count.

## Negative results and rule 14

The pointwise sign change rejects the pointwise comparison L_E(x) ≥ 0. The redo says so (lines 151 and 183). Both sides of (10) are shown strictly positive, and the average is left unsigned. A negative conditional value is not used to reject (1), a different gluing, or the purity consumer.

The fixed-box sequence rejects the claim that (2) and (5) alone force (1) when β may be chosen after the box. The text says it is not a counterexample at the release coupling β_K. It is not used to stop the release-trajectory estimate.

No negative result in the file rejects more than the statement it tests.

## First unproved step

ARGUED, this reviewer. The step is stated correctly. The median r_{1/2} is defined by π_S([0, r_{1/2}]) = 1/2, and x = q_S(r_{1/2}) lies in the retained window for late cutoffs. Because Φ pushes the split exterior reference to the joined one, ∫ L_E(x) dν_S = F_J(x+c/β) − r_{1/2}. Equation (10) is that inequality. It is the median case of (1). Row 1707 line 62 names this median test as the first rejection: a negative value kills (1) on that cube. Proving (10) leaves every other rank in I open, and the unbounded family of cutoffs open. It is a necessary piece of the target. It is not a restatement of the whole of (1), and it is not a side step. The extension named after it, the same sign at every retained rank on the same unbounded set of cutoffs, is the rest of (1).

## Did the redo do item (8)?

It works on the Wilson estimate item (8) names, on the Wilson premises, without putting the twin veto back. It does not decide that estimate. (H3) at the scale √m/β, the exterior approximation, and the failure of pointwise gluing are proved. The decision asked for, a proof or a refutation of (1), is not reached. The stopping place (10) is the correct next inequality of that decision.

RESULT: The proved claims hold: the uniform Wilson Fourier tail at scale √m/β, the absolute exterior approximation for both periods, the conditional split density floor, and the failure of pointwise gluing at every retained rank, including after gauge alignment. The forward margin 3/4 − 457/625 = 47/2500 and the spectral bound s < 4/21 hold, replayed in Lean 4.36.0 with the axiom lines above. No proved claim fails. No negative result rejects the averaged Wilson rank estimate (1). The first unproved step is (10), the averaged joined-minus-split Haar sign at the π_S-median, a necessary median case of (1) and not a side step. Item (8) asked for a decision of (1); the redo leaves that decision open. Neither band endpoint nor the mass-gap crux moves.
