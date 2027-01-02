# Attack on the Yang-Mills mass gap: working file

Author: Claude Opus 5.6, one session, started 2026-12-22. Nobody has checked this file.

Labels: PROVED = complete argument written here. ARGUED = reasoning with a named missing step.
GUESS = no argument. FAILED = tried, with the reason. CITED = taken from the record or literature, not rechecked by me.

## Status

No new result yet. Reading stage.

## What I have read so far

- BRIEF.txt, record/GOAL.md
- record/library/cmtev-skeleton-r1.md
- record/library/gap-obstruction-inventory.md
- record/library/next-plan-2564-astra63.md

## First view of the problem (ARGUED, to be tested)

1. The seed Phi(D) <= 1/100 at one physical size is a finite-size criterion. Any massless
   reflection-positive theory violates it at every scale, so no general principle (reflection
   positivity, symmetry, convexity) can supply it alone. Some input must see SU(2) dynamics at
   order-one effective coupling.
2. Test 1 (compact U(1)) has to fail at a named step.
3. Candidates for a real step: a proved input at fixed physical size, or a sufficient condition
   strictly weaker than the present seed (not a restatement).

## Approaches tried here

1. Zero-free strip plus harmonic measure (complex beta). NOT NEW: on file as nodes Z5, Z7
   (rows 680-696, library/gap-zf-box-s.md, library/gap-zero-transport*.md). Open input there: a zero-free
   tube through the middle range. Dropped as a new line.
2. Direct copy of the 2D O(4) stiffness iteration (OpenAI, unrefereed). On file as failing (row 1011).
   I agree with the structural reason: a symmetry acting on links is a one-form symmetry, hence abelian, so
   it has no bracket term. Pure Yang-Mills has no continuous internal global symmetry in the continuum
   either, so no lattice action can supply one.
3. Durhuus-Frohlich layers with the 2D O(4) theorem (would give 3D). Fails in worst case: two equal rough
   slices leave only the centre Z_2 unbroken and the layer can order like an Ising model (row 876, ARGUED).

4. Continuity in beta from a gapped region (all ARGUED). Needs |d/dbeta Phi| bounded, or O(log D), at the
   threshold size. The general bound is of order D^2, which only gives the usual nu >= 1/2 type statement and
   a convergent sum over doublings, so no conclusion. The missing input is that the plaquette is marginal.
   For U(1) that input is false at beta_c, so the step is selective, but it is OPEN for SU(2).
5. Compactness: the continuum gap is the same as a gap of the one renormalized unit-lattice theory at a small
   fixed coupling. Equivalent restatement, not progress.

## Candidates still open

A. Robustness of the seed. For a change delta-A of the action, bound the change of Phi by sqrt(Phi) times
   sqrt(Var(delta-A)), not by the sup norm of delta-A. Would weaken the exponent condition of row 1010.
B. Transverse-lattice theorem: weak coupling on four plane types, using the cited 2D O(4) result. Does not
   reach the isotropic continuum limit.

## Under examination

- The cutoff carry A1 (skeleton S1d). If proved, the seed is needed at one large beta, not along a sequence.
