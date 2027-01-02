# One-time edit helper for refH_check.py (my own script): two wrong labels, more references.
# Usage: python3 -I refH_edit8.py "<path of refH_check.py>"
import sys
p = sys.argv[1]
s = open(p, encoding="utf-8").read()
def rep(old, new):
    global s
    n = s.count(old)
    if n != 1:
        print("MATCHES", n, "for:", old[:90]); sys.exit(1)
    s = s.replace(old, new)
rep('["Stress S", "structure Conserved"', '["abbrev Stress", "structure Conserved"')
rep(' (T, "transfer.md", 15064, 15064, ["tag{811}"]),', ' (T, "transfer.md", 15063, 15063, ["tag{811}"]),')
extra = '''
 (OCT, "YM/Climb/Cells.lean", 24, 31, ["structure Scaling", "positive k : 0 < r k", "later : StrictAnti r", "drips"]),
 (OCT, "YM/Nonperturbative/Continuum.lean", 28, 39, ["theorem continuum_with_position_tests", "let R := fundedRun hG hb", "Final R.family (p.refine q) S", "Core.{u,v} hG F L Q", "Pert.FirstExtension F X"]),
 (OCT, "YM/R2I/Campaign/Accepted.lean", 150, 167, ["lemma fromFunded", "Trace.Target.Result.{u} F h"]),
 (OCT, "YM/R2I/Campaign/Accepted.lean", 135, 135, ["trace : ∀ (f:Extraction.Order)", "Trace.Target.Result"]),
 (OCT, "YM/Independent/ConstructionRun.lean", 14, 31, ["theorem constructionRun", "def fundedRun"]),
 (OCT, "YM/OPE/Orbits/Separated.lean", 30, 30, ["algebra_rate"]),
 (OCT, "YM/Source/Construction.lean", 74, 75, ["theorem reality"]),
 (OCT, "YM/Source/Construction.lean", 88, 89, ["theorem rotated"]),
 (OCT, "YM/OS/Slabs.lean", 19, 19, ["def Slab"]),
 (NOV, "YangMills/LatticeFields.lean", 64, 66, ["reflection"]),
 (NOV, "YangMills/Wightman.lean", 229, 233, ["spectralRepresentation", "positiveEnergy"]),
 (NOV, "YangMills/Wightman.lean", 273, 277, ["structure Axioms", "w0", "w3"]),
 (NOV, "YangMills/PhysicalOPE/PowerTrees.lean", 41, 43, ["def powerBound"]),
 (NOV, "YangMills/PhysicalOPE/PowerTrees.lean", 59, 82, ["structure PowerTreeExpansion", "coefficients", "spectators", "cutoffGain"]),
 (NOV, "YangMills/PhysicalOPE/Tree.lean", 60, 64, ["def iterated"]),
 (NOV, "YangMills/Existence.lean", 34, 34, ["fusionTrees : T.PowerTreeExpansion"]),
 (NOV, "YangMills/ShortDistance.lean", 101, 103, ["stress"]),
 (T, "transfer.md", 15791, 15791, ["CXXVII.1"]),
 (T, "transfer.md", 22064, 22064, ["Schatten", "O/CardsPressure"]),
 (T, "transfer.md", 22073, 22073, ["O/LogPlans", "contractivity"]),
 (T, "transfer.md", 22094, 22094, ["CLXXXIV.1"]),
 (T, "transfer.md", 22113, 22113, ["CLXXXIV.2"]),
]

bad = 0
'''
rep('\n]\n\nbad = 0\n', extra)
open(p, "w", encoding="utf-8").write(s)
print("ok", len(s))
