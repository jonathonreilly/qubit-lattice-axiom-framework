> Row 2637, snapshot of 2026-12-24T15:40Z of a run that is still going. Author: Claude Opus 5.6 at max effort. NOT CHECKED by another model.

# all-couplings-plan: from one coupling to every larger coupling (author: main worker, 24 Dec). STATUS: ARGUED, plan only

Claim (T-all). Let m >= 1, C_0 < sigma < (3/2) C_0. There is beta_* such that: if the m-level test e_{m+1}(w) <= eta_m holds at ONE beta_1 >= beta_* on ONE box n_1 x (2 n_1)^3, N_m <= n_1 <= e^{sigma beta_1},
then for EVERY beta' >= beta_1 it holds on some box n' x (2n')^3 with n' <= C n_1 exp( C_0 (beta'-beta_1) (1+o(1)) ).
Contrapositive: if at one large beta' the test fails for all n <= e^{sigma beta'}, then it fails in this sense at every smaller beta >= beta_*. One coupling decides all larger ones.

Ingredients.
 I1. (S2) For a schedule whose first plateau has the constant odd ratio q (any depth): with f_q(beta) := bare coupling after one more refinement by q at the same terminal coupling h,
     |sum c_j log Z(jn;(2n)^3) at beta - the same with n -> qn at f_q(beta)| <= C V a^D, V = physical volume of the box, a = spacing, in units of the unit scale of the q-schedule, D < 2, as long as C V a^D <= 1.
     The comparison is symmetric: the test can be carried up (refining) and down (coarsening).
 I2. f_q does not depend on the depth (one more coarse step on the first plateau is only a change of the unit of length: Finding 3 of one-coupling.md), it is continuous and increasing, slope near 1, and
     f_q(beta) = beta + b_1 log q + O(beta^{-kappa}) for some kappa > 0, b_1 = 1/C_0.
 I3. Two odd ratios q_1, q_2 = q_1 + 2, both above the threshold of the text: multiplicatively independent (a common base would divide 2). So {a log q_1 - b log q_2} is dense in R.
 I4. Lipschitz: for fixed q the combination sum c_j log Z(...) at spacing a, as a function of the bare coupling, has Lipschitz constant <= C V (V in unit-scale units, NOT the number of fine sites), because it is a function of the terminal coupling h and log Z^ has h-derivative <= C V.
 I5. Theorem FL: from the test at n one gets the test with arbitrarily small error at all n' >= A n. This absorbs a bounded change of the box and the need for multiples of 4B.

Argument. Let f = f_{q_1}.
 (a) Climb with ONE map: x_1 = f^{a_0}(beta_1), x_2 = f^{b_0}(beta'), both in [x, x + 2 b_1 log q_1], x as large as we like. As the orbits of beta_1 and beta' under the SAME map interlace, j = a_0 - b_0 is the number of f-steps between beta' and beta_1, j b_1 log q_1 = beta_1 - beta' + o(|beta'-beta_1|)
     (sign: j <= 0 for beta' >= beta_1 up to one step). So the errors made during the long climb cancel and do not spoil the size of the box at beta'.
 (b) Walk at height x: apply f_{q_1} and f_{q_2}^{-1} in turn, about 1/eps times, keeping the coupling in [x, x + C]. Each step is a translation up to O(x^{-kappa}); with x >= eps^{-2/kappa} the total error is <= eps. By I3 the walk brings x_1 to within 2 eps of x_2.
     The box is multiplied by q_1^a / q_2^b, which is bounded by a constant (the net displacement is bounded).
     Errors of I1 in the walk: the volume of the box in the units of the q_2-schedule is known only up to exp(O(x^{1-kappa})), but a^D = exp(-D C_0 x (1+o(1))), so C V a^D is still <= exp(-c x). Harmless.
 (c) Jump from the end of the walk to x_2 with I4: cost C V eps, V = the volume at beta' in the units of the q_1-schedule, finite; choose eps accordingly.
 (d) Go down from x_2 to beta' with f^{-b_0} (I1): error C V a(beta')^D, small if the box at beta' has n' <= e^{sigma'' beta'}, sigma'' < 1.5 C_0. With (a), (b): n' = n_1 q_1^{-j...} x bounded factor.
Order of choice: beta_1, beta', then eps (from V at beta'), then x.
Points to prove: I1 for both ratios with one bbar; I2 (rate kappa: from |e_m| <= bh_m^{-1/10+nu} and exponential convergence of alpha_m to b_1 log q on a constant plateau); I4; integrality of the boxes along the walk (n multiplied by q_1, divided by q_2: start with n divisible by a high power of q_2, possible by I5 because all large n pass;
 but n must stay <= the size allowed; the number of divisions is about 1/eps, while n'' at height x is about e^{C_0 x}, x >= eps^{-2/kappa}: enough room, but the divisibility must be arranged with the bounded factor: choose n'' as a multiple of q_2^b near the wanted size: possible iff q_2^b << n''. OK since b ~ 1/eps << x).
U(1): no asymptotic freedom, I2 fails (f_q(beta) - beta -> 0) and I1 fails (pi_1).
