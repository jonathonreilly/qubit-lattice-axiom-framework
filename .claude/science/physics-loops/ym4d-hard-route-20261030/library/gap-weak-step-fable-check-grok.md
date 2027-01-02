lead: anthropic/claude-opus-5-5 laptop lead (file written by Grok 4.7 headless, reasoning effort high, as the cross-provider check of row 1847; copied unedited except path scrubbing)
written: 2026-11-29T14:42:49Z (date -u)

# Check of FINISH row 1847

Checker report on `library/gap-weak-step-fable.md` (Claude Fable 5.2, unchecked). Read-only. No repository file except this report was written.

Lane: `.claude/science/physics-loops/ym4d-hard-route-20261030`. Checkout `4759849c08ae08e0b6a9c502bbd756ef61271d17`.

Sources named by the row: `library/gap-weak-floor-astra62.md` (row 1842), `library/gap-band-ledger-opus.md` (row 1839), and the Sussman–Alpoge YM4 Lean release at `3932084a9b82` (the gap chain records that revision; the step files are not inside `lean/gapchain/`).

Verdicts below are HOLDS, HOLDS AFTER CORRECTION, or FAILS. Exponents are recomputed with integer arithmetic.

## Method

The row was read in full (`library/gap-weak-step-fable.md`, 324 lines). Context read at the cited passages: `library/gap-weak-floor-astra62.md` (row 1842), `library/gap-band-ledger-opus.md` (row 1839), `library/gap-weak-cumulant-astra62.md` (row 1846, 21 lines), `library/lean-step-side-read-opus.md` (row 1464) at the radius derivation, and `library/gap-floor-fl1-astra62.md` (row 1754) at lines 78–89. The gap chain records the release at `lean/gapchain/GapChain/Stage0.lean` lines 9–15 (`3932084a9b82`). The step files are not in `lean/gapchain/`. They were read from the public tree of `github.com/ethanwsussman/Yang--Mills-LLM-experiment` at `3932084a9b82fc79466b4a2faad9ec032b637445`, folder `YM4 Lean` (12,591 `.lean` files). No Lean binary was available, so no file was elaborated and the release was not rebuilt.

Exponents below come from integer arithmetic. Bounds on ln 2 are the partial sum of \(\sum 1/(k\,2^k)\) with an explicit remainder. Bounds on ln \(n\) reduce to that series plus the artanh series. Comparisons of \(N^{100}\) with \(2^E\) use the bit length of the integer \(N^{100}\).

## Shorter range

**HOLDS.** `clusterRange` is \(\lceil x^{1/100}\rceil_+\) (`EffectiveDensityOfAStep.lean` line 14). At \(x = 2^{2800}\), \(x^{1/100} = 2^{28}\), so \(R(x) = 2^{28}\). For \(0 < x \le 2^{2800}\), \(x^{1/100} \le 2^{28}\), so \(R(x) \le 2^{28}\). `StepSetup.IsWellPosed` asks \(2^{40}\cdot\mathrm{side} \le \mathrm{range}\) (`FactorsOfAStep.lean` line 122). `Admissible` has \(2^{40} \le \mathrm{side}\) and `Odd side` (lines 99–100). The smallest such side is \(2^{40}+1\), and \(2^{40}(2^{40}+1) - 1 = 2^{80} + 2^{40} - 1 > 2^{80}\), so \((2^{40} L - 1)^{100} > 2^{8000}\). Row 1842 states this at lines 66–71. At \(x = 2^{2800}\) the same field asks for a range of at least \(2^{80}\).

## Density forgetting, \(x > 2^{3457}\)

**HOLDS AFTER CORRECTION.** The exponent holds. Two intermediate integers in the written proof are low.

`chain_tail` (`ParametersOfARenormalizationStep.lean` lines 151–154) says that every natural \(m\) with \(R(x) - 1 \le 64m\) satisfies

