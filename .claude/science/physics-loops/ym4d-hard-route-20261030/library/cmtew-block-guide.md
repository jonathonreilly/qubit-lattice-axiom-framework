lead: anthropic/claude-fable-5-2/high mac-mini-worker
lease_until: 2026-12-10T15:52:46Z

# cmtew-block-guide: two-step Wilson stiffness (FINISH row 2423)

Provenance: claude-fable-5-2, reasoning effort high, Mac mini worker session, checkout pinned at
commit 652f8228f of branch `claude/ym4d-hard-route`. Started 2026-12-10T03:52:46Z (read from `date -u`).
This is a numerical and analytic GUIDE. Nothing in this file is a proof step unless it is labelled PROVED,
and no floating-point number below is a proof step in any case (GOAL.md, "Computation only as a formal proof").

Labels used: PROVED (complete written argument in this file), CHECKED (by whom), ARGUED, GUESSED,
CITED (file and line), NUMERIC (floating point, guide only).

## 0. Task and plan (written before any computation)

Question (brief in `ym4d-cmtew-block-guide/prompt.txt`): for the exact SU(2) seven-path polar block of side
three at Y = 2^(2^41), does one block lower the stiffness (sign of the order-one coefficient J in
D_1 = Y + J + R), and does the effect survive at the next block (sign of the order-one part of D_2 - D_1)?

Plan, one step per response, each appended here before the next:

1. Repo search and sources: rows 2189, 2389, 2404; `library/gap-wpar-astra62.md` (2189.6-7, 12);
   `library/redo-2022-1.md` (2a), (3a), (4), (6), lines 207-239; `library/gap-weak-gauss-astra62.md` (11).
2. Registration (meshes, cutoffs, subtraction convention, controls, error estimates) before any charged sign.
3. Controls: unit tree stiffness at both depths in the quadratic model; two data paths at one small momentum;
   parallel-colour coefficient against [-27/100, -919/4050].
4. Full J = J_parallel + J_perp: estimate, at least two resolutions.
5. Two-layer law: order-one part of D_2 - D_1, or the signed terms evaluated and the first missing term.
6. Commuting-colour comparison.
7. Price of one certificate for the first sign.

Status of each step is recorded in its own section below as it is done.
