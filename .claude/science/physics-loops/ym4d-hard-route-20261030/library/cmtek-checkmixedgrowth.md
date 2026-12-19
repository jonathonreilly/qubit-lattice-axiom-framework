# Row 2304: check of row 2296 (library/cmtej-mixed-growth.md), mixed Theta/X growth

Checker: Claude Opus 5.5 (Claude Code subagent on the laptop), 2026-12-06. This is the first check
by a second model. It is not independent of the note in the sense of a separate formalization: it
re-derives the note's steps by hand and reads the pinned sources. No part of the analytic argument was
compiled in Lean by me (see "Lean" below).

Sources read (fresh blobless clones, pinned):
- October release `yang-mills-group/OpenAI-YM-20261028` at `3456e5e75cf8d4cd558955a5c7638fba2d68f464`.
- Adapter `yang-mills-group/YM` at `319ecd5274241200b27bb5b143a59133fd670ea6`, folder `submissions/openai-20261028`.
- Clone location (scratch): `.../scratchpad/cmtek-src/{oct,adapter}`.
- Note read in full (256 lines); R2296.lean and R2296.log read.

## C1. Section 3: uniform whole-slab bound and phase transfer — HOLDS

Source declarations, quoted (CITED, file:line at the October pin):

- `YM/OS/Slabs.lean:111-113`
  `def AllCopy := ∀ (D : ℕ) (R : ℝ), ∃ C : ℝ, ∃ A : ℕ, 0 < C ∧ ∀ (w : L.Word) (d : ℝ≥0), constrained D R w → Slab a d w → ∀ r : ℝ, 0 < r → r ≤ 1 → buffer a r d w → ‖P.place d w‖ ≤ radius C A w r`
  with `radius C A v r = C^v.length * ((v.length:ℝ)/r)^(A*v.length)` (line 109),
  `constrained d R v := ∀ i ∈ v, i.2.1 ≤ d ∧ ‖i.2.2‖ ≤ R` (line 31),
  `buffer r d w := spaced r (positions w) ∧ ∀ p ∈ w, r ≤ p.1 a ∧ p.1 a ≤ d - r` (lines 21-22),
  `spaced r x := ∀ i j, i ≠ j → r ≤ cubedist (x i) (x j)` with sup-norm `cubedist`
  (`YM/Space/Configurations.lean:51,70`).
  Quantifier order: D, R, then C, A, then the word (hence its length n and its labels). The constants
  are fixed before arity and word. This is the order the note needs.
- `YM/Work/B11.lean:60-73`, `theorem phase_cap ... (h : A.AllCopy) (D : ℕ) (R : ℝ) : ∃ C : ℝ, ∃ B : ℕ, 0 < C ∧ ∀ (i : P.X) (T : Table L), P.receives T i → ∀ w : L.Word, constrained D R w → ∀ r : ℝ, 0 < r → r ≤ 1 → spaced r (positions w) → ‖T.expect w‖ ≤ Spread.radius C B w r`.
  Constants before the character, the receiving table, and the word. Proof: `packed` (translate into a
  unit-padded slab, lines 30-45), `char_norm` (a star character is norm-contracting, lines 53-56),
  `slot_norm` (compression is norm-contracting, lines 47-51), then `AllCopy`.
- `YM/Phase/Mixture.lean:136-148`: `Selection.Certificate` has `lengths : Spread.Laws C.unselected P`,
  `chosen (i) : C.space.receives (C.ensemble i) i`, `states i : (ensemble i).Hierarchy`,
  `sym i : R.Oriented (ensemble i)`, `retains i d : null d = S.null d`, `goes : Spread.Laws C.slabs P`.
  `Spread.Laws.cap : P.AllCopy` (`Slabs.lean:153-154`). `Final.phase.phase` is that certificate
  (`YM/Spec/Closed.lean:45-47,64-73`).
- `Capped`, `YM/Euclid/Table.lean:97-99`:
  `def Capped := ∀ n (d : Caps n) (v : L.Vector d) (j : ℕ), ∃ A : ℕ, ∃ C : ℝ, 0 ≤ C ∧ ...`
  Constants after arity, label vector and derivative order, as the note says. The Bid statement
  `B11` (`YM/Bid/Phase.lean:104-106`) only concludes `OneCap (p i)`, also per fixed word
  (`OneCap`, lines 97-98). The stronger `phase_cap` is the internal lemma used to prove it.
