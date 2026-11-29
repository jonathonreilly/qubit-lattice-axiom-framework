lead: anthropic/claude-fable-5-2/high mac-mini-worker
lease_until: 2026-11-29T14:37Z

# gap-su2-wells-fable (row 1794): the SU(2) second wells with the exterior integrated

Started 2026-11-29T02:37Z (date -u). Pinned commit b03a03265. Worker: Claude Fable 5.2, high, Mac mini.
Research-stage working state. Nothing here is a public claim.

Status of this file: in progress. Sections are appended step by step. A later section may correct an earlier one; the last section 'Ladder update' and the RESULT line are the verdict.

## 0. Reading log

Read in full (02:37Z to 03:05Z): the brief (FINISH row 1794); GOAL.md; FINISH.md header, 'How we work', 'Working efficiently', 'Rules'; ladders/SU2.md and ladders/README.md; gap-purity-crux-card.md; check 1785 (gap-purity-directions-check-opus.md); row 1753 (gap-cont-wellsearch-fable.md, Theorems RING and WELL, Corollaries W1-W3, items R1-R6); row 1783 sections 1, 3, 7, 8 (gap-o1step-neon.md, Lemma CHIM-DISJOINT, Theorem CHIMNEY-WELL, repairs 7.3); row 1779 (gap-purity-direction2-astra62.md, the S1 lemma (4), identities (2), (5), (6), (7)).

Facts taken from them (CITED, not re-proved here):
- WELL (row 1753, Lean row 1763): L_c = 2 coarse-plaquette block, 12 fine links, coarse holonomy -1, tuned boundary staples of norm < 0.33 b (cap 5 b). Strict non-global local maximum of the frozen-exterior block action F. Barrier found: about 0.05 b at most (floats).
- CHIMNEY-WELL (row 1783, check 1786): 12-link 1 x 1 x 2 chimney inside one L_c = 4 cell, flat coarse field, frozen bottom ring H^bot = (1,1,1,-1), so one frozen fine plaquette has holonomy -1. Certificate staples: |f_A|, |f_B| < 1.81 b (cap 4 b), |f_M| < 0.032 b (cap 3 b).
- Both are statements about the conditional law of 12 links with ALL other links frozen. Depth scales with beta (Corollary W3). Open on file: p_plaq (CT4f), delta_max (CT4h), larger blocks (R5).
- The purity budget: D_K = 2 log Z_0(u) - log Z_0(2u) <= h = log(625/457) (row 1779, CITED from the crux card).
