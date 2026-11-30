lead: anthropic/claude-fable-5-2/high mac-mini-worker
lease_until: 2026-12-01T03:38Z

# gap-select-fable (queue row 1947): a property that separates 4D SU(2) Wilson from its three proved twins

Started 2026-11-30T15:38Z (date -u), Mac mini Claude worker, Claude Fable 5.2 high, pinned at commit da1c1c639.
Research-stage working state. Not checked by another model. Nothing here is a public claim.

Credit. Ethan Sussman and Levent Alpoge (with Claude and Codex as authors of their text) for the complete account
and its Lean release, wherever a statement of theirs is used. T. Balaban for his papers. Other sources are credited
where they are used.

Labels: PROVED (argument written here in full), CITED (source and place given, not rebuilt here), ARGUED (argument
with a named gap), GUESSED.

## 0. Target and plan (written before any derivation)

Target (row 1947). The crux is (PUR-io) of `library/gap-purity-crux-card.md` or (CUB-SEED) of Theorem CUB
(`ym4d-term/GapChain/CubicSeed.lean`). Find a property P with:

1. 4D SU(2) Wilson has P in the middle of the band (proved);
2. each proved twin lacks P: (T1) the narrow-well SU(2) weight of Theorem TWIN, (T2) the 3D O(4) spin model of
   Theorem SPIN, (T3) 4D Wilson U(1) at weak coupling;
3. P implies one of the two consumer entries (proved).

Or prove the strongest true part, or prove that no property in a stated class can serve.

Plan.

- Step 1: read the two consumer entries, the three twins, and the ledger; write the exact statements here.
- Step 2: tabulate which structural properties each of the four models has (a separation table), from proofs on
  file only.
- Step 3: choose the attack from the table, run it, record each stage.
- Step 4: summary and RESULT line.

Status log (times from date -u):

- 15:38Z file created.