- Build status (CITED): `verification/declaration-usage.tsv:247919` lists `YM.Work.B11.phase_cap` as used
  in the verified closure. `verification/build.log` ends with
  `DECLARATION_SCAN declarations=249713 directSorryAx=0 projectAxioms=0`.
- Identification of the kernel (CITED, definitional): `HierarchyBridge.lean:37`
  `correlation s v x := S.useAt (spectator F s) x v`; `spectator U (some i) = U.α.ensemble i := rfl`
  (`YM/OPE/Eye/Views.lean:29`); `useAt x v := S.classMoment T (fun i => (v i).1) x fun i => (v i).2`,
  `classMoment d x := (T.value d x).compLinearMap fun i => S.representative (d i)`
  (`YM/Euclid/Lift.lean:58-69`); `readAt : S.expect (realize v x) = S.read x v`
  (`YM/Euclid/Words.lean:103`). So `K_{i,v}(x) = T_i.expect (realize t x)` with `t j = ⟨4, S.representative 4 (v j)⟩`.
  `S.representative d` is a linear map (it is an argument of `compLinearMap`).
- Coordinates (CITED): adapter `Coordinates.lean:57-68` `pointEquiv_cube : cubedist (pointEquiv x) (pointEquiv y) = ‖x - y‖`;
  `SpacetimeDim d := Fin (d+1) → ℝ`, `NPointDomain d n := Fin n → SpacetimeDim d`
  (`YangMills/OSRecon/Vendored/Spacetime.lean:57,63`), so slot norm and joint norm are both the max norm.
- The adapter already does this for the constant word (CITED): `ArityGrowth.lean:20-48`
  `scalarKernel_all_arity_bound` calls `Work.B11.phase_cap F.α.space F.phase.phase.lengths.cap 4 ‖v‖`
  **before** `n` is introduced, then `chosen F.α.atPoint`. Its review log
  (`evidence/release-2026-11-05/review/review-ArityGrowth.log`) reports
  `[propext, Classical.choice, Quot.sound]` for `scalarKernel_all_arity_bound`,
  `targetKernel_all_arity_bound` and `E0_prime_growth`.

Re-derivation (PROVED, by me, from the quoted statements). Take `D = 4`,
`R = max(‖u_Θ‖, ‖u_X‖)` with `u_a = S.representative 4 a`. Apply `phase_cap` once to get `K, A`.
For any `i`, any `n`, any `v ∈ {Θ,X}^n` and any `x` with `spaced r x`, `0 < r ≤ 1`, the word `realize t x`
is `constrained 4 R`, `spaced r`, and `chosen i` supplies `receives (ensemble i) i`. Hence
`|K_{i,v}(x)| ≤ K^n (n/r)^{An}`, which is (3). The only change from the Lean-checked scalar proof is the
token vector `t`; the constants do not depend on it. The note's proof never uses `Capped`, `OneCap` or
`B11.answer` where uniformity is needed: the only occurrence of `Capped` (note line 57) is a contrast.
The second route via `Almanac.copy` (`YM/EveryPhase/Pack.lean:202-206`) also has `∃ C₀ Q, ∀ i w ...`
order. I agree with it, but the main bound does not need it.

## C2. Section 4: Taylor step, seminorm index 5 + A + h, factorial trade — HOLDS

Re-derived (PROVED, by me). Setting: `n ≥ 2`, `x` with distinct slots. `d` is the uncapped minimum pair
distance in the max norm, `δ = min(1,d)`, `M = ‖x‖` (joint max norm), `b = A + h`, `ℓ = bn`, `L = (5+A+h)n`.

1. Kernel: (3) with `r = δ` gives `|K_{i,v}(x)| ≤ K^n n^{An} δ^{-An}`.
2. Diagonal point: take a closest pair `(j,k)` with `‖x_j‖ ≤ ‖x_k‖` and set `a = x` with slot `j` replaced
   by `x_k`. On the segment from `a` to `x` only slot `j` moves, inside the closed ball of radius `‖x_k‖`.
   Some unchanged slot reaches `M` (if slot `j` reaches `M`, then so does `x_k`). So `‖y‖ = M` on the whole
   segment, and `‖x − a‖ = d`.
