# FINISH row 2155: repair round for O4 of (SC_1) (gap-o4-repair-fable)

Author: Claude Fable, repair-round author for row 2145 (written by Codex). Research text, author only, unchecked.
Status: complete (see RESULT at the end). About 45 minutes.

## Criteria fixed before any computation

Named inequality (O4): at beta = 7/10 (calibration) and beta = 1, on tori with periods divisible by 12 and >= 36, the chessboard norm of Bad_Q = {lambda_max of the transported adjacency of the reflection double of a 6^4 block >= 5} is at most 1/(81e).

Falsifier (runs first). The chessboard inequality gives z >= P_mu(Bad_Q). So:
- F1 (exact). If lambda_max >= 5 for EVERY complementary field on the tile (a deterministic lower bound, certified by an exact rational trial vector), then Bad_Q is the sure event, z = 1, and O4 is refuted at every beta (K1).
- F2 (exact). Otherwise, a certified lower bound P_mu(Bad_Q) > 1/(81e) at 7/10 refutes O4 there (K1).
- GUIDE (float, not load-bearing): Haar draws of the folded top eigenvalue, and a numerical minimisation of lambda_max over fields. If the minimisation finds a field with lambda_max < 5, F1 is dead.
Kill rule for my own route: if no proof route beats the calibration at 7/10, stop and record where it fails.

Labels: PROVED (by me here, unchecked), CITED, ARGUED, GUESSED, GUIDE (float or Monte Carlo, never a proof step).

## Sources and credit

Read: FINISH rows 2130, 2143, 2145, 2152, 2154 and rules 12, 13; `library/gap-coherence-astra62.md` (whole); `library/panel-opus-2143.md` (whole); `ym4d-coherence/folded_guide.py`, `ym4d-coherence/check.py` (colour and plaquette definitions), `ym4d-coherence/guide.txt`; `library/gap-sfsheet-repair-astra62.md` section "Two link colours" (graph G).
Credit: the chessboard estimate is Lemma 8.7 of CA-II by Ethan Sussman and Levent Alpoge, with Claude and Codex (cited through rows 2130/2145). The colouring is Carbon's and Neon's (rows 2016, 2105); G is row 2116's; the event is row 2143's (Claude Opus); the folded operator and the first three Haar quotients are row 2145's (Codex). Balaban's papers are not used in this row.
No repository search beyond the lane rows above was run (time); row 2145's search stands for the event.

## Outcome in one paragraph

