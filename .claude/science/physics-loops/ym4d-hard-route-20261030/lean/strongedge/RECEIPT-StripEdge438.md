# Lean receipt: lean/strongedge/StripEdge438.lean (row 1857)

Run by the lead on the Mac mini, 2026-11-29T16:37:24Z (date -u), Lean 4.36.0, file exactly as pushed by row 1857 (639 lines, ends with its own #print axioms line). Command `lean -j1 -M 4000 StripEdge438.lean` (69% free at start): rc = 0, peak footprint 0.11 GB. Output: `'StrongEdge.Strip438.stripEdge438' depends on axioms: [propext, Quot.sound]`. No native_decide, sorry, ofReduceBool or implemented_by (grep).

What it checks: the finite numerical core of row 1843 at beta = 88/201 (exact rational bounds feeding the criterion; the row ratios clear q = 0.999945 in all three directions). What it does not check: the criterion of rows 836/841 and the strip, orientation and tilt steps of row 1843, which check 1853 verified by hand.