3. Flatness (`ZeroDiagonalSchwartz`: all jets vanish on every `x_i = x_j`) gives `g^{(m)}(0) = 0` for `m < ℓ`,
   where `g(t) = f(a + t(x − a))`. The integral remainder gives
   `|f(x)| ≤ d^ℓ/ℓ! · sup_seg ‖D^ℓ f‖ ≤ d^ℓ/ℓ! · 2^L P_{n,s_h}(f) (1+M)^{-L}`. This uses `ℓ, L ≤ n s_h`,
   which holds.
4. `d^ℓ δ^{-An} ≤ 2^ℓ (1+M)^ℓ`. If `d ≤ 1`, the product is `d^{hn} ≤ 1`. If `d > 1`, then `δ = 1` and `d ≤ 2M`.
5. `L − ℓ = 5n` and `(1+M)^{-5n} ≤ ∏_j (1+‖x_j‖)^{-5}`, which integrates to `W^n`. `W` is finite because `5 > 4`.
6. `n^{An}/ℓ! = n^{-hn} · n^{ℓ}/ℓ! ≤ e^n n^{-hn} ≤ e^n (n!)^{-h}`. Here `n^ℓ/ℓ!` is one term of the series
   for `e^n`, and `n! ≤ n^n`.
7. Total: `∫|K f| ≤ (K e 2^{A+h+s_h} W)^n (n!)^{-h} P_{n,s_h}(f) ≤ β_h^n (n!)^{-h} P_{n,s_h}(f)`, with `β_h`
   as in (6) of the note. For `n = 1`: (3) at `r = 1`, and `s_h ≥ 5`. For `n = 0`: `S_∅(f) = f(0)`
   (`Basic.trivial`). Constants: `α = 1`, `s_h = 5 + A + h`, `γ = −h`. They depend on `h`, `K`, `A`, `W`, and
   not on `i`, `n`, `v` or `f`.

The `h`-free statement (5) (`s = max(5, A+1)`, `γ = A`) is exactly the adapter's Lean-checked
`E0_prime_growth` (`ArityGrowth.lean:91-157`) with the mixed `K`. Its pointwise lemma
`norm_smul_le_prod_centerWeight_of_affine_flat` (`ImportedDiagonalFlatBounds.lean:282-330`) bounds
`‖K X • f X‖` pointwise. Applied to the real kernel `|K_{i,v}|`, it gives the absolute integral
`∫|K f|`, as the note says. Measurability: `T_i` is `Smooth` on `conf` (`Hierarchy.smooth`), and the
kernel is zero off `conf`, which is open.

Guide only (not a proof step): an exact-integer Python check of `n^{An}(n!)^h ≤ (2.71828)^n ((A+h)n)!` for
`A,h ≤ 6`, `n ≤ 12` (588 cases) found 0 violations. Script:
`.../scratchpad/cmtek-checkmixedgrowth/factorial_guide.py`.

## C3. Section 5: RP, clustering, rotation costs — HOLDS (ARGUED and re-derived; no formal proof)

- RP (ARGUED, checked line by line by me). Each phase table is a `Hierarchy` (`Certificate.states i`). A
  `Hierarchy` includes `onTests : RPSmear` (`Words.lean:128-149`). `RPSmear` gives integrability and
  Gram nonnegativity for `PastTest`s, whose tests are `Test n = TestFunction (patch n)` with
  `patch n = conf n` (`YM/Euclid/Test.lean:17-18`). So they are compactly supported away from all
  diagonals, with all times positive. Both tags are real and even under time reflection.
  `trace_real` (`Centered.lean:69-71`) and `Tensorial` (`Stress.lean`) cover this. Lean `R2296.signs`
  and my `R2304.coefs` check the finite sign pattern (source time index 3). Approximation of a flat
  positive-time Schwartz test: an outer cutoff, then excision of `ε`-neighbourhoods of the internal
  diagonals. A cutoff derivative costs `ε^{-j}`, against jets of order `O(ε^M)`. This converges in
  `P_{n,s}`. The reflected product is flat across the blocks, because the supports lie in opposite open
  half-spaces. Continuity from (1) carries the nonnegative finite Gram sum to the limit. I found no gap.
