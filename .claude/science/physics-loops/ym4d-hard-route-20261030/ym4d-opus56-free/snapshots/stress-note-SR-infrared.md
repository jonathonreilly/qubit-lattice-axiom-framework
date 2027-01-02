> Row 2603, snapshot of 2026-12-24T16:45Z of a run that is still going. Author: Claude Opus 5.6 at max effort. NOT CHECKED by another model.

# SR: does the infrared have fewer degrees of freedom than the ultraviolet? (24 December 2026)

Status: first full version (24 December); being checked. Labels: PROVED / ARGUED / GUIDE / GUESS / FAILED / CITED.
"PROVED" = complete argument here, relative to the hypotheses that are listed with the statement.

Statement (i) of the task: P(T)/T^4 <= C P(T_1)/T_1^4 for T < T_1, C independent of T. Statement (ii): one excitation energy of one box is >= const/size.

## 0. Answer in short (details below)

1. (i) does not follow from symmetry of the box + reflection positivity + convexity + locality on the lattice (exact lattice families, section 3), nor from exchange symmetry on ALL flat tori + convexity + Lorentz invariance (a function with every theta >= 1, section 3.3). So the known exponent theta >= 1 is the best that these ingredients give.
2. In relativistic theories C = 1 is false (section 4). I know no example with an arbitrarily large factor, and no proof that there is none.
3. **(i) is not needed if the continuum theory has a local stress tensor on the torus.** Theorem SR1 (section 2): one energy on ONE torus T^3(M,2M,2M), E_2 M >= 22 log M + K', implies the gap. The number of degrees of freedom enters only through its logarithm, because the pressure of the tube is bounded by the correlation of the forces on two opposite cross-sections, a VACUUM quantity of the box.

---

## 1. A soft statement about boxes: the Casimir number (lattice, one coupling)

**Notation.** Z(x_1,...,x_4) > 0 symmetric in its four sides; Z(x,w) = Tr T_w^x in each direction, T_w >= 0 trace class, w = (y_1,y_2,y_3) the cross-section (space box); F = log Z >= -c|x|. (These are the hypotheses of C.0(d) of attack.md; on the lattice the sides are integers, in the continuum real.)
e(w) = log of the largest eigenvalue of T_w = - ground state energy; h(t;w) = F(t,w) - t e(w) = log(1 + S(t;w)), S(t;w) = sum over the excited states of (lambda_j/lambda_0)^t; E_2(w) = first excitation energy.
For fixed (b,c): l(b,c) = lim_x e(x,b,c)/x, **k(x;b,c) = e(x,b,c) - x l(b,c)**: the *Casimir number* of the box (x,b,c) in the direction x. By C.0(d): k >= 0, convex and non-increasing in x.
In the crossed channel k is thermodynamics: k(x;b,c) = lim_X (1/X) log(1 + S(x;(X,b,c))) = x p(x), p(x) the pressure of the tube (X -> infinity) x T^2(b,c), regarded as a one-dimensional system, at the temperature 1/x.

**Theorem SR0 (PROVED; hypotheses: only those just listed).** Let r >= 1, Y = 2^j r with j >= 1, w_0 = (r,2r,2r), and

    u = exp( Y k(r;2r,2r) + h(Y;w_0) ) - 1.                                                              (SR.1)

If u <= 1/100, then for all i >= 0

    S(2^i r; (max(Y,2^{i+1} r), 2^{i+1} r, 2^{i+1} r)) <= (90 u)^{2^i}/90.                               (SR.2)

So on all cubes of side 2^{i+1} r >= Y there is one ground state and a gap >= (1/r) log(1/(90u)), and p(2^i r) = p(2^i r;(2^{i+1} r)^3) <= 2 (90u)^{2^i}/90; in particular p(Y/2) <= 0.020 < 1/46: the box (Y/2;Y^3) passes the test of Theorem W1.
Conversely Y k(r;2r,2r) <= 2 h and h(Y;w_0) <= h for h = h(r;(Y,2r,2r)): the two terms in (SR.1) are small if and only if the elongated box (r;(Y,2r,2r)) has a small excited sum.

*Proof.* Fix the two sides (2r,2r). Read F(r,Y,2r,2r) in the two directions r and Y: r e(Y) + h(r;(Y,2r,2r)) = Y e(r) + h(Y;(r,2r,2r)). With e(x) = l x + k(x):

    h(r;(Y,2r,2r)) = Y k(r) - r k(Y) + h(Y;w_0) <= Y k(r) + h(Y;w_0).                                     (SR.3)

So S(r;(Y,2r,2r)) <= u: this is (SR.2) for i = 0. Step i -> i+1: put a = 2^i r. C.0(b)(2): if a side of length 2a is doubled at the time a, the other two sides being arbitrary and fixed, an excited sum v <= 0.06 becomes <= 2v(1+2v). Double the second and the third side, and the first one if it is 2a (if not, it is Y >= 4a and stays).
At most three doublings, starting from v = S_i <= 1/90: factor <= 9.3614. Then double the time: S(2a;w) <= S(a;w)^2. So S_{i+1} <= 87.7 S_i^2 <= (90 S_i)^2/90. The gap: S(2^i r;w) >= e^{-2^i r E_2(w)}. And p(n;w) <= 2 log(1+S(n;w)).
Converse: (SR.3) and k(Y) <= k(r) give h >= (Y-r) k(r) >= Y k(r)/2, and h(Y;w_0) = h - Y k(r) + r k(Y) <= h. QED

