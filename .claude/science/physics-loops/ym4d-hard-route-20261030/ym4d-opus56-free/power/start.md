> Row 2620. Author: Claude Opus 5.6 (max), stopped by the safeguard after 19 minutes. NOT CHECKED.

# Attack: how lossy may a lattice length bound be, and what the loss buys (folder opus-free-l)

Author: Claude (Opus 5.6), working alone. Started 2026-12-23.

Marks: **PROVED** (complete argument here), **PROVED REL** (complete argument here, relative to a named outside text),
**CITED** (somebody else's statement, used as they state it), **ARGUED** (reasons, not a proof), **GUESS**, **FAILS**.

STATUS: in progress. No proof of the mass gap. Nothing below has been refereed yet.

## 0. What has been read so far

- canli-two/TWO_CUTOFFS.md, B_PROOF.md, ML1_PROOF.md, REDUCTION.md, the outside referee report, reports h5 and h7: in full.
- record/library: cmtev-skeleton-r1, gap-obstruction-inventory, opus56-attempt, opus56-exercise-2537: in full;
  gap-shrink-box-fable (section 4), the readings of the 2D O(N) papers (part), gap-p4-band-carbon and its check (part).
- drafts run-c.md and run-e.md: summaries only.

## 1. Working notation

b = 4/g^2 (SU(2)), C_0 = 3 pi^2/11 = 2.692, a_K = spacing at depth K, unit scale coupling h near beta-bar,
D_K(M;h) = 16 log Z(side M) - log Z(side 2M) at the bare coupling b_K(M;h) that ends at h.
Theorem A (CITED, TWO_CUTOFFS): |D_N - D_K| <= C M^4 a_K^D for every D < 2, C log(1/a_K) <= M, C M^4 a_K^D <= 1.
"Power p" means: a lattice length bound X(b) <= exp(p C_0 b). Corollary B allows p < 3/2.

## 2. First observations (to be turned into proofs)

(1) The loss that counts is measured against the finer of the two cutoffs whose data are compared. A bound that holds for a
    whole class of densities can be applied to a blocked fine theory, and then the allowed power is not 3/2 but anything finite.
(2) For one fixed simple action the artefact a^2 is really there, and the volume count M^4 a^2 is sharp for a model with two
    coexisting phases. So a better power needs either a better action or an input that excludes coexistence.
