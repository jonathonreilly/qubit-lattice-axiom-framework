# Row 2344: the SU(2) seed and its consumer in the Lean kernel

Status: done 2026-12-08. Author: Claude Fable 5.2 (laptop agent; Lean on the Mac mini).
Not checked by another model. Record read at `~/ym4d-lead/clone` commit 1dd8c30c64b5.

Labels: PROVED (Lean kernel) = the Lean 4.33.1 kernel accepted the proof term; I report the
axiom list. CHECKED (by me) = I read the definitions and compared them with the prose.

## 1. Result in one paragraph

The seed is now a Lean proposition, and Reduction R-E of row 2214 is a kernel-checked theorem.
`GapChain.KernelSeed.su2_fixed_observable_gap_of_seed` says: for every (L, M, g0) of the
fixed-observable limit and every integer r >= 1, `SeedSA L M g0 r` gives SU(2) witnesses with
every cutoff `K j` in the entrance set `A r`, `HasMassGap` at `gapRate (2^15 * r)` and
`HasUniqueVacuum`. The chain closes. No named Prop is left open inside the consumer. No
`sorry`, `admit`, `native_decide` or new axiom is used. The axiom list of every new theorem
is `[propext, Classical.choice, Quot.sound]`. The only open input is the seed itself. This
run proves no estimate on the seed.

## 2. Files

Folder `cmteu-kernel-seed/` (next to this file):

| File | SHA-256 prefix | Content |
|---|---|---|
| `GapChain/SeedStatement.lean` | f234ca0f53ad92e8 | `Phi2`, `entranceSet` (the set A r), `SeedSA`. Statement only, 3 definitions, no proof. Imports `GapChain.Stage0` only. |
| `GapChain/SeedContraction.lean` | 349372f14d62a03e | Step S, Step W (equation (2), constant 70), iteration, dyadic telescope, P1 at Q = 512. Abstract `TorusData`. Imports `GapChain.CubicDefect` only. |
| `GapChain/SeedConsumer.lean` | f4ced00c79165b19 | Wilson bridge, P5, P6, P7 and the top theorem. Imports `Offset`, `CubicSeed` and the two files above. |
| `GapChain/SeedCheck.lean` | 52cd9a7c0cf83dc7 | `#print` and `#check` of the statements, for the statement check. Proves nothing. |
| `build.sh`, `try.sh` | | The build script and the test-compile script. |
| `logs/` | | `build.log` (times and free memory at each launch) and the Lean output of the new modules, of `Offset` and of `CubicSeed`. |

The statement, as the kernel prints it (`logs/SeedCheck.log`, verbatim):

```
def GapChain.KernelSeed.Phi2 : ℝ → ℕ → ℝ :=
fun β D => 16 * Real.log (Wilson.partition β fun x => D) - Real.log (Wilson.partition β fun x => 2 * D)
def GapChain.KernelSeed.entranceSet : ℕ → ℕ → ℝ → ℕ → Set ℕ :=
fun L M g₀ r => {k | Phi2 (betaAt L M k g₀) (r * L ^ k) ≤ 1 / 100}
def GapChain.KernelSeed.SeedSA : ℕ → ℕ → ℝ → ℕ → Prop :=
fun L M g₀ r => (entranceSet L M g₀ r).Infinite
```

The consumer, as the kernel prints it (`logs/SeedCheck.log`, verbatim):

```
su2_fixed_observable_gap_of_seed : YangMills.FixedObservableLimit fun L M g₀ =>
  ∀ (r : ℕ),
    1 ≤ r →
      SeedSA L M g₀ r →
        ∃ K v ν S X₂ X₄,
          (∀ (j : ℕ), ↑(K j) ∈ entranceSet L M g₀ r) ∧
            FixedObservableWitnesses L M g₀ K v ν S X₂ X₄ ∧
              HasMassGap (YangMills.Construction.LimitTheorem.centredOf S) (gapRate (2 ^ 15 * r)) ∧
                HasUniqueVacuum (YangMills.Construction.LimitTheorem.centredOf S)
```

## 3. Build

Machine: the Mac mini, folder `/Volumes/SANDISK SSD/lean-replay/r2344` (`src/`, `out/`, `logs/`).
Nothing was written into the built release or into any shared fixture.
Toolchain (queried in the release folder): `Lean (version 4.33.1, arm64-apple-darwin24.6.0,
commit 819816b2e0a3bf405af45ae5c7af2491d8f5bee6, Release)`. Release
`~/ym4d-papers/sa-ym4-lean-full` at 3932084a9b82fc79466b4a2faad9ec032b637445. Mathlib
0df444a360eaa60ab8c11dca51a86af692955474 (its `lake-manifest.json`).

