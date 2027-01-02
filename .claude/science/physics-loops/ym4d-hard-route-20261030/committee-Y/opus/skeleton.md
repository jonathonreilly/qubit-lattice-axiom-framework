# Phase Y, Y-opus: proposed amendment to the lane skeleton

Author: Claude Opus 5.5 (committee member Y-opus, FINISH row 2477), 2026-12-17. Not checked by
another model.

## Which file is the current skeleton

LANE/library/cmtev-skeleton-r1.md, where LANE =
~/ym4d-lead/clone/.claude/science/physics-loops/ym4d-hard-route-20261030, at clone commit d59c581cd53f.
FINISH.md "Current order" (line 84; row 2363) names it. Its section 0 is replaced by section 0 of
LANE/library/cmtev-contract-r8.md (GOAL.md, "Target contract"; rows 2403-2409). Its rule 14 (b) checks
were row 2408 (gpt-6.2-astra) and row 2409 (grok-4.7). The owner said on 2026-12-14 to ask before
counting landed Grok checks; I make no judgement on that here.

## Does it need to change for the route of report.md?

No structural change. The route is S1 as written: the crux on one family, in any of its forms, with
its consumer. Section 0, the milestones, the does-not-count list, S1a-S1f, S2-S16 and the gates stay
as they are.

I propose one bookkeeping amendment, below. It records the largest new line since the skeleton was
adopted (the December notebook, rows 2453-2476), so that the skeleton and the crux text name the same
forms. It adds no test, removes nothing and rejects nothing. It changes no clause that rule 14 governs.

## Why the amendment

1. S1f admits "any other sufficient estimate ... with its consumer proved". The November cube test
   (2567) has a consumer that is not proved: four premises are cited and not replayed, one is a missing
   Lean replay, and the identification of the release's perturbative graph evaluator with Yang-Mills
   is undetermined (rows 2468, 2469, 2472). So S1f gives the skeleton no place to record what a proof
   of (2567) would give and what it would still need. A conditional row does.
2. brief-crux-y.txt offers (2567) and (65) to solvers. The skeleton should name the same forms with
   the same premise states.
3. The outside thread's heat criteria (branch codex/ym4d-gap-20261215 at 8e6059353) are candidate
   consumers. Recording them as information, with their standing, saves a later run from deriving
   them again. Recording them does not count them.

## The amendment

### A. New row in section 1, after S1f

| S1g | **The November cube test (conditional form).** On the November construction
(github.com/yang-mills-group/OpenAI-YM-20261104 @ c1bb5a5566b2bad9d593980d470439f815895317), along the
matched trajectory of row 2453's notebook (LANE/ym4d-fresh-attack-astra63/build.md; the snapshot that
rows 2466-2476 used has SHA-256 2ce0ef60... and 45,140 lines): with Z(t; s³) the bulk-subtracted
limiting partition sum at time t on the spatial cube s³ (row 2468's correction; build.md §708,
(2554)), Z(s/8; s³)²/Z(s/4; s³) − Z(s/8; s³)Z(s/4; s³)/Z(3s/8; s³) ≤ ε for all s ≥ s₀, s₀/8 > Q, at
an absolute ε ≤ ε_* (Theorem 1204, (2567)); samples s_j = s₀2^{j/N} suffice (Theorem 1207).
Equivalent form: sup(log p − liminf_ord B) = ∞ with B = 32β²m²E C_ij² ((65) of
LANE/ym4d-cube-test-astra63/solution.md; row 2466). | H1-H5 of row 2468; identification of the
release's perturbative graph evaluator with textbook Yang-Mills (row 2472) | conditional: a
single-vacuum 4D Wightman SU(2) theory with mass gap ≥ (η/2s₀) log(1/(C₄ε)) ((2566)); not proved:
uniqueness of the continuum limit, identification with the equal-aspect cube limit, r = 1 (row 2468).
(2567) alone gives only a finite band and a gap on torus spectra. | OPEN. Theorem 1204 HOLDS AFTER
CORRECTION and Theorem 1207 HOLDS (row 2468, Google Carbon, one check). (2567) ⇔ (65) HOLDS (row
2475, Google Carbon, a different provider from the author). H1, H3, H4, H5 cited from the November
release, not replayed. H2: a missing Lean replay of edits found correct (row 2469, Carbon; nothing
compiled); the replay row 2471 stopped. Graph evaluator: UNDETERMINED at O(g²) composite-operator
renormalization and multi-loop subtraction, matching textbook values where tested (row 2472, Carbon).
Gap-strength: free massless fields and Maxwell violate (2567) at every size; free massive fields pass
(rows 2468, 2475). Attacks: rows 2473 and 2476 (Carbon, PARTIAL; first unproved step the weak-to-strong
crossover and (65) itself; the row 2476 note records that the 2474/2476 briefs were lead-written);
rows 2470 and 2474 (gpt-6.3-astra persistent) stopped at the usage limit without a RESULT. |

### B. S1 row: replace the first sentence

From: "S1 := S1a ∨ S1b ∨ S1c ∨ S1f;"
To: "S1 := S1a ∨ S1b ∨ S1c ∨ S1f; S1g is a conditional form of S1f on the November family (its consumer
is not yet proved);"

### C. S1 row, state column: append one sentence (information only)

"Forms on file of the same missing estimate (information; equivalences as the cited checks state
them): the seed and OneFold (2344, 2431/2434), the two numbers (2431/2434), N(r) (2281/2297), (2567)
and (65) (2466, 2468, 2475), the outside forms of rows 2443-2445, and the heat criteria of the
owner-run thread codex/ym4d-gap-20261215 at 8e6059353 (GA30, TR42, RF42; same-lineage, not reviewed,
gap-strength by the thread's own massless control; not shown equivalent to the seed)."

### D. Section 2, "How the lines combine": add one line

"- S1g + H1-H5 + the graph-evaluator identification → a candidate MS2 route on the November family
  (one identified full-field phase), subject to the open items in S1g's state column; nothing on this
  route counts toward MS2 until those premises are proved and checked."

## What does not change

- Section 0 of contract r8 and the milestones MS1-MS3.
- The does-not-count list and every gate (rows 2337, 2340), so no new rejection test.
- The order S1, S2, ..., S8, and S9-S16.

## Check before adoption

A faithfulness check of the S1g text and the sentence in C against rows 2466, 2468, 2469, 2471, 2472,
2473, 2474, 2475 and 2476, by a model of another provider. The amendment is bookkeeping. The briefs of
this phase do not depend on it.