- Clustering in each character (ARGUED). Unique heat vacuum in every phase chamber:
  `EveryPhase.every : (L.chambers i).UniqueHeat` (`YM/EveryPhase/Vacuum.lean:146-152`). The `Almanac`
  comes from `constructed`. A signed axis permutation maps `X` to `±(J_{ππ} − J_{π'π'})`, another bounded
  raw label, so finitely many label sets suffice. Domination for the shifted test uses the adapter's
  affine-flat lemma, which is uniform in the shift. No rate is given. The barycentric `none` table is
  not shown to cluster, as the note says.
- Rotation costs (PROVED by me). `Tensorial`: `act K (J_ab) = Σ K_ia K_jb J_ij`, so
  `U·X = Σ (U_a1 U_b1 − U_a2 U_b2) J_ab`. The coefficient ℓ1 sum is at most `‖col1‖_1^2 + ‖col2‖_1^2 ≤ 4 + 4 = 8`,
  because a unit vector in R^4 has ℓ1 norm at most 2. Because `S.representative 4` is linear,
  `‖rep(U·X)‖ ≤ 8 max_ab ‖rep J_ab‖`. This is one raw cap. The max-norm operator norm of `U` is the maximum
  row ℓ1 norm, at most 2. So the pullback costs `2^{k'+ℓ'}` in `p_{k',ℓ'}` and `2^{2ns}` in `P_{n,s}`, and
  `δ(Ux) ≥ δ(x)/2` costs `2^{An}` in (3). `Oriented` (`Stress.lean:46-48`) is covariance under all of
  `Ortho` (O(4)) in each phase. Scope remark: span{Θ, X} is not O(4)-invariant, so O(4) covariance holds
  for the full ten-component stress multiplet. The same proof covers that multiplet with
  `R = max over the ten reps` (§3, "any bounded raw-label set"). The note says this.
- Independence of `X` (not load-bearing, PROVED as stated). Axis permutations give `J_aa` all equal.
  The 3-4-5 rotation gives `25·U X = −7(J11 − J22) + 24(J12 + J21)`, which the Lean kernel checked.
  Then `J_ab = 0` for `a ≠ b`, conservation gives `∂J_diag = 0`, so `∂Θ = 0`. That makes `traceTwo`
  constant, which contradicts the positive `r^8 log^2` limit.

## C4. Section 6: the two counterexamples — HOLDS

- Single direction (PROVED). `φ = Σ_j a*⊗…⊗b*_j⊗…⊗a*` vanishes on `a^{⊗n}` and equals 1 on each word with
  one `b`. Pencil `[z]` coefficient = sum over slots (multilinearity). A polydisc Cauchy bound recovers
  specified-slot coefficients. The note correctly separates the two kinds of data.
- Gap counterexample (PROVED, re-derived). `AΩ = BΩ = e_1`, so all two-point functions equal
  `e^{-mt}`. All matrix entries of `A`, `B` and `e^{-uH} = P_Ω + e^{-mu}(1 − P_Ω)` are nonnegative in the
  basis, so the path `e_0 → e_k → e_0` gives a lower bound `e^{-mL_k} b_k` on `supp f_k`. The Lean
  kernel checked `⟨e_k, A^k e_0⟩ = 1` for `k ≤ 6` (`R2304.top_coefficient`). This is a guide for the
  path count; the general fact is the unique monotone path. Given `s, α, β, γ`, pick `k ≥ s`, `k > γ`,
  `k > β`, `(k/β)^{2k+1} > α`. Then `k^n (n!)^k (1+P_{n,k}) > α β^n (n!)^γ P_{n,s}`, using monotonicity
  of `P` in `s` and `n! ≥ 1`. The `b_k` are fixed before `(s, α, β, γ)`, so one model defeats every
  constant set. The all-`A` scalar family satisfies E0' with `s = 5`, `γ = 0`. The note's statement of
  what the example omits is accurate.

## C5. Scope — HOLDS, with two clarifications (no change to the math)