Recipe: the one of `~/lean-runs/cubic1930/build.sh` (row 1930), one module at a time in import
order, nice 15, each launch only at 40 percent free memory or more. For each module M the
script `build.sh` runs, from the release folder:

```
nice -n 15 ~/.elan/bin/lake env sh -c 'LEAN_PATH="$LEAN_PATH:$S/out" lean -R "$S/src" \
  -o "$S/out/GapChain/M.olean" -i "$S/out/GapChain/M.ilean" "$S/src/GapChain/M.lean"'
```

Commands run (S = the r2344 folder):

```
./build.sh SequenceLemma LemmaM1 TheoremS Wilson Transfer Periodic Trace Assembly Stage0 Stage2 \
           Stage3 Stage3b Stage4 Final Purity PurIo Offset CubicDefect CubicSeed   # 04:56:38Z-05:25:04Z
./build.sh SeedStatement SeedContraction SeedConsumer                               # 05:25:22Z-05:30:41Z
./build.sh SeedConsumer                                                             # 05:31:06Z-05:33:28Z (final source)
./build.sh SeedCheck                                                                # -05:35:53Z
```

- The 19 base modules are the committed sources (17 of `lean/gapchain/GapChain/`, 2 of
  `ym4d-term/GapChain/`). The SHA-256 of their concatenation on the Mini equals that of the
  clone (prefix 4fc53dc0d6f0fab9). All 19 compiled with exit code 0. This includes `PurIo` and
  `Offset`, which the row 1930 build folder did not contain.
- Free memory at each launch: 47 to 66 percent (`logs/build.log`); 46 to 48 percent at the test compiles.
- All four new modules compiled with exit code 0. The final `SeedConsumer` build has no
  warning. (The first build had one deprecation warning for `Set.mem_setOf_eq`; I replaced
  the name and added two small lemmas, then rebuilt.)
- Test compiles before the base build ended used `try.sh`. It writes to `out-t/` only.
  First test of `SeedContraction`: one error (a `ring` after `field_simp` had no goal left).
  I deleted that line. No other proof step failed.
- Source scan: `grep -n "sorry\|admit\|native_decide\|implemented_by\|^axiom\|unsafe" Seed*.lean`
  returns nothing.
- The base module `Stage0` contains the release-skeleton `sorry` declarations that earlier
  receipts report. No new theorem depends on them; the axiom lists below contain no `sorryAx`.

### Verbatim `#print axioms` output

`logs/SeedContraction.log` (complete file):

```
'GapChain.purity_finite' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.BoxSpectrum.purity_step' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.BoxSpectrum.drop_nonneg' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.BoxSpectrum.drop_contract' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.four_step_arith' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.FourAxis.contract' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.TorusData.fourAxis' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.TorusData.phi_nonneg' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.TorusData.phi_double' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.TorusData.phi_iter' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.TorusData.phiQ_dyadic' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.TorusData.phiQ512_of_phi' depends on axioms: [propext, Classical.choice, Quot.sound]
```

`logs/SeedConsumer.log` (complete file):

```
'GapChain.KernelSeed.phi_eq_Phi2' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.KernelSeed.Phi2_eq_cubicDefect' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.KernelSeed.Phi2_nonneg' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.KernelSeed.cubicDefect_of_Phi2' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.KernelSeed.exp_three_tenths' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.KernelSeed.purity_of_cubicDefect' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.KernelSeed.passing_of_entrance' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.KernelSeed.su2_fixed_observable_gap_of_seed' depends on axioms: [propext, Classical.choice, Quot.sound]
```

`logs/SeedStatement.log` is empty (three definitions, no theorem).
The reused base theorem, from this run's `logs/Offset.log`:
`'GapChain.Offset.su2_fixed_observable_gap_of_infinite_passing' depends on axioms: [propext, Classical.choice, Quot.sound]`
(printed over three lines in the log).

## 4. Table: prose step -> Lean declaration

All Lean entries are PROVED (Lean kernel). "abstract" means: proved for every `TorusData`
(spectra per box, exchange of time with one spatial axis), then used for the Wilson
`torusData β hβ`.

