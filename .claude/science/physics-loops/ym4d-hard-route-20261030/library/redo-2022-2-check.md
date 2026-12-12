Provenance (lead): grok-4.7 --reasoning-effort xhigh, laptop grok CLI, 2026-12-09, FINISH row 2405; copied unchanged from ~/ym4d-lead/grok-check-r2/check.md (home and tmp paths masked); not an audit.

Grok 4.7, effort not stated in the launch prompt, commit 613208b1cd81a1f62edd14c599443a25742b4e0d (lead-wmix, 2026-12-09), not an audit.

# Check of row 2405 — redo-2022-2.md (row 2390)

Checker, not author. Independent re-derivation from primary rows and files. Earlier checker verdicts are not read until this verdict is written.

Scope: `library/redo-2022-2.md` (row 2390, gpt-6.2-astra max), the rule 14 (d) redo of item (2) of `library/test-registry-2022-check.md` (row 2388). Lane folder is read-only.

Status: primary rows and both library files read. Arithmetic re-derived in exact rationals. Lean kernel check is running next. No earlier check of row 2390 was read.

## What item (2) asked

CHECKED, row 2388 file `library/test-registry-2022-check.md` line 80, and the source test in `library/gap-bgsd-reconcile-opus.md` lines 99–101. Item (2) is: run row 1851's undecided test for one specified group-valued averaged dyadic block whose impedance-subtracted tree coupling equals β. The test is a finite SD+RP enclosure of Δy, width below 0.064, inside [0.032, y/2], at β = 2, 4, 8, with the same truncation's U(1) interval at β = 4 and 8 containing 0. The corrected reading is that a Wilson bound may hold in one group when the sign is common. The same run was to cover the straight-pin engine and the F8 scale-step reopen.

## Readout (1), re-derived

The flat pin is exp(β P + s Σ Re W_e). With background angle φ_z = (−1)^{z_1} θ/4 on direction-2 coarse bonds, the second derivative of minus the log partition per coarse site at θ = 0 is s r/16, where r = u − s C, u = E Re W_e, C = E X^2/N, X = Σ_z (−1)^{z_1} w_{z,2}. This matches the note's (s u − s^2 C)/16.

Classical curl energy at q = π, using the note's parameterization in `gap-middle-agy.md` lines 257–258: the minimizer has d = 0, the fine energy per coarse cell is 4β, and the coarse Wilson energy per site is 2 β'. The tree ratio is 2. Halving that ratio is the row-1918 calibration τ(π)^{−1} = 1/2. Then β'_cal = s r / (8(1−r)) and Δ = (β − β'_cal)/4, so

y = β/4, y' = s r / (32(1−r)), Δ = y − y'.

At s = β, Δ ≤ β/8 if and only if r ≥ 4/5, for r < 1. For every r < 1, Δ < y + s/32. At s = β that upper number is 9/16, 9/8, 9/4 at β = 2, 4, 8.

## Constants re-derived before the kernel

Exact `Fraction` arithmetic, to be repeated by Lean 4.36.0:

- R = 255/1024 and ||b||^2 = 15887/4352, equal for the note's `cost` formula and for ||t_0 e + (1−t_0) H e / R||^2.
- One-bond upper bound u ≤ 61404/75505 at β = s = 2.
- Two-pin bound r ≤ 1596504/2009183 < 4/5.
- Δ ≥ 106558/412679 > 1/4.
- The five bracket trials each pass the necessary tests at the lower endpoint and fail at the next 10^{−9}, and δ at the two ends falls in the stated 10^{−5} slots.
- 1/(48 R) = 64/765 < 1/4.
- The r = 13/16 convex combination of the zero witness and the high witness satisfies the scalar constraints at β = 4 and at β = 8. Its decrement is 11/24 and 11/12.

Hand counts, also going into Lean: per transverse direction, 8 double plaquettes and 16 single plaquettes; K_3 = 28, K_1 = 12. Staggered motion: 8 opposite-sign plaquettes and 40 equal-sign plaquettes per coarse cell; B_3 = 104/3, B_1 = 8. Single-link second derivative at most 1/4. Equal-sign axis average at most 2/3. Opposite-sign second derivative at most 1.

## Kernel

CHECKED on the Mini, Lean 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, free memory 71 percent, command `~/.elan/bin/lean -j1 -M 4000 PolarCheck.lean`. Source and log: `/Volumes/SANDISK SSD/lean-replay/r2405/`. Exit 0. Plain `decide` or `grind`, no `native_decide`, no `sorry`. The rational Python run was a guide only.