What is proved (PROVED by the note, re-derived here; analytic steps are written deductions, not Lean). For
the October construction at the pins, every character `i` (selected `i*` included) and the `none`
table (by averaging the pointwise majorant), one set of constants satisfies the following for every
arity `n`, every word `v ∈ {Θ, X}^n` and every `f ∈ ZeroDiagonalSchwartz 3 n` (joint max norm):
`∫|K_{i,v} f| ≤ β_h^n (n!)^{-h} P_{n,5+A+h}(f)` for each fixed `h ≥ 0`. The same holds with `X`
replaced by any finite set of bounded-degree labels, in particular all `J_ab`. On that domain the
families also satisfy RP (per phase), clustering without rate (per phase), translation, permutation
symmetry, reality, and O(4) covariance with transformed tensor indices (full multiplet).

Clarification 1 (domain). OS-II E0' and the adapter's `OSArityLinearGrowthCondition`
(`YangMills/OSRecon/Growth.lean:90-107`) are stated on diagonal-flat tests. So on the OS domain the
growth clause for the mixed stress family is closed. (7) is needed only if T0 asks for full-Schwartz
Schwinger distributions or for the identification of the October contact terms. "First open" is the
note's ordering (ARGUED), not a theorem.

Clarification 2 (what stays open).
(a) No Lean proof of the mixed statement. The scalar case is Lean-checked; the mixed case changes only
the token vector in `ArityGrowth.lean`. Nobody has compiled that port. I could not build it: no
prebuilt October/adapter tree exists on the Mini or the laptop.
(b) No tensor-valued OS record exists. The adapter's `OsterwalderSchraderAxioms` is scalar, so mixed
O(4) covariance has no formal home.
(c) Clustering of the barycentric `none` table.
(d) The contact extension (7) and the Wilson-smear regulator identification (§7).
(e) Uniformity over field families of unbounded degree: `K, A` depend on `(D, R)`.
(f) The mass gap. The proof uses no gap, and clustering has no rate.

## Lean

Lean 4.36.0 (commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`) on the Mac mini at 61 percent free memory,
`~/.elan/bin/lean -j1 -M 4000 R2304.lean`, folder `/Volumes/SANDISK SSD/lean-replay/r2304`, exit 0.
File and log: `.../scratchpad/cmtek-checkmixedgrowth/R2304.lean`, `R2304.log`. Only `decide`. What the
kernel checked:
- `orth`: `U^T U = 25 I` for the scaled 3-4-5 rotation in the (1,2) plane.
- `coefs`: 25 × the coefficients of `U·X` are `J11: −7`, `J22: 7`, `J12 = J21: 24`, zero on axes 0 and 3.
- `abs_sum`: the absolute coefficient sum is `62/25 ≤ 8`.
- `row_l1`: the row ℓ1 norms are `≤ 2·5`.
- `top_coefficient`: `(A^k e_0)_k = 1` for `k ≤ 6` (truncated chain).
- `exponents`: `L = ℓ + 5n` and the sum of exponents, for `A, h, n < 8`.
- `weight_exponent`: `4 < 5`.

```text
'R2304.orth' depends on axioms: [propext]
'R2304.coefs' depends on axioms: [propext]
'R2304.abs_sum' depends on axioms: [propext]
'R2304.row_l1' depends on axioms: [propext]
'R2304.top_coefficient' depends on axioms: [propext]
'R2304.exponents' does not depend on any axioms
'R2304.weight_exponent' does not depend on any axioms
```

These are finite instances only. None of the analytic inequalities (3)-(6) was checked by a kernel.

RESULT: C1-C4 HOLD and C5 HOLDS with two scope clarifications. I re-derived the steps by hand against
the pinned sources: `AllCopy` and `B11.phase_cap` fix their constants before the arity, the word and the
character, and `Capped` is never used where uniformity is needed. This PROVES (written proof, not Lean)
mixed {Θ, X} growth `β_h^n (n!)^{-h} P_{n,5+A+h}` on diagonal-flat joint tests, uniform in the phase.
Per-phase RP, clustering and the O(4) costs are ARGUED soundly, and the §6 counterexamples are correct.
Nothing failed. First unproved steps: a Lean port of the mixed bound, and a tensor-valued OS record.
Beyond the OS flat domain, the contact inequality (7) stays open.
