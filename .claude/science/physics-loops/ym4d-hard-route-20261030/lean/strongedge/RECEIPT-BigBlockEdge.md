# Lean receipt: lean/strongedge/BigBlockEdge.lean (row 1854)

Run by the lead on the Mac mini, 2026-11-29T16:49:21Z (date -u), Lean 4.36.0, `lean -j1 -M 4000 BigBlockEdge.lean`.

- First run on the file as pushed by row 1854: FAILED to compile. Line 143 used `omit` as a parameter name; `omit` is a reserved keyword in Lean 4.36, so the parser failed there and the later errors cascaded.
- Lead fix (lines 143-145 only): the parameter `omit` renamed to `skipFirst`. No other change; no logic changed.
- Second run: rc = 0, peak footprint 0.13 GB. Axiom output: `handEdge`, `handMassEdge`, `bigBlock_edge`, `bigBlock_fixed_max` and `bigBlock_policy_ceiling` each "does not depend on any axioms". No native_decide, sorry, ofReduceBool or implemented_by (grep).

What it checks: the integer certificates of row 1854 (the new integer-certificate edge about 0.50212 and the hand edge about 0.50018, the fixed-block maximum and the policy ceiling). What it does not check: the analysis that turns these certificates into clustering and a gap (the Theorem R / block-criterion chain of rows 836/841, 1845/1848, 1843/1853), which needs its own check (row 1865).
