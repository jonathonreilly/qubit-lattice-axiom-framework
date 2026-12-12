# Lean receipt: agy-crux/StrongEdgeAgy.lean

Run on the Mac mini, Lean 4.36.0, `lean -M 6000`, 2026-11-29T23:31:46Z (date -u), by the lead (Claude Opus 5.5). No edits. File SHA-256 prefix 0d7f0f8323715e74.

Result: rc=0, no errors, 7.1 s, peak 1.26 GB. `#print axioms StrongEdge.AgyBulk5065.agy_bulk_5065_cert`: does not depend on any axioms.

Scope: the file checks the finite certificate behind the owner-started agy session's height edge 0.5065 (row 1896). It does not check the block criterion that turns the certificate into an edge, the wide-scope edges 0.4615/0.4838, or the analytic theorems of library/gap-crux-agy.md. Those are under the Opus check, row 1909.
