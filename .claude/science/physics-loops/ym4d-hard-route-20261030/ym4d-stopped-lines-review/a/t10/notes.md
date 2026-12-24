# T10: the deciding steps of the rebuilt bound (work/refute-g.md, section 4A)

Question: are the steps right that turn sections FH to FS of FB into rho_2(0,s] <= C c_uv s?
I re-derived them by hand and checked the numbers with `core.c` (output in `core.log`).
I did not use the checker's programs.

Notation as in section 4A: S = mass squared, u = T_2(0)Omega / S, E(dy) = energy in the transverse plane (total 1),
h = int |y|^2 E(dy) = lambda^2, m(z) = z K_1(z), g(z) = 2 J_1(z)/z.

1. e(t) >= 0. g(tM) - 1 is an even entire function of M of exponential type t and vanishes at M = 0. So (g(tM) - 1)u is a
   local smear of T_2(0)Omega and lives on lambda <= t. Hence u = g(tM)u on lambda > t, and
   e(t) = |g(tM)u|^2 - |1(lambda>t)u|^2 = |1(lambda<=t) g(tM)u|^2 >= 0. Input: finite propagation, (BE.1).
2. J(t) = <u,[min(h,t^2) - int min(|y|^2,t^2) E(dy)]u> >= 0. Jensen for a concave function, E has total 1. Input: h commutes with E(dy).
3. dJ/dt = 2t(N - P), with N = int g^2 d rho_2 - e and P = int m d rho_2. So 4A(t) = J(t) - int Omega(t sqrt s) d rho_2/s has derivative
   -2t e(t) <= 0, where Omega' = 2z(g^2 - m). Input: the law P(t) = int m(t sqrt s) d rho_2.
4. int_0^inf Omega dz/z = 0. This needs the zeroth and the logarithmic moment of 2z g^2 and of 2z m to agree.
   Zeroth: both 4. Logarithmic: both 4 log 2 + 2 - 4 gamma_E = 2.463726063. Closed form of Omega confirmed at four points.
   So for rho_2 = c ds the second term drops out and 4A = J.
5. For rho_2 = c ds: N(t) = 4c/t^2, and J = 4c E[b log b] with b = |y|^2/h and E b = 1.
   (int dh/h^2 {b min(h,1) - min(hb,1)} = b log b.) The free laws give 1/3, 11/18, 31/18, the known a/c.
6. If the intensity c(u) were unbounded, J per unit intensity would tend to 0 on suitable windows, so b = 1 almost surely.
7. b = 1 is impossible. In (FN.2) at gamma = 1 with |Z| = 1 the first harmonic drops out by centring, the second is constant in a at
   fixed D. Put l = a + b = D - 1. Dividing by the factors that are symmetric in a and b leaves
   G(a) = [b_3(-D)(2-a)(4-a) + C] / (4 Gamma(2+a/2) Gamma(3-a/2)), and G(a) = G(l-a) would be required.
   G vanishes at 6, 8, 10, ... and -4, -6, -8, ..., and at most at two more points (b_3(-D) is not 0 for |D| < 1).
   For l = -1 the mirror images of the forced zeros are odd integers. Contradiction.
   Numerically the relative asymmetry stays above 0.09 on -12 < a < 12 for every C in [-60,60] at l = -1.5, -1, -0.5.

Outcome: no wrong step among these.
Not checked by me: the law for P(t) in an interacting theory (step 1 of section 4A), the choice of windows and the limit in item 6
(semicontinuity of J, convergence of the Omega term), the approach to free Maxwell theory at short distance, and FQ itself.
The bound holds in every conformal theory, so it cannot give a gap.
