# Replaces the body of section 5.6 in refH.md (my own report file). Usage: python3 -I refH_edit56.py <path to refH.md>
import sys
p = sys.argv[1]
s = open(p, encoding="utf-8").read()
start = s.index("### 5.6 Comparison of the two trees")
new = """### 5.6 Comparison of the two trees

I compared the whole October tree `YM/` with the November files of the same names (script `refH_compare.py`; comments are removed before the code is compared). Of 9,457 October files:

* 8,130 are byte-identical, among them `EveryPhase/Pack`, `OS/Train`, `OPE/Eye/Fast`, `OPE/Log/Fees`, `MergeProof/Gardens`, `SharpGram/Assembly/SameFactory`, `UVExtension/Harvest/Barn`, `Independent/Core` and `Independent/ConstructionRun`;
* 1,234 have the same code and differ in comments, `#print axioms` lines or heartbeat numbers, among them `Extraction/Center`, `Cells/Packing`, `Phase/Mixture`, `Spec/Closed`, `Euclid/Stress`, `TraceExtension/Endpoint` and `R2I/Campaign/Accepted`;
* 22 differ only in `import` lines (one of them is `Cells/Corrected`);
* 62 have different code. I looked at 18 of these, all those near the H3 chain included: renamed or moved helper lemmas, `#check` lines, changed paths;
* 9 have no namesake, among them `Nonperturbative/Headlines.lean` and `Nonperturbative/Continuum.lean`, which `Comparators/Existence/Solution.lean` replaces.

None of the 62 and none of the 9 is a file that sections 1 to 4 cite for a hypothesis. So every tree-level verdict of sections 1 to 4 holds for November too.
"""
s = s[:start] + new
open(p, "w", encoding="utf-8").write(s)
print("ok", len(s))
