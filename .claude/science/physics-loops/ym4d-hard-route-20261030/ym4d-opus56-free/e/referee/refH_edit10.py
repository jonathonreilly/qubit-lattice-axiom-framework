# One-time edit helper: more direct Lean sources for H1 (structure EveryPhase.Completed), and new checks.
# Usage: python3 -I refH_edit10.py "<path of refH.md>" "<path of refH_check.py>"
import sys
p, q = sys.argv[1], sys.argv[2]
s = open(p, encoding="utf-8").read()
pairs = []
def rep(old, new): pairs.append((old, new))

# 1.1: second structure
rep('`Hierarchy` (`YM/Euclid/Words.lean` 141-148) is the list `laws : S.Basic, spin : S.RealSpin, translations : S.Homogeneous, positive : S.RP, onTests : S.RPSmear, smooth : S.Smooth, order : S.Capped`.\n',
 '`Hierarchy` (`YM/Euclid/Words.lean` 141-148) is the list `laws : S.Basic, spin : S.RealSpin, translations : S.Homogeneous, positive : S.RP, onTests : S.RPSmear, smooth : S.Smooth, order : S.Capped`.\n\n'
 'A second structure carries the real-time side: `EveryPhase.Completed F L` (`YM/EveryPhase/Extension.lean` 51-71). `constructed` exports it, because it is the field `reconstruction` of `Independent.Core` (`YM/Independent/Core.lean` 21). It also speaks about EVERY phase i, and it contains some facts that T derives by hand:\n\n'
 '```lean\n'
 'structure Completed (F : Final C f S) (L : Almanac F) : Prop where\n'
 '  isTheory (i) : (L.actors i).Realizes (W:=(L.contours i).world) F.sector.turns F.room.kernel.spin\n'
 '  into_onto (i) : Surjective (L.J i)\n'
 '  euclid (i) : (L.chambers i).UniqueHeat\n'
 '  ...\n'
 '  continued_stress (i) : Stress.Force S (F.α.ensemble i) (L.contours i) F.sector.turns F.sector.derivatives\n'
 '    F.room.kernel.spin (L.actors i) F.sector.energy\n'
 '```\n\n'
 'T does not cite this file (I searched T for its composite names). Where it is more direct than T\'s own source I say so below.\n')

# reflection positivity in all planes
rep('`T.respects S` are exactly fields available for each i. MATCHES.',
 '`T.respects S` are exactly fields available for each i. The lemma `EveryPhase.allPlanes` (`YM/EveryPhase/Extension.lean` 85-88) puts them together: every phase i, every axis, every K in O(4), every shift. MATCHES.')

# vacuum
rep('MATCHES. (The field `heat : UniqueHeat` of the Certificate alone would give this only for the selected phase. T correctly cites `HeadlineSpec`.)',
 'MATCHES. A more direct source, not cited by T: `Completed.euclid (i) : (L.chambers i).UniqueHeat`. It says, for EVERY phase i, that each heat-invariant vector of the EUCLIDEAN chamber of phase i is a multiple of the empty word (`UniqueHeat`, `YM/Phase/Mixture.lean` 35; proof `YM/EveryPhase/Vacuum.lean` 146-153). This is literally "the chamber ground space is one dimensional in each phase", T 14437, with no detour through (774). (The field `heat : UniqueHeat` of the Certificate is about the selected phase only.)')

# Ward identity: real-time version
rep('MATCHES. The rotation law 95-97 is the analogous statement for so(4).',
 'MATCHES. The rotation law 95-97 is the analogous statement for so(4). The real-time version is exported too, for every phase: `Completed.continued_stress (i)`, that is `Stress.Force` (`YM/EveryPhase/Implement.lean` 81-92). In words: in the Wightman theory of phase i the smeared J is symmetric, hermitian, conserved and Lorentz covariant, and the commutator of its charge (smeared in time, cut off in space outside the region of the test function) with any field is the infinitesimal translation or Lorentz transformation (`Generates`, 56-58). T derives its real-time version by hand (CLXV.1) and does not cite this one.')

# nontriviality
rep('MATCHES AFTER A SMALL ARGUMENT (the one T gives).',
 'MATCHES AFTER A SMALL ARGUMENT (the one T gives). There is a shorter one from an exported fact: `Realizes.faithful` (`YM/Fields/System.lean` 58, 131), which `Completed.isTheory i` gives for every i, says that a label which is not null has a nonzero field in phase i. The label Θ_J minus its mean in phase i is not null, because the centered trace pair of the selected phase is not zero. Its field has mean zero in phase i, so it would vanish if the Hilbert space of phase i were one-dimensional.')

