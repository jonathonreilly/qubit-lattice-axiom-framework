# Referee 2 (fresh subagent, had not seen my reasoning; read sections 0-10 of attack.md, 03:02-03:23; 8.3 was still empty)

Copied from its report by me, shortened in wording only.

## Verdicts
Theorem 4: right, no missing hypothesis. But "no level that counts in a cold box is steep" says too much (only the weighted sum is bounded, levels can
cancel). "Section 8.3 shows it failing" says too much (hypothesis is about p <= 1/46 and large r; U(1) slope at p = 1/46, r = 4 is 10.6 +- 11.8; the factor 10 is
seen only at p = 1 to 5.5 between r = 2 and 4).
Theorem 5: right, with repairs to the wording. 2 x 83.6 x .5056^2 = 42.74; log 46 = 3.829 > 3.76; L_1 >= 2l is what is needed; p > 0 is enough; even r >= 4 follows
because every step multiplies the size by 2^(j+1) >= 4 (say so). Cite Corollary 7.7 (b) for "the continuum theory". "(I) is needed only for beta_0 <= beta <=
beta_2 + 1" forgets the start size m_0: beta >= max(beta_2(sigma), log m_0/(sigma - kappa(1+1/j))).

## First step that does not follow
In reading order: 0.6 "If it holds at all large beta with a kappa < 4.0376, the continuum theory has a gap ... Without a gap it fails." (I) is conditional; where
every box is warm it holds vacuously (stable photon phase, U(1) above 1.01). It fails only on the cold side of beta*. Repair: "for all beta from one cold beta_0 on". 97 %
In the body: 3.1 "cost 0 is type (U)", as section 10 says. But "The step is false in three dimensions" is wrong support: in d = 3 the monopole operator is a relevant
scalar singlet, so the cost is 1 and "both types are possible" covers it. The example refutes counting only polynomials in f. In d = 4 the count is safe (no flux
through S^3). Only the exchange of limits is missing. 90 %

## Further points
1. 9.1 "margin of a factor 1.5", "the same number for the string tension": different number. |d log L/d beta| = |d log m/d beta| x (d log L/d log r). Dilute glueball gas:
   second factor 1.86 at p = 1/46, 1.38 at L = 7.52, 1.21 at L = 15. So with p_0 = 1/46 and kappa < 4.04 (I) is false in a gapped world. As a -> 0 it needs p_0 < .0025; near
   beta = 2.4 p_0 < 3e-9. A violation measured at p ~ .01 would mean nothing. Use a m_G of 2106.00364 Table 1, slopes 2.44, 3.43, 3.11, 2.99, 3.14. 90 %
2. 9.1 "can be broken or proved here"; "To prove the account, find out how it can fail". Only "no gap implies (I) fails" is proved. The mixed action violates both
   hypotheses, yet by Theorem 7 of the record it has the Wilson continuum limit. Repair: "broken, not proved". 95 %
3. 9.1 "So a proof must use the weak coupling or the pure Wilson form." Does not follow; must use something the mixed action lacks near its line. Weak coupling alone cannot
   suffice: the chain starts at a proven cold coupling (strong coupling) and must cross the region of order one. Say that (I) contains the hard stretch. 90 %
4. 9 (iii) "If Delta <= 0, then p >= 5.4": the formula gives 5.02 at z_A = z_B = 29. Placeholder DELTA empty, so ".08 sigma^2" has no source. 97 %
5. 9 (iii) ".012 sigma^2": assumes the cutoff effect is proportional to Delta. It is c a^2 sigma x sigma^2, c = .6 is enough. And a measured p sees the photon vacuum only if the
   run tunnels. Repair: drop the comparison, show hot and cold starts. 80 %
6. 0.7, 9 (i): "size of the smallest cold box ... measured", "cold boxes that are seen at beta <= 2.8": measured are string tension and T_c. In variant H these keep the shift .2575
   while the cold box's falls to 0. 95 %
7. Section 4 bold row "-> -1", section 7 "perfectly anticorrelated": no limit stated. At fixed beta E + B contains f^2; limit (rho^2-1)/(rho^2+1), rho = d log(1/e^2)/d log beta, -> -1 only
   for beta -> infinity. Loops of fixed size r add f^2 at relative order (r Lambda)^2. Repair: a -> 0 first, then r -> 0, and "nearly". 85 %
8. Section 4 "the only one where weakly coupled U(1) behaves differently for a reason of principle": three more rows (sum over T, trace correlator, a-anomaly). Special about the sign: no
   photon theory is known to satisfy it. 0.8 "plaquettes" -> "sums, for loops of small fixed size". 90 %
9. Section 10 "has a gap and confines at every coupling": cited section gives only the area law (Villain); formula for m_D is from section 6 of that paper. 85 %
10. 9 (i) "scales to about one per cent": a m_G/(a sqrt(sigma)) runs 3.33, 3.53, 3.53, 3.64, 3.77, 3.75 from beta = 2.30 to 2.70. Repair: "from 2.6 on". 90 %
11. 9 "a world of type (V) with its untuned critical point", 9.1 item 4 "every world without a gap that needs no coincidence", "The photon world lives in this interval": label ARGUED; the turn must
    come before beta_2, beta* may lie beyond. 80 %
12. 7 "each has a witness with a photon": zero-one-law row says "none known". 95 %
13. 3.6 "at a coupling with a cold box the added term should leave no trace": in the source the reduced model has Z = pure number, so p = 0 at every coupling, and still orders in mean field. De and
    Sarkar ignored the sign of the determinant. Authors' "most conservative view": "a lattice artifact, disconnected from the continuum limit". 80 %
14. 9.1 item 1 "so an improved action with a small constant is allowed": the class in record 7.6 has only functions of one plaquette. "This is finite" needs the record's warning in 8.4. 85 %
15. 0.9 Grady's world "does not survive later data": 8.2 ends "Not excluded: beta* above 2.8", and 3.18 is. Repair: "his scaling law does not survive". 90 %

## U(1)
Wrong or too strong: 6.4 "the theorem is known there", 9.2 "this is what Froehlich and Spencer prove" (they prove a massless phase at large beta, not a criterion from one box size); 0.6; bold row "-> 0"
is leading order only (at fixed beta a constant of order 1/beta, >= 0 by Ginibre); 3.6 "nothing to fix" (De-Sarkar study gauge-fixed compact U(1)).
Missing: (P) yes, at 1.01; 9 (i) yes; 9 (ii) does not apply; 9 (iii) same form if first order; 9.1 items 1, 2: weakly coupled U(1) fails both, as it must; 8.4 no verdict.

## Checked and right
Appendix A of the record (A2, (A.1), first part of (E1), constants). "Without a gap (I) must fail" for every p_0 <= 1/46, kappa < 4.0376, cold beta_0. Window remark. dp/dbeta. a^2 sigma = .0052,
.0005; 3.84; string-tension slopes. Quotations exact; conclusions in 3.3 allowed. 3D formula: exponent 2.4944. Section 7's list on (SIGN) agrees with the log. 8.5 first sentence has no label but can be proved
(two-constants theorem).
