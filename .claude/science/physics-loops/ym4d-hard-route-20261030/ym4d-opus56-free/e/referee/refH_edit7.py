# One-time edit helper for refH.md (corrections found after section 6 was written).
# Usage: python3 -I refH_edit7.py "<path of refH.md>"
# Every replacement must match exactly once, otherwise nothing is written.
import sys
p = sys.argv[1]
s = open(p, encoding="utf-8").read()
pairs = []

def rep(old, new):
    pairs.append((old, new))

# section 0: which log says what, and the two degrees of checking
rep('`build.log`/`kernel.log` report "DECLARATION_SCAN declarations=249713 directSorryAx=0 projectAxioms=0".',
    '`verification/build.log` reports "DECLARATION_SCAN declarations=249713 directSorryAx=0 projectAxioms=0".')
rep('and no `axiom`, `opaque`, `unsafe` or `native_decide` declaration.\n\n**Three levels of statement.**',
    'and no `axiom`, `opaque`, `unsafe` or `native_decide` declaration, and no option that switches off or bypasses the kernel check (`skipKernelTC`, `implemented_by`, `reduceBool`).\n\n'
    '**Two degrees of checking.** The kernel replay covers the 100,168 project declarations (of 250,319) that the 17 endpoints reach. `verification/declaration-usage.tsv` marks these "used". The others are marked "outside": they were compiled, without `sorry` and without project axioms according to `build.log`, but the replay did not cover them. I looked up the declarations on which the verdicts below rest (script `refH_usage.py`). The whole chain for (1254), from `Wcmain` and `gardena` to `producer` and `Almanac.priced`, is "used". "Outside" are:\n\n'
    '* `ShortPrice`, `cost_funding`, `Dress`, `price_plot_M`: the input (1257) of (1256), section 2.9;\n'
    '* `Orbits.all_rate` (its companion `algebra_rate`, `OPE/Orbits/Separated.lean` 30, is "used");\n'
    '* `Almanac.copy` (a short proof from "used" lemmas), `ClassWords.transported` (reflection positivity in rotated planes), and the summary theorem `Trace.Target.main`;\n'
    '* accessors of structure fields that no endpoint happens to call, such as `Broad.trace`, `Broad.logBudget`, `Core.services`. This is harmless: the structures are built inside "used" proofs (`fromFunded`, `Core.of_receipts`), so the facts in these fields are covered.\n\n'
    '**Three levels of statement.**')

# section 2.9: status of the lemmas behind (1257)
rep('This is what the Lean lemma gives.\n',
    'This is what the Lean lemma gives. Status: these four declarations (files `OPE/Log/Fees.lean`, `OPE/Log/PricePlot.lean`) are compiled theorems, but no endpoint uses them and the kernel replay did not cover them (section 0).\n')
rep('and the headline\'s family is `(Independent.fundedRun hG hb).family` with `Funded` proved in `Independent/ConstructionRun.lean` 14-17.',
    'and the headline\'s family is `(Independent.fundedRun hG hb).family` with `Funded` proved in `Independent/ConstructionRun.lean` 14-17. The statement of `constructed` hides this ("there is a family C"). The endpoint `continuum_with_position_tests` (`Nonperturbative/Continuum.lean` 28-39) does not: its statement names the family, see section 6 (2).')

# section 5.3: the two-scale remainder is now worked out
rep('* The two-scale remainder (917): for spectators at a fixed distance it is the public OPE (`CorrelationHierarchy.lean` 84-88). For a cluster of size r next to a field at distance r^α, a two-vertex tree in `PowerTreeExpansion` (`PhysicalOPE/PowerTrees.lean` 59-82) seems to give it; I did not work this out.',
    '* The two-scale remainder, third line of (917). For spectators at a fixed distance it is the public OPE (`CorrelationHierarchy.lean` 84-88). For a cluster of size r next to one field w of cap l at distance s = r^α, 0 < α < 1, it follows from `PowerTreeExpansion` (`PhysicalOPE/PowerTrees.lean` 59-82). Take the tree with one inner vertex: the n cluster fields (total weight W) hang on the inner vertex with scale r, the field w hangs on the root with scale s; both centers are at o; no further spectators; a point mass as measure. (i) `spectators` through output degree h gives ⟨X w⟩ = Σ_{j ≤ h} (flat coefficient)·(one-point value) + O(s^{h+1-W-l-ε} (r/s)^{-W-ε}). (ii) `coefficients` replaces each flat coefficient by the nested one, with error s^{j-W-l-ε} (r/s)^{-W-ε} (r/s)^{D+1}, D = truncation at the inner vertex. (iii) By the definition of `iterated` (`PhysicalOPE/Tree.lean` 60-64) the nested sum is the outer expansion of Σ_{i ≤ D} (coefficient of X)·⟨(field of channel i) w⟩, up to O(r^{i-W-ε} s^{h+1-i-l-ε}) for each i, by the public OPE for two points. One-point values are bounded uniformly in the phase (compact character space, `characterContinuity`). For fixed α > 0 choose h so large that α(h+1) exceeds (D+1)(1-α); then the error of (ii) with j = 0 dominates and the total is r^{-W} s^{-l} (r/s)^{D+1} r^{-ε\'}. These are exactly the exponents that T reads from `all_rate`. The bounds hold for all positions and all phases at once, since the quantifiers over them stand after `∀ᶠ r`. MATCHES AFTER A SMALL ARGUMENT.')

