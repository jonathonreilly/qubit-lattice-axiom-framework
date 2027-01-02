# Fixes one cross-reference and appends section 6 to refH.md (my own report file).
# Usage: python3 -I refH_edit6.py <path to refH.md>
import sys
p = sys.argv[1]
s = open(p, encoding="utf-8").read()
old = "MATCHES AFTER A SMALL ARGUMENT, resting on 4.3 below."
assert s.count(old) == 1
s = s.replace(old, "MATCHES AFTER A SMALL ARGUMENT, resting on 3.3 below. (T gives the same derivation from (814) at 29634.)")
assert "## 6. Summary" not in s
s = s.rstrip("\n") + """

## 6. Summary

### (1) Table: one row per atomic claim

How to read it. Lean paths are under `YM/` of the October release. "Exported" says whether the fact can be read from the statement of `YangMills.constructed` (level B in section 0), or is a general lemma that applies to the data it returns: "yes". "No" means that it is proved in the release for the same family but is not part of that statement. No row rests on an open hypothesis: every Lean fact listed is a theorem for the constructed family, with "G simple" and "b > 0" as the only hypotheses. SMALL ARGUMENT means MATCHES AFTER A SMALL ARGUMENT; the argument is in the section given in brackets. The last column is about the PUBLIC STATEMENT of November (paths under `YangMills/`). In November's internal tree every October verdict holds unchanged (5.6).

| # | Claim used in T | Lean location, October | Exported | Verdict October | Verdict November, public statement |
|---|---|---|---|---|---|
| 1 | H1 normalization, unit, permutations | `Euclid/Table.lean` 71-78, for every phase by `Phase/Mixture.lean` 136-148 `states i` | yes | MATCHES | MATCHES, `VacuumReconstruction.lean` 25-31, `CorrelationHierarchy.lean` 126-128 |
| 2 | H1 reality, translation invariance | `Euclid/Table.lean` 80-86 | yes | MATCHES | SMALL ARGUMENT, `VacuumReconstruction.lean` 96-103, 115-118 (5.2) |
| 3 | H1 full O(4) covariance | `Euclid/Stress.lean` 46-48 `Oriented`, by `sym i` | yes | MATCHES | MATCHES, `StressTensor.lean` 71-74 |
| 4 | H1 reflection positivity, all planes | `Euclid/Words.lean` 123-124 `RP`; `Euclid/OtherPlanes.lean` 80-112 | yes | MATCHES | SMALL ARGUMENT from the Wightman theory of each phase (5.2) |
| 5 | H1 bounds on separated points | `Euclid/Table.lean` 88-99 `Capped` | yes | MATCHES | SMALL ARGUMENT, `VacuumReconstruction.lean` 119-124 (5.2) |
| 6 | H1 exactly one vacuum in EACH phase | `Nonperturbative/HeadlineSpec.lean` 70-71 `unique`, 79 `characters (i)` | yes | MATCHES | MATCHES, `Wightman.lean` 234-236 |
| 7 | H1 energy spectral measures, (774) | `EveryPhase/Projection.lean` 97-100 `bHeat_pair`, `EveryPhase/Pack.lean` 117-132 | yes | MATCHES | SMALL ARGUMENT (5.2) |
| 8 | H1 momentum in the forward cone | `Nonperturbative/HeadlineSpec.lean` 68-69 | yes | MATCHES | MATCHES, `Wightman.lean` 229-233 |
| 9 | H1 locality | `Nonperturbative/HeadlineSpec.lean` 63-65 `localFields` | yes | MATCHES | MATCHES, `Wightman.lean` 268-269 |
| 10 | H1 J exists, symmetric, real, conserved | `Euclid/Stress.lean` 57-62 `Conserved`, by `Spec/Closed.lean` 41 | yes | MATCHES | MATCHES, `StressTensor.lean` 78-79; reality `VacuumReconstruction.lean` 102-103 |
| 11 | H1 J is a tensor under O(4) | `Euclid/Stress.lean` 64-66 `Tensorial` | yes | MATCHES | MATCHES, `StressTensor.lean` 80-82 |
| 12 | H1 the same J in all phases | `Phase/Mixture.lean` 136-148 `retains`, `flux` | yes | MATCHES | MATCHES, `CorrelationHierarchy.lean` 48 |
| 13 | H1 Ward identity (772), all smooth compact windows | `Euclid/Stress.lean` 72-73, 79-94 `translation` | yes | MATCHES | MATCHES, `StressTensor.lean` 83-87 |
| 14 | H1 each phase is nontrivial | `Nonperturbative/HeadlineSpec.lean` 92-95 with `retains` | yes | SMALL ARGUMENT, T's own (1.2) | MATCHES, `VacuumReconstruction.lean` 95 `faithful` |
| 15 | H2 null energy operators | none | - | NOT FOUND; hand work of T, not examined here | NOT FOUND |
| 16 | H3 cell bound, constant independent of m, N, p | `Extraction/Center.lean` 38-40 `Wcmain`; `Cells/Packing.lean` 68-79 `CellHyp`; proved by `MergeProof/Gardens.lean` 19 | yes, field `F.room.copies` | MATCHES | NOT FOUND |
| 17 | H3 chessboard inequality | `Cells/Certificate.lean` 14-24 | yes | MATCHES | NOT FOUND |
| 18 | H3 B_m = 1 + C a_m^(-d-δ) | `OPE/Eye/Fast.lean` 22-31 | yes | MATCHES | NOT FOUND |
| 19 | H3 odd tile width, even number of tiles | `Lattice/Scale.lean` 92, 76; `Cells/Tiling.lean` 19-25 | yes | MATCHES | NOT FOUND |
| 20 | H3 power argument for a long column | `OS/Train.lean` 70-71, 116-117 `producer` | yes | MATCHES | NOT FOUND |
| 21 | H3 choice of level, t/a_m = t^(-o(1)) | `RG/History.lean` 98 `Gentle` (T cites `OPE/Log/Plans.lean` 15-18, not exported, not needed) | yes | MATCHES | NOT FOUND |
| 22 | H3 operator bound (1254), T 22048 | no Lean statement | - | SMALL ARGUMENT: T 22056-22073, checked line by line (2.4) | NOT FOUND |
| 23 | H3 energy blocks (1255), T 22076 | no Lean statement | - | SMALL ARGUMENT from row 22 (2.4) | NOT FOUND |
| 24 | H3 ρ([0,v²]) ≤ C v² for v ≥ 1 | no Lean statement | - | SMALL ARGUMENT from row 33 (2.8) | SMALL ARGUMENT from `mixed` |
| 25 | H3 input of (1256): cell bound (1257) of a difference | `OPE/Log/Fees.lean` 53-58, 66-69; `OPE/Log/PricePlot.lean` 23-46 | no (`LogPackage`) | MATCHES | NOT FOUND |
| 26 | H3 input of (1256): frames at all caps, (906) | `TraceExtension/Atlas/Global.lean` 16-21; `Next/UV_STRESS/Focus.lean` 208-212 | no (`Bliss`) | MATCHES | MATCHES, stronger: `ShortDistance.lean` 72-78, 98-108 |
| 27 | H3 input of (1256): two-scale rate (917) | `OPE/Orbits/Separated.lean` 27; `OPE/Exchange/Arrangement.lean` 68 | yes (`Core.services`) | MATCHES | fixed spectator distance MATCHES; moving distance not worked out (5.3) |
| 28 | H3 expansion between heat buffers (1256), T 22088 | no Lean statement | - | LONG hand argument from rows 22, 25-27; I found no gap but did not re-prove all of it (2.9) | NOT FOUND |
| 29 | H4 OPE, uniform in the phase | `Nonperturbative/HeadlineSpec.lean` 24-38 | yes | MATCHES | MATCHES, `CorrelationHierarchy.lean` 80-88 |
| 30 | H4 difference of two phases (811) | row 29 with D = 5 | yes | SMALL ARGUMENT (3.2) | MATCHES, `PerturbativeMatching/Correlations.lean` 56-64; weaker power in `FieldMeasurements.lean` 19-22 |
| 31 | H4 trace pair, second line of (814), in every phase | `Nonperturbative/HeadlineSpec.lean` 92-95 (selected phase) with row 30 | yes | SMALL ARGUMENT (3.3) | SMALL ARGUMENT, `CorrelationHierarchy.lean` 195-196 (5.4) |
| 32 | H4 trace better than canonical (1597) | row 31; for the selected phase directly `TraceExtension/Endpoint.lean` 67-82 `HighEnergy` | yes | SMALL ARGUMENT (3.4) | SMALL ARGUMENT from row 31 |
| 33 | H4 all products of stresses (813), shear pair, first line of (814) | `TraceExtension/Endpoint.lean` 99-107 `stress`, 37-64 `FieldComparison` | NO | from the release: SMALL ARGUMENT; from `constructed` alone: WEAKER THAN USED (3.3) | MATCHES, `ShortDistance.lean` 104-108 `mixed` |
| 34 | H5 constant of (1254) common to all phases | `EveryPhase/Pack.lean` 95-97, 196-199 `priced` | yes | MATCHES, given row 22 | NOT FOUND |
| 35 | H5 constant of the weak bound (858) common | `EveryPhase/Pack.lean` 202-206 `copy` | yes | MATCHES | NOT FOUND |
| 36 | H5 limits (814) common to all phases | rows 30, 31, 33: threshold in r before the phase | as rows 31, 33 | SMALL ARGUMENT | MATCHES, `∀ s` after `∀ᶠ r` in `mixed` |
| 37 | H5 two-letter slabs through time ties (input of (1698)) | `OS/Slabs.lean` 155-156 `regular`, for all phases `EveryPhase/Pack.lean` 134-155 | yes | MATCHES | NOT FOUND |
| 38 | H5 all inputs of the gap test (1698) | rows 1-14, 31, 33, 35, 37 | all but row 33 | SMALL ARGUMENT for each input; T's proof of (1698) itself is hand work and not examined here | not all available: rows 35 and 37 are missing |

### (2) The first place where the hand argument uses more than the Lean statement gives

**(1254), the point you asked about most.** No gap. The constant of the cell bound is chosen before the level m, before the cutoff, the period, the site and the label; the phase does not occur in it. The number of tiles is even by construction (`side_four`). The period only has to be large, and it is sent to infinity first. The physical stress tensor of every phase is covered, because it has a fixed cutoff representative which is the same in all phases. The step from the unselected table to the phases is a Lean lemma (`Almanac.priced`), so the constant is automatically common.

**Measured against the whole October release:** I found no place where T uses more than what is proved there.

**Measured against the statement of `YangMills.constructed`:** the first place is **T 15076 and 15091-15107**, the proof of (813) and of the first line of (814), r⁸ Z(r) → 8q/π⁴ (row 33). T uses `Trace.Target.Result.stress`: all products, all derivatives, all real r → 0. The exported theorem gives the shear pair only along one sequence of scales (`Pert.FirstExtension`), and for all real r only the trace pair. A sequence is not enough: Z is decreasing, so a bound along r_k extends to all r only if the ratios r_k/r_{k+1} are bounded, and nothing is exported about them.
*Repair:* none needed in the mathematics. `Broad.trace` (`R2I/Campaign/Accepted.lean` 135) proves `Result` for every `Final` on the same family, T says so at 15076, and November exports the needed limit. What should be repaired is the citation: name `Trace.Target.Result` as a separate input, or add it to the exported theorem.
The second place is (1256), T 22094-22130 (rows 25, 26): `LogPackage` and `Bliss` are not exported. Same repair, `Broad.logBudget` and `Broad.trace`.

**Measured against the public theorem `YangMills.jointExistence` of October** (the only one compared by the comparator): already the first use fails, T 14425-14433. That statement contains no stress tensor, no Ward identity and no Wightman axioms for phases other than the selected one. T does not claim to use it.

### (3) November in short

* **H1: yes, in the public statement,** for every phase, including one vacuum per phase, the same stress tensor for all phases, tensor law and Ward identity. Reflection positivity, reality and (774) follow by standard arguments.
* **H4: yes, in the public statement,** and better than October's export: the shear limit holds for all real r → 0, all products and derivatives, uniformly in all phases.
* **H5: half.** The limits (814) are common to all phases. The common constant of the operator bounds is not public.
* **H3: no.** The public statement contains no operator bound at all. The nearest item, `sliceGrowth`, bounds vacuum correlations with constants that depend on the phase and on the number of points.
* **First place where T uses more than the public statement:** T 22052, the cell bound. For the gap test (1698) alone, where (1254) is not needed (T 29634): the weak bound (858), T 15786-15802.
* **Repair:** inside the November tree. The public proof uses the same run and the same `Final` F (`Comparators/Existence/Solution.lean` 32-57), which carries `F.room.copies : CellHyp`, and the Lean files of the H3 chain have the same code as in October. A clean fix would be one more field in `ContinuumLimit`, for example the statement of `Almanac.copy` for the weak bound and of `Wcmain` for the sharp one.
* The two exports are complementary: October's `constructed` returns F with the cell bound but not the shear limit; November's public theorem gives the shear limit but not the cell bound.

### (4) What I could not decide

1. **Compilation.** I built and replayed nothing. For October I rely on the logs in `verification/`. November has no logs in its folder; I only know that the text contains no `sorry` outside the two reference statements and no `axiom` declaration.
2. **The proofs behind the cell bound.** I followed who supplies `Wcmain` down to `gardena` and checked there that the constant does not depend on the level. I did not read the renormalization-group files below it. Their correctness rests on the kernel check.
3. **T's hand proofs around (1256).** CXXXIV to CXXXVI, (917)-(921) and CLXXXIV: I read them and checked the parts named in 2.9, but did not re-prove them completely.
4. **H2** (null energy operators): no Lean counterpart, not examined.
5. **T's proofs of the gap test (1698), of (2397) and of (2400):** I only checked their Lean inputs.
6. **Section 2.7**, my route to (1254) without a transfer operator, is a sketch.
7. **Different limit tables.** The cell constant is the same for all volume sequences. Whether the short-distance thresholds are the same for two different limit tables S is not stated in Lean. T does not need it.
8. **A derivation of (858) from November's public statement by some other route:** I know none, and I cannot exclude one.
"""
old_status = [l for l in s.split("\n") if l.startswith("STATUS:")][0]
s = s.replace(old_status, "STATUS: finished. Sections 0 to 4: October. Section 5: November. Section 6: the four-part summary (table, first gap, November in short, undecided points). File and line references were checked by script (refH_check.py); the two trees were compared by script (refH_compare.py). Nothing was built.")
open(p, "w", encoding="utf-8").write(s)
print("ok", len(s))
