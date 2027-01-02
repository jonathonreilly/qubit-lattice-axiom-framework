Provenance (lead): grok-4.7 --reasoning-effort xhigh, laptop grok CLI, 2026-12-09, FINISH row 2386; copied unchanged from ~/ym4d-lead/grok-check-b8/check.md (home and tmp paths masked); not an audit.

Grok 4.7, xhigh (effort as launched, FINISH row 2386), commit c037c6cd266dd0866af3a80dadccb6d201aac75d, not an audit.

Checked `library/redo-b8-bgsd.md` (row 2375, gpt-6.2-astra max) from the note, FINISH rows 1851, 2023, 2024 and 2375, and the readout in `library/gap-bgsd-reconcile-opus.md` and `library/gap-bgsd-sdp-astra62.md`. No earlier check of this redo was read. Monte Carlo tables in the note are guides and were not used as proof steps.

Rule 14 (FINISH.md line 71), the part used here: a test is any text used to reject or stop a line, and a wrong test reopens what it rejected. The deciding statement left open by row 1851, and reopened by rows 2023/2024, is a finite SD+RP enclosure of Δy of width below 0.064 inside [0.032, y/2] at β = 2, 4, 8 for one calibrated averaged block, with the same truncation's 4D U(1) interval at β = 4, 8 containing 0.

Notation carried from those rows: y = β/4, r = D/s = u − s C_π, y' = s r / [16(1−r)], Δy = y − y'. At s = β, r ≥ 2/3 if and only if Δy ≤ y/2, and r = (500β−64)/(625β−64) if and only if Δy = 4/125 = 0.032. The width of y' on an r-interval [l, h] is β(h−l)/[16(1−l)(1−h)].

## Lean

Mini free memory at launch was 74 percent. Lean 4.36.0, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, `-j1 -M 4000`. Folder `/Volumes/SANDISK SSD/lean-replay/r2386/`. Both processes exited 0.

`B8.lean` is the note's source. Its SHA-256 is `348c2ff4b7c907ae8adda74d961f40f9c7d8671ba2cba7db38dfb23b6d35147b`, the same hash the note records. Kernel axioms, verbatim:

```text
'B8.aliasSum' does not depend on any axioms
'B8.polarBracket' does not depend on any axioms
'B8.fluxFields' depends on axioms: [propext, Classical.choice, Quot.sound]
'B8.shiftCaps' does not depend on any axioms
'B8.objective' does not depend on any axioms
'B8.twoStar' does not depend on any axioms
'B8.strengthWindow' does not depend on any axioms
'B8.twinBrackets' does not depend on any axioms
'B8.fluxJetConstants' does not depend on any axioms
'B8.Tree.stationarity' depends on axioms: [propext, Classical.choice, Quot.sound]
'B8.Tree.calibration' depends on axioms: [propext, Classical.choice, Quot.sound]
'B8.Touch.privateLink' does not depend on any axioms
'B8.residuals' does not depend on any axioms
```

`B8Arith.lean` is this check's cleared-denominator re-derivation. Every theorem there is axiom-free:

```text
'B8Arith.polyBracket' does not depend on any axioms
'B8Arith.fourierIdentity' does not depend on any axioms
'B8Arith.calibrationAtRoot' does not depend on any axioms
'B8Arith.scales' does not depend on any axioms
'B8Arith.stiffnessReadout' does not depend on any axioms
'B8Arith.windowValues' does not depend on any axioms
'B8Arith.twoThirds' does not depend on any axioms
'B8Arith.spinSixFifths' does not depend on any axioms
'B8Arith.spinOne' does not depend on any axioms
'B8Arith.decrementModerate' does not depend on any axioms
'B8Arith.shiftBound' does not depend on any axioms
'B8Arith.witnessDecrement' does not depend on any axioms
'B8Arith.twinIntervals' does not depend on any axioms
'B8Arith.jetCoefficient' does not depend on any axioms
'B8Arith.losesResolution' does not depend on any axioms
```

The three author theorems that name `propext`, `Classical.choice` and `Quot.sound` are `decide` proofs of closed `Bool` facts (sign fields on all 64 sites, and the stencil equations on the 4×2×2×2 cell). The kernel accepted them. The rational constants below do not use those axioms.

