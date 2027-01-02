# Fresh look at the gluino mass road: report

Working file of one agent (`work_k/fresh`). Stage 1 and Stage 2 are in `ideas.md`; programs and data are in `num/`.
Notation as in `attack.md`: Phi(n;beta,M) = 16 log Z_n - log Z_{2n}, Lemma 3(b): a box number <= 0.0198 in one box n gives a
gap >= 1/n on all boxes with sides >= 2n. Labels: PROVED / ARGUED / NUMERICAL / GUESS.

Contents: 1 all ideas and their fate. 2 a road without ultraviolet input (main results: Theorems 1 and 2). 3 where the zeros of that road are.
4 phase variance. 5 all scales together. 6 a square root in Theorem B. 7 other starts. 8 judgement. 9 what to do next.

State of the overlap with `attack.md` (it was changed while I worked, last look 24 December, 11:00): Theorem 1, Lemma 1, Corollary 1 and Propositions 2, 4, 5, 8 of this report have been checked there by others and are now its Theorem D2, Lemma 6, Corollary D3, Lemmas G1, G2, G3 and Proposition D4 (Theorem D2 with a slightly better K);
Propositions 6 and 7 are in Proposition K2 and Theorem B3. **Not yet there: section 2.6 (Lemma E, Corollary E, Lemma T, Theorem 2), which also corrects a sentence at the end of 6.2 of `attack.md`,** the numbers of 3.3 and 4, and the numbers on (ORD) for the overlap gluino in 8.2.

---

## 1. All ideas and their fate

"There" = already in `attack.md`; "killed" = refuted by an example there or by a short argument (details in `ideas.md`, Stage 2); "open" = not refuted, but I have no handle.