\[
4\exp(-(15/16)\,rt\, m / 2^5) + 3\exp(-gasRate\cdot x - rt\, m / 2^8) + 2x\, N(0)\exp(-\delta_1 m / 2) \le \exp(-rt\, m / 2^{12}).
\]

The source writes `15 / 16 * T.rt * m / 2 ^ 5` inside `Real.exp`. This check did not elaborate the file. The arithmetic uses real division. With that reading, \(2^5 = 32\), so the first exponent is \(15\, rt\, m / 512\), and \(15/512 - 1/4096 = 119/4096\). The middle term has coefficient 3, so it is positive for every real `gasRate`. The first term is therefore strictly smaller than the right side, and \(rt\, m > 4096 \ln 4 / 119 = 8192 \ln 2 / 119\).

The series bounds give \(47.71648490039556 < 8192\ln 2/119 < 47.71648490039557\). The row’s \(47.7132\), from \(8192\times 0.6931/119\), is a valid lower bound. `ColdChainConstants` gives \(0 < \delta \le 1/8\) and \(0 < N(j)\) for every \(j\) (`ConstantsOfTheColdChain.lean` line 10). `Admissible` gives \(rt \le \delta_c / 2^{14}\) and \(\delta_c \le \delta_1 / 2^6\) (lines 104–106). Hence \(0 < rt \le 2^{-23}\), with equality permitted by the three non-strict inequalities. Positivity of \(N(0)\) is true. The coefficient 3 already makes the first term strict.

The least such \(m_0\) therefore satisfies \(m_0 > (8192\ln 2/119)\cdot 2^{23}\). That product lies in \((400274886.967337,\ 400274886.967338)\), so \(m_0 \ge 400274887\). Minimality gives \(R - 1 \ge 64(m_0 - 1) + 1 = 25617592705\), hence \(R \ge 25617592706\). Since \(R = \lceil x^{1/100}\rceil\), one has \(x > (R - 1)^{100}\). The integer \(25617592705^{100}\) has floor \(\log_2\) equal to 3457 and is not a power of two, so \(x > 2^{3457}\).

The row writes \(47.7132 \times 2^{23}\) and concludes \(m_0 \ge 400247642\) (line 201). The product \(47.7132 \times 2^{23}\) equals \(400247331.2256\), so that sentence supports \(m_0 \ge 400247332\). From the row’s own \(m_0\), \(64(m_0 - 1) + 2 = 25615849026\), which matches the row’s \(R\). The base \(25615849025^{100}\) also has floor \(\log_2\) equal to 3457. The exponent survives the slip. \(\log_2 25617592706 = 34.5764\), so the row’s “\(R > 2^{34.57}\)” is a faithful rounding. At \(x = 2^{2800}\), \(R = 2^{28}\) and the least \(m_0\) is \(2^{22}\), so \(rt\, m_0 \le 1/2\). The clause demands more than \(47.7\).

The slogan \(rt\, R \ge 64 \times 47.7\) follows from the sharper product. With \(R \ge 64(m_0 - 1) + 2\) and \(rt\, m_0 > 47.71648\), one has \(rt\, R > 64(47.71648 - rt)\). Since \(rt \le 2^{-23}\), the right side exceeds \(64 \times 47.7\).

Where the clause is read: `DensitiesOfTheImageProof.lean` line 492 sets `tail_bound := fl.chain_tail`. Line 349 uses it inside `groundDensity_forget` (lines 288–295). Lines 350–354 unfold `StepParameters.decayRate`. The definition is `p.rt / 2 ^ 12` (`EffectiveDensityOfAStep.lean` line 11). The return proof puts the floor witness into the maximum it returns (`ExpansionReturnsAtDrawnParametersProof.lean` lines 31–32, the `yF` conjunct). `expansion_returns_admissible` calls `image_hull_expansion` (`FromZetaOfAGroundIsBorelProof.lean` lines 87–88). That is `imageHasHullExpansion_holds`, which takes `densities_are_local` and `eventually_floor_conditions` (`FromTwoSumsOnABoxProof.lean` lines 189–190). `densities_are_local` is `densityLocality_holds` applied to `eventually_floor_conditions` (`FromDoubleRatioOverHeldBondsProof.lean` lines 132–133).

