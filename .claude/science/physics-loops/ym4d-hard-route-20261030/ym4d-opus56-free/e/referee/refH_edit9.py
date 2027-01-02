# One-time edit helper for refH.md: one citation that repairs both releases; null energy search in November.
# Usage: python3 -I refH_edit9.py "<path of refH.md>"
import sys
p = sys.argv[1]
s = open(p, encoding="utf-8").read()
pairs = []
def rep(old, new): pairs.append((old, new))

rep('File and line references were checked by script (refH_check.py); the two trees were compared by script (refH_compare.py). Nothing was built.',
    'File and line references were checked by script (refH_check.py), the replay status of the cited declarations too (refH_usage.py, refH_usage2.py); the two trees were compared by script (refH_compare.py). Nothing was built.')

rep('I looked up the declarations on which the verdicts below rest (script `refH_usage.py`).',
    'I looked up the declarations on which the verdicts below rest, and everything else in the cited line ranges (scripts `refH_usage.py`, `refH_usage2.py`).')

rep('NOT FOUND in October, and T does not claim otherwise.',
    'NOT FOUND in October, and T does not claim otherwise. The same search in November (public files and the whole tree) finds nothing either.')

a = s.index('*Repair:* none needed in the mathematics.')
b = s.index('The second place is (1256), T 22094-22130 (rows 25, 26):')
old = s[a:b]
new = (
 '*Repair:* the mathematics needs none, only the citation. `Broad.trace` (`YM/R2I/Campaign/Accepted.lean` 135) proves `Result` for every `Final` on the same family, as T says at 15076. The one difficulty is that `constructed` hides the family ("there is a C"). There are two clean ways around it, and neither needs opening a proof.\n\n'
 '* (i) Cite `YM.Nonperturbative.continuum_with_position_tests` (`YM/Nonperturbative/Continuum.lean` 28-39) instead of `constructed`. It is one of the replayed endpoints, it has the same content for H1 to H5, and its statement NAMES the family: `let R := fundedRun hG hb`, then `F : Final R.family (p.refine q) S`. So `Broad.trace` and `Broad.logBudget`, which hold for `R.family`, apply to the F that it returns. (T 15076 cites these lines, but advises to keep an argument from inside the proof; that is not necessary.)\n'
 '* (ii) Cite the structure `Broad` itself, that is `R2IGoals.fromFunded` (`Accepted.lean` 150-167) for the run of `constructionRun` (`YM/Independent/ConstructionRun.lean` 14-28). This single statement contains every Lean input of H1, H3, H4 and H5: `trace` and `logBudget` for the family, and, in the field `refine`, for every extraction order an F with its Almanac L, `EveryPhase.Completed F L` (from which `Core` gives the Wightman axioms of each phase), `Trace.Target.Result F h`, the OPE data and `Mantle`. **It is the best citation, because it is the same in both releases** (November: `YM/R2I/Campaign/Accepted.lean` 114-152, same code), and November\'s public proof is built from exactly this statement (`Comparators/Existence/Solution.lean` 32-43).\n\n')
pairs.append((old, new))
rep('Same repair, with `Broad.logBudget` (Accepted.lean 133) and `Broad.trace`. One reservation:',
    'The same two citations repair it (`Broad.logBudget`, `Broad.trace`, and `Broad.refine` for `Mantle`). One reservation:')
rep('* **Repair:** inside the November tree. The public proof uses the same run and the same `Final` F (`Comparators/Existence/Solution.lean` 32-57), which carries `F.room.copies : CellHyp`, and the Lean files of the H3 chain have the same code as in October. A clean fix would be one more field in `ContinuumLimit`, for example the statement of `Almanac.copy` for the weak bound and of `Wcmain` for the sharp one.',
    '* **Repair:** cite `Broad` as in (2)(ii) and work with the F that `Broad.refine` returns. The public proof builds its hierarchy from such an F (`Comparators/Existence/Solution.lean` 32-57), F carries `F.room.copies : CellHyp`, and the Lean files of the H3 chain have the same code as in October. If one wants to use only the PUBLIC statement, it would need one more field in `ContinuumLimit`, for example the statement of `Almanac.copy` for the weak bound and of `Wcmain` for the sharp one.')
for old, new in pairs:
    n = s.count(old)
    if n != 1:
        print("MATCHES", n, "for:", old[:90]); sys.exit(1)
for old, new in pairs:
    s = s.replace(old, new)
open(p, "w", encoding="utf-8").write(s)
print("applied", len(pairs), "replacements; length", len(s))
