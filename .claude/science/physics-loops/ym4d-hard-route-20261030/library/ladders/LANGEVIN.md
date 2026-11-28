# Ladder LANGEVIN: large-N clustering at bare order-one coupling by Langevin tangents (row 1709)

Target (row 1709, library/gap-largen-build-astra62.md): for lambda = g^2 N in [1, 2], exponential clustering uniform in volume and rank for N >= N0(lambda), and a transfer gap. Theorem 4 (PROVED, unchecked) reduces it to one finite polynomial inequality (6): a positive bounded-range quadratic form Q on tangent data whose energy decreases under the leading generator with a positive margin.

| Rung | Statement | Status | Row | Gate |
|---|---|---|---|---|
| LV1 | Theorem 4 and the identities (1)-(5), (13), (14), (18), (21), (23), (24) | PROVED, HOLDS by check 1731 (Opus; wording corrections; counts of Lemmas 8, 13, 18 not rederived) | 1709 | done |
| LV2 | A positive local form Q satisfying (6) at one lambda in [1, 2]: must use matrix (colour-plane) weights, not scalar trace weights (Lemma 5), and survive the expansion (24) of planes chosen after observation | not closed (row 1732, unchecked): one-link instance decided (no form for g > 1); a form of radius R needs R >= (L_c - 5)/2 | 1732 | check 1739: HOLDS (one-link decision, Corollary C2 conditional, 60-square certificate with corrected remainder); three side claims fail |
| LV2b | Exact certificate pushed from lambda > 96 toward smaller lambda with radius 0, 1, 2 | lambda > 256/3 (exact 41-squares identity, row 1741, unchecked); Q = E fails at lambda <= 64; radius 1 needs lambda > 128/3 | 1741 | check 1745: HOLDS (41-square identity confirmed) |
| LV3 | Certified search for Q | format designed; base certificate at lambda > 96 (Q = E, 60 squares per site) verified exactly (row 1732, unchecked) | 1732 | Lean kernel |
| LV4 | Blocked form | DESIGNED and CHECKED: Theorem B HOLDS AFTER CORRECTION on compatible tori (check 1745); higher-harmonic identification FAILS | 1741 | done |
| LV5 | Fluctuation gap for the block-conditioned law uniform in the background (large fields) | queued | 1746 (Mini) | row 1753: a second well exists (exact certificate), so no beta-uniform sup-form gap; LV5 must bound the probability p_plaq of such backgrounds |
