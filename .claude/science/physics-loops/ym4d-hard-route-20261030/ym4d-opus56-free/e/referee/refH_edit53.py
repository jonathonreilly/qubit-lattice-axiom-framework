# Inserts one paragraph into section 5.3 of refH.md (my own report file). Usage: python3 -I refH_edit53.py <path to refH.md>
import sys
p = sys.argv[1]
s = open(p, encoding="utf-8").read()
anchor = "**In the tree the whole chain is there, unchanged.**"
assert s.count(anchor) == 1
new = """**Inputs of (1256) that ARE public in November.** The short-distance half of T's proof of (1256) has public counterparts, partly stronger than what T proves by hand:

* T (906) and (913), convergence of all products of transported fields of all caps to the free ones with all derivatives: `mixed` with unmarked slots (`ShortDistance.lean` 104-108), for all real r → 0 and uniformly in the phase. T has to pass from subsequences to all r by hand (CXXXIV.3).
* T (909), first limit, U_r^{-1}(r⁴ J_ab) → J^M_ab: `MaxwellLimit.stress` (101-103).
* T (911), the powers of U_r and of its inverse: `FrameBounds` (72-78): forward r^{e−δ} on rows that vanish below degree e, inverse r^{−d−δ}.
* The two-scale remainder (917): for spectators at a fixed distance it is the public OPE (`CorrelationHierarchy.lean` 84-88). For a cluster of size r next to a field at distance r^α, a two-vertex tree in `PowerTreeExpansion` (`PhysicalOPE/PowerTrees.lean` 59-82) seems to give it; I did not work this out.

What is missing is the other half: the cell bound of the difference (1257) and the column of 2n copies.

"""
s = s.replace(anchor, new + anchor)
open(p, "w", encoding="utf-8").write(s)
print("ok", len(s))