## Density locality

### The formula and \(x > 2^{8089}\)

**HOLDS.**

`DensityLocality` (`LocalityOfTheDensities.lean` lines 42–43) requires the block-activity bound for every natural \(m\) with \(R/(4L) \le m\). The estimate that proves it is `density_locality_arith` (`LocalityOfTheDensitiesProof.lean` lines 135–144). Its hypotheses include \(L \ge 2^{15}\), \(rt \le \delta\), \(E \ge 0\), \(x \ge 1\), \(r \le 4Lm\), \(c = 3\,rt/(128 L)\), and clause (S): \(C_0 x^{C_0} e^{-cr} \le e^{-x^{1/200}}\), with \(K_0 + 4C_\psi + 2L^4 + L^4(4E+2) \le C_0\).

Lines 207–219 of that proof record \(x \le x^{C_0}\), \(e^{-x^{1/200}} \le 1\), and \(K_f x \le e^{cr}\), with \(K_f\) that sum. Lines 220–229 give \(c\cdot(4Lm) = (3/32)\,rt\, m\). Thus \(c_0 R = (3/32)\,rt\, R/(4L)\), and (S) at the supplied constants forces

\[
(3/32)\, rt\, R/(4L) \ge \ln(K_f x).
\]

The witness sets \(K_f = K_0 + 4C_\psi + 2L^4 + L^4(4E+2)\), \(C_0 = K_f + 2^{21}L + 4n_0 + 2^{17} + 2\), and \(c_0 = 3\,rt/(128\cdot\mathrm{side})\) (lines 263–267 and 281). \(K_0 = L^4 \sigma^2 N(0) > 0\) (lines 263–264). `E := 4 * T.B` (`ParametersOfARenormalizationStep.lean` line 69) and `1 ≤ T.B` (line 121), so \(E \ge 4\) and \(4E+2 \ge 18\). With \(C_\psi \ge 0\), \(K_f \ge 20 L^4\). The inequality is strict because \(K_0 > 0\). The proof passes `stretched_tail.1` at line 654 and applies the floor at `R.coupling` (line 312). The locality witness `yF` sits in the maximum at line 284. The image proof takes locality from `hLoc` (`DensitiesOfTheImageProof.lean` line 457) as `y6` (line 469) and takes the floor again as `y10` at `C = 1`, `c = 1` (line 473), both inside the maximum at line 474.

The weakest admissible numbers are the smallest odd side \(L \ge 2^{40}\), the largest rate \(rt = 2^{-23}\), and \(K_f\) at its infimum \(20 L^4\). Then \(128 L/(3\,rt) = 2^{70}/3\) at \(L = 2^{40}\), and \(K = 20\cdot 2^{160} = 5\cdot 2^{162}\). The least integer \(R\) with \(R > (2^{70}/3)\ln(K(R-1)^{100})\) is \(R = 2251491640189548661545477\). Its base-2 logarithm is \(80.89715539824562\). \((R-1)^{100}\) has \(\log_2\) in \((8089.715539824562,\ 8089.715539824563)\), so \(x > (R-1)^{100} > 2^{8089}\), and the same power is smaller than \(2^{8090}\). Replacing \(L\) by \(2^{40}+1\) and \(K\) by \(20(2^{40}+1)^4\) moves the crossing to \(\log_2 = 80.89715539824695\) and leaves the integer exponent at 8089. The row’s “\(r \ge 2^{80.897}\)” matches this crossing. Its intermediate weakenings \(x > 2^{7500}\) and \(x > 2^{8070}\) (lines 225–226) sit below the same fixed point.

