# Test T2: the sign (MK-Phi)_3 of library/opus56-attempt.md at D = 2 (row 2532, listed there as "Not tested")
Written before any run. Floating-point Monte Carlo, a guide, not a proof.
Claim tested: Phi2[beta](6) <= Phi2[R_3 beta](2), Phi2[f](N) = 16 log Z_N - log Z_2N, SU(2), four-torus.
Left side: integral over beta of 96*6^4*(<P>_6 - <P>_12), P = (1/2) tr U_p averaged over plaquettes, trapezoid rule, start at beta = 1.6
(finite-size effects of side 6 below that are checked by the first nodes: they must be compatible with 0).
Right side: weight w = nine-fold convolution of exp(9 beta x); path exp(s log w), 0 <= s <= 1; integral over s of
96*2^4*(<log w>_2 - <log w>_4), Simpson rule.
KILL at D = 2: left - right > 5 standard errors at one beta in 1.6..3.4. A pass proves nothing beyond "not refuted".
Validation, before the claim is read: (a) reproduce two entries of the note's table 5.3 (b = 2, D = 2: Wilson side 4 and map side 2, beta 2.5);
(b) one-plaquette and strong-coupling values of <P>.