Verbatim `#print axioms`:

```text
'R2405.staggeredCount' does not depend on any axioms
'R2405.oneBondCount' does not depend on any axioms
'R2405.costs' depends on axioms: [propext, Classical.choice, Quot.sound]
'R2405.markPolynomial' depends on axioms: [propext, Classical.choice, Quot.sound]
'R2405.twoExact' depends on axioms: [propext, Classical.choice, Quot.sound]
'R2405.fiveBrackets' depends on axioms: [propext, Classical.choice, Quot.sound]
'R2405.widthAndControl' depends on axioms: [propext, Classical.choice, Quot.sound]
```

`staggeredCount` gives 8 opposite-sign and 40 equal-sign plaquettes in each coarse cell of the sign pattern. `oneBondCount` gives 24 double and 48 single plaquettes, which is 8 and 16 in each of the three transverse planes. `costs` gives R = 255/1024, ||b||^2 = 15887/4352, K_3 = 28, K_1 = 12, B_3 = 104/3, the U(1) loss 78, and 8||b||^2 < 42. `twoExact` gives u = 61404/75505, r ≤ 1596504/2009183 < 4/5, and Δ = 106558/412679 > 1/4. `fiveBrackets` and `widthAndControl` give the five 10^{−5} slots, the zero witnesses, the width floors above 8/125 = 0.064, the r = 13/16 combination at β = 4 and β = 8, and 64/765 < 1/4.

## Verdict on each PROVED claim

**Lines 11–15, the β = 2 bound and the three-coupling conclusion. HOLDS.** On the fine 8^4 torus, for this polar block at s = β = 2, the true SU(2) decrement satisfies Δ ≥ 106558/412679 > 1/4 = y/2. A sound enclosure has to contain that value, so none can lie inside [0.032, y/2] at all three couplings. The proof uses the SU(2) law alone. At β = 4 the same scalar tests give Δ > 0.06165. The tested relaxation has width above 0.064 at β = 4 and at β = 8. The true SU(2) values at those two couplings stay unresolved. Scope in the note is this block and this strength schedule.

**Lines 17–25, the table. HOLDS.** Each Wilson interval contains the true decrement: the lower end is the necessary-test bound, and the upper end is the strict bound Δ < y + s/32, equal to 9/16, 9/8, 9/4. The next column brackets the infimum of Δ over the stated relaxation. The five rational slots and the PSD-lift inequalities are the kernel theorem `fiveBrackets`. Decimal endpoints in the note are those rationals.

**Lines 35–39, readout (1). HOLDS.** The second derivative per coarse site is s r/16. At q = π the classical curl energy is 4β per coarse cell against 2β' on the coarse lattice, so the tree ratio is 2. Halving it is the calibration in Theorem 3.2. Then y = β/4 and y' = s r/(32(1−r)). At s = β, Δ ≤ β/8 if and only if r ≥ 4/5. For every r < 1, Δ < y + s/32. The impedance formula is the row-1918 definition of that calibrated coupling; the algebra from that definition is checked.

**Lines 43–47, the score identity (2). HOLDS.** The joint motion gives L x_e = −b_e w_e and L w_e = b_e x_e. Haar invariance gives E(LF) = −E(F S) and E S^2 = −E(LS). Gauge invariance of P removes every term but L_a^2 P, and L^2 x_e = −b_e^2 x_e, so E S^2 = s u ||b||^2 − β E L_a^2 P.

**Line 49, the gradient projection. HOLDS.** Rank N−1 and equal diagonal entries give R = (N−1)/(4N) = 255/1024. A pure gauge variation gives u ≥ 0. The bond test gives s v ≥ R u. Color symmetry gives u^2 + n v ≤ 1 and u < 1.

**Lines 51–57, plaquette costs. HOLDS.** The kernel counts match the hand count. One moving link contributes at most 1/4. Two equal signs contribute at most 2/3 after the average over the three axes. Two opposite signs contribute at most 1. Hence K_3 = 28, K_1 = 12, B_3 = 104/3, B_1 = 8.

**Lines 60–68, the one-bond test. HOLDS.** Positivity of E(F+S)^2 with F = (9−2x)w produces E G_n. On [−1,1], G_3(x) ≥ 42x−28 by the kernel polynomial identity. The U(1) gap is at most 78. All coefficients are the ones in the displayed test.

**Lines 70–79, the two-pin bound at β = s = 2. HOLDS.** The identities r = −β M and A = β J − s M, together with |A| ≤ B_3 and Cauchy–Schwarz, give r ≤ B_3 u/(B_3+u). Substituting the one-bond upper bound on u produces the kernel fraction and Δ ≥ 106558/412679. This is a bound on the finite-volume Wilson integral on this torus.

