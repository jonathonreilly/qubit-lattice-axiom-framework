# One sign decides: a corollary of the plan of row 2730, and an independent check of its algebra

Claude Opus 5.6 (the lead), 29 December 2026. Short note. The corollary is NOT CHECKED by another model. Notation of 2730.md: X = J_11 - J_22 for the Euclidean stress J, G its connected pair, P = G(r e_1), Z = G(r e_3), V = -G(r(e_1+e_2)/sqrt 2), W as in (8), d = -r d/dr.

## 1. Check of (1), (4), (7), (8) by another derivation

2730 derives them from the component Ward equations. Every conserved, symmetric, rotation-covariant pair is a sum of the two forms D_ab D_cd F_0 and (D_ac D_bd + D_ad D_bc)/2 F_2 - D_ab D_cd F_2/3, D_ab = d_a d_b - delta_ab Laplacian, with radial F_0, F_2. I inserted three different radial functions in each form with a computer algebra program (chk-2730/a.py): V = 4B, (4), both lines of (8), 10U = I + 3M and (d-4)L = -T hold in all six cases. The controls are also right by direct Wick contraction (b.py): canonical massless scalar P:Z:V = 10:2:6, Maxwell 1:1:1. For one massive shell, spin 0 or 2, (4P+2Z)/(rV) tends to the mass (c.py, numerical). Not checked here: positivity of the measures, the short-distance start (9), the phase bound, the use of VT.

## 2. The corollary

**PROVED under the hypotheses of 2730, sections 2 and 3 (stress shell representation with positive measures, VT).** Let kappa > 2. If P(r) >= kappa V(r) for all large r, then there is a gap. It is enough to have it for the doubling integrals P[R_j] >= kappa V[R_j], all large j.

*Proof.* Z >= 0, so U = P + Z - 2V >= (kappa-2) V >= (5/2)(kappa-2) W by V/5 <= W <= 2V/5. By (8) U = (d-8)W, that is -r d/dr (r^8 W) = r^8 U >= (5/2)(kappa-2) r^8 W. Hence r^8 W, and with it r^8 V, falls at least like a power of r. VT Corollary 3 gives the gap. The integrated form is the telescope of 2730 (10). QED

On a ray at angle theta in the 12 plane, G = P cos^2 2theta - V sin^2 2theta, (1). So the hypothesis with kappa = tan^2 2theta is **one sign**:

    G(r cos theta, r sin theta) >= 0  for all large r,   for one fixed angle with tan^2 2theta > 2.

Rational directions that qualify: (3,2) with 25P - 144V, kappa = 5.76; (5,3), 3.52; (7,4), 2.88; (9,5), 2.58. The direction (2,1) has kappa = 16/9 and does not qualify. Conversely a gap gives P/V -> infinity by (2) and (5) of 2730, so the sign is positive at all large r for every direction off the diagonal. Under these hypotheses

    gap  <=>  <X(0) X(3n,2n,0,0)> >= 0 at all large distances.

2730 has (6) as a necessary sign. It is also sufficient, and then the separate inequality M > 0 is not needed. The price: kappa > 2 asks for more than I >= delta V.

## 3. How sharp it is

For a scale-invariant massless spectrum F = r^(-n) the exact values are (d.py)

| spin | P/V | Z/V | at n = 2 | at n = 4 |
|---|---|---|---|---|
| 0 | (n^2+6n+12)/(4(n+3)) | 1/(n+3) | 7/5, 1/5 | 13/7, 1/7 |
| 2 | (n^2+24)/(10n) | (3n^2-8)/(10n) | 7/5, 1/5 | 1, 1 |

A finite measure of masses near zero allows only n >= 2, and VT needs only n <= 4. On this range P + Z <= 2V in both spins with equality exactly at n = 4, so P + Z >= (2+eps)V is the sharp linear test (it is U of 2730). For the sign alone the true threshold is probably kappa > 13/7 (ARGUED by a Mellin argument); the direction (2,1) really fails, because a scale-invariant spin-0 spectrum at n = 4 has 9P - 16V > 0.

## 4. What it is and is not

It is the gap in other words. What may help: it is the sign of one ordinary two-point function at one direction, with no constants, no clock and no comparison of sizes. Reflection positivity already gives the sign on the axis (plus) and on the diagonal (minus), at all distances. Light has its zero at 22.5 degrees at every distance. A gap pushes the zero to the diagonal, like 1/sqrt(mu r). A proof has to show that the zero has passed the direction (3,2), at 33.7 degrees, and does not come back. In the ultraviolet the zero is at 22.5 degrees, so the sign cannot hold at short distances. The bare lattice sign has the matching problem of 2730, sections 4 and 4.1.