| Idea | Fate in one line |
|---|---|
| I1 zeros in M on a line (Heilmann-Lieb, Lee-Yang) | killed as an exact statement: three-gluino singlet there, closed line of links here (Prop. 4); what is left: Theorem Z there, Prop. 3 and the numbers of 3.3 here |
| I2 multivariate stability, negative association | killed for SU(2) (same reason) |
| I3 log-convexity in M | there (Lemma 1), too weak |
| I4 positivity of characters for (ORD) | killed by Z_N, N >= 3 (Theorem R) |
| I5 twisted partition functions, index | partly there; an index does not see massless supermultiplets, so it gives no start |
| I6 number of flavours as the road | killed: bulk transitions, extensive errors |
| I7 pure Yang-Mills theory as the empty sector of SYM | killed here: needs one Weyl species with a conserved number on a lattice |
| I8 Nicolai map | there: no control of 0++ |
| I9 majorization of the spectra | killed (ARGUED): stronger than (ORD), higher levels move the wrong way |
| I10 decoupling | there; **becomes an identity in section 2** |
| I11 small circle | there (Theorem C is its rigorous shadow) |
| I12 twisted boxes | killed here: the free twisted theory is scale invariant, its box number is a constant above the threshold |
| I13 comparison across cutoffs | there: (CMP), (TC) |
| I14, I15 N = 4 or N = 2 as the start | there: no rigorous end point |
| I16 mass profiles, chessboard | killed by Z_N |
| I17 law of the signs independent of M | there in the slab; fails in four dimensions (frustration) |
| I18 stability interval | there (Theorem B); **improved in section 6** |
| I19 curvature of the orbit space | open, no handle: beaten by the Hessian of order beta |
| I20 sandwich by boundary conditions | killed here by Proposition H: both families approach pure Yang-Mills theory from above |
| I21 induced gauge action, free probability | killed: auxiliary flavours destroy real zeros |
| I22 sign of the trace anomaly | there as the heavy end of (ORD); not a general law |
| I23 large N | there |
| I24 computer proof plus one monotonicity | open; the monotonicity is (ORD) |
| I25 Parisi-Sourlas | killed: no positive transfer matrix at the start, works for U(1) |
| I26 mass inequalities | there (Proposition F) |
| I27 exchange twist of two copies | there |
| **N1** all scales together | **proved**; taken over as Proposition K2; three additions in section 5 |
| **N2** phase variance instead of susceptibility | **proved** (Prop. 5); strong in small boxes, does not reach large ones (section 4) |
| **N3** gluino on a coarser lattice | **proved** (Theorem 1): removes (UV), (DEC), the matching and the tuning from Theorem D; two inputs are left |
| **N4** square root of the box number | **proved** (Prop. 7): distance n^{-2} instead of n^{-4} in Theorem B |
| **N5** other starts with an exact end | **proved** as an implication (Theorem 1', Prop. 8); shows what the supersymmetric start is good for |
| **N6** coarse gluino with positivity | **proved** (Lemma T, Theorem 2): one box number <= 0.0198 at the light end is enough, and zero-free widths c/log l with any c > 0. My earlier statement that this fails for a -> 0 was wrong (2.6) |
| **N7** boxes with even sides | **proved** (Lemma E, Corollary E): the theorems of `attack.md` on the gluino road hold for every real mass, not only for M > -1 |

---

## 2. A road without ultraviolet input: a gluino that lives on a coarser lattice

### 2.1 The idea

Theorem D of `attack.md` needs, besides a gap at the light end (END) and a zero-free region (ZF), a bound (UV) that is uniform in
the cutoff, a matching of couplings, and decoupling (DEC). All three come from the fact that the gluino has as many modes as the
gluons, (l/a)^4. This is not necessary. The road is a device; only its end has to be pure Yang-Mills theory. Two remarks:

1. *The road does not need reflection positivity.* The proof of Theorem A uses only that Phi is analytic and bounded and small near the
   start. Positivity (Lemma 3) is used at the end point alone, and there the gluino is gone. (If the road has positivity, the input at the light end becomes much weaker: 2.6.)
2. *So the gluino may have a cutoff b >> a of its own.* Let it live on a lattice of spacing b, coupled to the gauge field through blocked
   or smoothed links V_b(U). The dependence on its mass is then a polynomial of the fixed degree const·(l/b)^4, whatever a is.

With a gluino of Ginsparg-Wilson type everything is also exact and bounded for every gauge field, and it decouples at a *finite* mass.

### 2.2 The set-up

G compact and simple, d = dim G. Fine torus (Z/n)^4 with the Wilson weight at beta, <.>_n its expectation, Phi^{YM}(n;beta) its box number.
Coarse torus (Z/nu)^4, n = r nu, spacing b = r a. For L = nu, 2 nu let W_L[U] be a matrix on the coarse spinor space C^4 x C^d x l^2((Z/L)^4),
of dimension 2N_L, N_L = 2 d L^4, a measurable function of the fine gauge field on the box rL, with

  W W^* = 1,   gamma_5 W gamma_5 = W^*,   C W C^{-1} = W^T   (C unitary and antisymmetric, C gamma_mu C^{-1} = -gamma_mu^T).

Example: W = -gamma_5 sign(gamma_5(D_W[V] - rho)), the adjoint overlap operator with coarse links V = V_b(U) in G, antiperiodic in all directions.
The gluino of mass m has the operator D(m) = (1/b + m/2)(1 - z W), z = (2 - mb)/(2 + mb). So

  m from 0 to 2/b   is   z from 1 to 0,   and at m = 2/b, z = 0, **the gluino has disappeared exactly**.

Put P_L(z) = < Pf(C(1 - z W_L)) / Pf C >_{rL} and, near the real axis,

  Phi(z) = Phi^{YM}(n;beta) + 16 log P_nu(z) - log P_{2nu}(z).

**Lemma 1 (PROVED).** For every gauge field, Pf(C(1-zW))/Pf C = prod_{j=1}^{N_L} (1 - z w_j), where the w_j are half of the eigenvalues of W (each
eigenvalue has an even multiplicity), |w_j| = 1, and the list is closed under complex conjugation. So it is positive for -1 < z < 1, and

  (1-|z|)^{N_L} <= |Pf(C(1-zW))/Pf C| <= (1+|z|)^{N_L}   for |z| < 1,

*uniformly in the gauge field, in beta and in the cutoff a*. P_L is a polynomial of degree <= N_L with P_L(0) = 1.

*Proof.* C(1-zW) is antisymmetric, because (CW)^T = W^T C^T = -C W C^{-1} C = -CW. W = C^{-1}(CW) is a product of two antisymmetric matrices, so its
eigenvalues have even multiplicities, det(1-zW) = prod (1-z w_j)^2, and the Pfaffian, a polynomial in z with the value 1 at z = 0, is prod (1-z w_j).
gamma_5 W gamma_5 = W^* = W^{-1} makes the spectrum symmetric under w -> 1/w = \bar w, with multiplicities. QED

### 2.3 The theorem

**Theorem 1 (PROVED).** Let Omega be a simply connected domain, symmetric under conjugation, 0 in Omega, Omega in {|z| < 1}, and psi the conformal map of the
unit disc onto Omega with psi(0) = 0. Let 0 < rho < 1, E a closed interval of real z in psi({|w| < rho}), and suppose

- **(END')** |Phi(z)| <= eps for z in E;
- **(ZF')** P_nu and P_{2nu} have no zero in Omega.

Let omega be the harmonic measure of psi^{-1}(E), seen from w = 0, in {|w| < rho} minus psi^{-1}(E), and

  K = eps + 256 d log2 · (rho/(1-rho)) · nu^4.

Then 0 <= Phi^{YM}(n;beta) <= eps^omega K^{1-omega}. If this number is <= 0.0198, pure Yang-Mills theory at the coupling beta has a gap >= 1/n on every box with
sides >= 2n.

*Proof.* Put A = 32 d nu^4 log 2. By Lemma 1 and |z| < 1, 16 log|P_nu| <= 16·2d nu^4 log 2 = A and log|P_{2nu}| <= 2d(2nu)^4 log 2 = A on Omega. By (ZF')
f_1 = 16 log P_nu o psi and f_2 = log P_{2nu} o psi are analytic in the unit disc, with the value 0 at w = 0, because P_L(0) = 1. By the lemma of Borel and Caratheodory
|f_i(w)| <= 2A rho/(1-rho) for |w| <= rho. So |Phi(psi(w)) - Phi^{YM}| <= K_0 := 4A rho/(1-rho) there. At a point of E this gives Phi^{YM} <= eps + K_0,
so |Phi(psi(w))| <= eps + 2K_0 = K for |w| <= rho. The function log|Phi o psi| is subharmonic, <= log K on |w| = rho and <= log eps on psi^{-1}(E). At w = 0 it is
log Phi^{YM}(n;beta) (nothing is to be proved if Phi^{YM} = 0), and the two-constants theorem gives the bound. Phi^{YM} >= 0 and the last sentence are Lemma 3 of
`attack.md` for pure Yang-Mills theory. QED

**Corollary 1 (uniform in the cutoff; PROVED).** Fix nu, Omega, E, rho, eps with eps^omega K^{1-omega} <= 0.0198. Let beta_k -> infinity and let n_k = r_k nu be the size, in lattice units, of a
box of fixed physical length l, so n_k a_k = l. If (END') and (ZF') hold for these k, with any choice of the matrices W, then lattice Yang-Mills theory at beta_k has a gap >= 1/l in physical
units, on all boxes with sides >= 2l, uniformly in the cutoff.

*What has become a theorem.* Compare with Theorem D: (UV) is the lemma of Borel and Caratheodory applied to a polynomial of fixed degree. (DEC) and the matching of the couplings are the
identity P_L(0) = 1: the box number at the end is that of pure Yang-Mills theory **at the same beta**, exactly. There is no point M_s(beta) to be tuned, because chiral symmetry is exact.
The Pfaffian is positive for all masses on the road, so there is no sign problem. Nothing is lost in powers of the cutoff, so the exponents 5/4, 45/44, 1+theta/4 of section 8 do not appear.
Two inputs are left, (END') and (ZF'), at one physical size.

**Proposition 1 (the road exists in the continuum; PROVED).** For real z in [0,1) the density of the theory with gluino relative to pure Yang-Mills theory on the same box lies between
((1-z)/(1+z))^{N_L} and its inverse, for all beta and a. So along every sequence of cutoffs for which pure Yang-Mills theory on the box of size L has a limit, in the sense that <f> converges for a class
of bounded functions that contains the polynomials in the entries of W_L and their products with the observables, the theories with gluino have a limit, too, for all z in [0,1) at once. And (without any
assumption) the coefficients of the polynomials P_nu, P_{2nu} lie in a compact set, so a subsequence of cutoffs has limit polynomials P^0_nu, P^0_{2nu}, with P^0(0) = 1 and the bounds of Lemma 1; if the
limit polynomials have no zero in the closure of Omega (assumed to be in {|z| < 1}), (ZF') holds for all late members of the subsequence.
*Proof.* Lemma 1 and dominated convergence; Hurwitz for the last sentence. QED

So the distance between supersymmetric and pure Yang-Mills theory is, in a box of fixed size, a bounded change of the measure on a fixed finite number of modes. **All that is infinite in Theorem D (the number of modes, the running
between b and a) sits in the pure gauge measure, which is the same at both ends of the road.**

### 2.4 What the two remaining inputs say

**(END')** is a finite-volume gap statement for the following theory (ARGUED). Gluons with cutoff a; one adjoint Majorana gluino with exact lattice chiral symmetry and cutoff b. Above 1/b it is pure
Yang-Mills theory. Below 1/b it has the fields of N = 1 super Yang-Mills theory, and with exact chiral symmetry the only relevant or marginal parameter besides the coupling is the gluino mass. So for b Lambda << 1 and m << Lambda it is
SYM with a small soft mass, up to operators of dimension >= 5 with coefficients ~ b (or dimension 6 and b^2), whose supersymmetry breaking part goes away with b (Curci-Veneziano, Kaplan). The statement needed is |Phi| <= eps on an interval m_0 <= m <= m_1, that is, one vacuum and
exponentially small finite-size effects in a box of m_g l correlation lengths. It is a gap for a theory with *broken* supersymmetry at the scale b, so one needs the supersymmetric gap and its stability under small irrelevant perturbations in a finite box. As in Theorem D this is an open input, and it is a gap.

**(ZF')** is a statement about pure Yang-Mills theory alone. Write y = mb/2 = (1-z)/(1+z), so the road is y from y_0 > 0 to 1. By Proposition 2 below

  P_L = (2/(1+y))^{N_L} · E_L[ y^{S} ],

where S is a random number in {0,1,...,N_L}: draw a gauge field from pure Yang-Mills theory on the box L, then toss independent coins with the probabilities p_j(U), the eigenvalues of a compressed projector. (ZF') says that
the generating function E_L[y^S] has no zero near [y_0,1] for the two boxes l and 2l, uniformly in a. The number of coins is fixed.

*Tests of the theorem against the known examples.*
- G = U(1) (or Z_N) with a neutral gluino: W does not depend on the gauge field, P_L is a fixed polynomial with all zeros on |z| = 1, so (ZF') holds with Omega = the whole disc. (END') fails: Phi = Phi^{U(1)} + (a number that is small in large boxes), and the photon keeps Phi^{U(1)} large.
- Special plaquette weights with a narrow well (Theorems W, W1, W2): there (ZF') has to fail, since the theorem holds for every weight for which Lemma 3 holds. So **a proof of (ZF') must use the weight, here in the form of the distribution of S in pure Yang-Mills theory.** The obstacle found in `attack.md` is still there; what is gone is everything ultraviolet around it.
- A first-order transition of the pure theory at the end point y = 1 itself (Theorem O) gives zeros at y = 1 and is excluded by (ZF').
- A neutral field that switches the theory between two masses (Proposition U) corresponds here to a W that depends on it. Then (ZF') fails at the switching point.

### 2.5 What it costs

Harmonic measure is lost with the length of the road, and the road ends at m = 2/b. If the half plane Re m > 0 is free of zeros, omega is about (2/pi) arcsin(m_1 b/2) for E = [m_0,m_1]. With d = 3, eps = e^{-m_g l} (m_g the gap at the light end) and
E = [m_g/4, m_g], the condition of Theorem 1 becomes (`num/size.py`; the harmonic measure is computed, the margin rho optimized):

| b m_g | omega | log K | needed m_g l | sites nu = l/b |
|---|---|---|---|---|
| 1 | 0.32 | 27 | 69 | 69 |
| 1/2 | 0.155 | 35 | 216 | 432 |
| 1/4 | 0.077 | 42 | 559 | 2234 |
| 1/10 | 0.031 | 51 | 1750 | 17500 |

These are fixed numbers, independent of the cutoff. They show that one should not take b smaller than (END') requires. (A gap m_g ~ Lambda and b Lambda = 1/4 would already make the running coupling at b fairly small.)
The width may shrink with the box, as in Proposition K: if the zero-free neighbourhood of the road (length R in the variable y) has the half-width w, then omega ~ exp(-(pi/2) R/w), and one size l with
w >= (pi/2 + o(1)) R/log(m_g l) is enough, with constants that do not depend on a. The iteration over scales of Proposition K2 is not available for this gluino, because it uses Lemma 3(c), that is, positivity along the road. It is available for the gluino of 2.6.

**Proposition 1' (the set of good masses is open, uniformly in the cutoff; PROVED).** For real z in [0,1), |dPhi/dz| <= 64 d nu^4/(1-z). So |Phi| <= 0.0099 at z_1 implies |Phi| <= 0.0198 for |z - z_1| <= 1.5·10^{-4}(1-z_1)/(d nu^4), whatever a and beta are.
*Proof.* |d log P_L/dz| = |<sum_j w_j/(1-z w_j)>_z| <= N_L/(1-z), the average with the positive weight at z; 16 N_nu + N_{2nu} = 64 d nu^4. On the interval 1 - z >= 0.99 (1-z_1). QED
(In Theorem B of `attack.md` the same distance is measured in units of the lattice spacing a, and an input on c_n - c_{2n} is needed to make it physical.)

### 2.6 A coarse road that keeps reflection positivity: one number at the light end is enough

*Correction.* An earlier version of this section (quoted at the end of 6.2 of `attack.md`) said: with links that respect positivity the light gluino sits below M = -1 when a -> 0 at fixed b, where the transfer matrix is not known
to be positive, so Lemma 3(c) and the iteration over scales are lost. **The conclusion was wrong.** In boxes with even sides the range M > -1 is not needed. This makes the road of this section better than that of Theorem 1.

**Lemma E (even boxes: every real mass; PROVED).** Let all sides be even. Then Lemma 2 and Lemma 3 of `attack.md` hold for **every real M**, with S(t;B) = sum_{j>=2} |lam_j/lam_1|^t, and so do Theorem A (with the base point M = infinity) and
Propositions K and K2.
*Proof.* G_B(M) = prod (M+b_i)^{2-n_i} is a bounded real multiplication operator for every real M, so by (2.1) of `attack.md` T_B(M) = Q_B^{1/2} G_B(M) Q_B^{1/2} is self-adjoint and trace class. For even t, Z(t;B) = Tr T_B^t = sum_j |lam_j|^t: the same formula as for
the positive operator |T_B|. In the proofs of Lemmas 2 and 3 only such numbers occur: times n, 2n and the times of the certificate (n times 1, 2, 3, 4, 6, 8, 12, ...), and sides that serve as times after an exchange of axes; all are even if n and all sides are. (If Z_n and Z_{2n} are not 0, no intermediate Z is 0.) In the proofs of Theorem A and of Propositions K, K2
M > -1 is also used for the lower bound Z_D(M) >= (M+1)^{2dD^4} Z_D^{YM}. In the variable z = 1/(M+4), P_D(z) = z^{2dD^4} Z_D/Z_D^{YM}, take instead P_D(0) = 1, |P_D(z)| <= (1+4|z|)^{2dD^4} and Harnack's inequality for the harmonic function 2dD^4 log(1+4(z_b+1)) - log|P_D| >= 0: if P_D has no zero at a distance < delta <= 1 from
[0,z_b], this function is at most 3^{1+2z_b/delta} times its value at z = 0. So log K <= 4 log n + C/delta. In Proposition K2 the scales k with a width < k^{-2} can be left out (their sum is finite); at the others log K = O(k^2), and the steps k'-k >= 5 log k' of that proof are still long enough for large k'. QED

**Corollary E (PROVED).** Fix beta >= 0 and any z_b > 0. Let d(n) be the smaller one of 1 and the distance of the zeros of P_n from [0,z_b]. If sum_k d(2^k) = infinity, then either pure Yang-Mills theory at beta and all gluino masses M >= 1/z_b - 4 are gapped (on boxes with even sides), or none of them is.
In `attack.md` this is proved for z_b < 1/3, that is M > -1. The supersymmetric point has M_s = -1.33 at beta = 2.6 and -1.44 at beta = 2.3, that is z = 0.375 and 0.391, and lies above -1 only for beta above about 3.2 (values from 2.1 of `attack.md`, the last one ARGUED there). **So without Lemma E the light end of the road is not covered at these couplings; with it, it is.**
(That the transfer matrix has negative eigenvalues below M = -1 is known, for domain-wall quarks as "oscillatory terms", arXiv:0710.0425. For the gap of T^2 they do no harm.)

**The coarse gluino.** Let G = SU(2). Cut the fine lattice into blocks of r^4 sites, centred at the coarse sites X. For each block and each of its 8 faces let a_X(x), x on the face, be multiples of SU(2) matrices that are functions of the gauge field *inside the block* only, covariant (a_X -> g(x) a_X(x) h_X^{-1}), defined by one rule for all
blocks and faces up to the symmetries of the lattice, with sum_{x in face} |a_X(x)|^2 = 1. Example: the lowest eigenfunction of the covariant Laplacian of the block, restricted to the face and normalized. Put

  V_mu(X) = sum_{x in the face between X and X+mu} a_X(x)^* U_mu(x) a_{X+mu}(x+mu),   (𝒱_mu(X))_{ab} = (zeta/2) tr(sigma_a V_mu(X) sigma_b V_mu(X)^*),

zeta > 0 a number that may depend on beta and r but not on U. By Cauchy-Schwarz |V| <= 1, so the real 3x3 matrices 𝒱 have norm <= zeta. They need not be orthogonal. Let H be the hopping operator of 2.1 of `attack.md` on the coarse lattice, with 𝒱_mu T_mu in the place of T_mu. Two versions of the gluino:
- *Wilson:* L_5 = 1, C' = C, kappa = 4 zeta >= ||H||, mass parameter u = 1/(M+4).
- *Domain wall, without Pauli-Villars fields:* L_5 copies s = 1..L_5; H gets the additional term P_-^{(5)} S + P_+^{(5)} S^T, P_±^{(5)} = (1 ± gamma_5)/2, S the open shift in s; C' = C R_5, R_5 the reflection s -> L_5+1-s; kappa = 4 zeta + 1, u = 1/(M+5). (The usual Pauli-Villars fields are left out: they would in general destroy positivity, and they are not needed, because b stays fixed.)

Put F(u;U) = Pf(C'(1-uH))/Pf C' and P_nu(u) = <F(u;.)> over pure Yang-Mills theory on the box with n = r nu. This is a polynomial of degree <= N_nu = 2dL_5 nu^4 with P_nu(0) = 1 and |P_nu(u)| <= (1+kappa|u|)^{N_nu}. **At u = 0 the gluino is gone, at the same beta.**

**Lemma T (PROVED; tested).** For every real u, <F(u;.)> Z^{YM} on a box with coarse sides nu_0,...,nu_3 is a symmetric function of the four sides and equals Tr T(u)^{nu_0} with a self-adjoint trace class operator T(u) that depends on nu_1, nu_2, nu_3. So by Lemma E, Phi(nu;u) := Phi^{YM}(r nu;beta) + 16 log P_nu(u) - log P_{2nu}(u) >= 0 for real u and
even nu, and Lemmas 2 and 3 of `attack.md` hold on the road, with b as the unit of length.
*Proof.* (1) *Gluino.* The proof of Lemma 1 of `attack.md`, (a) to (c), uses of the matrices T_mu only that they are real. For the domain wall the new term is (1/2)(S+S^T) - (1/2) gamma_5 (S-S^T). Its first part is real, symmetric, commutes with R_5 and goes into 𝔅. The second one goes into 𝔇, since gamma_5 anticommutes with gamma_0.
C'^T = -C', C'(gamma_5(S-S^T)) is antisymmetric because R_5(S-S^T) is symmetric, and conj(C' gamma_5 (S-S^T)) = -C^{-1} gamma_5^T R_5 (S-S^T) = gamma_5 (S-S^T) C'^{-1}; this is the relation that step (c) needs. So at a fixed gauge field the gluino integral is Tr prod_t [ A_t G_t(M) A_t^* Gamma(𝒱_{0,t}) ] with self-adjoint G_t(M) for real M, up to the power of u.
(2) *Crossing.* 𝒱_0 = zeta alpha_t^* 𝐔 alpha'_{t+1}, where alpha_t maps e_a to the function a_X(x) sigma_a a_X(y)^*/2^{1/2} of pairs (x,y) of points of the last time slice of the block, alpha'_{t+1} is the same for the first time slice of the next block, and 𝐔 is the unitary map M(x,y) -> U_0(x) M(x,y) U_0(y)^*. So Gamma(𝒱_0) = Gamma(zeta^{1/2} alpha_t)^* Gamma(𝐔) Gamma(zeta^{1/2} alpha'_{t+1}).
The integral over the links U_0 that cross the plane, with the plaquettes that cross it, is the operator 𝒦𝒫 of `attack.md` on L^2(links of a fine time slice) ⊗ (Fock space of the pairs), 𝒫 the projection on the invariant vectors of a unitary representation of the gauge group of the slice that commutes with 𝒦 >= 0. So 𝒦𝒫 >= 0, and it is trace class.
(3) *Slab.* What is left between two planes is the operator S with the kernel int d(inner links of the slab) w Gamma(zeta^{1/2}alpha') A G(M) A^* Gamma(zeta^{1/2}alpha)^*. The time reflection of the slab exchanges alpha and alpha' and leaves w, A, G(M) unchanged, up to a coarse gauge rotation h_X that drops out. So the kernel is Hermitian, S = S^*, and T = (𝒦𝒫)^{1/2} S (𝒦𝒫)^{1/2}.
(4) The symmetry in the sides is proved as in 2.1 of `attack.md`; for the domain wall the spin matrix s = n̸ gamma_5 has to be multiplied by R_5. QED
*Test (NUMERICAL, `num/rp_test.py`).* For slabs S_1..S_k the numbers Pf(slab i, mirror image of slab j) must form a positive semidefinite matrix. For random real 3x3 matrices as spatial links, random alpha, alpha', and a real mass near M + 4 = 0, -0.4, 0.5 (each slab with its own), 14 nearly singular Gram matrices (5x5, 6x6) for the Wilson and the domain wall gluino are
positive, with smallest relative eigenvalues between 7·10^{-4} and 6·10^{-2}. As a control the same program with periodic gluinos in time, which gives Tr (-1)^F S_i S_j^*, finds a negative eigenvalue in all 14 cases.
*Test with everything included, in two dimensions (NUMERICAL, `num/rp2d.c`).* SU(2), r = 2, frames from the block Laplacian, one Majorana gluino with two spinor components, for which single Pfaffians have both signs (all of the lemma carries over, with 4 in the place of 16). Phi(2;M) = 4 log Z_2 - log Z_4, from pure gauge fields:

| M, beta = 8, zeta = 1.2 | -2.00 | -1.52 | -1.16 | -1.04 | -0.80 | -0.56 | -0.32 | -0.08 | 0.40 | 1.60 | 5.20 | infinity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Phi(2;M) | 3.99(4) | 3.34(4) | 2.54(4) | 2.50(4) | 2.79(4) | 3.47(4) | 3.05(2) | 1.862(8) | 0.773(5) | 0.298(2) | 0.1878(4) | 0.1622 |

So it is positive also for M < -1, where up to 40 percent of the single Pfaffians on 4^2 are negative. At beta = 2, zeta = 1.5 the same holds wherever the errors allow a statement. For the odd size 3 the mean Pfaffian is a real polynomial of the odd degree 27 and changes its sign at a real mass (M = -3.4 at beta = 2): the condition "even" cannot be dropped.
The zeros with the largest real part, in the variable (M+2)/zeta, for nu = 2, 3, 4: 1.231+0.634i, 1.280+0.313i, 1.289+0.173i at beta = 8 (errors <= 0.003; the imaginary parts are 2.5, 2.8, 2.8 divided by nu^2), and 0.805+0.453i, 0.847+0.306i, 0.87(1)+0.21(1)i at beta = 2. They come down to the light end of the road like 1/volume, and none is next to the road itself.

**Theorem 2 (a coarse road with all scales; PROVED).** Let nu_0 be even, u_1 > 0, nu_k = 2^k nu_0, and 1 >= w_1 >= w_2 >= ... > 0 with **sum_k w_k = infinity**, for example w_k = c/k with any c > 0. There is a number K_*, which depends only on dL_5, nu_0, kappa u_1 and (w_k), such that the following holds for all beta, all r and every choice of the frames a_X. Suppose

- **(END'')** Phi(nu_0;u_1) <= 0.0198;
- **(ZF'')** for 4 <= k <= K_*+1 the polynomial P_{nu_k}(u) has no zero at a distance < w_k u_1 from the road [0,u_1].

Then pure Yang-Mills theory at beta has a gap >= 1/l_* on all boxes with sides >= 2 l_*, l_* = r nu_0 2^{K_*}, that is l_* = 2^{K_*} l_0 in physical units if l_0 = nu_0 b.

*Proof.* Let t = u/u_1, p_k(t) = P_{nu_k}(u_1 t), phi_k(t) = Phi(nu_k;u_1 t), A_k = N_{nu_k} log(1+2 kappa u_1), so A_{k+1} = 16 A_k, and U_w = {dist(t,[0,1]) < w}.
(1) *Bound.* Let k >= 4, w = w_{k+1}. For i = k, k+1 the function f_i = log p_i, f_i(0) = 0, is analytic in U_w, and h_i = A_i - Re f_i >= 0. By Harnack's inequality in discs of radius w around points of [0,1], h_i <= 3^{1+2/w} A_i on [0,1]. By the lemma of Borel and Caratheodory in the same discs |f_i| <= 3h_i + A_i <= 12·9^{1/w} A_i on U_{w/2}. So
|16 f_k - f_{k+1}| <= K_0 := 24·9^{1/w} A_{k+1} there. If phi_k <= 0.0198 at one point of [0,1], then Phi^{YM}(r nu_k;beta) <= 0.0198 + K_0, so |phi_k| <= K(k) := 3K_0 + 1 on U_{w/2}, and

  log K(k) <= 4k log 2 + (log 9)/w_{k+1} + log[ 1 + dL_5 nu_0^4 log(1+2 kappa u_1) ] + 8.      (2.1)

(2) *Good points.* Call t in [0,1] k-good if phi_k(t) <= 0.0198. By Lemma 3(c) (Lemma T, Lemma E) then phi_{k+j}(t) <= 8 exp(-2^{j-1}) for j >= 2; so t is (k+j)-good for j >= 4. By (END'') phi_4(1) <= 0.0027. By (1) and Cauchy's estimate |phi_4'| <= 4K(4)/w_5 for |t-1| <= w_5/4. So all points of I_0 = [1-delta_0,1], delta_0 = 0.00425 w_5/K(4), are 4-good.
(3) *One step.* Let I = [x,1] contain I_0 and consist of k-good points, k' = k+j, j >= 4, eta = min(w_{k'+1},delta_0). On U_{eta/2} |phi_{k'}| <= K = K(k'), on I phi_{k'} <= eps = 8 exp(-2^{j-1}). Let om be the harmonic measure of [x,x+eta/2] in U_{eta/2}. At x - eta/8 it is at least 0.4 (compare with the disc |t-x| < eta/2 slit along a radius), and by Harnack's inequality in discs of
radius eta/8 it is at least 0.13 e^{-c_1 L/eta} at x - L, c_1 = 16 log 3. By the two-constants theorem phi_{k'}(x-L) <= K(eps/K)^{om} <= 0.0198 as soon as om log(1/eps) >= log K + 4. As log(1/eps) >= 2^{j-2}, this is true if

  c_1 L/eta <= (j-2) log 2 - log[(log K(k')+4)/0.13].      (2.2)

If w_{k'+1} >= k'^{-2}, then by (2.1) log K(k') + 4 <= C_2 k'^2, and for j >= 5 log k' + C_4 the right side of (2.2) is >= j/4. C_2, C_4 >= 6 depend on dL_5, nu_0, kappa u_1, w_5 only. So all points of [0,1] at a distance <= j eta/(4c_1) from I are k'-good, and those of I are, too.
(4) *Iteration.* Start with k_0 = 4 and I_0. Let k_{i+1} = k_i + j_i, j_i the smallest j >= 4 with j >= 5 log(k_i+j) + C_4. Make a step if w_{k_{i+1}+1} >= k_{i+1}^{-2}, otherwise keep the interval. With eta_{i+1} = min(w_{k_{i+1}+1},delta_0) and j_{i+1} <= 2j_i,

  sum_i j_i eta_{i+1} >= (1/2) sum_i j_{i+1} eta_{i+1} >= (1/2) sum_{k > k_1} min(w_k,delta_0) = infinity,

and the scales without a step contribute only sum_i j_i k_{i+1}^{-2} < infinity to the left side. So after finitely many steps, a number that depends only on the data listed, t = 0 is k-good with k = K_*. There phi_k(0) = Phi^{YM}(r nu_k;beta) <= 0.0198. Use Lemma 3(b) for pure Yang-Mills theory. QED

**What is better than in Theorem 1.** (i) (END'') is *one* number below 0.0198 at one size and one mass. (END') asks for a finite-size effect like e^{-80} on an interval. (ii) The widths may shrink like c/log l with any c > 0, at finitely many sizes. (iii) Phi >= 0 on the whole road, so Proposition 7 (section 6) applies to it, too. (iv) For the domain wall gluino the light mass is exponentially small in L_5 on a whole interval of u, so a soft mass of the order Lambda needs no fine tuning (ARGUED; the method is that of hep-lat/0008009). An explicit mass term that couples the two walls (S gets a real corner element) keeps Lemma T and gives a second road parameter. (v) One local rule gives F for all sizes. So (ZF'') cannot be satisfied by choosing unrelated functions for two sizes, a loophole of Theorems 1 and 1' that `attack.md` points out in 6.3.
Everything else is as in Theorem 1: no bound (UV), no decoupling (DEC), no matching of couplings; the mean is over pure Yang-Mills theory at one beta.

*How large is l_*?* The constants of the proof are chosen for shortness and are absurdly bad. With the true harmonic measure one step from l_0 to l_* is often enough: if the half plane of 2.5 is free of zeros, the table there holds with e^{-m_g l} replaced by 8 exp(-l/2l_0), so l_* = 2^{11} l_0 for b m_g = 1/4. For a uniform strip of half-width w (in units of the road length)
l_*/l_0 is about 2^9, 2^{11}, 2^{16} for w = 1, 1/2, 1/4. With w_k = c/k all scales are needed; a factor 2 in the size is worth a length (2 log 2/pi) w_k, so K_* is of the order exp(2.3/c). The theorem holds in every other real variable that is a fixed conformal map of a neighbourhood of the whole road, with the same proof; for example log(u_c - u) with a number u_c > u_1, which stretches the light end, where the zeros are closest (log m itself is not regular at the end u = 0).

**What is not proved.**
- *How the constants depend on the cutoff.* Only through log log(1 + 2 kappa u_1) in (2.1). (ARGUED) The frames on the two sides of a plane are rotated against each other by the fluctuations with wave lengths between a and b. For U(1) at weak coupling this can be computed: the phase between them has the Fourier transform (i/p) int dx_0 e^{-p|x_0|} E_L(p,x_0), its variance is
 (g^2/2 pi^2) log(b/a), and |V|^2 falls like (a/b)^{g^2/2 pi^2}. With C_F = 3/4 and the running coupling of SU(2) this gives |V|^2 ~ R^{-0.41}, R = log(1/a Lambda)/log(1/b Lambda), a wave function renormalization of a charged field at a sharp time. So with zeta = 1/|V|^2_{typical} (or, what is the same, u_1 ~ 1/(4|V|^2)) kappa u_1 grows like a power of log(1/a), and log log(1+2kappa u_1) like
 log log log(1/a). Strictly speaking the theorem is therefore not uniform in the cutoff. It is uniform if the worst-case bound |F| <= (1+kappa|u|)^N is replaced by the mean: *suppose <|F(u;.)|>_{r nu_k} <= e^{A_k} for |u| <= 2u_1, with A_k <= C 16^k independent of a*; the proof uses nothing else. (Without this, and with zero-free regions of a fixed width at all sizes, one step gives l_* <= C (1 + log log log(1/a)) l_0, so the gap goes to zero at most that slowly.) For U(1) at fixed weak coupling the normalized V is a mean of e^{i(phase)} of a logarithmically
 correlated Gaussian field over a face, and all its moments are finite in the limit a -> 0 (imaginary multiplicative chaos, arXiv:1806.02118).
 (NUMERICAL, `num/frame.c`: 4D SU(2), Wilson weight, 2 blocks in each direction, block size b = 0.72(1) sigma^{-1/2} fixed, the frames of the example above.)

 | r = b/a | beta | mean of \|V\|^2 | relative spread | <\|V\|^8>/<\|V\|^2>^4 | plaquette of the unit links V/\|V\| |
 |---|---|---|---|---|---|
 | 2 | 2.2986 | 0.604(1) | 0.21 | 1.26 | 0.632(2) |
 | 3 | 2.4265 | 0.526(1) | 0.18 | 1.18 | 0.664(3) |
 | 4 | 2.5115 | 0.495(1) | 0.16 | 1.14 | 0.682(3) |
 | 6 | 2.6350 | 0.461(1) | 0.14 | 1.11 | 0.704(5) |
 | 8 | 2.7400 | 0.443(2) | 0.13 | 1.09 | 0.711(9) |

 So |V|^2 falls slowly (from r = 4 to 8 with about twice the slope C_F g^2/2 pi^2 of the lowest order, g^2 = 4/(beta <plaquette>)), the normalized link V/<|V|^2>^{1/2} fluctuates less and less, and its direction is a smooth coarse link whose plaquette settles at a value that belongs to the scale b.
- *(END'').* The theory at the light end has gluons with the cutoff a and one Majorana gluino with the cutoff b. It is super Yang-Mills theory with a soft mass only up to corrections that vanish with b, and nobody has proved its gap. Theorem 2 only lowers the price: one box, one number.
- *(ZF'').* Open. The remarks of 2.4 and sections 3 and 4 about zeros apply. On this road single Pfaffians may be negative for the Wilson gluino.
- *Boxes with odd coarse sides* are not covered on the road. This does not matter at its end.

---

## 3. Where are the zeros of this road?

### 3.1 A generating function of coin tosses

Every W allowed in 2.2 is W = -gamma_5 (1 - 2 Pi) with an orthogonal projector Pi = (1 + gamma_5 W)/2, because (gamma_5 W)^* = W^* gamma_5 = gamma_5 W and (gamma_5 W)^2 = W^* W = 1. (For the overlap operator Pi projects on
the negative modes of H_W = gamma_5(D_W - rho).) Let Pi_+ be the compression of Pi to the spinors of chirality +, a matrix of size N_L with 0 <= Pi_+ <= 1.

**Proposition 2 (PROVED, four dimensions).** The eigenvalues of Pi_+ have even multiplicities. Let p_1,...,p_Q, Q = N_L/2 = d L^4, be the eigenvalues, each counted half as often as it occurs, and k_0 = (N_L - Tr Pi)/2. This is an integer, and with
y = mb/2 = (1-z)/(1+z)

  Pf(C(1-zW))/Pf C = (2/(1+y))^{N_L} · y^{k_0} prod_{j=1}^{Q} (1 - p_j + p_j y^2),   k_0 + 2·#{j: p_j = 1} >= 0.

So P_L = (2/(1+y))^{N_L} E_L[y^S], S = k_0 + 2·(number of heads of Q independent coins with the probabilities p_j(U)), E_L the average over pure Yang-Mills theory and the coins.
At y = 1 (pure Yang-Mills theory) both factors are 1. At y -> 0 (massless gluino) only S = 0 is left.

*Proof.* T = (W+W^*)/2 = (W + gamma_5 W gamma_5)/2 is the part of W that is diagonal in the chirality, and on chirality + it is P_+ gamma_5 W P_+ = 2 Pi_+ - 1. So t = 2p - 1 is the real part of an eigenvalue w. The antiunitary map
Theta psi = C^{-1} \bar psi satisfies Theta W Theta^{-1} = W^*, commutes with gamma_5 (four dimensions) and has Theta^2 = C^{-1} \overline{C^{-1}} = -1, as C is unitary and antisymmetric. So it acts on the eigenspaces of Pi_+, and they have even dimension.
For |t| < 1 the off-diagonal part of W maps the eigenspace of T for t in chirality + one to one onto the one in chirality -. So if p occurs 2k times in Pi_+, w and \bar w occur 2k times each in W, and Lemma 1 has the factor [(1-zw)(1-z\bar w)]^k = [1 - 2zt + z^2]^k = (1+z)^{2k}[1-p+py^2]^k.
Let the value t = 1 (t = -1) occur 2a_± (2b_±) times in the chirality ±. Lemma 1 has the factor (1-z)^{a_+ + a_-}(1+z)^{b_+ + b_-}, that is y^{a_+ + a_-} apart from powers of 1+z, and the product over j gives y^{2a_+}. The rest is y^{a_- - a_+}. As the two chiralities have the same dimension, a_+ + b_+ = a_- + b_-, and
Tr Pi - N_L = (1/2) Tr gamma_5 W = (1/2)(2a_+ - 2b_+ - 2a_- + 2b_-) = 2(a_+ - a_-). So a_- - a_+ = k_0. All N_L factors 1+z = 2/(1+y) are counted. QED

(k_0 is minus half of the index of the lattice Dirac operator of the gluino. In the continuum the index is 2 N_c Q_top for SU(N_c) on the torus without twist, so k_0 = -N_c Q_top. For SU(2) it is even, up to lattice artefacts.)

**Proposition 3 (the zeros are symmetric; PROVED).** If k_0 is even for almost every gauge field, E_L[y^S] is a polynomial in y^2 with coefficients >= 0. So its zeros are symmetric under y -> -\bar y, there is none with |arg y| < pi/N_L, and a *simple* zero on the imaginary axis stays on the
imaginary axis under every small change of the plaquette weight or of W that keeps k_0 even. (A zero can leave the axis only after a collision with another one.)
For general k_0, E_L[y^S] = e(y^2) + y o(y^2), e and o with coefficients >= 0; if e and o have only negative zeros and these interlace, all zeros have Re y < 0 (Hermite-Biehler).

### 3.2 The best possible case is false as an exact statement

For each single gauge field all zeros lie on the imaginary axis of the mass (|z| = 1). If that were true for the averages, (ZF') would hold with the whole half plane Re m > 0. Call this the Lee-Yang property (LY).
It is a theorem for some fermions at infinite coupling (monomer-dimer systems, Heilmann-Lieb), so it is a natural guess. It is false here.

**Proposition 4 (one closed line of links; PROVED).** Take SU(2), a lattice with nu sites in one direction and the other directions absent, the overlap operator with rho = 1 on the four-component spinors, antiperiodic, and any distribution of the holonomy in which its adjoint angle theta
(eigenvalues 1, e^{±i theta} of Ad P) is not constant up to sign. Then the averaged Pfaffian has zeros with 0 < |z| < 1, that is, with Re m > 0.
*Proof.* With rho = 1 the kernel is D_W - 1 = -[P_- T + P_+ T^*], T the covariant shift, P_± = (1 ± gamma_0)/2, a unitary matrix up to the sign. So W = P_- T + P_+ T^*. As T^nu = -Ad P, det(1-zT) = det(1 + zeta Ad P) = (1+zeta)(1 + 2 zeta cos theta + zeta^2), zeta = z^nu. Two spin states
for each sign of gamma_0 give det(1-zW) = det(1-zT)^4, so the Pfaffian is (1+zeta)^2 (1 + 2 zeta cos theta + zeta^2)^2. With s = (zeta + 1/zeta)/2 the average is 4 zeta^2 (1+zeta)^2 [ (s + <cos theta>)^2 + Var(cos theta) ], and its zeros are s = -<cos theta> ± i sqrt(Var(cos theta)). They are not real, so |zeta| != 1, and of the two solutions zeta,
1/zeta one lies in the unit disc. QED
For the Haar measure <cos theta> = -1/2, Var = 1/4, zeta = 0.588 e^{±64.1 i pi/180}: in a long line the zeros are at m l = 0.53 ± 1.12 i (and + 2 pi i k). They go to the massless point like 1/l and stay away from the road.

*The reason* is a level that is doubly degenerate for every gauge field, beyond the doubling that the Pfaffian takes care of: the average of (s - s_j)^2 is (s - <s_j>)^2 + Var(s_j). In one dimension the degeneracy comes from the rotations of the missing directions.
A generic gauge field in four dimensions has no such degeneracy, and for levels that repel each other the average is better behaved (expected characteristic polynomials of the classical random matrix ensembles are orthogonal polynomials, with real zeros only).
But nearly degenerate levels that fluctuate together do the same harm, and small lattices with their few momenta are full of them. This is what one sees (3.3).

### 3.3 Numbers (NUMERICAL)

SU(2), Wilson weight, r = 1 (gluino and gluons on the same lattice), one adjoint overlap gluino, antiperiodic in all directions, averages over pure gauge fields from a heat bath; program `num/ov.c`.
The plaquette agrees with the exact two-dimensional values. The road is 0 < y <= 1; zeros with |y| > 1 correspond to masses above the point 2/b where the gluino has disappeared, and are irrelevant.

In two dimensions rho = 1; in four dimensions rho = 2.0. (A first four-dimensional series with rho = 1.4, kept in `num/old_rho1.4`, is useless for the light end: at beta <= 2.3 the critical point of the Wilson kernel is at |M_s| > 1.4, so that operator has no light modes.)
Lemma 1 and Proposition 2 were checked by comparing det(1-zW) at a complex z with the product formula on single fields, also with index -2 (`num/chk.c`: agreement to 10 digits).
Zeros were located by Newton iteration on the average itself, evaluated from the stored spectra without cancellations (`num/zeros.c`); errors in the last digits from two halves of the data. Listed are the zeros with Im y > 0 and the smallest |y|, and those with Re y > 0 next to the road, with their angle arg y in units of pi (0.5 = imaginary axis).

*Two dimensions* (g b = 2 beta^{-1/2}; k_0 can be odd on coarse lattices, here in up to half of the fields):

| beta | L | lowest zeros y | zeros with Re y > 0 |
|---|---|---|---|
| 4 | 4 | -0.064(1)+0.189(1)i, -0.047+0.471i, -0.036+0.675i | none with \|y\| < 10 |
| 4 | 6 | -0.077(5)+0.087i, -0.065(5)+0.242i, -0.052+0.373i | none with \|y\| < 1.3 |
| 4 | 8 | -0.062(9)+0.046(7)i, -0.050(2)+0.139(3)i, -0.044+0.231i, -0.042+0.315i | none with \|y\| < 0.45 (not searched beyond) |
| 8 | 4 | -0.0015+0.207i, -0.0011+0.487i, -0.0013+0.662i | none with \|y\| < 7 |
| 8 | 6 | -0.0023+0.100i, -0.0018+0.263i, -0.0014+0.386i | none with \|y\| < 1.2 |
| 16 | 4 | 0.236i, 0.517i, 0.660i, 0.791i (exactly on the axis, k_0 = 0 for all fields) | none with \|y\| < 5 |

So in two dimensions the whole half plane Re m > 0 is free of zeros as far as the road goes, and the lowest zero goes to 0 like 1/volume. (`attack.md`, 3.7, finds the same picture for the Wilson gluino, on a curved line.)
Where k_0 is always even the low zeros are *exactly* on the axis, as Proposition 3 allows; a fraction of fields with odd k_0 pushes them to the left, away from the road.

*Four dimensions*, beta = 2.3 (lattice spacing 0.37 in units of sigma^{-1/2}):

| L | fields | levels with \|y\| < 1 per field | zeros next to the road | arg y / pi |
|---|---|---|---|---|
| 2 | 20000 | 1.7 | 0.231(1)+0.827(1)i, 0.148(2)+0.996(3)i | 0.413, 0.453 |
| 3 | 2400 | 13.5 | 0.083(2)+0.461(6)i, 0.038(3)+0.577i, 0.022+0.712i, 0.016+0.796i | 0.443, 0.479, 0.490, 0.493 |
| 4 | 101 | 42.8 | 0.00(1)+0.26(1)i, 0.00(1)+0.30(1)i, 0.004(3)+0.362(1)i, 0.002(2)+0.396(1)i | 0.50(1), 0.50(1), 0.50, 0.50 |

The zeros move towards the imaginary axis when the box grows. On 4^4 all twelve zeros with |y| < 0.62 lie on it within the errors (|Re y| <= 0.007). They are simple, and by Proposition 3 a simple zero is locked to the axis as long as k_0 is even (here it is odd in 8 of 101 fields). (Small samples do not pull the zeros to the axis: twelve subsets of 100 fields of the 3^4 run
give 0.443(4) pi for the angle of the zero next to the road, the full run 0.443 pi.) This is what the two vacua at theta = pi suggest: a mass m = i|m| is the same as theta = pi, where for SU(2) two vacua that are exchanged by CP have the same energy for every |m|; a sum of two exponentials e^{-V E(m)} + e^{-V E(-\bar m)} has its zeros exactly on Re m = 0, and by Proposition 3 corrections cannot move a simple zero off the axis (ARGUED).
These boxes are small (l = 1.1 and 1.5 sigma^{-1/2} for L = 3 and 4), so this is a hint and no more. No zero is seen anywhere near the road.

*A gluino that is coarser than the gauge field.* beta = 2.55 on 6^4, gluino on the 3^4 lattice with b = 2a = 0.31 sigma^{-1/2}, coarse links from blocks of 2^4 sites projected to SU(2) (`num/ovb.c`), rho = 1.6, 600 fields, k_0 = 0 on all of them. Zeros next to the road: 0.110(2)+0.86(2)i, 0.075(5)+1.026(3)i, 0.029+1.146i, at the angles 0.459, 0.477, 0.492 in units of pi.
This is the pattern of the 3^4 lattice with b = a (0.443, 0.479, 0.490). The zeros sit at larger |y|, since there are only 2.7 levels with |y| < 1 per field; rho = 1.6 is probably close to the critical point of this kernel. Var(theta) < 2 holds for |arg y| <= 0.43 pi at all 0 < y <= 1 here, too.


---

## 4. Phase variance: only the fluctuation over the gauge field moves the zeros

**Proposition 5 (PROVED).** Let F(z;U) be the factor of the gluino (a Pfaffian), z complex, F(z;U) != 0 for almost every U, and let nu_z be the probability measure with the density |F(z;.)|/<|F(z;.)|> relative to the pure gauge measure. Let theta be a real measurable function with
F = |F| e^{i theta}. If Var_{nu_z}(theta) < 2, then <F(z;.)> != 0; more precisely |<F>| >= (1 - Var/2) <|F|>.
*Proof.* With c the mean of theta, |<F>|/<|F|> >= Re E e^{i(theta - c)} = E cos(theta - c) >= 1 - E(theta - c)^2/2. QED

F(z;U) != 0 for all U holds for the Wilson gluino at Re M > 0 (bare mass) and for a gluino with exact chiral symmetry in the whole physical range Re m > 0 (Lemma 1), where theta = sum_j arg(1 - z w_j) with principal values. So on the whole road of section 2 the ensemble nu_z exists.

*Comparison with Proposition J.* There the radius of the zero-free disc is 0.6/sigma with sigma^2 = second derivative of log Z in the logarithm of the mass. That is the sum of two parts, sigma^2 = (mean over the fields of the variance at a fixed field) + (variance over the fields of the mean) =: s_1^2 + s_2^2;
in the language of Proposition 2, s_1^2 = E sum_j 4 v_j (coin noise, with v_j = p_j y^2 (1-p_j)/(1-p_j+p_j y^2)^2) and s_2^2 = Var(k_0 + sum_j 2 p_j y^2/(1-p_j+p_j y^2)) (gauge noise). Zeros of single fields are far away here, so s_1 cannot produce zeros of the average.
Proposition 5 needs only the gauge noise: to first order in the angle phi of y = |y| e^{i phi}, theta = phi·(k_0 + sum_j 2 p_j y^2/(1-p_j+p_j y^2)) + O(phi^3), so Var theta ~ s_2^2 phi^2 and the criterion gives |phi| < sqrt(2)/s_2.
For a gluino with the same cutoff as the gluons the coin noise is the ultraviolet part, s_1^2 ~ m^2 l^4/a^2, while for a chirally symmetric gluino each closed quark line is proportional to m, so s_2^2 ~ m^2 l^4 chi_disc has no power divergence (ARGUED, perturbation theory). So in physical units the width of the certified zero-free region in one box of size l
is of the order 1/(l^2 sqrt(chi_disc)) and does not go to zero with the cutoff, against a/l^2 from Proposition J. For the coarse gluino of section 2 both are finite, and this is a gain in the constant.
Like Proposition J it is a statement for one box: s_2^2 grows like the volume.

*Numbers (NUMERICAL).* In all boxes that I could reach the criterion is very effective, because the gauge noise is a small part of the total:

| box | y | coin noise s_1^2 | gauge noise s_2^2 | radius of Prop. J in arg y | Var(theta) at arg y = 0.3 pi, 0.4 pi, 0.45 pi |
|---|---|---|---|---|---|
| 3^4, beta = 2.3 | 0.2 | 9.3 | 0.07 | 0.20 | 0.04, 0.03, 0.02 |
| | 0.4 | 29.7 | 0.25 | 0.11 | 0.38, 1.20, 2.21 |
| | 0.6 | 52.5 | 0.29 | 0.083 | 0.42, 1.19, 2.07 |
| | 1.0 | 92.9 | 0.37 | 0.063 | 0.36, 0.85, 1.55 |
| 4^4, beta = 2.3 | 0.2 | 30.4 | 0.18 | 0.11 | 0.19, 0.41, 0.57 |
| | 0.4 | 93.7 | 0.36 | 0.063 | 0.38, 0.80, 1.09 |
| | 0.6 | 164 | 0.52 | 0.047 | 0.49, 0.99, 1.39 |
| | 1.0 | 291 | 0.92 | 0.036 | 0.77, 1.51, 2.24 |
| 8^2, beta = 4 | 0.05 | 1.7 | 0.17 | 0.44 | 0.18, 0.41, 0.62 |
| | 0.4 | 20.9 | 0.08 | 0.13 | 0.08, 0.18, 0.28 |
| | 1.0 | 44.7 | 0.05 | 0.091 | 0.05, 0.09, 0.15 |

So Var(theta) < 2 holds in the sector |arg y| <= 0.43 pi for all 0 < |y| <= 1 on the 3^4 and on the 4^4 lattice (101 fields), and for |arg y| <= 0.45 pi, |y| >= 0.05 in two dimensions with g l = 8. There Proposition 5 (with measured variances) gives the whole zero-free region that Theorem 1 wants, where Proposition J gives a sector of 0.1.
The gauge noise per site is 0.003 to 0.005 on 3^4 and 0.0014 to 0.0036 on 4^4 (y >= 0.4). If it stays of the order of the last two numbers, the first-order criterion |arg y| < sqrt(2/s_2^2) gives an opening of about 0.4 to 0.6 for L = 8 and 0.06 to 0.09 for L = 20 (on 4^4 it is 1.5). **So the second moment certifies a wide sector up to about ten lattice spacings b, and fails by one to two powers of ten in arg y for the boxes of 50 to 200 correlation lengths that Theorem 1 asks for,
and for the larger ones among the sizes of Theorem 2.** To go further one has to use that the phases of distant parts of a large box are nearly independent,
and that is clustering along the road. This is the precise point of failure of N2.

*What the variance is.* On the ray arg y = phi, theta = sum_j arg(1-p_j+p_j y^2) + k_0 phi; for phi -> pi/2 each term tends to a step function, so theta/pi becomes the number of levels of the gluino Dirac operator below |m|. For smaller phi it is the same number smoothed over a width of order |m| cos(phi). So zeros can come close to the road only if the smoothed mode number fluctuates by O(1) over the gauge fields.

*How far is SYM from pure Yang-Mills theory in one box?* The logarithm of the gluino factor itself fluctuates very little: at y = 0.2 (m = 0.4/b, about the scale of the string tension) its variance over the pure gauge ensemble is 0.007 per site on 3^4 and 0.004 per site on 4^4 at beta = 2.3 (0.010 and 0.005 at y = 0.1). A correlation volume of pure SU(2) theory at this coupling is less than one site. So as probability measures the two theories are close at the scale of the correlation length,
and one can go from one to the other by reweighting in boxes of up to about 5^4 sites. This does not prove anything about large boxes, but it says that the walls of `attack.md` section 7 would need a very special weight.


---

## 5. All scales together: what is left beyond Proposition K2

My idea N1 (the gap can be lost only if the zero-free widths are summable over the dyadic scales) was taken over into `attack.md` as Proposition K2 while I was working. Two additions (by now both are there, too, partly in a better form). By Lemma E they hold for every real mass if the sizes are even, and by Theorem 2 the criterion can be used on the coarse road.
Let beta and J = [M_a,M_b] be fixed, k = log_2 n, d_k the smaller one of (M_a+1)/2 and the distance from J to the zeros of Z_n Z_{2n}, and D_k = sup_{i>=k} d_i.

**Proposition 6 (PROVED).** (a) The hypothesis (3.4') of K2 can be satisfied for some sequence of scales if and only if sum_k D_k = infinity. So if one mass in J is gapped and one is not, then sum_k D_k < infinity.
In particular k D_k -> 0: for **every** c > 0 and **all** large n = 2^k, not only for a subsequence, Z_n Z_{2n} has a zero at a distance < c/log n from J.
(b) (A finite-size scaling law for the zeros at a wall.) Let M_* in J be a mass without a gap, and let there be A, nu > 0 with Phi(n;beta,M_* - t) <= 0.0198 for all 0 < t <= t_0 and all n = 2^k >= A t^{-nu} (the correlation length grows at most like t^{-nu}).
Then for all large n = 2^k the product Z_n Z_{2n} has a zero at a distance <= C n^{-1/nu} (log n)^{3.5/nu} from [M_* - t_0, M_*]. The same holds from above.

*Proof.* (a) "Only if": sum_r (k_{r+1}-k_r) d_{k_{r+1}} <= sum_k D_k, because d_{k_{r+1}} <= D_k for k <= k_{r+1}. "If": given k_r put j_r = k_r + 10 log k_r (rounded up) and choose k_{r+1} >= j_r with d_{k_{r+1}} >= D_{j_r}/2. For large k_r then k_{r+1} - k_r >= 5 log k_{r+1}: for
k_{r+1} <= 2k_r because 10 log k_r >= 5 log(2k_r), otherwise because k_{r+1}/2 >= 5 log k_{r+1}. And the sum of D_k over j_r <= k < j_{r+1} is at most (j_{r+1}-j_r) D_{j_r} <= 2 (j_{r+1}-j_r) d_{k_{r+1}} <= 8 (k_{r+1}-k_r) d_{k_{r+1}}, since j_{r+1} - j_r <= k_{r+1} - k_r + 10 log k_{r+1} + 1 <= 4(k_{r+1}-k_r).
So the sums diverge together. D_k does not increase, so a finite sum implies k D_k -> 0.
(b) Use the one-step statement in the proof of K2: if all masses of an interval I (|I| >= delta/4) are k-good and there is no zero of Z_n Z_{2n}, n = 2^{k'}, at a distance < delta from J, k' - k >= 5 log k', k' large, then all masses of J at a distance <= (k'-k) delta/8 from I are k'-good. Apply it with J = [M_*-t_0,M_*], k = k' - ceil(5 log k'),
I = [M_*-t_0, M_*-t_k], t_k = (A 2^{-k})^{1/nu}. As M_* is not k'-good, delta < 8 t_k/(k'-k). Here 2^{-k} <= 2 n^{-1} k'^{5 log 2}, and 5 log 2 < 3.5. QED

(b) is the rigorous half of the usual rule that the zeros come in like L^{-1/nu}. It can be used as a test: in simulations with a second-order wall anywhere on the road *every* large box must show such zeros, and boxes without them put a bound on the correlation length.

## 6. A square root in Theorem B

Theorem B carries a box number <= 0.0099 over a distance 6·10^{-4}/(n^4 delta), delta a bound on c_n - c_{2n}. It uses only the first derivative of Phi. But Phi >= 0, and a non-negative function with a bounded second derivative has a small slope where it is small.

**Proposition 7 (PROVED).** Let chi_D = dc_D/dM, M_1 > -1, Phi(n;beta,M_1) <= 0.0099, and chi_n(M) - chi_{2n}(M) <= kappa, kappa > 0, for |M - M_1| <= 0.065/(n^2 sqrt(kappa)) (assumed to lie in M > -1). Then Phi(n;beta,M) <= 0.0198, so every box with sides >= 2n has a gap >= 1/n, for

  |M - M_1| <= 0.0145/(n^2 sqrt(kappa)).

*Proof.* Phi'' = 16 n^4 (chi_n - chi_{2n}) <= C := 16 n^4 kappa. Let f = Phi >= 0. From 0 <= f(x ± h) <= f(x) ± f'(x) h + C h^2/2 with h = sqrt(2f(x)/C) one gets |f'(x)| <= sqrt(2 C f(x)), so sqrt(f) has the Lipschitz constant sqrt(C/2) as long as x ± h stays in the interval; while f <= 0.0198, h <= 0.2/sqrt(C) = 0.05/(n^2 sqrt(kappa)).
So f(M) <= 0.0198 if |M-M_1| sqrt(C/2) <= sqrt(0.0198) - sqrt(0.0099) = 0.0412, that is |M-M_1| <= 0.0583/sqrt(C) = 0.0145/(n^2 sqrt(kappa)). QED

*Remarks.* (1) Only the *difference* of two susceptibilities at the sizes n and 2n enters, and only its upper bound. Its ultraviolet part cancels, so in physical units the distance is of the order 1/(l^2 sqrt(kappa)) with a finite kappa (ARGUED), against 1/(l^4 delta) in Theorem B. For l of some ten correlation lengths this is a gain of two to four powers of ten; the
interval of 10^{-9} Lambda in section 4 of `attack.md` becomes something like 10^{-5} Lambda. The same trick works for tau_n >= 0 in Theorem B2, with the second derivative of tau_n. (2) It agrees with the examples: at the first-order wall of Proposition U kappa is of order n^4, and the distance is n^{-4} again. (3) It does not change the picture: the steps still add up to a finite distance, because n
has to grow before every new step.

---

## 7. Other starts: once the end is exact, supersymmetry is optional

**Theorem 1' (PROVED, same proof).** In Theorem 1 the Pfaffians can be replaced by any functions F_nu(z;U), F_{2nu}(z;U), measurable in U and analytic in z in Omega, with F(0;U) = 1, |F_nu| <= e^{A/16} and |F_{2nu}| <= e^A for all U and all z in Omega. Then (with E, eps, rho, omega as there) Phi^{YM}(n;beta) <= eps^omega (eps + 8A rho/(1-rho))^{1-omega}.

So a road to pure Yang-Mills theory can start at any theory that differs from it, in a box of fixed size, by a bounded change of the weight of finitely many coarse variables. One has then only two tasks, the gap at the start and the zeros. Three starts, and where each one keeps its difficulty:

| start | change of the weight F | gap at the start | zeros on the way | for G = U(1) at weak coupling |
|---|---|---|---|---|
| softly broken SYM | coarse Ginsparg-Wilson gluino, y from y_0 to 1 | open; argued by supersymmetry; an infrared problem | expected only near Re m = 0 | **start fails**, (ZF') is true |
| Higgs phase | coarse Higgs field in the fundamental representation, hopping kappa from kappa_1 to 0 | a weakly coupled massive theory if b Lambda << 1: an ultraviolet problem | the real axis is cut by a first-order line at weak coupling (see below) | start holds, **zeros fail** (Coulomb phase) |
| strong coupling at the scale b | exp(-lambda sum_P s(V_P)) with a bounded function s of the coarse plaquettes, lambda from lambda_1 to 0, that cancels the effective action at the scale b | strongly coupled coarse field with massive fluctuations: an ultraviolet problem | the usual road in the coupling, but only up to the coupling at the scale b, a fixed number | start holds, **zeros fail** (deconfinement) |

*With positivity.* A coarse Higgs field h_X in SU(2) with the extra weight exp( kappa sum_{X,mu} [(1/2) tr(h_X^* V_mu(X) h_{X+mu}) - 1] ), kappa >= 0, and the links V of 2.6 is reflection positive for the same reason (V is a sum of terms theta(G) G). In the unitary gauge h = 1 this is F(kappa;U) = exp( kappa sum [(1/2) tr V_mu(X) - 1] ), entire in kappa, F(0) = 1,
|F| <= e^{8 |kappa| nu^4}. So Theorem 2 holds for it with the same proof (PROVED): one box number <= 0.0198 at one kappa_1, and zero-free widths w_k with sum_k w_k = infinity on the way to kappa = 0. Compared with Theorem D6 of `attack.md` the widths may be c/k with any c > 0, but the start is not a theorem here.

This confirms the remark at the end of 8.4 of `attack.md` in a sharper form: in the second and third row the start is a problem of a kind that constructive field theory treats, but (ZF') has to know that G is not abelian. **On the road from SYM (ZF') is true for U(1) as well, so it may have a proof that does not touch confinement.** This is the real advantage of the supersymmetric start.

*The same at a fixed lattice coupling: a start with a proof (PROVED, standard).* G = SU(2), r = 1, one frozen Higgs doublet h_x in SU(2) with hopping kappa >= 0; in the unitary gauge the extra weight is prod_l exp(-kappa(1 - (1/2) tr U_l)). Reflection positivity and Lemmas 1-3 hold for kappa >= 0, and Z_n(kappa) is entire with |Z_n(kappa)| <= Z_n(Re kappa).
**Proposition 8.** There are absolute constants c_H, n_H such that Phi(n;beta,kappa) <= 0.0198 for all beta >= 0, kappa >= c_H (1+beta), n >= n_H.
*Proof.* Write exp(-beta(1-(1/2)tr U_p)) = 1 + g_p, -1 <= g_p <= 0, and let rho be the normalized link measure with the density prop. to exp(-kappa x_l), x_l = 1 - (1/2) tr U_l. For unit quaternions 1 - (1/2) tr U = |1-U|^2/2, so 1 - (1/2) tr U_p <= (1/2)(sum of 4 terms |1-U_l|)^2 <= 4 sum_{l in p} x_l and |g_p| <= 4 beta sum_{l in p} x_l.
The law of x is prop. to sqrt(x(2-x)) e^{-kappa x} dx, so E x^m <= (6/kappa)^m for 1 <= m <= 6, kappa >= 1. A link lies in 6 plaquettes. Hence for a set X of plaquettes E prod_{p in X} |g_p| <= (4 beta)^{|X|} · 4^{|X|} (6/kappa)^{|X|} = (96 beta/kappa)^{|X|}. A plaquette has 20 neighbours (common link), so there are at most (20 e)^k connected sets of k
plaquettes that contain a given one, and for 96 beta/kappa small enough the polymer expansion of log Z_n converges with any wanted rate. Clusters that do not wind around the torus give n^4 f(beta,kappa), those that do have at least n plaquettes and add up to at most n^4 e^{-2n}. So 0 <= Phi(n) <= 32 n^4 e^{-2n}. QED
So at each fixed beta one hypothesis is enough: *if the zeros of Z_n(kappa) Z_{2n}(kappa) near [0, c_H(1+beta)] satisfy sum_k D_k = infinity (Section 5), pure SU(2) lattice theory has a gap at beta.* (K and K2 hold for this family with the same proof, with K = const n^4 (beta + kappa).) The point of failure is known: for beta > 2.7266(16) a first-order line crosses the real kappa axis (NUMERICAL: Bonati, Cossu, D'Elia, Di Giacomo, arXiv:0911.1721). So this
road is closed exactly where the continuum limit is, and open (as far as simulations tell) at stronger coupling. One can pass the end point of the line only by going around it in the plane (beta,kappa), that is, essentially along the road in beta.


---

## 8. Judgement

**8.1 "The missing step is a statement about the Wilson weight that general principles do not give."** I agree. I found no way around the examples (Theorems W, W1, W2, W3, Proposition U), and they apply to my roads as well: Theorems 1 and 2 hold for every plaquette weight for which Lemma 3 holds, so for the special weights (ZF') and (ZF'') have to fail.
But the statement in question can be made much smaller than in `attack.md`. There it is about polynomials whose degree and coefficients grow with the cutoff, with zero-free widths, a matching of couplings, a tuned mass and small powers of the cutoff (5/4, 45/44). Section 2 shows that all this comes from giving the gluino as many modes as the gluons.
With a coarse gluino the question is about the mean of one bounded function of a fixed number of coarse variables in pure Yang-Mills theory, on tori of a fixed size, uniformly in the cutoff. For the gluino with exact chiral symmetry (2.2) it is the generating function of *one* integer random variable S, the number of coarse modes that are "on".

**8.2 "The best substitute question is (ORD)."** Only partly. Three reservations.
1. *(ORD) for all masses is a property of the Wilson operator, not of the physics.* For the overlap gluino the difference Phi(y) - Phi(1) has the wrong sign at masses of the order of its cutoff (NUMERICAL, two dimensions, `num/ord2.py`): beta = 2, boxes 2 and 4: -0.0050(4) at y = 0.9, -0.0090(8) at y = 0.8 (eleven to twelve standard errors);
   beta = 4, boxes 4 and 8: -0.008(3) at y = 0.5. For light gluinos it is positive and large in the same boxes: +0.31(1) and +0.025(8) at y = 0.2, +0.58(1) and +0.21(1) at y = 0.1. In four dimensions at beta = 2.3 the difference for the boxes 2 and 4 has the sign of (ORD) at every y, from +0.187(5) at y = 0.95 to +13.9(2) at y = 0.05; only between the sizes 3 and 4 the volume dependence per site is reversed at y >= 0.9, by about 3 standard errors, a hint of the same effect. So the comparison of the *end points* survives, the monotone path does not:
   a proof of (ORD) for all M would have to use details of the Wilson operator at masses of the order of the cutoff, where they are irrelevant.
2. *One needs only the two end points,* (CMP), and the monotone path between them is the part that is not physical.
3. *On one lattice the comparison must be accurate* up to a factor 1.02 or 1.25 in the exponent. With the coarse gluino any constant is allowed, because the end is at a fixed physical size.

**8.3 A better question.** Let the gluino live on a coarse lattice of a fixed spacing b, and let F(U) be its Pfaffian, normalized such that F = 1 when the gluino is gone. For *pure* Yang-Mills theory on tori, uniformly in the cutoff a:

> **(Q1)** The mean <F>_l has no zero at a complex gluino mass near the road. For the gluino of 2.6 (reflection positive) it is enough that this holds within c/log(l/l_0) of the road, with any c > 0, for the sizes l = 2^k l_0 up to a fixed one. For the gluino of 2.2 the mean is E_l[y^S], and one size l and 2l are enough, but l has to be large.
> **(Q2)** At *one* mass and *one* size: <F>_{2l} <= C (<F>_l)^{16} with C close to 1 (or with l replaced by a multiple of l on one side).

Each of them, together with a gap at the light end, gives the gap of pure Yang-Mills theory uniformly in the cutoff (Q1: Theorems 1 and 2; Q2: Phi^{YM} = Phi(light end) + log <F>_{2l} - 16 log <F>_l). Reasons why I find this a better form of the open problem than (ZF) + (UV) + (DEC) or (ORD):
- it is about pure Yang-Mills theory only, and about a bounded number of modes; nothing in it diverges;
- for the gluino of 2.2 all coefficients are positive, so it can be tested in quenched simulations without a sign problem, and in small boxes even by plain averaging, because the weight y^S fluctuates very little (variance 0.004 to 0.007 per site at m b = 0.4, section 4);
- (Q1) is true for G = U(1), so it need not contain confinement; this is a real difference to the roads that start in a Higgs phase or at strong coupling;
- zeros can only come from the fluctuation of the *number of modes* over the gauge field (Proposition 5: on the ray arg y = phi the relevant variance is that of a smoothed mode number). So (Q1) is a question about the rigidity of the Dirac spectrum in pure Yang-Mills theory, a quantity that is studied for its own sake.
What it does not do: (Q1) for large boxes is still a statement about the absence of a phase transition. By the theory of Dobrushin and Shlosman a zero-free strip that is uniform in the volume *and the boundary conditions* is equivalent to uniform clustering along the road. So one should not expect a soft proof of (Q1) in its strong form;
the hope is the weak form (periodic boxes, finitely many sizes, widths that may shrink).

**8.4 The start.** I think the start is the more serious hole of the programme. It is a gap for a theory whose supersymmetry is broken by the regularization and by the mass, in a finite box, with a definite number (two) of vacua at m = 0. None of the known arguments for the gap of SYM says anything in this situation.
Theorem 2 brings it down to the weakest form that a gap can have, *one* box number below 0.0198 at one mass and one size; Theorem 1 needs a finite-size effect of the order e^{-80}. But it stays a hypothesis, and the road adds another one to it.
Theorem 1' shows that supersymmetry is needed for one thing only: that the start fails, and the zeros behave, when G is abelian. If one is willing to use non-abelian information in the zeros, there are starts that are ultraviolet problems (section 7; Lemma D5 and Theorem D6 of `attack.md` contain a proof of such a start, relative to the published construction of the continuum limit), and then supersymmetry can be dropped.

## 9. What I would do next

1. State the open problem as Theorem 2: (END'') and (ZF''), with the domain wall gluino of 2.6 on the coarse lattice. In `attack.md` 6.2 the sentence that the iteration over scales is not available on the coarse road should go, and Lemma E should replace the restriction M > -1 (section 2.1, Theorem A, Propositions K, K2) for boxes with even sides.
2. Make the constants of Theorem 2 strictly uniform in the cutoff: show <|F(u;.)|> <= e^{C nu^4} for the normalized links of 2.6 in one box of fixed size. This is an ultraviolet question of the kind that the published construction of the continuum limit treats (moments of a smeared composite field), and the numbers of 2.6 say that it is harmless.
3. Measure E_l[y^S] in quenched SU(2) theory for a coarse overlap gluino with l/b = 4 and 8 and two cutoffs a at fixed b (3.3 has one small example with l/b = 3, b = 2a). This needs only the spectrum of a matrix of size 12 (l/b)^4 on each gauge field, no dynamical gluinos. Look at (Q2), at the position of the first zeros, and at the variance of the mode number.
4. Prove everything in two dimensions, where pure Yang-Mills theory is exactly solvable and a coarse gluino can be coupled to exact coarse links: the start, the zeros and the conclusion. The numbers of 3.3 say that (ZF') holds there with the whole half plane. This would be the first complete example of the mechanism in an interacting gauge theory.
5. Compute in one loop the shift of the coupling by the coarse gluino at the scale b, and choose W or a counterterm such that it has the sign that (Q2) needs.
6. Not worth more time, in my opinion: an exact Lee-Yang property in the mass (false, Proposition 4), majorization, more general-principle bounds (the walls show the limit), and (ORD) for all masses.

## Programs and data (`num/`)

| file | what it does |
|---|---|
| `ov.c`, `ovb.c` | pure SU(2) gauge fields, spectrum of the overlap gluino (on the lattice of the gauge field; on a coarser lattice with blocked links), coefficients of E[y^S]; data `d2L*_b*.txt`, `e4L*_b2.3.txt`, `c4N3_r2.txt`; `old_rho1.4/` is the useless first series |
| `zeros.c`, `ana.py`, `ord2.py`, `chk.c` | zeros of the averages by Newton iteration; variances of sections 4; comparison of box numbers of 8.2; check of Lemma 1 and Proposition 2 |
| `rp_test.py` | Gram matrix test of Lemma T |
| `rp2d.c`, `rp2d_ana.py`, `rp2d_roots.py` | Lemma T and Lemma E with everything included in two dimensions, zeros on that road; data `rp2d_b*_nu*.txt` |
| `frame.c`, `frame.log` | norm and plaquette of the reflection positive coarse links in four dimensions |
| `size.py` | the table of 2.5 |

## Summary (at most 40 lines)

1. **Ideas.** Of the 27 mechanisms written down before I read `attack.md`, 25 are killed or already there and 2 are open without a handle.
   Seven further ideas (N1 to N7) came up while reading and working. They survive, and what is claimed about them is proved (section 1).
2. **Theorem 1 (PROVED).** Put the gluino on a coarser lattice of fixed spacing b. Then its mass enters through a polynomial of fixed
   degree for every cutoff a, and at one finite mass the gluino is gone exactly, at the same beta. The ultraviolet bound, the decoupling,
   the matching of couplings and the small powers of the cutoff are no longer needed. Two inputs are left, a gap at the light end and
   no zeros near the road, in boxes of fixed physical size. (By now this is Theorem D2 of `attack.md`.)
3. **Theorem 2 (PROVED, new).** The coarse gluino can be coupled such that reflection positivity survives. Then *one* box number <= 0.0198
   at *one* light mass is enough at the start (Theorem 1 needs a finite-size effect like e^{-80}), and the zero-free width may shrink like
   c/log l with any c > 0, at finitely many sizes. The constants still depend on the cutoff through log log of a number that grows like a
   power of log(1/a). That this can be removed is ARGUED; measured coarse links support it. I had claimed the opposite before,
   and `attack.md` quotes that at the end of 6.2. It should be corrected.
4. **Lemma E (PROVED, new).** In boxes with even sides the theorems of `attack.md` on the gluino road hold for every real gluino mass, not
   only for M > -1. Without this the supersymmetric end of the road is not covered for beta below about 3.
5. **Where zeros come from (PROVED).** On the road of Theorem 1 the partition function is E[y^S] in pure Yang-Mills theory, S the number of
   coarse gluino modes that are "on". That all zeros lie on the imaginary axis of the mass is false as an exact statement (one closed line of
   links). A zero needs a phase that fluctuates by O(1) from one gauge field to the next; the large ultraviolet noise does not count.
6. **Zeros (NUMERICAL).** SU(2), beta = 2.3, overlap gluino: the zero next to the road has arg y = 0.41 pi, 0.44 pi, 0.50(1) pi on 2^4, 3^4,
   4^4 (0.5 pi is the imaginary axis). In two dimensions the zeros are on that axis or beyond it. For the gluino of Theorem 2 in two
   dimensions they come down to the light end like 1/volume. No zero was seen near a road.
7. **Smaller results (PROVED).** A gap can be lost on the road only if the zero-free widths at the sizes 2^k have a finite sum. The interval
   of Theorem B is of order n^{-2} instead of n^{-4} if a susceptibility difference is bounded. A frozen Higgs field gives a start with a
   proof at every beta; but for beta > 2.73 a first-order line cuts the direct road (NUMERICAL, arXiv:0911.1721).
8. **(ORD) (NUMERICAL).** For the overlap gluino in two dimensions (ORD) fails at heavy masses (11 to 12 standard errors), while the two end
   points compare as expected. In four dimensions (beta = 2.3, boxes 2 and 4) it holds at all masses tested.
9. **Judgement.** The first half of the conclusion of `attack.md` is right: what is missing is a statement about the Wilson weight that
   general principles do not give. My theorems hold for every positive definite weight, so they do not change this.
   The second half I would change: (ORD) for all masses is a property of the lattice fermion, not of the physics. Better questions are
   (Q1) in pure Yang-Mills theory, in boxes of fixed size and uniformly in the cutoff, the mean of the coarse gluino factor F has no zero
   near the road; or (Q2) <F>_{2l} <= C (<F>_l)^{16} at one mass and one size. (Q1) holds for U(1), where the start fails, as it should.
10. **Not done.** The gap is not carried from one end to the other. The start is open: nobody has a gap for softly broken super Yang-Mills
   theory in a finite box with a cutoff, not even as one number. (Q1) and (Q2) are open, too. My second-moment criterion certifies
   zero-free regions only in small boxes (measured up to 4 coarse spacings, extrapolated to about 10).
11. **Next.** Use Theorem 2 as the statement of the open problem; prove the moment bound for the coarse links; measure E[y^S] for l/b = 4
   and 8 at two cutoffs; do the two-dimensional theory completely.

