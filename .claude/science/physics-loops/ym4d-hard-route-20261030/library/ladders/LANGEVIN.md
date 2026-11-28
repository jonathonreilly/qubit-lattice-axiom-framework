# Ladder LANGEVIN: large-N clustering at bare order-one coupling by Langevin tangents (row 1709)

Target (row 1709, library/gap-largen-build-astra62.md): for lambda = g^2 N in [1, 2], exponential clustering uniform in volume and rank for N >= N0(lambda), and a transfer gap. Theorem 4 (PROVED, unchecked) reduces it to one finite polynomial inequality (6): a positive bounded-range quadratic form Q on tangent data whose energy decreases under the leading generator with a positive margin.

| Rung | Statement | Status | Row | Gate |
|---|---|---|---|---|
| LV1 | Theorem 4 and the identities (1)-(5), (13), (14), (18), (21), (23), (24) | PROVED, HOLDS by check 1731 (Opus; wording corrections; counts of Lemmas 8, 13, 18 not rederived) | 1709 | done |
| LV2 | A positive local form Q satisfying (6) at one lambda in [1, 2]: must use matrix (colour-plane) weights, not scalar trace weights (Lemma 5), and survive the expansion (24) of planes chosen after observation | not closed (row 1732, unchecked): one-link instance decided (no form for g > 1); a form of radius R needs R >= (L_c - 5)/2 | 1732 | check 1739: HOLDS (one-link decision, Corollary C2 conditional, 60-square certificate with corrected remainder); three side claims fail |
| LV2b | Exact certificate pushed from lambda > 96 toward smaller lambda with radius 0, 1, 2 | lambda > 256/3 (exact 41-squares identity, row 1741, unchecked); Q = E fails at lambda <= 64; radius 1 needs lambda > 128/3 | 1741 | check 1745: HOLDS (41-square identity confirmed) |
| LV3 | Certified search for Q | format designed; base certificate at lambda > 96 (Q = E, 60 squares per site) verified exactly (row 1732, unchecked) | 1732 | Lean kernel |
| LV4 | Blocked form | DESIGNED and CHECKED: Theorem B HOLDS AFTER CORRECTION on compatible tori (check 1745); higher-harmonic identification FAILS | 1741 | done |
| LV5 | Fluctuation gap for the block-conditioned law, uniform in the background | not closed (row 1746): sup form PROVED only for 256/(3 lambda)+2aL<1 (Proposition S); refuted for frozen-exterior blocks at weak coupling (row 1753; every even N, Lemma EMB; no outer staples for even N>=2n, Theorem RING-N). Replaced by LV5a-LV5e | 1746 | check 1759 |
| LV5a | Theorem B': floor form of Theorem B with good sets (Lemmas T', D, G'); planar corollary | PROVED conditional; check 1759 HOLDS | 1746 | checked 1759 |
| LV5b | (FG-typ): gap at backgrounds passing finitely many tests, lambda in [1,2], stiff kernel; same kind as (PS) with a source (PS8w) | open; the crux. Check 1759: 'no plaquette is small' FAILS as an inference, so a small-field route at typical configurations is not ruled out | 1764 (Neon) | cross-provider check |
| LV5c | Two-cut threshold of the centre-frustrated ring (2D heat-kernel twin), filling-number variance, gap probability | REFUTED as a bad-background mechanism in the heat-kernel twin (row 1761; check 1767 HOLDS, example valid for T <= pi^2/2^16): rare collar crossings and a variance floor are incompatible for the exact heat-kernel bridge; support classification and the Wilson weights (13) open; 4D input nu_(V,p) | 1761 | checked 1767 |
| LV5d | (FG-rar): bad backgrounds have probability <= n_c e^(-kappa N) | open; tools (H3) of row 1741 | | after LV5b |
| LV5e | Fixed-N form: bad regions integrated, not frozen (Lemma GRIF; Balaban's large-field step) | not written | | after LV5b |
