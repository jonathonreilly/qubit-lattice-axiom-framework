# Direct scale test of the decimation inequality (row 2532, statement (2)), written before any run (2026-12-23)

Statement: Phi2[f](bD) <= Phi2[R_b f](D). At D of several lattice units both sides are the same decreasing function of
(size / physical length) up to lattice artefacts, so the statement needs: the image action R_b f at side D is not deeper in the
confined phase than f at side bD. Row 2532 tested this only through the later flow of the map ("same later flow = same scale").

Test: thermal lattices Nt = 4, spatial side 8, 12 (16 if needed). Action = R_b(Wilson beta), one-plaquette weight from characters
(I_n(b^2 beta)/I_1(b^2 beta))^(b^2). Find beta*_b(4), the Wilson coupling whose image is critical at Nt = 4 (Binder cumulant of the
Polyakov loop crosses between spatial sides).

Reference (published, Wilson): beta_c(4) = 2.2986(6), beta_c(8) = 2.5115(40), beta_c(12) about 2.636 (interpolated / recalled, +-0.01).
Control: my code with the Wilson action must give beta_c(4) = 2.299 within 0.01.

KILL b = 2 (guide): beta*_2(4) > 2.5115 by more than 0.012. KILL b = 3 (guide): beta*_3(4) > 2.636 by more than 0.02.
PASS proves nothing. Expected from row 2532's matching: beta*_2 = 2.557 (fails), beta*_3 = 2.599 (passes by 0.037).

## Addendum (written after the first step was seen to pass, before any second-step run)

First step, b = 3: the image is critical at Nt = 4 for beta near 2.18 (Ns = 8), far below Wilson's 2.636 at Nt = 12. Row 2532's
matching ("same later flow = same scale") predicted 2.60. So that matching is wrong by about 0.4 in beta for the first step, because it
ignores the change of action from Wilson to a heat-kernel-like weight. The dangerous case is a later step, where the change of action drops out.

Second step. Let f_k(beta) = R_b^k Wilson(beta), beta_k(Nt) = the beta at which f_k is critical at time extent Nt.
The statement at f_1 needs, in the scale sense, beta_2(Nt) <= beta_1(b Nt).
 Test S2: b = 2, Nt = 4: beta_2(4) against beta_1(8). KILL b = 2 (guide) if beta_2(4) - beta_1(8) > 0.02 + 3 errors.
 Test S3: b = 3, Nt = 2: beta_2(2) against beta_1(6). KILL b = 3 at D = 2 (guide) by the same rule.
 Test S4 (if affordable): b = 3, Nt = 4: beta_2(4) against beta_1(12).
 Critical point: Binder cumulant U4 = 0.465 (3D Ising value for the cubic box) at Ns = 2 Nt, the same aspect ratio on both sides, so that
 the finite-size offset is the same on both sides to leading order. The Ns = 2 Nt value of beta is used on both sides.

## Second addendum (2026-12-23, 09:05, before any k = 1, Nt = 8 result was seen)

run4.sh was stopped after the b = 2, k = 2, Nt = 4 points (U4 = 0.055, 0.107, 0.307, 0.580 at 2.30, 2.37, 2.44, 2.51; so beta_2(4) is about 2.48)
and replaced by th3.c, which adds reflection updates with an accept/reject step. Agreement with th2 at (b 3, k 2, 2.05, Nt 2, Ns 4): 0.4246(26) against
0.4253(61). The kill rules are unchanged:
 S2: KILL b = 2 as a step-by-step inequality (guide) if beta_2(4) - beta_1(8) > 0.02 + 3 errors.
 S4: KILL b = 3 in the same sense if beta_2(4) - beta_1(12) > 0.02 + 3 errors. Ns = 2 Nt everywhere, U4 = 0.465.
Expectation before the run, from the Wilson couplings and the shift of the map: S2 close to the limit or failing by about 0.03; S4 passing by about 0.04.
