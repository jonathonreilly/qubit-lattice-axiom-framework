# Phase G briefs from the Opus synthesizer: order and provider

Each brief is self-contained. It goes to a model that has read neither plan. The lead appends only
`committee/process-appendix.txt` and a footer with the output path. The report (returned to the lead
as text, because the harness refused a subagent write of `report.md`) says why each brief exists. Its
codes (E1-E7, T1-T6, N1-N5, P1-P3, W1-W3, U1-U2, C1-C12, R1-R6) refer to its sections 2-4.

## Run order

| Order | Brief | Kind | Named inequality or question | Provider | Start |
|---|---|---|---|---|---|
| 1 | `brief-long-step.txt` | crux; Gaussian GUIDE first | long step on a class the step reproduces; minimum: one interacting decrement at a named beta | OpenAI | now |
| 2 | `brief-short-step.txt` | crux; controls first | short step H -> H - c min(H, 1) through order-one stiffness, or the exact input the 2D template lacks in 4D | Anthropic | now |
| 3 | `brief-exit.txt` | crux; models first | small stiffness implies the checked entrance Phi_2 <= 1/100 | either | now |
| 4 | `brief-check-twist.txt` | check (rule 12 (a)) | row 2218: Lemma 1, Theorems A and B, Proposition F, section 7 | OpenAI | now |
| 5 | `brief-check-junction.txt` | check of an obstruction (rule 12 (g)) | rows 2205 and 2209: truth and exact scope | OpenAI | now |
| 6 | `brief-lit-crossover.txt` | reading (owner rule: new path) | prior work for briefs 1-3 | OpenAI | now; merge into row 2224 if its scope already covers Q1-Q4 |
| 7 | `brief-check-wide.txt` | check of a steering claim (rule 12 (g)) | rows 2208 and 2202 | OpenAI | when a Codex slot is free |
| 8 | `brief-coupling-window.txt` | reading and proof | port item P2: OpenAI's bare couplings against the calibrated band | either | after brief 7 holds |

If every slot is free, start briefs 1-6 together, brief 7 when a Codex slot frees, and brief 8 after
brief 7. If slots are short, start in this order: 2, 1, 3, 4, 5, 6, 7, 8. Brief 2 goes first because it
is the cheapest test of the whole route: if a required input has no 4D analogue, the route stops at
the crossover and briefs 1 and 3 lose most of their value. Briefs 4 and 5 are short checks; their
results are needed when the committee reads briefs 1-3, not while those run.

## Provider reasons

- Brief 1 on OpenAI. The 4D twist identities it may use (row 2218) and the range results (row 2198)
  are by a Claude model; an OpenAI prover gives a derivation not anchored on them. It can also serve
  as the repair round of row 2218's line under rule 13 (g), which needs a model other than the author.
  If the lead wants a named-style repair, add one sentence to item 1 of THE TASK: "Use a variance
  lower bound from an exact Ward identity and upper bounds only, not an evaluation of the ceiling."
- Brief 2 on Anthropic. Brief 1 runs on OpenAI; the two steps share machinery, so two providers give
  two independent derivations of it.
- Brief 3: either. Prior work on its question is split across providers (rows 1948, 1953, 2213 by
  OpenAI; rows 2205, 2209, 2210, 2214 by Anthropic). Run it on whichever provider has a free slot
  first; if both are free, Anthropic balances the load.
- Briefs 4, 5 and 7 on OpenAI. Rows 2218, 2205, 2209, 2202 and 2208 were written by Claude models.
  Rule 12 (d) sends checks of Claude-written notes to Codex. Rule 12 (c): targeted checks, xhigh.
- Brief 6 on OpenAI, on a reading model (owner rule: cheap models read).
- Brief 8: either. Rows 2202 and 2208 are by Claude; an OpenAI model gives an independent reading,
  but the question is new work, not a check.

## Contingent items (no brief yet; the lead writes them from the results)

- Junction round 2. If brief 5 does not confirm the obstruction's truth and scope, the cell-junction
  route keeps its share (rule 12 (g)): one repair round on the surviving form, on an OpenAI model.
- Crossover tool. If brief 2 shows that a required input fails in 4D for every class containing the
  Wilson slabs (K3 for the template's crossover): a brief to build a rigorous, finitely parametrized
  blocking step across the order-one window (the repair round of row 2217's line, on an Anthropic
  model), and an open brief on the window with no method named.
- Engine round 2 or repair, per rule 13 (c) and (g), from brief 1's result.
- Chain-end checks (rule 12 (b), (d)): batched Claude Opus checks of the Codex-written steps that the
  chain uses (rows 2212, 2204, 2200, 2199, 2211, and any new OpenAI proof), before any endpoint moves.

## Machines

- Exact finite computations that are proof steps go to the Lean 4.36.0 kernel on the Mac mini at 40
  percent free memory or more, as the appendix says. Every brief repeats the 4.36 trap: decide does
  not reduce rational comparisons; clear denominators to Nat or Int (row 2212's replay failed this
  way).
- Brief 1's GUIDE and brief 2's optional Monte Carlo guide are numerics: under 2 GB each, one BLAS
  thread, nice. Brief 1 can reuse the exact-Gaussian-sum scripts in LANE/ym4d-slab-fable/,
  LANE/ym4d-cmte-slabkernel/ and LANE/ym4d-wilsonsew/.
- Brief 8 may need OpenAI's Lean build. That build has not been replayed by the team (row 2062
  deferral). If brief 8's result rests on OpenAI's theorems, the lead's replay comes before anything
  builds on it.

## Items from the report that need no brief

- The template form of the band lemma (report section 5.1) is an owner decision, with a short
  composition argument by me (ARGUED, unchecked). It can ride on the chain-end check.
- Kill labels for rows 2198-2221 (report section 5.4) are proposals for the lead under rule 13 (g).
- No brief for: the UV carry (row 2220) and exact blocking (row 2217), which wait for a crossover
  result; the direct-crossing neutral lines (rows 2199, 2211, 2213, 2216), which wait for a named
  mechanism; stress words on the release (rows 2201, 2221), which wait for brief 7; strong-side
  bare-beta increments, which move nothing on the crux.