Near this floor, \(\ln(K_f x)\) is about \(5720\), and \(2^{12.5} \approx 5792\). Also \(128/(3\,rt) = 2^{30}/3\), whose base-2 logarithm is \(30 - \log_2 3 \approx 28.415\). The product is about \(2^{40.9} L\). The row’s “about \(2^{41} L\)” (lines 14 and 255) is a fair rounding of the release-margin demand.

### \(x > 2^{2881}\) with the margins removed

**HOLDS AFTER CORRECTION.** The exponent \(2881\) holds. It is the fifth-term bound. The RESULT line attributes it to the formula \((3/32)\,rt\, R/(4L) \ge \ln(K_f x)\).

All five terms of `density_locality_arith` are non-negative, so the fifth term alone yields \((3/32)\,rt\, m \ge \ln(L^4(4E+2))\) at every \(m\) where the displayed bound is claimed, including the least \(m_0\) with \(R \le 4Lm_0\). The estimate’s own hypotheses are \(L \ge 2^{15}\), \(E \ge 0\), and the cold-chain cap \(\delta_1 \le 1/8\), which gives \(rt \le 1/8\) once the factors \(2^6\) and \(2^{14}\) are dropped. Then \(L^4(4E+2) \ge 2^{61}\) and \(m_0 \ge (256/3)\cdot 61\cdot\ln 2\).

The series bounds put this threshold in \((3608.06212387470,\ 3608.06212387471)\), so \(m_0 \ge 3609\). The row’s chain (line 234), \((32\times 8/3)\times 61\ln 2 > 85.33\times 42.27 > 3607\), fails at the last comparison: \(85.33\times 42.27 = 3606.8991\). The exact product does exceed \(3608\), so the stated conclusion \(m_0 \ge 3608\) is true and one short of the sharp integer. The base \(2^{17}\times 3607 = 472776704\) and the corrected base \(2^{17}\times 3608 = 472907776\) both satisfy \(base^{100} > 2^{2881}\) with floor \(\log_2\) equal to 2881. \(\log_2 472776704 = 28.81698\), so \(R > 2^{28.8}\) holds for the base they print, and in particular \(R > 2^{28}\).

Recomputing the RESULT line’s \(K_f\) formula on these same caps, \(L = 2^{15}\), \(rt = 1/8\), \(K_f = 20 L^4\), gives a different integer. The prefactor is \(2^{25}/3\). The least \(R\) with \(R > (2^{25}/3)\ln(K(R-1)^{100})\) is \(27379179845\), and \((R-1)^{100}\) has \(\log_2\) in \((3467.236017951925,\ 3467.236017951926)\). That formula, with the release margins removed down to the estimate’s hypotheses, forces \(x > 2^{3467}\). Lemma N2b’s \(2^{2881}\) is the weaker necessary condition obtained by using \(\ln(L^4(4E+2))\) at \(E = 0\) in place of \(\ln(K_f x)\). Both exclude \(x \le 2^{2800}\).

The six table rows, recomputed with the same fifth-term argument:

| Kept hypotheses | Sharp \(m_0\) | Row’s \(m_0\) | floor \(\log_2(base^{100})\) | Row’s claim |
|---|---:|---:|---:|---|
| \(rt\le 1/8\), \(L\ge 2^{15}\), \(E\ge 0\) | 3609 | 3608 | 2881 | \(x > 2^{2881}\) |
| \(rt\le 1/8\), \(L\ge 2^{16}\), \(E\ge 4\) | 4033 | 4022 | 2997 | \(x > 2^{2997}\) |
| \(rt\le 1/8\), \(L\ge 2^{24}\), \(E\ge 4\) | 5925 | 5915 | 3853 | \(x > 2^{3852}\) |
| \(rt\le 2^{-23}\), \(L\ge 2^{16}\), \(E\ge 4\) | 4228018717 | \(4.2\times 10^9\) | 4997 | \(x > 2^{4997}\) |
| \(rt\le 2^{-23}\), \(L\ge 2^{33}\), \(E\ge 4\) | 8445498385 | \(8.4\times 10^9\) | 6797 | \(x > 2^{6797}\) |
| \(rt\le 2^{-23}\), \(L\ge 2^{40}\), \(E\ge 4\) | 10182107660 | \(1.0\times 10^{10}\) | 7524 | \(x > 2^{7524}\) |