| Prose step (source) | Lean declaration | Note |
|---|---|---|
| Input: Z(x) = Tr T^{x_i}, positive trace-class T, each direction (row 2080 "group scope", GL8; row 2206 (I1)) | existing `Wilson.Assembly.torusData`, `torusData_weight`; `TorusData.cross` | Reused. The other three directions come from `cross` (kernel-checked from `Wilson.partition_permute`). The hand "axis permutation" step of row 2206 is therefore not needed. |
| Step S, combinatorial: 1 - P' = 2 sum_{j<k}(p_j p_k)^2 / P^2 <= (1-P)^2 / (2 P^2) | `purity_add`, `purity_finite`, `BoxSpectrum.purity_step` | Stated without normalisation: 2 (S2^2 - S4) <= (S1^2 - S2)^2 for the power sums S_m = 1 + sum ratio_i^{m t}. Induction on the number of levels, then a limit. Multiplicities are counted by the list. |
| Step S: a_i >= 0 | `BoxSpectrum.drop_nonneg`; `TorusData.fourAxis` (n0..n3) | abstract |
| Step S, analytic: z <= 1/12 gives a_i(D_i y) <= (11/20) z^2 | `drop_real`, `BoxSpectrum.drop_contract`; `TorusData.fourAxis` (c0..c3) | Same constants 1/12 and 11/20. Different inner route, see section 5 item 8. |
| Step W: A(x) = 8a_1 + 4a_2 + 2a_3 + a_4; a_i(2x) <= c0 A(x)^2; A(D_i x) = 2A(x) - 16a_i(x) + a_i(2x); A(x_k) <= (41/40) 2^k s | inside `FourAxis.contract` and `four_step_arith` | The identities are discharged by `linarith`/`ring` on the 16 instances; they are not separate lemmas. Intermediate constants 201/100, 405/100, 82/10 in place of (41/40) 2^k. |
| Equation (2): A(x) <= 1/100 gives A(2x) <= 70 A(x)^2, any four periods >= 3 | `FourAxis.contract` | abstract; constant 70 as in the record |
| (2) on cubes: Phi_2(D) <= 1/100 gives Phi_2(2D) <= 70 Phi_2(D)^2 (row 2206 form of row 2080 (1), brief item (a)) | `TorusData.phi_double`; `TorusData.phi_nonneg` | `phi n = 16 log W(n^4) - log W((2n)^4)` (existing `TorusData.phi`) |
| s_k <= s_0 (70 s_0)^{2^k - 1} | `TorusData.phi_iter`: phi(2^k D) <= (7/10)^{2^k} / 70 | from s_0 <= 1/100 |
| Dyadic telescope d_{2^h} = sum_{k<h} 16^{-k-1} s_k (row 2080 line 74) | `TorusData.phiQ_double`, `TorusData.phiQ_dyadic` | Phi_{2q}(n) = 16 Phi_q(n) + phi(q n); Phi_{2^h}(n) <= ((16^h - 1)/15) eps |
| P1 at T = 64 D, Q = 512: Phi_512(64 D) <= 2^36 (7/10)^64 / 1050 <= 511*3/20 (brief item (b)) | `TorusData.phiQ512_of_phi`; `KernelSeed.cubicDefect_of_Phi2` | Lean bound ((16^9 - 1)/15) (7/10)^64 / 70, checked by `norm_num` in the kernel |
| Row 2080 (1) in the form d_q(D) <= 1/1600 gives d_q(2D) <= 1200 d_q(D)^2, general q, Q | not formalized | Not needed by R-E. The work is done by `phi_double` and the dyadic telescope. |
| Step C: p nonincreasing in each period; d_Q(2^k D) <= s_k/15 for all Q >= 2; (1a), Hoelder; P1 for T not a multiple of D | not formalized | Not needed: R-E uses only T = 64 D and Q = 512 = 2^9. |
| P2, P3, P4 (Q = 256 CUB threshold, rounding, account sizes) | not formalized | Not on the R-E path. |
| P5: cubicDefect(beta, 512, n) <= 511*3/20 gives purity >= 457/625 on the cube 512 n at u = n (brief item (c)) | `KernelSeed.purity_of_cubicDefect`, `exp_three_tenths` | Uses existing `thermal_le_phiQ`, `phiQ_eq`, `neutralTail_of_wilsonThermal`, `Stage4.neutralTail_iff_sectorWeight`, `Stage4.cubeFluxSpectrum`, `Purity.purity_eq_sectorMoments`. Surrogate: exp(3/10) <= (40/37)^4 <= 625/457 in place of 9989/7400. |
| P6: side / 512 = n exactly; 1024 divides l = 2^15 r; 4 divides the side | inside `purity_of_cubicDefect` (`Nat.mul_div_cancel_left`) and the top theorem (`⟨32 * r, by ring⟩`) | |
| R-E, one cutoff: k in A_r gives k in passingCutoffs(2^15 r) | `KernelSeed.passing_of_entrance` | With the two side conditions 0 < beta_k and 3 <= r L^k; see the repair in section 6. |
| P7, quantifiers; Reduction R-E (brief item (d)) | `KernelSeed.su2_fixed_observable_gap_of_seed` | Applies `Offset.su2_fixed_observable_gap_of_infinite_passing` to A_r minus finitely many cutoffs. |
| "Sufficient form of the entrance" (thermal sums <= 1/3000) | not formalized | Not part of the consumer. |
| Link statement to the record | `KernelSeed.Phi2_eq_cubicDefect` (Phi2 beta D = cubicDefect beta 2 D), `phi_eq_Phi2`, `Phi2_nonneg` | |

