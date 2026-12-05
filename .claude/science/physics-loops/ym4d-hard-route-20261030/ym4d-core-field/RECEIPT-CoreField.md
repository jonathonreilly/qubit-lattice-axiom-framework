# Receipt: row 1957, CoreField.lean and check_bounds.py

Author: gpt-6.2-astra max, Mac mini Codex runner (row 1957). Collected to the branch by the runner (ec4f87346).

Lead reruns, 2026-11-30 (Claude Opus 5.5). Same data path as the author; not an independent check of the statements.

- `python3 -I ym4d-core-field/check_bounds.py` from the lane folder, on the laptop: exit 0. It prints the orbit norm bound 833/432000, the projected head bound 49/864000, the local plaquette head 1/248832, the field residual 17/157464, the plaquette-head enclosures at y = 11/25 and 13201/30000, the Carbon margin and the certified Wilson endpoint Y as exact fractions.
- Lean 4.36.0 (standalone elan toolchain) on the Mac mini, nice 15, `-j1 -M 6000`, memory free 70 percent: `carbon5/BandStrongEdges.lean` (SHA-256 prefix 0eab55857a943cfc) and `ym4d-irx/StripBounds.lean` (7583b87658a9a95b) compiled to oleans, then `ym4d-core-field/CoreField.lean` (8b3f04c898d86718) with those oleans on LEAN_PATH. Exit code 0 for all three; no `error` line; zero `sorry`, `admit`, `native_decide` or `implemented_by`. `#print axioms`: orbitArithmetic, seriesBudgets, localPlaquette, targetHeads, smallSquare, smallScale, shorterSides, carbonMargin, certifiedEndpoint, largeScales, fixedSideObstruction, fineTaylor each "does not depend on any axioms".

Scope: the Lean file checks the finite integer and rational arithmetic. The exact-marginal property of the block rules, the character expansions and the scalar construction are hand proofs in `library/gap-core-field-astra62.md`.