The event Bad_Q is not rare. It is typical. The reflection double creates states localised at the 16 corners of the tile, and these push the top eigenvalue of the double to about 5.02-5.14 for Haar fields and for Wilson fields at beta = 7/10 and beta = 1. All 6 Haar tiles and all 80 Wilson tiles I drew are bad (GUIDE). Since the chessboard norm is at least P_mu(Bad_Q), the named inequality O4 is false at both couplings if the guide is right. I could not certify this: there is no deterministic lower bound of 5 (a field with folded top eigenvalue 4.957 exists, GUIDE), and the one exact tool on file for a Gibbs lower bound (row 2145's one-link density floor) is below 1/(81e) already for one constrained link (PROVED, exact). No proof of O4 is possible on this evidence, and none was found. Row 2145 had the decisive numbers in its own guide (5.099, 5.080, 5.051, all above the threshold 5) and did not read them as a falsifier.

## 1. The falsifier inequality (PROVED from CITED)

The chessboard estimate bounds a product of tile events by the product of their norms. For one tile it reads P_mu(Bad_Q) <= z_mu(Bad_Q) (CITED, CA-II Lemma 8.7 as used in `library/gap-coherence-astra62.md` eq. (2)). So a lower bound on the Gibbs probability of Bad_Q is a lower bound on the norm. The symmetric sector of the double is an invariant subspace of the transported adjacency. In orthonormal coordinates it is the folded operator with plaquette weights w_p / sqrt(w_v w_v') (row 2145, section "Which field is doubled"). Hence lambda_max(double) >= top eigenvalue of the folded operator, and {folded top >= 5} is inside Bad_Q.

Check of my folding weights against an exact known value: the flat field gives folded top eigenvalue 6.000000 (`ym4d-o4-repair/guide1.out`); the exact value is 6. My implementation (`ym4d-o4-repair/fold.py`) is separate from row 2145's and reproduces its three numbers (5.0994, 5.0796, 5.0514 for seeds 1-3). Agreement of the two is not the check; the flat value 6 is.

## 2. GUIDE: Bad_Q is typical (float and Monte Carlo; not load-bearing)

Haar, full tile (`ym4d-o4-repair/guide1.py`, `ym4d-o4-repair/guide1.out`): top three folded eigenvalues per seed.

| seed | top three | mass of the top vector within sup-distance 2.5 of a corner |
|---|---|---:|
| 1 | 5.0994, 5.0869, 5.0723 | 0.84 |
| 2 | 5.0796, 5.0746, 5.0596 | 0.88 |
| 3 | 5.0514, 5.0489, 5.0426 | 0.90 |
| 4 | 5.0406, 5.0354, 5.0331 | 0.92 |
| 5 | 5.0525, 5.0439, 5.0358 | 0.86 |
| 6 | 5.0609, 5.0469, 5.0461 | 0.90 |

The top states sit at tile corners. Row 2143's guide value 4.65 is for the ordinary periodic torus. The event of (SC_1) is defined on the reflection double, and the double is more coherent: at a corner 16 mirror images of the same field meet, so every closed walk that leaves through a mirror plane and returns by the mirrored path has trivial transport.

One corner alone, Dirichlet outside the box [0,m]^4 (`ym4d-o4-repair/guide2.out`; a lower bound on the folded top):

| m | nodes | flat value | Haar min / median / max | fraction >= 5 |
|---|---:|---:|---|---:|
| 2 | 108 | 5.3334 | 4.604 / 4.814 / 5.019 (200 draws) | 0.005 |
| 3 | 384 | 5.6411 | 4.779 / 4.938 / 5.129 (200 draws) | 0.145 |
| 4 | 1000 | 5.7767 | 4.911 / 4.972 / 5.048 (30 draws) | 0.23 |

So one corner is bad with Haar probability of order 1/4 or more, and a tile has 16 corners.

Wilson measure (`ym4d-o4-repair/gibbs.py`; heat bath on the periodic 8^4 torus, 8 + 3 sweeps per sample, closed tile [0,6]^4 cut at the origin; outputs `ym4d-o4-repair/gibbs07.out`, `ym4d-o4-repair/gibbs10.out`). Normalisation check against an exact value: the mean plaquette is 0.168 at 7/10 and 0.238 at 1; the exact one-plaquette values r(beta) = M'/M are 0.17153 and 0.24019 (`ym4d-o4-repair/norm.out`, exact series), and the strong-coupling plaquette equals r(beta) to leading order.

| beta | tiles with folded top >= 5 | min / median / max |
|---|---:|---|
| 7/10 | 40 of 40 | 5.017 / 5.058 / 5.108 |
| 1 | 40 of 40 | 5.016 / 5.066 / 5.143 |

Direction of the estimator (rule 12 (h)): the folded top is a lower bound on lambda_max of the double, so "folded top >= 5" implies Bad_Q. The samples are successive heat-bath states (3 sweeps apart), not independent. The 8^4 torus is not in the named family (periods >= 36); at these couplings the plaquette correlation is short, so I expect no change, but this is not tested. Read as: P_mu(Bad_Q) is near 1 at both couplings, against the target 1/(81e) = 0.0045.

## 3. Certification attempts, and where each fails

Target of the falsifier: a certified P_mu(Bad_Q) > 1/(81e) at 7/10.

F1, sure event. If every field were bad the norm would be 1 at every beta. This fails (GUIDE). A soft-max gradient descent on the full tile (`ym4d-o4-repair/descent.py`, `ym4d-o4-repair/descent.out`) takes a Haar field from 5.067 to a field with top three folded eigenvalues 4.9566, 4.9496, 4.9490, still falling at 100 steps. Caveat: this is the symmetric sector only; the sectors odd under a mirror vanish on that mirror plane and were not computed. The largest exact deterministic bound I can state is weaker than 5: on an induced tree of the folded graph the transports can be gauged away, so lambda_max is at least the tree's weighted Perron value for every field; the corner star gives sqrt 8 (folded weights 2, sqrt 2, sqrt 2). I found no induced tree near 5 and the descent says none exists.

F2, exact Gibbs lower bound through one-link densities. Row 2145 bounds the conditional density of one link from below by e^{-6 beta}/M(6 beta). PROVED (exact fractions, `ym4d-o4-repair/onechord.py`, `ym4d-o4-repair/onechord.out`): at beta = 7/10, 81 < e^{16/5} M(21/5) (the partial sums give 24.11 x 5.42 = 130.7), so e^{-6 beta}/M(6 beta) < 1/(81e). Any event that constrains even one gauge-invariant link variable gets a certified probability below the target from this tool, whatever the Haar mass of the constraint. With F1 dead, this tool cannot certify the refutation. Normalisations checked in the same script: m_2 = 1/4, m_10 = 21/512, and M(t) = sum (t^2/4)^j / (j!(j+1)!) coefficient by coefficient.

F2, moments. Bad_Q contains {R >= 5} for any Rayleigh quotient R <= 6 of a field-dependent trial vector, and P(R >= 5) >= E_mu[R] - 5. This needs E_mu[R] >= 5 + 1/(81e) for a rational function of the field; the typical value is about 5.06, so the margin is there, but I have no exact Gibbs (or even Haar) expectation of such an R. Polynomial versions (y.A^{2k}y against 5^{2k}, upper bound 6^{2k}) lose the factor (5/6)^{2k} and fail for every k that resolves the eigenvalue.

What a certificate would need (ARGUED; not done): (i) an exact Haar lower bound on P_H(one corner bad), for instance a second-moment bound on closed-walk counts at the corner with exact Haar contractions; (ii) a comparison of the Wilson law of the tile's complementary links with Haar in L^2, which at beta = 7/10 <= 353/500 the full KP expansion of rows 2152/2154 could supply (the density is Z(U)/Z_W and its first field-dependent term is row 2143's 4 r^4 per 2x2 patch). Neither is a short computation. Until one exists the refutation is GUIDE-level.

## 4. Proof attempts for O4

None can succeed if section 2 is right: O4 asks for an upper bound 0.0045 on a probability that the guide puts near 1. The two openings left by row 2145's scope paragraph (a smaller exact f_0 - f_W; a smaller joint integral of 1_{all bad} Z(U)) do not help, because the obstruction is not the price of flat fields. The Haar mass of the event is itself of order 1. Row 2143's M3 route (coherence as a volume-order large deviation under a strongly coupled marginal) fails for the same reason: the corner states need no coherence of the field; the mirror symmetry of the double supplies it.

The calibration at 7/10 is not met by any route, as the kill rule requires me to record. Stopped here.

Remarks on scope (ARGUED; not a new statement, no reformulation is proposed as output). (a) The kill is of the event as defined: threshold 5 on the reflection double of a 6^4 tile. It says nothing about lambda_max on the ordinary torus (row 2143's 4.65) or about M1's good-block contraction. (b) The chessboard estimate applies to any event that depends on the links of one closed tile; it does not require the event to be defined through the double. (c) At beta = 7/10 the walk threshold 1/r + 5r is above 6 (r(7/10) = 0.1715 gives 6.69), so no field is bad for the walk test there; the threshold 5 at 7/10 was a calibration of the event, not of the method. At beta = 1 the walk threshold is 5.364 and the sampled folded tops reach 5.14.

## Lean

None. The one PROVED computation is positive-series rational arithmetic in `ym4d-o4-repair/onechord.py`.

## Files

`ym4d-o4-repair/fold.py` (folded operator), `ym4d-o4-repair/guide1.py`, `ym4d-o4-repair/guide2.py`, `ym4d-o4-repair/descent.py`, `ym4d-o4-repair/gibbs.py`, `ym4d-o4-repair/onechord.py`, and their outputs `guide1.out`, `guide2.out`, `descent.out`, `gibbs07.out`, `gibbs10.out`, `norm.out`, `onechord.out`. One numeric process at a time, one BLAS thread.

Yardstick: no change. Strong endpoint 353/500, weak endpoint existential, no lemma inside the band.

RESULT: killed. O4 of (SC_1) is not proved at 7/10 or at 1 and no beta or torus family is certified. Kind: K1 at GUIDE level only (not certified): the event is typical, not rare; folded top eigenvalue >= 5 in 6 of 6 Haar tiles and 40 of 40 Wilson tiles at each of beta = 7/10 and 1 (corner states of the reflection double, range 5.02-5.14), so z >= P_mu(Bad_Q) is near 1 against the target 1/(81e). The certified falsifier failed: no deterministic bound (a field with folded top 4.957 exists, GUIDE) and the exact one-link density floor is below 1/(81e) for a single link at 7/10 (PROVED). Until a certificate exists the formal kind is K3 for every proof style (the repair round found no route that meets the 7/10 calibration).