## 5. Where the Lean statement differs from the prose

1. Partition function. `Wilson.partition β n` is the integral of `exp(-β * action)` against
   product Haar probability on the links of the periodic torus with sides `n : Fin 4 → ℕ`;
   `action` is one copy of `1 - Re tr U_p / 2` per geometric plaquette (`Wilson.lean`
   125-161, `action_eq_geometric`). `fun _ => D` is the torus D^4. No twist. This is the
   record's "full untwisted Z". CHECKED (by me). Per-plaquette constants cancel in `Phi2`
   only in the prose; the Lean definition fixes one normalisation, so nothing is left to choose.
2. Logarithm. `Real.log` is the natural logarithm, with the junk value `log x = log |x|` for
   x <= 0 and `log 0 = 0`. Harmless: `Wilson.partition_pos` gives Z > 0 for every β and all sides.
3. Division. The only real divisions are by numerals (`1/100`). The only natural-number
   division is `Γ.side / 512` in the existing `passingCutoffs`. In the consumer the side is
   `2^15 r L^k = 512 * (64 r L^k)`, so the division is exact (proved, `Nat.mul_div_cancel_left`).
4. Sides are natural numbers: `r * L ^ k`, `2 * D`. There is no parity condition on r, L or D
   in the statement or in the proof. `1024 ∣ 2^15 * r` holds for every r.