## 1. Tree calibration — HOLDS

PROVED in the note, CHECKED here. The positive root of 23p² − 2p − 8 = 0 is p = (1+√185)/23. The numerator of poly(5/8) is negative and the numerator of poly(2/3) is positive, so 5/8 < p < 2/3. Then 2p − 1 > 1/4, so |M| ≥ 2p − 1 > 1/4 and W = M/|M| is smooth on the whole fine configuration space.

The Fourier weights give 4G = (4/3)[(1+p)/2]² + (8/15)[(3p−1)/2]². The coefficients of that quadratic are 23, −2 and 7, so 4G = (23p² − 2p + 7)/15. The two quadratics differ by 15, so 4G = 1 on the root and G = 1/4.

The stencil is the same fact by a second route. In the note's scaling, `row` = 12Q and H(field) = 20 · row(source) = 240 Q* b. On the root, row(field) = 720 b, so Q H⁺ Q* b = (720/12)/240 b = b/4. Lean's `stationarity` and `calibration` accept that PDE and that readout on the period cell; the source is periodic with the cell, so the identity extends to the side-eight torus. The quadratic action (β/2)⟨A, HA⟩ + (s/2)‖QA − b‖² then has minimized stiffness D = sβ/(β + s/4). The twist V = exp(t_z θ T/4) extracts this same D after the factor sixteen, and y' = β/4 for every s > 0. That is the original impedance subtraction at the tested mode, in both groups, because the quadratic form is the Cartan/U(1) component.

## 2. Physical SU(2) window at β = 2 for 0 < s ≤ 6/5 — HOLDS

PROVED in the note, CHECKED here. Gauge averaging puts the true pin mean u on endpoint spins with conditional field strength k ≤ 8s. On S³, 3m(k) = k E(1−x₀²) ≤ 8s(1−m(k)²). For s ≤ 6/5 the value m = 6/7 is a strict upper bound, because (48/5)(1−(6/7)²) < 3·(6/7). Six distinct spatial neighbours on the side-four torus and Cauchy–Schwarz give r ≤ u ≤ m √((1+5m²)/6) < 19/25. At s = 6/5 this yields y' < 19/80, so Δy > 1/2 − 19/80 = 21/80. And 21/80 > 1/4 = y/2. For every smaller positive s the same majorant is only looser, so Δy ≥ 21/80 on the whole interval. The s ≤ 1 endpoint is the same argument with m = 5/6, r < 13/18 and Δy ≥ 27/80.

The true value lies above [4/125, y/2]. No interval that contains it is contained in that window. This uses the true pinned law of this block at β = 2. It stops at s = 6/5 and does not reach s = β = 2.

The sentence that s = β/2 cannot pass the three-coupling test is the β = 2 member of that package (s = 1 ≤ 6/5). It does not by itself reject an s = β/2 estimate at β = 4 or β = 8.

## 3. Tested two-pin SD and time-site RP system at s = β, β = 2, 4, 8 — HOLDS

PROVED in the note, CHECKED here. The listed system is the ordinary Gram matrix, time-site reflection, the stated symmetries, endpoint gauge SD, fine-link SD on temporal links and on spatial links at odd fine time, and one even-time spatial row E L_e^J f = 0 for the coarse plaquette trace. The square-plaquette row is not part of this system.

The fully-frustrated and untwisted centre patterns exist: Lean's `fluxFields` accepts both sign fields on every spatial face and winding. Each pattern lifts through this block because p > 1/2 forces the polar part to carry the straight-path sign. The cold limit of the deformed weights is supported on those holonomies, and the equal mixture satisfies the linear row E L f = 0 because the two supports contribute −1 and +1. Endpoint SD and the untouched fine-link SD pass to the limit because the deformation is coarse-gauge invariant and depends only on even-time spatial links. Time-site RP is preserved because the extra factor is a positive function of each time slice.