Each stated power of two is a true lower bound on \(x\). The printed \(m_0\) integers are valid and, on the first three rows, short of the sharp integer. The third row’s corrected base already satisfies \(x > 2^{3853}\); the printed \(2^{3852}\) remains true. The coefficient on the release rows is \(18 L^4\), from \(E \ge 4\). `L_gt` is `11 * 2 ^ 12 * baseDepth < side` with `625 ≤ baseDepth` (`ParametersOfARenormalizationStep.lean` lines 98 and 101), so \(\mathrm{side} > 45056 \times 625 = 28160000\). The table’s \(L \ge 2^{24}\) is a weaker stand-in for that clause, and the resulting power remains a lower bound.

Lemma N2b keeps the five-term shape, \(R = \lceil x^{1/100}\rceil\), \(L \ge 2^{15}\), \(rt \le 1/8\), and \(E \ge 0\). The phrase “any constants” in the RESULT line is wider than those hypotheses. Step 5 of the row (lines 282–290) already records that a different locality estimate, a larger \(m\) threshold, or another range function is a different statement.

## No step at \(R \le 2^{28}\)

**HOLDS**, for the form named in section 3.3 of the row.

Forgetting alone, at every admissible side, forces \(R \ge 25617592706 > 2^{34} > 2^{28}\), hence \(x > 2^{3457}\). The fifth-term locality bound, with its own hypotheses and \(\delta_1 \le 1/8\), forces \(R > 2^{28.8}\) and \(x > 2^{2881}\). Clause (S) at the release margins forces \(x > 2^{8089}\). Each of these is read on the return chain cited above. The field \(2^{40} L \le R\) is a further obstruction at the release side. Once `chain_tail` or the five-term bound is kept, that field is not the binding obstruction.

## Admission field \(2^{40} L \le R\)

**HOLDS AFTER CORRECTION.** The two inequalities cover the binding sites that were opened. The name-line count is 38 in the 26 reader files, where the row writes 36. The 26-file Lean receipt was not re-run.

`IsLargeRange.range_large` is exactly `64 * side + 2 ^ 16 ≤ range` (`GeometryOfFreeBonds.lean` line 23). A second copy of the field sits on `ReadsCaseTests` (`AdmissionAtAStepForm.lean` line 12). The restating lemma `side_mul_le_range` is `2 ^ 40 * side ≤ range := wellPosed.range_ge_side` (`HullStatesAreGroundsProof.lean` line 102). Its two call sites in that file are lines 374 and 961.

A walk of all 12,591 `.lean` files finds the string `range_ge_side` on 47 lines in 35 files. Removing the two definitions (`FactorsOfAStep.lean` line 122, `AdmissionAtAStepForm.lean` line 12) and the seven named producers (`RegularityOfTheImageProof.lean` 58, `FactorsOfAFamilyProof.lean` 677, `MarkedIntegralsAreTheGasAtAStepProof.lean` 441, `MarkedIntegralsAreTheGasProof.lean` 533, `MajorantsOverAStepOfAnArrayProof.lean` 185, `PartsOfTheGasAreColdMeansProof.lean` 1606, `ExponentialMomentOfTheSizesProof.lean` 186) leaves 26 files and 38 lines. Those 26 files split as 15 in `ClusterExpansionOfAStep`, 3 in `LawByMomentsOfTheFlow`, and 8 in `ResponseInTheExpansion`, which matches the row. `ExpansionReturnsAtDrawnParametersProof.lean` lines 59–66 build `IsWellPosed` with an anonymous constructor and discharge `2 ^ 40 * side ≤ clusterRange x` from `range_ge` at \(C = 2^{40}L + 4n_0 + 2^{17}\) (line 57). That producer is absent from the name walk, as the row says.