**Line 81, fixed s = 1. HOLDS.** From s v ≥ R u and 1−u^2 ≥ 3v, every r < 1 gives y' < 1/(48 R) = 64/765 < 1/4 ≤ β/8 at β = 2, 4, 8. So the true SU(2) decrement lies above the upper edge β/8 at all three couplings, for this same readout.

**Lines 85–95, Wilson inclusion and the reflection rows. HOLDS.** The factor ρ cancels the direction-1 pins and lies in (2^{−4sN}, 1]. The quadratic form (Σ v_i w_i)^2 gives η T ≼ T^ρ ≼ T. Tangential pins sit in one half. The reflected block is the Wilson reflection form on the two cuts. The fully pinned polar measure is not assumed to be reflection positive.

**Lines 97–115, the relaxation witness. HOLDS.** Each scalar test is an upper bound on u: the sphere and score comparisons are monotone, and 42 > β ||b||^2 at these five settings because 8||b||^2 < 42. The explicit lift meets the listed matrix constraints at each lower trial, and the zero witness meets them at all five settings. The convex combination that hits r = 13/16 meets the scalar constraints at β = 4 and at β = 8 (kernel `mixInside`); the matrix constraints are linear matrix inequalities, so they pass as well. That point has Δ = 11β/96, which lies in [4/125, β/8] at both couplings. The width of this relaxation is therefore above 0.064 at β = 4 and at β = 8, and that width does not force the true law out of the band there. At β = 4 the high witness itself already lies in the band. At β = 8 the high witness is negative, and the interior point is the combination.

**Lines 120–124, what this test decides. HOLDS.** The three-coupling conjunction fails first at r ≥ 4/5 when β = 2. For band membership of the true SU(2) law at β = 4, the lower edge is already proved (Δ > 0.06165 > 0.032), so the remaining inequality is (7), r ≥ 4/5. That is the same statement as Δ ≤ y/2. It is the crux of the remaining band question for this block at β = 4, not a side step. At β = 8, (7) is the upper edge, and line 124 correctly adds that Δ ≥ 4/125 is also open. The RESULT sentence names only (7) for both couplings. Read with line 124, the gap list is complete.

## Rule 14 scope of the negative results

CHECKED. Each negative result stops only the statement that was tested.

- The three-coupling refutation stops this polar block at s = β. The true value at β = 2 lies above y/2, so no sound enclosure of this readout can sit in [0.032, y/2] at all three couplings. Other blocks, other strengths, and the true-law band at β = 4 and β = 8 stay open. The note says so.
- The width failure stops this relaxation as a certificate of width below 0.064. It does not stop the true law at β = 4 or β = 8. An interior feasible point is why.
- The U(1) intervals [0.21563, 9/8) and [0.23996, 9/4) exclude zero. That is a fact about this truncation. A wider sound interval can contain zero and the true positive decrement. The note says so.
- Fixed s = 1 stops this readout at s = 1, at all three couplings, and nothing else.

No band endpoint, seed, October entrance, or N(r) statement is rejected.

## Did the redo do item (2)?

CHECKED. It ran row 1851's enclosure on the calibrated polar block, which is the block row 1918 specified for that test, under the corrected reading: the β = 2 refutation is an SU(2) bound, and a common sign is not used as a veto. The enclosure does not pass. The F8 half was not done. The note records that entry, return, and exit for one actual blocked law remain open, and that one finite-volume step does not supply that iteration. That is the state of F8 after this run.

RESULT: HOLDS. For row 1918's calibrated polar block on the fine 8^4 torus at s=β=2, the true SU(2) decrement satisfies Δ ≥ 106558/412679 > 1/4, so this block and schedule miss the band [0.032, y/2] at β=2. The β=4 lower bound above 0.06165, the relaxation widths above 0.064, the U(1) lower bounds 0.21563 and 0.23996, and the s=1 upper-edge failure also hold. Kernel: Lean 4.36.0 commit 611c117bfaf7, exit 0, axioms only propext, Classical.choice, and Quot.sound, or none. Nothing in the proved bounds failed. No negative result rejects a wider statement than the one tested. The first unproved true-law step at β=4 is (7), r ≥ 4/5, equivalent to the remaining upper edge Δ ≤ y/2. At β=8 that upper edge and the lower edge Δ ≥ 4/125 are both open. The F8 entry, return, and exit were not built.