**Corollary SR0.1 (PROVED).** Suppose log(1+S(t_0;w_0)) <= C_e |w_0|/t_0^3 at one time t_0 (*trivial extensivity*: in the construction it follows with t_0 = M_0 L^{K(beta)}/const, the ultraviolet size, from Lemma W5a and the lengthening inequality in the proof of Theorem W2'). If E_2(w_0) >= 1/Lambda and Y - t_0 >= Lambda (4 C_e (r/t_0)^3 + 10), then h(Y;w_0) <= e^{-10}. So

    k(r;2r,2r) <= 1/(200 Y),     Y ~ 4 C_e Lambda (r/t_0)^3,                                              (SR.4)

is enough for the conclusion of Theorem SR0.
*Proof.* S(Y;w_0) <= e^{-(Y-t_0)E_2} S(t_0;w_0) <= e^{-10}. Then u <= exp(1/200 + e^{-10}) - 1 = 0.0051 < 1/100. QED

**Corollary SR0.2 (three eigenvalues at one coupling; PROVED relative to the inputs of Theorem W1 and Lemma W5a).** Let beta >= beta_*, r_0 = M_0 L^{K(beta)} the box side of fixed physical size (H.4), C_1 the constant of Lemma W5a, r >= 2 r_0 even, w_0 = (r,2r,2r), Y = 2^j r <= e^{sigma beta}, j >= 1, and suppose

    (a)  E_2(w_0) (Y - r_0) >= 4 C_1 (r/r_0)^3 + 10,        (b)  Y e(r,2r,2r) - r e(Y,2r,2r) <= 1/200.

Then the conclusion of Theorem W1 holds. Here -e(r,2r,2r), -e(Y,2r,2r) are two GROUND STATE energies and E_2 is one excitation energy; (a) only asks that E_2 is not smaller than a fixed negative power of r/r_0 (times 1/r_0), if Y is a corresponding power of r.
*Proof.* Lemma W5a: log(1+S(r_0;(2r_0)^3)) <= C_1. Lengthening at the time t = r_0 from b = 2r_0 to h costs h/r_0 per side (proof of Theorem W2'), so log(1+S(r_0;w_0)) <= 4 C_1 (r/r_0)^3, and S(Y;w_0) <= e^{-10} by (a). (SR.3) reads h(r;(Y,2r,2r)) = Y e(r) - r e(Y) + h(Y;w_0) <= 1/200 + e^{-10}. Theorem SR0 (its proof uses only this number) gives p(Y/2) <= 1/46. QED
(Relation to attack.md H.11, row "ground state energies in three directions": there Y = 2r, and the excited sum S(2r;(r,2r,2r)) is "missing". With Y a power of r it is not missing any more: trivial extensivity and a very weak energy bound control it. The left side of (b) is Y k(r) - r k(Y) >= 0; for a photon it is of the order Y/r.)

*What this says.* No bound on the number of thermal levels (statement (i)) is needed, if instead of the thermal number p(r) one knows the finite-size correction of one GROUND STATE energy: **a Casimir number k(r;2r,2r) that is small like a fixed negative power of r, and an excitation energy that is not smaller than some (any) negative power of r, give the gap.** The number of species enters k linearly, but the energy of the box not at all.
*Tests.* Photon: r k(r;2r,2r) = O(1) (a constant of the shape), (SR.4) asks for r k <= (t_0/r)^{2+...}: fails. YM x photon: the same. BZ: r k = O(c). Two vacua: E_2 is exponentially small, (SR.4) fails because Lambda is exponentially large. Theories with a gap: k ~ e^{-mr}, passes.
On the lattice, k(r) small is still a statement of the strength of the gap at this r. The next section derives it from ONE ENERGY.

---

## 2. One energy on one torus is enough, up to a logarithm, if there is a local stress tensor

### 2.1 Hypotheses

Continuum theory; all lengths in units of a fixed ultraviolet length (in the construction: the length at which the renormalised coupling is fixed). M >= 16, b = c = 2M; w = w_x = (x,2M,2M) for x in an open interval I that contains M; H_x the Hamiltonian on the torus w_x, Omega_x its ground state, H' = H_x - E_0(x), P_perp = 1 - |Omega_x><Omega_x|; e(x) = -E_0(x), k(x) = e(x) - x l as in section 1 with b = c = 2M.

* **(H1)** *Partition functions.* The hypotheses of section 1 for real sides, and trivial extensivity: log Tr e^{-(H_w - E_0(w))} <= C_e |w| for w = (M,2M,2M).
* **(H2)** *Lorentz invariance of the thermodynamics of the tube* R x T^2(2M,2M): for b_0 > |b_1| the function b_0 p( (b_0^2 - b_1^2)^{1/2} ), p(x) = k(x)/x, is convex in (b_0,b_1).
  (Reason: it is lim_X X^{-1} log Tr exp(-b_0 H - b_1 P_1) on (X,2M,2M), minus b_0 l. The pressure is a Lorentz scalar, log Z = X b^0 p. On the Euclidean side: the torus with periods (b_0,a), (0,X) in the (0,1) plane is for X -> infinity a cylinder of circumference rho = (b_0^2+a^2)^{1/2} and length X b_0/rho, so log Z = X b_0 (l + p(rho)); a = i b_1. This is exactly the input that gives the known theta >= 1.)
* **(H3)** *Stress tensor on the torus.* There is a Hermitian field T_11 on R x T^3_w (w = w_x, x in I), covariant under translations, with Omega_x in the domain of the smeared fields, whose commutator at space-like distance vanishes in matrix elements <Omega_x, [.,.] Omega_x>, and which generates the change of the length x: for two *different* points s != s' of the circle of length x, and A_s = int dy dz T_11(0,s,y,z),

      e''(x) = int_{-oo}^{oo} dX < A_s Omega_x, e^{-|X| H'} P_perp A_{s'} Omega_x >        (x in I).                     (SR.5)

  (Reason: exchange of directions. For a finite length X of the tube, F(x,X,b,c) = log Tr e^{-x Hh}, Hh the Hamiltonian on (X,b,c) in the direction 1; so F'' = <Hh^2> - <Hh>^2 = <Hh(s) Hh(s')>_c for every s != s', and Hh(s) = - int dX dy dz T_11(X,s,y,z) (the energy density in one channel is minus the stress T_11 in the other one). So F''/X = int dX <A_s(X) A_{s'}(0)>_c, and X -> infinity. No contact term, because s != s'.)
* **(H4)** *Ultraviolet bound, uniform in M.* ||T_11(phi) Omega_x|| <= C_T for phi(t,x) = h(t) g(x_1) chi(y,z), h, g >= 0 fixed smooth functions with integral 1 and support in [-1/16,1/16] (g translated to any point of the circle), chi any member of a partition of unity of the cross-section into at most 4 (2M)^2 pieces of unit size. (Polynomial growth of C_T with M would only change the number K below.)

### 2.2 The theorem

Let Delta_T = the bottom of the energy spectrum (above E_0) on the vectors P_perp T_11(h g x 1) Omega_x, 1 = constant function of (y,z), for x in I. These are states of transverse momentum zero, neutral under all symmetries that leave T_11 invariant (centre fluxes, charge conjugation, reflections of the directions 2, 3). Always Delta_T >= E_2.

**Theorem SR1 (PROVED as an implication from (H1) to (H4)).** For every kappa >= 0 there is a K'(kappa, C_e, C_T) with this property. If for ONE M >= 16

    Delta_T M >= (20 + 2 kappa) log M + K'     and     E_2(w) >= M^{-kappa}                               (SR.6)

on the torus w = (M,2M,2M) (the first inequality on (x,2M,2M) for x in some neighbourhood of M), then the theory has a mass gap: one ground state and an excitation energy >= .77/M on all cubic tori of side 2^i M >= (8 C_e + 1) M^{3+kappa}.
In particular: **if all excitation energies of ONE torus T^3(M,2M,2M) are >= (22 log M + K')/M, there is a gap.**
(The first form is a one-box criterion in the channel of the stress tensor. attack.md H.11, last but one row of the table, asks for such a number; the infinite-volume analogue is Theorem R.)

### 2.3 Proof

**Step 1 (Lorentz: the Casimir number is bounded by the second derivative at the same length).** *Claim:* as measures on (0,oo)

    k''(dx) >= (2 k(x)/x^2) dx,     so    k(x) <= x^2 k''(x)/2   wherever k'' exists as a derivative.                 (SR.7)

*Proof.* k is convex, so p = k/x is locally Lipschitz and p' has locally bounded variation. Put b_0 = x cosh(eta), b_1 = x sinh(eta), c = cosh(eta), s = sinh(eta), and B = p'(x), D = x p''(x) - p'(x) (a distribution in x). For f(b_0,b_1) = b_0 p((b_0^2-b_1^2)^{1/2}) the second derivatives are

    f_00 = 3 c B + c^3 D,    f_11 = - c B + c s^2 D,    f_01 = - s B - c^2 s D,

so for a fixed vector v = (v_0,v_1), at the points with the hyperbolic angle eta,

    d_v^2 f = c (c v_0 - s v_1)^2 D + (3 c v_0^2 - 2 s v_0 v_1 - c v_1^2) B >= 0                                    (SR.8)

as a distribution in (x,eta). The coefficients are smooth functions of eta, so (SR.8) holds for each single eta as a distribution in x. eta = 0, v = (0,1): B <= 0. For eta > 0 take v_1 = 1 and v_0 with c v_0 - s = 1/(2s): (SR.8) becomes D >= (3 + tanh^2 eta) |B|. (Check: with c v_0 = s + w the second coefficient is (3w^2 + 4sw - 1)/c, the first one c w^2; the quotient 3/c^2 + 4s/(c^2 w) - 1/(c^2 w^2) is maximal at w = 1/(2s) with the value (3 + 4s^2)/c^2 = 3 + tanh^2 eta.)
Let eta -> oo: D >= 4|B|, i.e. **x p'' >= 3 |p'|**, i.e. q(x) := - x^3 p'(x) >= 0 does not increase with x.
Since p(x) -> 0 as x -> oo: p(x) = int_x^oo q(y) y^{-3} dy <= q(x)/(2x^2), hence k(x) = x p(x) <= q(x)/(2x). And k'' = 2p' + x p'' = q/x^3 + (-q')/x^2 >= q/x^3 >= 2k/x^2, because -q' >= 0 is a measure. QED
(q is the entropy density divided by the temperature 1/x in the tube; q non-increasing in x means: speed of sound <= 1, or Var H >= Var P_1 in the thermal state. For a two-dimensional conformal theory k = pi c/(6x) and (SR.7) is an equality.)

**Step 2 (exchange of directions: e'' is a correlation of the forces on two opposite cross-sections).** k'' = e''. Let delta = 1/16, x in I, x >= M, A = T_11(h g_{x/2} 1), B = T_11(h g_0 1): T_11 smeared in time with h, over the whole cross-section, and in x_1 with g near x/2, respectively near 0. *Claim:* e''(x) = int_R G(X) dX, where

    G(z) = <A Omega, e^{-z H'} P_perp B Omega>  for Re z >= 0,     G(z) = <B Omega, e^{z H'} P_perp A Omega>  for Re z <= 0.     (SR.9)

*Proof.* First, G is well defined and analytic in the plane cut along {i t : |t| >= r}, r = x/2 - 4 delta: for z = i t, |t| < r, the two expressions are <Omega, A B(-t) Omega>_c and <Omega, B(-t) A Omega>_c, and the supports of A and B(-t) are at space-like distance (distance in x_1 at least x/2 - 2 delta, in time at most |t| + 2 delta). So the two functions, analytic in the open half planes and continuous up to the boundary, agree on the segment; by Morera's theorem G is analytic across it.
Let W(z) be the same function for the fields at sharp time (smeared only with g over x_1): for Re z > 0 it is analytic, because e^{-zH'} regularises, and its boundary values are the Wightman distributions; by locality and the edge-of-the-wedge theorem W is analytic in the plane cut along {i t : |t| >= x/2 - 2 delta}. G(X) = int int dt dt' h(t) h(t') W(X + i(t - t')), |t - t'| <= 2 delta. W decays like e^{-E_2 |Re z|}, uniformly in the strip |Im z| <= 2 delta. So int dX W(X + ia) does not depend on a in this strip, and int G dX = int W(X) dX = int int ds ds' g_{x/2}(s) g_0(s') e''(x) = e''(x) by (SR.5). QED

**Step 3 (cluster lemma with a sharp rate; compare K. Fredenhagen, "A remark on the cluster theorem", 1985).** Let Delta <= Delta_T, KK = ||P_perp A Omega|| ||P_perp B Omega||. *Claim:*

    |G(X)| <= KK exp( - Delta (X^2 + r^2)^{1/2} ),        int_R |G| dX <= KK (2r + 2/Delta) e^{-Delta r}.                     (SR.10)

*Proof.* By (SR.9), |G(z)| <= KK e^{-Delta |Re z|} in the whole cut plane, up to both sides of the cuts. Let R(z) = (z^2 + r^2)^{1/2}, principal branch: z^2 + r^2 is a negative real number or 0 only on the cuts, so R is analytic with Re R > 0 in the cut plane, Re R = 0 on the cuts, and |R - (+-z)| = r^2/|R +- z| -> 0 for |z| -> oo in the half planes +-Re z >= 0. The function v = log|G| - log KK + Delta Re R is subharmonic in the cut plane, bounded above, v <= 0 at the cuts, and limsup v <= 0 at infinity, because v <= Delta (Re R - |Re z|). By the maximum principle v <= 0. Put z = X. For the integral use (X^2+r^2)^{1/2} >= r for |X| <= r, and r + |X| - r = |X| for |X| >= r. QED

**Step 4 (the numbers).** The cross-section has at most 16 M^2 pieces, so KK <= 256 M^4 C_T^2 by (H4). Let Delta = (K log M + K')/M with K = 20 + 2 kappa; we may assume K' >= 2, so 2/Delta <= M, and 2r <= x; r >= M/2 - 1/4. Steps 1 to 3 give for almost all x in I, x >= M, and by continuity of k at x = M:

    k(M;2M,2M) <= (M^2/2) 256 M^4 C_T^2 (2M) e^{-Delta r} = 256 C_T^2 M^7 e^{-Delta r},
    Delta r >= (K/2) log M + (31/64) K' - K/20           (M >= 16: log(M)/(4M) <= .0434, 1/(4M) <= 1/64).                    (SR.11)

By (H1) with t_0 = 1: S(Y;w) <= exp(4 C_e M^3 - (Y-1) E_2(w)) <= e^{-10} for Y - 1 >= M^kappa (4 C_e M^3 + 10). Let Y = 2^j M, j >= 1, be the least such number; Y <= (8 C_e + 1) M^{3+kappa}. Then

    Y k(M;2M,2M) <= 256 C_T^2 (8 C_e + 1) M^{10+kappa} e^{-Delta r} <= 1/200                                                (SR.12)

as soon as (31/64) K' >= K/20 + log(51200 C_T^2 (8 C_e + 1)): the power of M cancels, because K/2 = 10 + kappa. So u <= exp(1/200 + e^{-10}) - 1 <= .0051, 90 u <= .46, and Theorem SR0 with r = M gives the statement (gap >= .77/M on the cubes of side 2^i M >= Y). The last sentence of the theorem is the case kappa = 1, because then E_2 >= (22 log M + K')/M >= 1/M and Delta_T >= E_2. QED

### 2.4 For the constructed theory

**Corollary SR1.1 (PROVED relative to T7', T9 of attack.md H.1, and to the hypothesis that the continuum limit of the torus partition functions satisfies (H1) to (H4)).** Let h be a point of the window, and let the continuum theory of the renormalised coupling h at the unit of length have the properties (H1) to (H4). If for one M the torus T^3(M,2M,2M) of this continuum theory satisfies (SR.6), the conclusion of Theorem W1 holds.
*Proof.* (SR.2) makes S(n;(2n)^3), n = 2^i M, as small as we like for i large; by C.0(c) D(2n) = Phi(2n) <= 38 p(n) + 54 log(1+S(2n;(2n)^3)) <= 1/92. For fixed n and N -> oo, D_N(2n;h) -> D(2n) (Theorem A of the outside text = T7'), and p(2n/a_N;beta) is one of the 15 non-negative terms of D_N(2n;h). So p(2n/a_N;beta) <= 1/46 at beta = b_N(2n;h) for all large N. Since log(1/a_N) = (C_0 + o(1)) beta (H.4, up to the choice of zeta in H.3), 2n/a_N <= e^{sigma beta} for large N, C_0 < sigma < (3/2) C_0: this is the hypothesis of Theorem W1. QED
So here M is fixed first and then the cutoff is removed. No statement uniform in the bare coupling is needed, no statement about many scales, and no statement about the number of levels.

| | asks for | used in addition |
|---|---|---|
| W1 | p(r) <= 1/46: ALL levels, with multiplicity | - |
| W2' | E_2 r >= 2 log N(r) + 20, N the number of thermal levels; a priori only log N <= C M^3 is known, i.e. E_2 M >= C M^3 | - |
| W6 | (i) no growth of P/T^4 AND (ii) E_2 r >= C | - |
| **SR1** | **E_2 M >= 22 log M + K' (only in the T_11 channel; elsewhere E_2 >= M^{-kappa})** | local stress tensor and boosts in finite volume |

### 2.5 Tests and attempts to break it

1. *Free photon, any conformal theory, BZ, YM x photon.* T_11 (zero transverse momentum) creates from the vacuum of the torus a pair of photons with the momenta +-(0,pi/M,0): Delta_T M <= 2 pi. In a scale invariant theory Delta_T M is a constant. So (SR.6) fails for all large M, as it must. (In two dimensions the exact form is E_2 M <= 4 pi, from the state made by T.)
2. *Two vacua.* E_2(w) is exponentially small: the second half of (SR.6) fails.
3. *Very many species (N ~ e^{10 mM} particles of mass m).* Then p(M) is not small although E_2 M = mM is large. Excluded by (H4): C_T^2 >= const N, so K' >= 2 log N.
4. *Without a local T the statement is false.* The modular invariant function Z = |T_n J(q)|^2, T_n J = q^{-n} + sum_{m>=1} c_n(m) q^m with integers c_n(m) > 0 (Hecke operator on J), is the partition function of a circle with integer multiplicities, it is symmetric under exchange of the two directions, k = pi c/(6x) with c = 24 n, and the first excitation energy at the length x is 2 pi (n+1)/x: arbitrarily large E_2 x, and p is not small. (As a function of q the first excited level above q^{-n} is q^1.) What it lacks for n >= 2 is the state L_{-2}|0> made by a stress tensor. So no argument that uses only partition functions of tori can give "energy => gap"; this is the content of Canli's TARGET 2.2. The proof above uses the correlation function (SR.5) at exactly this place.
5. *A second phase that shows only in larger boxes (first-order transition as a function of the size).* Suppose the ground state on T^3(M,2M,2M) belongs to a phase 1 with a large gap, while a phase 2 has lower bulk energy density, -l_2 < -l_1. Reflection positivity makes every Casimir energy negative: E_0^{(2)}(M) = - l_2 M - k_2 with k_2 >= 0. So phase 1 can be the ground state at M only if k_1(M) >= (l_2 - l_1) M + k_2: phase 1 has itself a large Casimir number, i.e. it is a hot phase with many light degrees of freedom in the crossed channel, and Step 3 says that this is impossible if the forces are uncorrelated. On the lattice such systems exist (residual entropy, k = sigma (L - x) for x < L, k'' = 0 there); Step 1 excludes them: a temperature independent entropy density contradicts "s/T does not decrease with T". So both ingredients, boosts and locality, are used and necessary.
6. *Is it circular, or a restatement?* The hypothesis is a statement about one eigenvalue problem in one finite volume. It is true in every theory with a gap for M large, so on tori it is equivalent to the gap (as every sharp one-box criterion, attack.md H.15). It is weaker than W2' and W6 in kind: (i) is gone.

### 2.6 Remark on (H2): boosts are not needed, locality is enough

(H2) is used only as "Var H >= Var P_1 per unit length in the thermal states of the tube at all temperatures <= 1/M" (speed of sound <= 1). If one does not want to assume rotation invariance on a torus, it follows from locality:

**Lemma SR2 (speed of sound <= speed of light; PROVED as an implication).** Let a translation invariant KMS state at the inverse temperature x on the tube be given, and let d, j, pi be T_00, T_01, T_11 integrated over the cross-section and smeared in time with a fixed test function of integral 1. Suppose d_t d = d_X j and d_t j = d_X pi (conservation, and the same j in both: T_01 = T_10); the truncated two-point functions C_ab(X,t) = <a(X,t) b(0,0)>_c are smooth, bounded by C_1, and bounded by C_1 e^{-mu(|X|-|t|)} for |X| >= |t| + 1 (locality and clustering). Let chi_H = int dX C_dd(X,0), chi_P = int dX C_jj(X,0) (= Var H, Var P_1 per unit length). Then chi_P <= chi_H.
*Proof.* S_ab(q,t) = int dX e^{-iqX} C_ab(X,t) is analytic in |Im q| < mu. For real q, S_aa(q,t) = int e^{i omega t} S_aa(q,d omega) with positive measures; conservation gives int omega^2 S_dd(q,d omega) = q^2 S_jj(q,0) and int omega^4 S_dd(q,d omega) = q^4 S_{pi pi}(q,0) <= C q^4; and S_dd(0,t) = chi_H for all t. Let g_t(kappa) = S_dd(kappa/t,t).
On the real axis |g_t(kappa)| <= S_dd(kappa/t,0), which is <= C and tends to chi_H locally uniformly for t -> oo; g_t(0) = chi_H. For |Im kappa| <= mu t/2 the bounds on C_dd give |g_t(kappa)| <= C (t+1) exp(|Im kappa| (1+1/t)). By the three-lines theorem between Im kappa = 0 and |Im kappa| = t^{1/2}, limsup |g_t(kappa)| <= C e^{|Im kappa|}, locally uniformly. So a subsequence converges locally uniformly to an entire function g of exponential type <= 1 with |g| <= chi_H on the real axis.
Second derivative at 0: S_dd(q,t) = S_dd(q,0) + i t m_1(q) - t^2 q^2 S_jj(q,0)/2 + O(t^3 |q|^3), where by the KMS condition 0 <= m_1 = int_{omega>0} omega (1 - e^{-x omega}) S_dd(q,d omega) <= x q^2 S_jj(q,0). So g_t''(0) = - chi_P + O(1/t), g''(0) = - chi_P. Bernstein's inequality for entire functions of exponential type <= 1 gives chi_P = |g''(0)| <= sup_R |g| <= chi_H. QED
With chi_H = k''(x) and chi_P = - p'(x) (the enthalpy relation Var P_1/L = T(eps+P), i.e. the local Ward identity [T_00(X),T_01(0)] ~ i (T_00+T_11) delta'(X) together with KMS) this is x p'' >= 3|p'|, the only thing taken from (H2) in Step 1. So all hypotheses of Theorem SR1 are properties of a local, conserved, symmetric stress tensor on tubes and tori, plus ultraviolet bounds.

### 2.7 Numerical check of the three steps (GUIDE)

`scratch-SR/free2d.py`, `.out`: free scalar of mass m on a circle of length M (two dimensions; the zero transverse momentum part of the four-dimensional box). (SR.5): int dX <T_11(X,s) T_11(0,0)>_c = k''(M) to 7 digits at s = M/2 and at s = .3M, for m M from .05 to 8. (SR.7): the quotient 2k/(M^2 k'') is .955, .654, .452, .239, .091, .027 at m M = .05, .5, 1, 2, 4, 8: always < 1, -> 1 for m M -> 0. (SR.10): <T_11(X,M/2) T_11(0,0)>_c exp(2m (X^2+M^2/4)^{1/2}) falls slowly with X: the rate Delta = 2m with (X^2+r^2)^{1/2} is the true one. So the exponent Delta_T M/2 in (SR.11) is sharp for free fields: k(M) ~ e^{-mM}, Delta_T = 2m.

### 2.8 What the public construction supplies, and what is missing for (H1) to (H4)

Read in the November release (`_releases/OpenAI-YM-20261104`, README and `lean/YangMills/{Existence,FiniteVolume,StressTensor,WilsonLattice}.lean`; CITED, statements only, proofs not checked).
* *There:* at each fixed physical period (hypercubic torus) the correlation functions of all lattice insertions converge locally uniformly at separated points when the cutoff is removed (`FixedPointReturns`); a symmetric, conserved stress tensor with translation and rotation Ward identities in the infinite-volume theories obtained along sequences of periods (`StressWardLaws`), and every continuum field, also T, is the image of a lattice insertion of bounded range (`represents`).
* *Not there:* the same Ward identities at FIXED period; tori with unequal sides (x,2M,2M) x X, X -> oo; the derivative with respect to one side. These are ultraviolet statements at fixed finite volume (the Ward identity is local, its proof should not see the period), so they are of another kind than the gap; but nobody has written them. (H4) and trivial extensivity are of the same type (the second is Lemma W5a for hypercubes).
* *One natural input from which (H2) and (H3) should follow (ARGUED):* (R) the continuum limit at fixed finite volume is invariant under Euclidean motions: the partition function of a flat torus Z^4/Lam depends only on its isometry class, and the two-point functions of the layer operators of 2.9 are covariant. (Rotation of the tube gives log Z = X b_0 (l + p(rho)) and with positivity of the trace the convexity (H2); rotation invariance and positivity in all directions give the light cone.) In infinite volume the release has this; at fixed volume the correction to rotation invariance is again an irrelevant local operator.

### 2.9 (SR.5) before the continuum limit: an exact lattice identity (PROVED)

The force that enters (SR.5) is not a mysterious operator: it is the derivative with respect to the thickness of ONE layer of the lattice, a sum of plaquette functions.

**Lemma SR3.** Let w be the plaquette weight (Wilson's or any other smooth positive class function), Z(n) the partition function on the box (n,X,b,c), F = log Z, n >= 4. Let K_tau, 0 < tau <= 1, be positive class functions, smooth in tau, with K_1 = w and K_tau -> c_0 delta_1 (weakly) for tau -> 0. In the layer s (the plaquettes (1,j) between the hyperplanes x_1 = s and s+1, and the plaquettes (j,k) in the hyperplane x_1 = s) replace the weight by K_tau for the first and w^tau for the second kind; do the same in a second, not adjacent layer s' with tau'. Let O_tau(s) = d/dtau log(weight of the layer s), a sum of functions of single plaquettes of this layer. Then for every s, s'

    F(n) - 2F(n-1) + F(n-2) = int_0^1 int_0^1 dtau dtau' < O_tau(s) O_tau'(s') >_c   (expectation with the two modified layers).          (SR.14)

*Proof.* Let Z(tau,tau') be the partition function with the modified layers. For tau -> 0 the weight K_tau of the plaquette over the link (x,j) of the hyperplane s identifies U_j(x+1) with the gauge transform of U_j(x) by the links U_1 of the layer; there is one such plaquette for each link variable of the hyperplane s+1, so the integration over these variables is carried out and gives a constant c_0^{#}; the links U_1 of the layer drop out by gauge invariance, the plaquettes in the hyperplane s have weight 1. So Z(0,tau') = const x (the box with n-1 hyperplanes and the modified layer s'), Z(1,1) = Z(n), Z(0,0) = const^2 Z(n-2). The mixed difference of log Z is F(n) - 2F(n-1) + F(n-2), the constants cancel; and d_tau d_tau' log Z is the truncated expectation, because the weight is a product. QED
Divide by X and let X -> oo: the second difference of e(x;b,c) in x = n is the sum over the time X of a truncated correlation of two plaquette operators on two arbitrary different cross-sections, in the ground state of the space box with the two modified layers (whose physical lengths lie between n-2 and n lattice units). With (SR.7) in the form k(M+a) <= ((M+a)^2/2) a^{-2} [e(M+a) - 2e(M) + e(M-a)] (from k'' >= 2k/x^2 as a measure), Theorem SR1 can be stated with these correlations at small lattice spacing a instead of T_11. **So what is really needed from the ultraviolet side is: (SR.10) for them, i.e. finite propagation speed (locality in real time) of the finite-volume limit theory, and Step 1.** The identity itself is free.

### 2.10 How much relativity is used

* *A finite speed is enough.* If the commutators in (H3) vanish only for |x_1 - x_1'| > v|t - t'| with some v >= 1, replace r by r/v: K = v(20 + 2 kappa). If the speed of sound in the tube is only known to be <= v_1, then with the entropy density S(T) of the tube T dS/dT >= S/v_1^2, p <= S T v_1^2/(1+v_1^2), k'' = T^3 dS/dT, so k <= (v_1^4/(1+v_1^2)) x^2 k'' in place of (SR.7).
* *What (H2) excludes* is residual entropy: a constant term k(x) -> k_oo > 0, or k = sigma (L-x) for x < L, both with k'' = 0 at x = M. Lattice systems have such terms. If one knows k(x) -> 0 for x -> oo in the tube, then k(M) = int_M^oo (x-M) e''(x) dx, and (SR.6) with log x on all tori (x,2M,2M), x >= M, replaces (H2).

---

## 3. (i) from soft properties: no

### 3.1 Honest lattice models on Z^4 (PROVED)

**Proposition N1.** Let d in {1,2,3} and let Z_d(n_1,...,n_d) be the partition function of a nearest-neighbour model on Z^d that is symmetric under permutations of the axes, with transfer matrices >= 0. On Z^4 put, for every d-element set I of directions, an independent copy of this model on every d-plane parallel to I. This is a nearest-neighbour model on Z^4 (binom(4,d) species per site), invariant under all symmetries of Z^4, reflection positive in all directions if Z_d is, and

    Z(n_1,..,n_4) = prod_I Z_d(n_I)^{ prod_{j not in I} n_j },     P(T) = binom(3,d-1) P_d(T).

* d = 1, Ising chain with coupling J: P(T)/T = log(1 + tanh(J)^{1/T}). So P = T log 2 (1+o(1)) (theta = 0) for all 1 >= T >> e^{-2J}: P/T^4 grows by the factor (T_1/T)^3 over a range as long as one likes, while the pressure at T_1 = 1 is <= log 2 for all J.
* d = 2, critical Ising model: P_2 = (pi/12) T^2 (1+o(1)), P = (pi/4) T^2 (1+o(1)): theta = 1 for all T -> 0, sup_T P/T^4 = oo in one fixed theory.
* d = 3, any massless model: P ~ T^3, theta = 2, sup_T P/T^4 = oo.

*Proof.* A plane parallel to I meets the box in an n_I-torus; there are prod_{j not in I} n_j of them. Direction 1 as time: species with 1 in I contribute their transfer matrices, the others a projection onto one vector times a number; both are >= 0. P(T)/T = lim F(1/T,w)/|w| - g/T: species with 1 in I (binom(3,d-1) of them) contribute P_d(T)/T, the others nothing. QED
So exchange symmetry, reflection positivity in all directions, convexity, locality and nearest-neighbour range do not give (i), nor any theta > 0 with a uniform constant; and theta = 1, 2 occur at all scales in one theory. (All these models have a large p(r): consistent with W1.)

### 3.2 The same with exactly Wilson's local data (PROVED, relative to A.2 of attack.md)

**Proposition N2.** Let K be even, K >= 8, beta >= 0, e^2 > 0. For a coarse link L = (X,i) and j != i let phi^j_L be the hidden angle of appendix A.2 built only from the special links of L with transverse offset +-j (early minus late ones, M = 1). Under the Wilson measure all phi^j_L are independent, uniform on the circle and independent of the ordinary links. The weight

    e^{-S_W(U)} prod_{X; i != j} theta_e( phi^j_{(X,i)} - phi^j_{(X+Kj,i)} )

is continuous, positive, gauge invariant, of finite range, invariant under translations by K and all symmetries of the axes, reflection positive in the planes x_mu = K/2 mod K for all four mu; the joint law of all links in every box of side K is exactly that of the Wilson theory at beta; and on the torus with sides K D_mu

    Z' = Z_W prod_j Z_1(D_j)^{3 prod_{k != j} D_k},   Z_1(D) = sum_{m in Z} e^{-e^2 m^2 D/2},     P'(T)/T = P_W(T)/T + 3 K^{-3} log sum_m e^{-e^2 m^2 D/2},   T = 1/(KD).

For e^2 -> 0 at fixed D the last term is (3/2) K^{-3} log(2 pi/(e^2 D)) + o(1). So [P'(T)/T^4]/[P'(T_1)/T_1^4] -> (D/2)^3 for T_1 = 1/(2K), T = 1/(KD), D even, e^2 -> 0: **(i) fails with every constant C in this class, although all local data up to the scale K are those of Wilson's theory.**
*Proof.* Factorisation as in A.2.4: the density depends on independent uniform angles only; the chain in direction j of the angles phi^j_{(X + mKj,i)}, m in Z/D_j, has the partition function int prod d phi prod theta_e(phi_m - phi_{m+1}) = sum_m e^{-e^2 m^2 D_j/2}; there are 3 choices of i and prod_{k != j} D_k chains.
Reflection positivity. Planes orthogonal to j: a coupling that crosses the plane is theta_e(phi_L - phi_{rL}) = sum_m e^{-e^2m^2/2} f_m conj(f_m o r), f_m = e^{i m phi_L}. Planes orthogonal to i: both links cross, phi_L - phi_{L'} = a + b with a o r = - b (early and late parts), as in A.2.3. Planes orthogonal to k != i, j: every chain lies on one side. Law in a box of side K: the weight and the uniform law are invariant under a common shift of all angles of one chain, so a Fourier coefficient of the special links in R can be nonzero only if R contains all special links with offset +-j of at least two coarse links X, X + mKj of a chain; a box of side K covers at most one coarse link in each direction i (A.2.4 (3); with offset +-j only: the transverse coordinates X_j - 1, X_j + 1 occur, so at most one multiple of K). QED
So a proof of (i) has to use more than local data + positivity + symmetry: the exact Lorentz invariance of the continuum limit, or its stress tensor, or Wilson's weight globally.

### 3.3 Exchange symmetry on ALL flat tori, with Lorentz invariance (PROVED)

For a lattice Lam in R^4 let m(Lam) be the length of its shortest nonzero vector, and for theta >= 1, kappa > 0

    FF(Lam) = kappa Vol(R^4/Lam) / m(Lam)^{theta+1}.

**Proposition N3.** FF depends only on the flat torus R^4/Lam (invariance under O(4) and under every change of basis: exchange of all directions, also for skew tori). For Lam generated by a space lattice Ls in {0} x R^3 and a time vector (b_0,b), put e(Ls) = lim FF/b_0 = kappa |Ls|/m(Ls)^{theta+1}, h = FF - b_0 e(Ls). Then
(1) h >= 0, h does not increase with b_0, FF is convex in b_0 at b = 0; the same in every direction of a rectangular box; FF(b_0,b) <= FF(b_0,0) (the bound |Tr e^{-b_0 H + i b.P}| <= Tr e^{-b_0 H});
(2) in infinite volume FF/|Ls| -> kappa b_0 |b|^{-theta-1}: relativistic thermodynamics with P(T) = kappa T^{theta+1}; the continuation kappa b_0 (b_0^2 - b_1^2)^{-(theta+1)/2} is convex in the forward cone if and only if theta >= 1;
(3) in every tube T^2(b,c) the reduced pressure p(x) = kappa b c (x^{-theta-1} - m_2^{-theta-1})_+, m_2 = min(b,c), satisfies x p'' >= 3|p'| as a measure, so also k <= x^2 k''/2 and (x k)' <= 0.
*Proof.* m(Lam) = min(m(Ls), min over vectors with time component n b_0, n >= 1) <= m(Ls), and vectors of the second kind have length >= b_0, with equality possible at b = 0, n = 1. So FF >= b_0 e, at b = 0 FF = kappa |Ls| max(b_0^{-theta}, b_0 m(Ls)^{-theta-1}), a maximum of convex functions, and FF(b_0,b) <= FF(b_0,0). (2): Step 1 of 2.3 with p = kappa x^{-theta-1}: x p'' >= 3|p'| means theta + 2 >= 3. (3): direct computation; at x = m_2 the derivative p' jumps upwards. QED
So every inequality that is homogeneous of degree one in log Z and follows from exchange symmetry (skew tori included), convexity in the sides and in the boosts, monotonicity and the thermodynamic limit holds for P = kappa T^{1+theta}, for every theta >= 1: **these ingredients cannot give more than the known theta >= 1.** What FF lacks is that exp(FF) is a sum of exponentials with positive integer weights (h vanishes for b_0 >= m(Ls)); it is the leading order for a large number of degrees of freedom.
With exact positivity: F* = rho V sum_i x_i^{-2} on rectangular tori is, for every rho > 0 and all real sides, exactly the logarithm of a Laplace transform of a positive measure in each direction (one ground state; e^{rho|w|/t} is the transform of delta(E) + (rho|w|/E)^{1/2} I_1(2 (rho|w|E)^{1/2})), symmetric, with P = rho T^2. Only the integrality of the multiplicities is lost, and the planes model of 3.1 has even that. So theta = 1 is attained by exact examples of all structural properties except full rotation invariance.

### 3.4 Consequence for suggestion 1 of the task (FAILED, with the reason)

Slabs and tubes with two or three short sides: the reduced theory is two-dimensional, theta >= 1 is known in each tube, and combining the four directions gives only relations that F*, respectively FF, satisfies. There is no gain from combining them.

---

## 4. Relativistic theories: the constant C = 1 is false; is there an unbounded example?

* **Four dimensions, C = 1 false (CITED).** Asymptotically safe gauge-Yukawa theories (Litim-Sannino) flowing to the Gaussian fixed point: D. H. Rischke, F. Sannino, [arXiv:1505.07828](https://arxiv.org/abs/1505.07828): f_IR >= f_UV; the thermal degrees of freedom decrease from the infrared to the ultraviolet (not monotonically). The theory is weakly coupled throughout, so this is a controlled example; the factor is 1 + O(epsilon).
* **Three dimensions (CITED).** Critical O(N) model to its ordered phase: f_UV = (4/5) N at N = oo (Sachdev 1993), f_IR = N - 1: factor 5/4. L. Fernandez-Sarmiento, R. Penco, R. A. Rosen, [arXiv:2508.14978](https://arxiv.org/abs/2508.14978), quote it as the counterexample to monotonic thermal free energy.
* **Infrared free couplings (ARGUED).** Massless QED, phi^4: the trace anomaly beta(g)/(2g) F^2 at temperature T is negative, eps - 3P ~ - const T^4/log^2: d log(P/T^4)/d log T < 0 at low T, summable, total factor finite. So the sign alone fails also in the simplest theories.
* **Composite states (ARGUED).** SU(N_c) with N_f flavours: N_f^2 - 1 Goldstone bosons against 2(N_c^2-1) + (7/2) N_c N_f: the inequality f_IR <= f_UV of Appelquist, Cohen, Schmaltz ([hep-th/9901109](https://arxiv.org/abs/hep-th/9901109)) is a conjecture. Large violation would need N_f >> N_c, but then chiral symmetry is not broken (asymptotic freedom N_f < 11 N_c/2; a-theorem: N_f^2 - 1 <= 62 (N_c^2-1) + 11 N_f N_c). So the possible factor is bounded by a number.
* **No example with an arbitrarily large factor found.** Generalized free fields and towers have no stress tensor or unbounded ultraviolet data; the lattice examples of section 3 have no Lorentz invariance.

**Positive facts.**
* *End points of flows (CITED + conjecture).* If the ultraviolet and the infrared limit are conformal theories, a_IR <= a_UV (a-theorem: Komargodski-Schwimmer; from averaged null energy: T. Hartman, G. Mathys, [arXiv:2309.14409](https://arxiv.org/abs/2309.14409)). For free theories f <= a in units of a real scalar (scalar 1, 1; Weyl fermion 1.75, 5.5; vector 2, 62). Y. Kusuki, Y. Tang, [arXiv:2610.37449](https://arxiv.org/abs/2610.37449) (October 2026) PROPOSE f <= 4 pi^2 a (a = 1/360 for the scalar), i.e. f <= a in scalar units, for every unitary conformal theory in four dimensions; not proved. With it: **f_IR <= a_IR <= a_UV**: for SU(2) Yang-Mills f_IR <= 186 against f_UV = 6, i.e. (i) with C = 31 at the infrared END. In three dimensions C. P. Herzog, A. Stergiou, [arXiv:2610.33179](https://arxiv.org/abs/2610.33179) conjecture entropy <= const x C_T. So even "thermal degrees of freedom <= const x central charge" for conformal theories is open at present; a general proof of (i) would contain such a statement.
* *Near the infrared end (CITED).* arXiv:2508.14978 conjecture that symmetry preserving irrelevant perturbations of the infrared theory increase the entropy; for Goldstone bosons this follows from the positivity of the coefficient of s^2 in the forward amplitude. Then P/T^4 approaches its infrared value from above in T, which is the good sign.
* *The two-point function of T in infinite volume (CITED, from the record, not checked by me).* Run 2456, (2446), Experiments CCCLXI-CCCLXIII ("PROVED by hand under the same hypotheses as (2405), unreviewed"): sup over all phases and all mass scales t of U_t^2 = t^{-2} int (1+m/t)^{-5/2} d rho_2(m) is finite, rho_2 the spin-two spectral measure of the stress tensor. In words: the strength of the vacuum two-point function of T at the distance R (R^8 S(R) in the notation of drafts/run-e.md, spin-two part) does not grow for R -> oo. This is (i) for the vacuum strength of T instead of the pressure; it excludes the second, growing alternative of (2413). attack.md H.10 quotes only (2397), (2407), (2413) ("grows at most like a power"); it should be updated, with the remark that (2446) is unreviewed.
* *Status in models:* H. Kouno, R. Oshima, K. Kashiwa, [arXiv:2603.02085](https://arxiv.org/abs/2603.02085) use "P/T^4 does not decrease with T" as a criterion for the validity of a hadron gas: a requirement, not a theorem. The bound c_s^2 <= 1/3: A. Cherman, T. D. Cohen, A. Nellore, [arXiv:0905.0903](https://arxiv.org/abs/0905.0903), conjectured for theories with gravity duals at high temperature and zero density; P. M. Hohler, M. A. Stephanov, [arXiv:0905.0900](https://arxiv.org/abs/0905.0900), approach from below for a class of holographic theories. The first bullet of this section is a violation at zero density (tiny, in a weakly coupled theory).

---

## 5. Consequences of Theorem SR1 for (i), and "win-win" (suggestions 3 and 4)

**5.1 An exact inequality between the pressure and the force correlation (PROVED relative to (H2), (H3) for infinite cross-section).** On S^1_M x R^3, M = 1/T,

    P(T)/T^4 <= (M^5/2) int d^3y <T_11(s,y) T_11(0,0)>_c       for every s in (0,M), e.g. s = M/2.                        (SR.13)

(Step 1 with k/(bc) -> M P(1/M).) For a conformal theory the right side is 6 P/T^4. So **(i) follows from a bound on ONE vacuum quantity: that the strength of the two-point function of T_11 at the antipodal distance M/2 on S^1_M x R^3, in units of M, does not grow with M.** The pointwise bound |<T_11(M/2,y) T_11(0,0)>_c| <= C (M^2/4 + y^2)^{-4}, which holds in a conformal theory, would do. In the vacuum of R^4 the strength of the two-point function of T is bounded in this sense by (2446) of run 2456 (unreviewed). To carry its proof (averaged null energy, detectors) over to one compact direction is the best lead for (i) that I see: null lines orthogonal to the circle are still achronal, and the state on S^1_M x R^{1,2} is still a Lorentz invariant vacuum of a theory in 1+2 dimensions. Not attempted (GUESS that it can work).

**5.2 Pressure and screening mass (PROVED in the form (SR.11); the form for infinite cross-section ARGUED).** k(M;2M,2M) <= 256 C_T^2 M^7 e^{-Delta_T (M/2 - 1/4)}: the thermal pressure of a tube at the temperature 1/M is at most a power of M times exp(-Delta_T/(2T)), Delta_T the lowest screening energy in the channel of T_11. So a plasma with P ~ T^4 always has a T_11 screening mass <= C T log(1/T).

**5.3 Corollary (gapless phases; PROVED relative to (H1) to (H4)).** If there is no gap, then for every M >= 16 and kappa >= 0 the torus T^3(M,2M,2M) has a state with E_2 <= M^{-kappa}, or T_11 creates from its ground state a state of energy <= ((20+2 kappa) log M + K')/M. In particular E_2(M,2M,2M) <= (22 log M + K')/M for ALL M. Before: E_2 M <= C M^3 (W2' with trivial extensivity). In two dimensions the corresponding statement is E_2 M <= 4 pi.

**5.4 Win-win.** Suppose (i) fails for the constructed theory, i.e. P/T^4 grows without bound towards low T. By Theorem SR1 this can only happen if the energies stay below (22 log M + K')/M at every M: the failure of (i) does not produce a gap or a contradiction, but it does not matter either, because (ii) with a logarithm is enough by itself. Conversely a proof of (i) would improve (ii) only from "22 log M + K'" to "a constant".
So the target of W5/W6 changes from "a sign and one energy" to **"one energy, E_2 >= (22 log M + K')/M on one torus"**, at the price of the stress tensor in finite volume (section 2.8), an ultraviolet input.

---

## 6. What was tried and failed

* **Combining slabs and tubes** (suggestion 1): FAILED, section 3.4; F* and FF satisfy all relations.
* **Positivity of the trace beyond first degree in F.** Integrality of multiplicities + modular invariance cannot give "energy => few levels" (T_n J, test 4 of 2.5), nor (i) (planes model). FAILED.
* **Sum rule (T d/dT - 4)(eps - 3P) = int <Theta Theta> + contact terms:** gives an upper bound for the growth of eps - 3P towards low T, no sign. FAILED for (i).
* **Causality of hydrodynamics / no trapped sound:** every c_s^2 <= 1 is consistent (Lemma SR2 is all that locality gives for a two-point function of T in the thermal state). FAILED for theta > 1.
* **A version of Theorem SR1 on the lattice at one coupling, without any continuum input:** FAILED at one point. The identity (SR.14) is exact, and T_w^m B T_w^{-m} is strictly local with range m (one site per step), so the truncated function g(t), t = 0, 1, ..., of two layer operators at distance n/2 continues to an even function of the integer t for |t| < n/2 - c. This gives sum_t g(t) = int [1/(y-1) - P(y)] sinh(E) d rho(E), y = cosh E, for EVERY polynomial P of degree < n/2 - c, rho the spectral measure (E >= Delta).
  If the layer operator created only energies <= E_max (lattice units), Chebyshev polynomials would give the bound exp(-Delta n/(2 sinh(E_max/2)) (1+o(1))): a cluster theorem with the finite speed sinh(E_max/2). But for compact variables rho has a tail at high energy (many quanta at one place) that falls only like e^{-const E log E}, and P(cosh E) grows like e^{nE/2}. Real-time locality, where the evolution is unitary, is needed, and T_w has no local real-time evolution on the isotropic lattice. So a continuum input (section 2.8) cannot be avoided in this way.
* **Holography:** in Einstein-scalar models c_s^2 > 1/3 in the logarithmic mean for all low T needs a scalar with the wrong sign of the kinetic term, i.e. negative norm of the states made by the trace. This suggests that (i) is true for theories with a semiclassical dual (ARGUED, not written out).
* **Counterexample with Lorentz invariance and a large factor:** many light composites, infrared free theories, asymptotically safe theories: factors bounded (section 4). None found.

## 7. Literature used (all CITED; read in abstract or in the passages quoted)

K. Fredenhagen, A remark on the cluster theorem, Commun. Math. Phys. 97 (1985) 461 ([zbMATH entry](https://portal.mardi4nfdi.de/wiki/Item:Q1068335)): exponential clustering with the exact rate from [A, e^{itH}Be^{-itH}] = 0 for |t| < tau; Step 3 gives an own proof of the form needed.
hep-th/9901109; 0905.0903; 0905.0900; 1505.07828; 2309.14409; 2508.14978; 2603.02085; 2610.33179; 2610.37449 (links in section 4). Record: run 2456 `record/ym4d-method-transfer-astra63/transfer.md`, (2397), (2407), (2413), (2446). Release: `_releases/OpenAI-YM-20261104`.

---

## Five-line summary

1. (i) is not a consequence of exchange symmetry, reflection positivity, convexity, locality on the lattice (exact models, also with exactly Wilson's local data), nor of exchange symmetry on all flat tori + Lorentz invariance + convexity (function with every theta >= 1). PROVED.
2. In relativistic theories C = 1 is false (asymptotically safe theories, 3D O(N)); a large factor is not known; for conformal end points (i) with C = a_UV/f_UV (31 for SU(2)) would follow from the a-theorem and the bound f <= 4 pi^2 a proposed in October 2026. CITED/conjecture.
3. **(i) is not needed.** Theorem SR1: with a local stress tensor on the torus, ONE energy on ONE torus, E_2(M,2M,2M) >= (22 log M + K')/M, gives the gap; only states made by T_11 need this, all others only E_2 >= M^{-kappa}. PROVED as an implication from (H1) to (H4).
4. Mechanism: pressure of the tube <= energy fluctuations (Lorentz or locality) = correlation of the forces on two opposite cross-sections (exchange of directions) <= e^{-Delta M/2} (locality + energy); the number of species enters only through its logarithm.
5. Soft part on the lattice at ONE coupling (Theorem SR0, Corollary SR0.2; PROVED, no stress tensor): two ground state energies, Y e(r,2r,2r) - r e(Y,2r,2r) <= 1/200 with Y a power of r, and E_2(r,2r,2r) not smaller than a fixed negative power of r give the conclusion of W1; the number of thermal levels is not needed.

## What is still weak

* (H2) to (H4) and the partition functions of tori with unequal sides are not in the texts for FIXED volume (section 2.8). They are ultraviolet statements, but they have to be proved. Until then SR1 is conditional on more than W6 was. (SR0 and SR0.2 are not affected.)
* K = 22 and K' (which contains log C_T^2) are large: the torus must have a side of several hundred correlation lengths if one wants to verify the hypothesis in a theory with a gap m: M m >= 22 log M + K'.
* (SR.6) is a statement of the strength of the gap for large M (test 6), not an independent mechanism. Compared with W6 the energy bound is stronger by a logarithm and (i) is dropped; compared with W2' the a priori bound on the number of levels is dropped.
* (i) itself stays open for Lorentz invariant theories.

## Next step

(a) Prove (R) of section 2.8 (Euclidean invariance of the limit at FIXED finite volume, for tori with unequal sides) with the methods of the construction; with the exact identity (SR.14) for the layer operators this is all that (H2), (H3) need. (H4) is a short-distance bound uniform in the volume. (b) Put Theorem SR1 into attack.md in place of the pair (i) + (ii) of W6, and correct H.10 ("Missing: that a priori bound") and the citation of (2413) by (2446). (c) For (i): try to carry (2446) over to S^1_M x R^3, (SR.13).