5. `entranceSet` ranges over all k in ℕ, including k = 0 and the early cutoffs where
   `renormalizedBareCoupling` is not known to be the positive root. There `betaAt` can be 0
   (Lean's inverse of 0), and then Z = 1 and `Phi2 = 0 <= 1/100`. At k = 0 with r <= 2 the
   torus has a side below 3. So early junk cutoffs may belong to A r. Harmless for the seed:
   `SeedSA` asks for an infinite set, and the fixed-observable limit gives the positive root
   at all large k, so only finitely many cutoffs are affected. It matters for one prose
   sentence; see section 6.
6. Coupling range. The contraction is proved for the Wilson torus data at β > 0 (the type of
   `torusData β hβ`), not at β >= 0 as in row 2206. Harmless: the consumer uses it only where
   `betaAt > 0`.
7. Quantifier order. As in the Offset theorem: L0, then L, then M and δ, then g0, then r and
   the seed, then the witnesses K, v, ν, S, X2, X4. The witnesses depend on r. The top
   theorem's L0 is `max L0' 3`, where L0' is the (opaque) bound of the Offset theorem. In the
   Offset proof L0' is itself a maximum with 13, so no L is lost; formally both statements
   are "there is L0".
8. Proof route of Step S. The prose uses e^z - 1 <= z/(1 - z/2). Lean uses Mathlib's
   `Real.exp_bound'` with three terms (e^z <= 1 + z + z^2/2 + (2/9) z^3), which gives
   e^z - 1 <= (169/162) z on [0, 1/12], then -log(1-y) <= y/(1-y). The stated constants 1/12
   and 11/20 are unchanged.
9. Step C is replaced. Lean does not prove that the pressure is monotone, and it does not
   prove d_Q <= s_k/15 for general Q. It uses the exact dyadic telescope for Q = 2^9 and the
   bound phi(2^b * 64 D) <= (7/10)^64/70 for b < 9. The number is the same as in the prose
   up to the term -1 in 16^9 - 1.
10. Conclusion. The Lean conclusion is literally that of the Offset theorem at ℓ = 2^15 r,
    with "∀ j, K j ∈ A" read at A = `entranceSet L M g₀ r`. `gapRate ℓ = (2/ℓ) log(2^18/5041)`.
11. Names. The brief's "A r" is `entranceSet L M g₀ r`. The namespace is `GapChain.KernelSeed`.

## 6. Hand steps that are wrong or incomplete as written, and the repairs

- R-E, row 2214, says "A_r is included in passingCutoffs(2^15 r)". As written this is not
  proved, and the Lean theorem does not state it. The hand proof needs β_k > 0 (transfer
  operator, Lean `torusData`) and r L^k >= 3 (every torus side at least 3, row 2214 section 1
  (iii)). Neither is given for every k in A_r: see section 5 item 5. Repair (PROVED, Lean
  kernel): `passing_of_entrance` carries the two conditions as hypotheses, and the top
  theorem applies the Offset theorem to `entranceSet \ {k | k < max k₀ 1}`. Here k₀ is the
  cutoff from which the release gives the least positive root. The set is still infinite
  (`Set.Infinite.sdiff`), k >= 1 gives L^k >= L >= 3, and the root gives β_k > 0. The
  conclusion "every K j in A_r" is unchanged. The repair costs nothing.
- No other hand step failed. P1, P5, P6 and equation (2) hold as written at the instances
  R-E uses.

## 7. What was not done

- Task 4 (October family, row 2245): not attempted. Reasons: no built October Lean release
  was found on the Mini (no `PublicWilson.lean` within four levels of the worker home or of
  the replay folder; no October entry in `~/ym4d-papers`); the row
  2245 consumer is a long written proof (four-copy trace bound, mesh-first limits, transport
  to the Wightman generator) with period-by-period quantifiers; rows 2260 and 2274 record
  that its hypothesis is on a different family. This is a separate formalization, not an
  extension of the present files. The abstract parts of `SeedContraction.lean`
  (`FourAxis.contract`, `phi_iter`) do not depend on the family and could be reused there.
- The general-ratio statements of row 2080 (1), Step C, (1a) and P2-P4 are not in Lean
  (section 4). They are not needed for R-E.
- Statement faithfulness is CHECKED by me only. Another model should compare section 2 with
  the record. The points to test are section 5 items 1, 5 and 7.

## 8. The first unproved step

`GapChain.KernelSeed.SeedSA L M g₀ r` for one integer r >= 1, at the (L, M, g₀) of the
fixed-observable limit: the set of cutoffs k with

    16 * log Z_{betaAt L M k g₀}((r L^k)^4) - log Z_{betaAt L M k g₀}((2 r L^k)^4) <= 1/100

is infinite. Everything after it is in the kernel. Nothing in this run bears on whether it holds.

RESULT: PROVED (Lean 4.33.1 kernel, axioms [propext, Classical.choice, Quot.sound], no sorry): the seed is stated in Lean (`Phi2`, `entranceSet`, `SeedSA` in `GapChain/SeedStatement.lean`) and Reduction R-E is the kernel theorem `GapChain.KernelSeed.su2_fixed_observable_gap_of_seed`: for all (L, M, g0) of the fixed-observable limit and all r >= 1, `SeedSA L M g0 r` gives SU(2) witnesses on cutoffs in A r with HasMassGap at gapRate(2^15 r) and a unique vacuum; on the way, the contraction Phi_2(D) <= 1/100 => Phi_2(2D) <= 70 Phi_2(D)^2 (`TorusData.phi_double`, general periods in `FourAxis.contract`), P1 at Q = 512 (`phiQ512_of_phi`) and P5/P6 (`purity_of_cubicDefect`) are kernel theorems, with no named Prop left open. Failed or repaired: the prose inclusion "A_r ⊆ passingCutoffs(2^15 r)" is not proved for the finitely many early cutoffs (coupling not known positive, or side below 3); the Lean proof removes them, with the same conclusion. Not done: the October family (task 4), and the general-ratio forms of row 2080 (1), Step C and P2-P4, which R-E does not need. Statement faithfulness is not yet checked by another model. First unproved step: `SeedSA L M g0 r` itself, i.e. 16 log Z((r L^k)^4) - log Z((2 r L^k)^4) <= 1/100 at beta = betaAt L M k g0 for infinitely many k, for one fixed r.