On that support, (T_i + T_i*)² = 2I from the winding −I, so each pair has norm √2. For the frustrated sign, A² = 6I, so ‖A‖ = √6. The constant-spinor identity W + W* = 2c(W)I gives 6u ≤ ‖A‖. Hence u ≤ (1/2)(1/√6 + 1/√2). The integer bounds 12² < 25·6 and 24² < 289·2 give 1/√6 < 5/12 and 1/√2 < 17/24, so u ≤ 9/16. Also 9·3 < 16·2, so 9/16 < 2/3. With C_π ≥ 0, r ≤ 9/16 and Δy ≥ β/4 − y'(9/16) = 19β/112. Since 19 > 14, 19β/112 > β/8 = y/2 at each of β = 2, 4, 8.

This feasible moment lies outside [0.032, y/2]. The listed relaxation therefore fails the location test at every positive width. The square row evaluates to −1 on both supports of the mixture, so it removes this witness. The note's next sentence keeps stronger spatial identities and further RP planes open. That scope is right.

## 4. U(1) outer intervals contain zero — HOLDS

PROVED in the note, CHECKED here. On S¹ the same one-spin identity has coefficient n = 1, so m ≤ 16s/(1+16s) and r ≤ u ≤ 16s/(1+16s). Then y' ≤ s², while y' > −s/16 for every finite r < 1. At s = β the true Δy therefore lies in [β/4 − β², β/4 + β/16]. At β = 4 this is [−15, 5/4]. At β = 8 it is [−62, 5/2]. Both contain 0. They are one-spin outer bounds. They do not identify the true U(1) flow with zero, and they do not put zero in the feasible set of a stronger SDP. The note says both of those limitations.

## Does any failure reject more than the system tested?

No.

The physical bound rejects sound enclosures of the true law of this averaged block at β = 2 for 0 < s ≤ 6/5. A true value outside [0.032, y/2] stops every sound truncation of that law. It does not stop another block, the stiff point s = β = 2, or the β = 4 and β = 8 members on their own.

The location failure rejects the moment system named in section "A finite spatial and temporal SD test": Gram, time-site RP, endpoint gauge SD, the stated fine-link rows, and the one even-time plaquette row. Joining the witness to any point that remains after adding only r ≥ 0 still leaves the feasible image outside the window. That sentence stays inside this relaxation. The square row, further fine spatial identities, and further RP planes are left open in the note, and the argument really does leave them open.

## First unproved step

The note's step is stated correctly. At s = β = 2 the tested curvature is r = u − 2 C_π. The even-time two-pin SD identity is exact: C_π = A + M_force, with A the local gradient overlap and M_force the correlation of the Wilson score against the whole-box alternating sum. So u − 2 C_π and u − 2(A + M_force) are the same number. The proved norm bounds are |A| ≤ 5/2 and |M_force| ≤ B √(N C_π), with B = 39 + 36β + 6s (equal to 39 + 42β at s = β) and N = 256. Those bounds, and the 2×2 Gram bound they imply, hold for every C_π in [0, N] by taking A = 0 and M_force = C_π. They do not decide r against 2/3. A proof of u < 2/3 would also decide it, and that proof is not in the note. The hot/cold tables are consistent with a miss and are not a proof.

This comparison is the first gate of the crux for this block. An upper bound r < 2/3 puts the true Δy above y/2 at β = 2 and s = β, which ends every sound enclosure of this block. A lower bound r ≥ 2/3 still leaves the upper endpoint 4/125, the width 8/125, the same enclosure at β = 4 and at β = 8, and a U(1) interval from that same truncation. The row 1851 question is that whole package. The signed Wilson bound is the first missing comparison inside it.

The weak-side return and the transport to the neutral seed are cited as open. They are not the first missing step for the stiff block.

RESULT: All four PROVED claims HOLD: tree calibration with G = 1/4 and y'_tree = β/4; the true SU(2) window of this block fails at β = 2 for every 0 < s ≤ 6/5 because Δy ≥ 21/80 > 1/4; the listed two-pin SD and time-site RP system fails the location test at s = β for β = 2, 4, 8 because the feasible Δy is at least 19β/112 > y/2; the U(1) outer intervals [−15, 5/4] and [−62, 5/2] contain 0. No claim failed. No failure rejects more than the exact system tested. The first unproved step is stated correctly and is the first gate of the crux: a signed Wilson bound deciding u − 2C_π against 2/3 at β = 2 and s = β for this block. The width, the upper endpoint, β = 4, β = 8 and the same-truncation U(1) twin remain open if that comparison is at least 2/3.
