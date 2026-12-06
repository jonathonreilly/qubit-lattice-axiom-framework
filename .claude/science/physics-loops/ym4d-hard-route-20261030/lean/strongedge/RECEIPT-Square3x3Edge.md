# Lean receipt: lean/strongedge/Square3x3Edge.lean (row 1852)

Run by the lead on the Mac mini, 2026-11-29T15:17:48Z (date -u), Lean 4.36.0 (lane toolchain), file exactly as pushed by row 1852 (it ends with its own `#print axioms` lines).

- Command: `lean -j1 -M 4000 Square3x3Edge.lean` (70% memory free at start). rc = 0. Peak footprint 1.21 GB.
- Axiom output:
  - `StrongEdge.Square3x3.square3x3_417` does not depend on any axioms;
  - `StrongEdge.Square3x3.square3x3_endpoint` does not depend on any axioms;
  - `StrongEdge.Square3x3.square3x3_maximal` depends on axioms: [propext, Quot.sound].
- No native_decide, no sorry, no ofReduceBool (checked by grep).

What this checks: Carbon's fixed 3x3 vertex-block integer certificate (row 1845, Proposition 5.3) at beta = 417/1000 (alpha <= 1248683009/1250000000) and at its endpoint beta = 23563772/56507365 (about 0.41700), and the maximality of that endpoint for this certificate. What it does not check: the analysis that turns the integer certificate into clustering and a gap (Theorem R of row 836 with check 841, as applied by Carbon Step 5; check 1848 checked that analysis for the 2x2 block; its 3x3 application at periods >= 5 is not separately checked).