Sites opened and matched to the row:

- `DensitiesOfTheImageProof.lean` lines 268–287, `frame_bounds_of_range`. From \(r'/64 \le m\) and \(2^{40}\cdot\mathrm{side} \le r\) it concludes \(2^{17} \le m\). The \(2^{17}\) conjunct needs \(r' \ge 2^{23} - 63\): \(64(2^{17}-1) = 2^{23}-64\), so the least integer \(r'\) with \(r'/64 > 2^{17}-1\) is \(2^{23}-63\). Field (W1) gives \(r \ge 2^{23}\) and \(r' \ge r - 1 \ge 2^{23}-1\). Field (W2), \(r \ge 2^{20}\), does not.
- `ZetaOfAGroundIsBorelProof.lean` lines 903–905. `coupling_le_of_clusterRange` is fed `2000000 ≤ R.range`, taken from `2 ^ 40 ≤ R.range` by `norm_num`. Here \(2^{20} = 1048576 < 2000000 < 8388608 = 2^{23}\), so (W1) covers the literal and (W2) does not. Lines 906–909 turn `16 ≤ frameReach = range / 2 ^ 11` into a need for \(r \ge 2^{15}\), which \(2^{23}\) covers.
- The same file, lines 976–978, fills `IsLargeRange` by proving `64 * side + 2 ^ 16 ≤ 2 ^ 40 * side` and then transporting the inequality to the range. (W1) is that interface field.
- `OneStepIsTheLawOfTheMirrorProof.lean` lines 337–341 take `range_ge_side` and insert `side ≤ 2 ^ 40 * side` to conclude `side ≤ range`. Replacing the middle step by `side ≤ 64 * side + 2 ^ 16` is the edit the row describes, and (W1) supplies it.
- `AdmissionReadsVOnItsHullProof.lean` lines 384–394 derive the intermediate `2 ^ 56 ≤ R.range` from `2 ^ 40 * 2 ^ 16 ≤ 2 ^ 40 * side` and `L_ge`. The stated goal is `frameReach + (10 * range / side + 1) ≤ nextRange / 2`. This check did not elaborate the row’s replacement of `2 ^ 56` by `2 ^ 23`, so closure of that patched `omega` is unchecked.

(W1) in place of (R40), at \(L \ge 2^{40}\), requires \(x > (64L + 2^{16} - 1)^{100}\). The base \(64\cdot 2^{40} + 2^{16} - 1 > 2^{46}\), so \(x > 2^{4600}\). The row’s comparison with row 1842’s \(2^{8000}\) is arithmetically right, and Step 3 shows that `chain_tail` and clause (S) ask for more than this gain.

The row labels the 26-file elaboration **PROVED** and the sentence “the release step holds with (R40) replaced by (W1)” **ARGUED**, because the definitions and producers were not edited and the release was not rebuilt (lines 82–83). The scratch hashes it prints (`weaken.py` `645dc924`, `patch.py` `4b7a17e6`, `patch2.py` `26760bd0`, `run.sh` `2b5dff7f`) are not in this checkout, and there is no Lean binary here. This check therefore does not confirm the receipt. It confirms the file count, the three predicted (W2) obstructions, and the sites above.

## Six of the sixteen floor clauses

**HOLDS AFTER CORRECTION.** The six names have no reader on `FloorConditions`. The row’s count of `.radius_ge` hits on the other structure is 24; the walk finds 25.

`FloorConditions` has sixteen fields (`ParametersOfARenormalizationStep.lean` lines 127–154): `coupling_le`, `drift_le`, `sqrt_bounds`, `radius_ge`, `cold_tail`, `rate_tail`, `square_tail`, `root_tail`, `weight_tail`, `range_ge`, `stretched_tail`, `log_powers`, `stable_nearby`, `error_sum`, `gas_powers`, `chain_tail`.

Dotted projections over all 12,591 files:

| Field | Lines | This walk |
|---|---:|---|
| `sqrt_bounds`, `rate_tail`, `square_tail`, `root_tail`, `weight_tail` | 0 | only the structure declaration, plus an unrelated theorem `one_sub_sqrt_bounds` in `OnePointInAnOrbitProof.lean` |
| `radius_ge` | 25 | all in `ColdChainAtEveryLevel`, on `t` or a cold-chain constructor (`ComparisonOfAgreeingPairsProof.lean`, `GaugeMapAcrossFramesProof.lean`); the `FloorConditions` field is only the declaration at line 131 |
| `chain_tail` | 1 | `DensitiesOfTheImageProof.lean` line 492 |
| `drift_le` | 1 | matches the row’s count |
| `error_sum` | 1 | matches |
| `cold_tail` | 2 | matches |
| `log_powers` | 4 | matches |
| `gas_powers` | 6 | matches |
| `stretched_tail` | 8 | matches |
| `stable_nearby` | 23 | matches |
| `range_ge` | 111 | the row says “about 30 on floor hypotheses” and does not claim this raw total |
| `coupling_le` | 103 | the row leaves the name unexamined because it is shared |

The destructuring search the row describes (obtain, rcases, cases, match in the 67 files that name the structure) was not repeated. The projection walk and the bare-name walk are what this check did.

`boxRadius` in this file is `clusterRange x / 2 ^ 11` (line 33), and `radius_ge` is `16 ≤ boxRadius x ∧ C ≤ boxRadius x` (line 131). Row 1464, lines 53–57, turns \(C \le R/2^{11}\) with \(C = 2^{40}L + 4n_0 + 2^{17}\) into \(x > (2^{51} L)^{100}\). At \(L = 2^{40}\) that is \(x > 2^{9100}\). The arithmetic \((2^{51}\cdot 2^{40})^{100} = 2^{9100}\) holds. The field is part of the witness. The projection walk finds no proof that reads it.

Row 1754, lines 78–89, eliminates \(E\) between `weight_tail` and `sqrt_bounds` and concludes \(x > 2^{640045} L^{15976} \ge 2^{1279085}\). The source fields match the shape used there: `weight_tail` has the factor \(2^{-5} = 1/32\) (line 137), and `sqrt_bounds` has `1 + E₃ ≤ sqrt x` (line 130), with `E₃ := E / η₃` (line 70) and `η₃ ≤ 1` (line 108). The exponent addition \(640045 + 40\cdot 15976 = 1279085\) holds. This check did not re-prove the weight inequality itself. Both numbers are properties of a witness that still carries the six fields. Ledger row 1839 lists them as unchecked lower bounds (lines 112 and 136) on top of the checked bound \(y_F > 2^{2800}\) (line 136).

## The pair with (b)

**The published window, \(2^{98788}\): HOLDS** as exponent arithmetic on the inequality row 1842 displays. **The actual-separation sentence in the RESULT line: FAILS.**

Row 1842, lines 83–85, states \(G > (2/3)^{20} A^{1900} > 2^{98788}\) with \(A = 2^{12} L\) and \(A \ge 2^{52}\). The algebra \(1/95 - 1/100 = 1/1900\) gives the exponent 1900, and \((2/3)^{20}(2^{52})^{1900} = 2^{98820}/3^{20}\). This exceeds \(2^{98788}\) exactly when \(2^{32} > 3^{20}\). Here \(2^{32} = 4294967296\) and \(3^{20} = 3486784401\). Also \(2^{31} = 2147483648 < 3^{20}\), so the value lies strictly between \(2^{98788}\) and \(2^{98789}\). This check recomputed that comparison. It did not re-prove the geometric hypotheses of the window theorem (the factor \(3/2\), the separation \(d = P^{1/95}\), and \(A R(x) \le d\)).

Section 4.3 of the row under check is conditional: “If row 1846 proves (b) at the actual separation, the binding number becomes 8089.” The RESULT line drops the condition and states that the actual-separation pair needs \(2^{8089}\). The file `library/gap-weak-cumulant-astra62.md` is 21 lines. It cites the pair geometry and stops in the plan. It has no proof of a floor and no RESULT line. Nothing in the files read discharges that conditional.

The size “about \(2^{6000}\)” in Step 5, item 3, is labeled **GUESSED**. With the weakest reading of `log_powers` (the coefficient \(C\) set to 1, natural log, and \(R\) free of \(x^{1/100}\)), the pair \(R \ge (2^{70}/3)\ln(K_f x)\) and \(R^{12}\ln x \le x^{1/6}\) at \(L = 2^{40}\), \(rt = 2^{-23}\), \(K_f = 20\cdot 2^{160}\) crosses near \(\log_2 x = 5863.9\). The printed “about \(2^{6000}\)” sits next to that weakest reading. A larger floor coefficient \(C\) moves the crossing up. The conclusion of the row does not use this guess.

## Does the conclusion follow?

The conclusion that the weak floor cannot be lowered inside the release’s step form follows, for the form the row defines in section 3.3 and Step 5.

That form keeps `DensityLocality` at every \(m \ge R/(4L)\), proved by the five-term estimate, together with `chain_tail` and \(R = \lceil x^{1/100}\rceil\). Inside it:

- clause (S) with \(K_f \ge 20 L^4\) and the release rate and side bounds forces \(\log_2 y_F > 8089\);
- the fifth term, with \(L \ge 2^{15}\), \(E \ge 0\) and \(\delta_1 \le 1/8\), forces \(\log_2 y_F > 2881\);
- `chain_tail` with \(rt \le 2^{-23}\) forces \(\log_2 y_F > 3457\) at every side, and \(R > 2^{34}\).

Each of these is strictly above \(2^{2800}\), where \(R = 2^{28}\). Replacing \(2^{40} L \le R\) by \(64 L + 2^{16} \le R\) and \(2^{23} \le R\) removes an admission obstruction and leaves these three in place. The same conclusion does not extend to a locality proof with a different estimate, nor to a range function other than `clusterRange`. The row says so at lines 253 and 282–290.

Two sentences in the RESULT line need the corrections above. The exponent \(2881\) is Lemma N2b’s fifth-term bound; the \(K_f\) formula on the estimate’s caps forces \(x > 2^{3467}\). The clause “with (b) at the actual separation the pair needs \(2^{8089}\)” has no proof in row 1846. The published-window half of that sentence, \(2^{98788}\), matches the exponent arithmetic of row 1842.

RESULT: The conclusion follows for the release’s step form (five-term `DensityLocality` at every \(m \ge R/(4L)\), `chain_tail`, and \(R=\lceil x^{1/100}\rceil\)): no such step exists at \(R\le 2^{28}\), clause (S) forces \(x>2^{8089}\) at the release margins, and the fifth-term bound forces \(x>2^{2881}\) under \(L\ge 2^{15}\), \(E\ge 0\) and \(\delta_1\le 1/8\). HOLDS AFTER CORRECTION on the printed intermediates (the product \(85.33\times 42.27>3607\) is false and the sharp \(m_0\) is 3609; \(47.7132\times 2^{23}=400247331.2256\), so the written \(m_0\ge 400247642\) does not follow, while the corrected \(m_0\ge 400274887\) still gives \(x>2^{3457}\); the same \(K_f\) formula with the estimate’s caps forces \(x>2^{3467}\)). The admission field is \(64L+2^{16}\le R\) and \(2^{23}\le R\) at the binding sites opened here; the 26 reader files match, the name-line count is 38 rather than 36, and the 26-file Lean receipt was not re-run. Six of the sixteen `FloorConditions` fields have no reader (the other-structure `.radius_ge` count is 25, not 24). The published pair bound \(2^{98788}\) matches row 1842’s exponent arithmetic (\(2^{32}>3^{20}\)). The actual-separation claim does not follow: `library/gap-weak-cumulant-astra62.md` is a 21-line stub with no RESULT line.
