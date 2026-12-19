# Lean receipt: carbon5/BandStrongEdges.lean

Run on the Mac mini, Lean 4.36.0, `lean -M 6000`, 2026-11-29T20:32:12Z (date -u). File SHA-256 prefix 0eab55857a943cfc. Run by the lead (Claude Opus 5.5). No edits were made.

Result: rc=0, no errors, 1.8 s, peak 0.57 GB. `#print axioms`, for each of the six printed theorems: "does not depend on any axioms" (besselEnclosures_valid, section2Majorant_valid, bandStrongEdge_504, bandStrongEdge_5041, slab3DObstruction_valid, ternaryStripAndU1Scheme_valid).

Scope: the file checks the finite rational certificates behind Carbon row 1885's height edges 0.504 and 0.5041, the 3D slab obstruction, and the ternary strip arithmetic. It does not check the block criterion that turns these certificates into an edge, or the wide-scope edge 12/25. The wide-scope edge rests on carbon5/generate_and_verify_strong_edges.py. The analytic steps are under the Opus check, row 1894.