# by-product
rep('Verdict on H1: every atomic claim has a declaration,',
 '* **Not asked for, but exported and not cited in T:** a low-energy bound that is COMMON to all phases, `Completed.light` and `Completed.heat` (`EveryPhase/Extension.lean` 57-63, `EveryPhase/Light.lean` 221-222). For every finite sum A of products of fields smeared with compactly supported tests there is one M such that, for all phases i, the energy distribution of AΩ gives (0,u] at most M u² (0 < u ≤ 1), and ⟨AΩ, (e^{-sH} − P₀) AΩ⟩ ≤ M s^{-2} for s ≥ 1.\n\n'
 'Verdict on H1: every atomic claim has a declaration,')

# table rows
rep('| 4 | H1 reflection positivity, all planes | `Euclid/Words.lean` 123-124 `RP`; `Euclid/OtherPlanes.lean` 80-112 |',
    '| 4 | H1 reflection positivity, all planes | `Euclid/Words.lean` 123-124 `RP`; all planes, every phase: `EveryPhase/Extension.lean` 85-88 |')
rep('| 6 | H1 exactly one vacuum in EACH phase | `Nonperturbative/HeadlineSpec.lean` 70-71 `unique`, 79 `characters (i)` |',
    '| 6 | H1 exactly one vacuum in EACH phase | `Nonperturbative/HeadlineSpec.lean` 70-71 `unique`, 79 `characters (i)`; directly in the Euclidean chamber: `EveryPhase/Extension.lean` 54 `euclid (i)` |')
rep('| 14 | H1 each phase is nontrivial | `Nonperturbative/HeadlineSpec.lean` 92-95 with `retains` | yes | SMALL ARGUMENT, T\'s own (1.2) |',
    '| 14 | H1 each phase is nontrivial | `Nonperturbative/HeadlineSpec.lean` 92-95 with `retains`, or with `faithful` (`Fields/System.lean` 131) | yes | SMALL ARGUMENT, T\'s own or a shorter one (1.2) |')

for old, new in pairs:
    n = s.count(old)
    if n != 1:
        print("MATCHES", n, "for:", old[:100]); sys.exit(1)

c = open(q, encoding="utf-8").read()
anchor = '\n]\n\nbad = 0\n'
if c.count(anchor) != 1:
    print("anchor in check script not unique"); sys.exit(1)
extra = '''
 (OCT, "YM/EveryPhase/Extension.lean", 51, 71, ["structure Completed", "isTheory (i)", "into_onto (i) : Surjective (L.J i)", "euclid (i) : (L.chambers i).UniqueHeat", "continued_stress (i)"]),
 (OCT, "YM/EveryPhase/Extension.lean", 54, 54, ["euclid (i)"]),
 (OCT, "YM/EveryPhase/Extension.lean", 57, 63, ["light", "heat", "M*u^2"]),
 (OCT, "YM/EveryPhase/Extension.lean", 85, 88, ["lemma allPlanes", "ClassWords.transported"]),
 (OCT, "YM/Phase/Mixture.lean", 35, 35, ["def UniqueHeat"]),
 (OCT, "YM/EveryPhase/Vacuum.lean", 146, 153, ["theorem every (i : F.α.space.X) : (L.chambers i).UniqueHeat"]),
 (OCT, "YM/Fields/System.lean", 58, 58, ["def notLost"]),
 (OCT, "YM/Fields/System.lean", 131, 131, ["faithful : R.operators.notLost"]),
 (OCT, "YM/EveryPhase/Implement.lean", 56, 58, ["def Generates", "Season f", "Reservation X f c"]),
 (OCT, "YM/EveryPhase/Implement.lean", 81, 92, ["structure Force", "symmetric", "hermitian", "conserve", "commutator : Generates Q T R"]),
 (OCT, "YM/EveryPhase/Light.lean", 221, 222, ["theorem light_bound", "M*u^2"]),
 (OCT, "YM/Independent/Core.lean", 21, 21, ["reconstruction : EveryPhase.Completed F L"]),
 (NOV, "YM/R2I/Campaign/Accepted.lean", 114, 152, ["structure Broad", "logBudget", "refine (f:Extraction.Order)", "lemma fromFunded"]),
 (NOV, "Comparators/Existence/Solution.lean", 32, 43, ["fundedRun nativeSimple one", "R2IGoals.fromFunded", "broad.refine order"]),
 (T, "transfer.md", 14437, 14437, ["one dimensional in each phase"]),
]

bad = 0
'''
c = c.replace(anchor, extra)
for old, new in pairs:
    s = s.replace(old, new)
open(p, "w", encoding="utf-8").write(s)
open(q, "w", encoding="utf-8").write(c)
print("applied", len(pairs), "replacements; length", len(s))