# section 6 (1): rows 25 and 27
rep('| no (`LogPackage`) | MATCHES | NOT FOUND |',
    '| no (`LogPackage`); compiled, not in the kernel replay | MATCHES | NOT FOUND |')
rep('| fixed spectator distance MATCHES; moving distance not worked out (5.3) |',
    '| SMALL ARGUMENT, `PhysicalOPE/PowerTrees.lean` 59-82 with a two-vertex tree (5.3) |')

# section 6 (2)
rep('the first place is **T 15076 and 15091-15107**, the proof of (813)',
    'the first place, among the passages that feed H1 to H5, is **T 15076 and 15091-15107**, the proof of (813)')
rep('A sequence is not enough: Z is decreasing, so a bound along r_k extends to all r only if the ratios r_k/r_{k+1} are bounded, and nothing is exported about them.',
    'A sequence alone does not suffice: Z is decreasing, so a bound along r_k extends to all small r if the ratios r_k/r_{k+1} stay bounded, but the exported `Climb.Scaling` (`YM/Climb/Cells.lean` 24-31) only says that r_k is positive, strictly decreasing and tends to 0.')
rep('What should be repaired is the citation: name `Trace.Target.Result` as a separate input, or add it to the exported theorem.',
    'What should be repaired is the citation. There is a clean way. The replayed endpoint `YM.Nonperturbative.continuum_with_position_tests` (`YM/Nonperturbative/Continuum.lean` 28-39) states the same results, but for a family that it names: `let R := fundedRun hG hb` and then `F : Final R.family (p.refine q) S`. For this R, `R2IGoals.fromFunded` (`Accepted.lean` 150-167), applied to the data of `constructionRun` (`Independent/ConstructionRun.lean` 14-31), gives `Broad`, and `Broad.trace` holds for every `Final` on `R.family`, hence for the returned F. So nobody has to open a proof. T cites the same lines (15076, "O/Continuum 28-48") but says to keep an argument from inside the proof, which is not necessary. If T cites this endpoint instead of `constructed`, the gap is closed.')
rep('`LogPackage` and `Bliss` are not exported. Same repair, `Broad.logBudget` and `Broad.trace`.',
    '`LogPackage` and `Bliss` are not exported. Same repair, with `Broad.logBudget` (Accepted.lean 133) and `Broad.trace`. One reservation: the lemmas for (1257) are compiled but were not in the kernel replay (section 0).')
rep('(the only one compared by the comparator)',
    '(the statement that is compared with the reference file `Challenge.lean`; the type match and the replay are recorded in `verification/joint-check.log`, and the README says that the standalone Comparator was not run)')

# section 6 (3)
rep('the weak bound (858), T 15786-15802.', 'the weak bound (858), T 15791-15802.')
rep('* **H3: no.** The public statement contains no operator bound at all.',
    '* **H3: no.** The public statement contains no operator bound at all. Only the short-distance half of the input of (1256) is there: frames, their powers, and the two-scale remainder (5.3).')

# section 6 (4)
rep('1. **Compilation.** I built and replayed nothing. For October I rely on the logs in `verification/`.',
    '1. **Compilation.** I built and replayed nothing. For October I rely on the logs in `verification/`. Their kernel replay covers the declarations reached by the 17 endpoints (100,168 of about 250,000). The cell bound, the inputs of (1254), `Trace.Target.Result`, `Bliss` and `LogPackage` are among them. The lemmas behind (1257) are not; they are compiled only.')

for old, new in pairs:
    n = s.count(old)
    if n != 1:
        print("MATCHES", n, "for:", old[:90]); sys.exit(1)
for old, new in pairs:
    s = s.replace(old, new)
open(p, "w", encoding="utf-8").write(s)
print("applied", len(pairs), "replacements; length", len(s))
