# Report of referee 3 (fresh subagent, 04:03, on Theorems 5 and 6 only; scripts in ref3_work/)

Verdicts. Theorem 5: correct. Theorem 6 (a): correct. Theorem 6 (b) (old version): the proof is correct, but its hypothesis very probably fails in a confining theory with a gap; the comment that claims the opposite is wrong, so (b) as stated is not a usable route to the gap. Every step of the three proofs re-derived.

Theorem 5. Constants safe: .50554, 83.585, 42.74, log 42.8 = 3.7565, log 46 = 3.8286. p > 0 is needed for log L and is true (every character coefficient of the link weight is positive for beta > 0). Step in beta, exponent (j+1)/j, start and liminf right; Corollary 7.7 (b) quoted correctly, hypotheses met. Cosmetic: kappa has to be measurable; use the smallest function that satisfies (I), a supremum over countably many r. "The path is free": no error found; the path must avoid the constant action, where p = 0.

Theorem 6 (a). 36 and 1152 right; decay on J and the negation of "for all large r" handled correctly.

Theorem 6 (b), old version. Distance of G' from the zeros, e^M, h, cross-cut, final size and 11/(9 pi) right; a numerical Dirichlet solution confirms the bound for omega.

The wrong comment: "so for such boxes the zeros stay outside |Im beta| < pi/(2 x 2.69) = .584. The margin is the same factor 1.5." It forgets the winding flux tubes. Their term e^(-2 sigma x^2) has modulus exp(-2 sigma |x|^2 cos(5.38 Im beta)) and explodes beyond |Im beta| = pi/(4 x 2.69) = .292. So zeros are expected near .292, below the required .389, and larger boxes do not help. Evidence: the text's own gas at |x| = 8 gives log|p| = -25, +28, +198 at Im beta = 0, .30, .389; the Migdal-Kadanoff recursion for SU(2) has its nearest zeros at .276 to .281 for sizes 2^9 to 2^15, each above e^(4.04 Re beta).

Repair proposed: delete the .584 and the margin; for any w > 0 the same proof shows that all beta >= beta_0 are cold, which excludes world (U); for the gap use zeros only around [beta_0,beta_1], at any distance and for infinitely many r, and Theorem 5 from beta_1 on.

Attempts to break: no counterexample from coexisting vacua or first-order transitions. Not checked: Corollary 7.7 (b) and its inputs, the proofs of (E2) to (E5), the GUIDE numbers.
