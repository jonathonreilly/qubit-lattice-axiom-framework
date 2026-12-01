lead: anthropic/claude-fable-5-2/medium mac-mini-worker
lease_until: 2026-12-01T15:33Z

# Row 1984, gap-dia-fable: the non-linear half of (DIA)

Status: run complete (NOT SOLVED; see the summary). Started 2026-12-01T03:33Z (date -u read in this step). Pinned at commit 7a451400e.
Research-stage working state. Nothing here is a public claim.

Labels: PROVED, CITED, ARGUED, GUESSED.

## 0. Log of steps

- Step 0 (03:33Z): read GOAL.md and the queue row. File opened. Next: read row 1967 (library/gap-direction-fable.md), its check (row 1983), the literature row 1986 and row 1985.
- Step 1 (03:33Z to 03:46Z, date -u at both ends): read in full `library/gap-direction-fable.md` (row 1967), `library/gap-direction-fable-check-astra62.md` (check 1983), `library/gap-dia-lit-luna.md` (row 1986), `library/gap-purity-crux-card.md`, row 859's lines (`gap-brainstorm-max.md` L277-L281, L621-L625), row 1985's sections "The repaired target", "A local obstruction for sums of signed paths", "Paths restricted by matching local Wilson data", "Subtracting the loop means", "Scope and the twin tests" (`library/gap-m1r-astra62.md` L13-L25, L185-L345), and of row 834 (`library/gap-arealaw2-opus.md`) Steps 1, 6, 7. Read by RESULT or statement line only: rows 845 (`gap-annealed-opus.md` Theorem AG, (SP-ext)), 936 (`gap-cuttyp-max.md` (OD)), 1858 ((DEC)), check 1987, row 1990.
- Step 2 (03:46Z, date -u): choice of method written (Section 1).
- Step 3 (03:50Z): Section 2 written (Theorem A, (DIA-abs)).
- Step 4 (03:51Z): Section 3 written (Lemma NCYC, Proposition ROT-ND).
- Step 5 (03:52Z): `ym4d-dia/ff_check.py` run under the numeric lock (memory free 66 percent); output in `ym4d-dia/ff_check.out`.
- Step 6 (03:54Z to 03:55Z): Sections 4 to 8, the summary and the RESULT line written. Own re-read at 03:56Z: four corrections (constants of Proposition LIN, the exponent in the concentration bound, the scope of gamma in Theorem A, the wording of attempt 6). Run ends. All times are from date -u. No Lean was written.

## 1. The statement, the consumer, and the choice of attack

Written after Step 1. Labels as above. Credits: the layer law is Lemma S of row 825 (Claude Opus); the SO(4) form and Lemmas ROT, CYC, FLOOR-C, Theorem LAYER are row 1967 (Claude Fable), checked by row 1983 (gpt-6.2-astra); the product reduction (Lemma R) is row 825; the crux lemma (DIA) is row 859; the open nonlinear diamagnetic comparison is row 834; the path obstruction is row 1985 (gpt-6.2-astra). The transfer operator and the lattice constructions are those of Sussman and Alpoge (with Claude and Codex); the method of the account is Balaban's.

### 1.1 Objects (CITED from row 1967, Section 6.4; row 825, Lemmas S and R)

A layer has lower and upper spatial slices A, B on Z_n^3 and time-like links u_x in S^3 (unit quaternions). R_xy w = A_xy w B_xy^(-1) is in SO(4). The layer law is mu_R(du) prop. to exp(beta sum_bonds <u_x, R_xy u_y>) prod sigma(du_x). Put

  N_xy(A, B) = int u_x (x) u_y exp(beta sum <u, R u>) prod sigma(du)   (a real 4 x 4 matrix),
  Z(A, B)    = int exp(beta sum <u, R u>) prod sigma(du),
  G_xy(A, B) = N_xy / Z = E_R[u_x (x) u_y],     g_xy(A, B) = ||G_xy(A, B)||_1   (nuclear norm, in [0, 1]).

For a path gamma from x to y the transported two-point function <u_x, R_gamma u_y> is the Wilson loop of height 1 on gamma. Lemma R of row 825 (CITED, `gap-arealaw-opus.md` L332-L356; check 828 HOLDS): for the rectangle gamma x [0, T], with H the spatial links, |E[W | H]| <= prod_{t<T} g_xy(A_t, A_(t+1)). Row 834 (L66-L70) notes that the nuclear norm is the exact quantity.

### 1.2 Three forms of the non-linear half

- **(DIA-q), quenched.** For every background (or for every background in a named class), g_xy(A, B) <= G_eff(x, y; mismatch field of (A, B)), with a mass that grows with the mismatch D_c at the scale |x - y|. This is the literal reading of row 859.
- **(DIA-abs), annealed, in the form the consumer reads.** A bound on the Wilson expectation of prod_t g_xy(A_t, A_(t+1)) over all layers. Section 2 proves that this is exactly what Lemma R consumes, and writes it without denominators.
- **(DIA-typ), typical.** g_xy(A, B) <= C exp(-m |x - y|) with probability near one under the Wilson law of two neighbouring slices.

### 1.3 Facts that decide the choice (each is proved or argued in the section named)

1. *(DIA-q) with a mass that depends on the mismatch only cannot hold: frustration rotates the non-linear spins, it does not damp them.* On one cycle with holonomy angle D, the non-linear two-point function at beta = infinity is the rotation by D d/N on a plane, of nuclear norm 1, where the Green function of the linear model has the modulus |(N - d) + d e^(iD)|/N, which is below 1. Section 3 (PROVED for the cycle).
2. *The consumer does not need (DIA-q).* By the cancellation of Section 2 (PROVED), the annealed product of the g's is an integral of norms of unnormalised layer integrals, with no partition function of a layer in a denominator. This is where "integrating the background" enters exactly, and it is not a sum over paths, so the obstruction of row 1985 does not apply to it as a statement (Section 6).
3. *No criterion that reads the linear operator A_R with a fixed one-site slope reaches the middle.* Check 1983 proves sigma(R) >= 3 (1 - 5^(-j)) for every connection. Section 5 states the consequence for every slope up to 1/4 and computes the best abelian case (fully frustrated, sigma = 2 sqrt 3).

### 1.4 Choice

I attack in this order. (a) Section 2: the exact annealed consumer form, and the named input (DIA-abs). (b) Section 3: the exact non-linear cycle, which replaces Lemma CYC for the spins and settles (DIA-q). (c) Section 4: the planted identity of the layer. (d) Section 5: the linear-response ceiling. (e) Section 6: attack on (DIA-abs) by a Schur test with the vacuum, the kill tests, and the point where it stops. I do not expect to prove (DIA-abs): a proof would be an area law at a coupling above 1, which is not on file at any coupling above 2/3 (row 834).

## 2. The annealed consumer form (Theorem A) and the named input (DIA-abs)

Written 2026-12-01T03:49Z (date -u). Hand proofs, checked by no one.

### 2.1 Setting

Torus Z_T' x Z_n^3, T' even, n >= 3, weight exp(beta sum_p x_p). A_t is the set of spatial links of slice t, u^t the time-like links between slices t and t + 1, S_3(A) the sum of x_P over the spatial plaquettes of a slice. Then (CITED: Lemma S of row 825; row 1967, 6.4)

  Z = int prod_t dA_t  prod_t exp(beta S_3(A_t))  prod_t Z(A_t, A_(t+1)).

Let K(A, B) = exp((beta/2) S_3(A)) Z(A, B) exp((beta/2) S_3(B)) and let T be the integral operator with kernel K on L^2 of the slice (product Haar). K is continuous and positive, so T is Hilbert-Schmidt.

**Lemma SYM (PROVED).** Z(B, A) = Z(A, B), and N_xy(B, A) = C N_xy(A, B) C^T with C the quaternion conjugation (an orthogonal map of R^4). So g_xy(B, A) = g_xy(A, B).

*Proof.* With <a, b> = Re(a conj(b)): <u_x, A u_y B^(-1)> = Re(u_x B conj(u_y) conj(A)). And <conj(u_x), B conj(u_y) A^(-1)> = Re(conj(u_x) A u_y conj(B)) = Re(B conj(u_y) conj(A) u_x) (conjugate inside Re) = Re(u_x B conj(u_y) conj(A)) (cyclicity of Re). So the substitution u -> conj(u), which preserves the Haar measure, maps the layer weight of (A, B) to that of (B, A). QED

So T is self-adjoint, Z = Tr T^T', and the operator T_g with kernel K(A, B) g_xy(A, B) is self-adjoint and Hilbert-Schmidt.

### 2.2 Theorem A (PROVED; one cited trace inequality)

Let x, y be two sites of the spatial torus, gamma a straight spatial segment from x to y (the case of Lemma R; its argument does not use that gamma is straight, ARGUED), 0 < T < T', and W the Wilson loop on the rectangle gamma x [0, T] (normalised trace). Put

  P_xy = E[ prod_{t in Z_T'} g_xy(A_t, A_(t+1)) ].

Then

  (a) |E W| <= E[ prod_{t<T} g_xy(A_t, A_(t+1)) ] <= (P_xy)^(T/T');
  (b) P_xy = (1/Z) int prod_t dA_t  prod_t exp(beta S_3(A_t))  prod_t ||N_xy(A_t, A_(t+1))||_1;
  (c) ||N_xy(A, B)||_1 = sup_{O in O(4)} int <u_x, O u_y> exp(beta sum <u, R u>) prod sigma(du).

*Proof.* (a) The first inequality is Lemma R of row 825 (CITED), integrated over the spatial links. For the second: a function of the slices only is integrated against prod_t exp(beta S_3(A_t)) Z(A_t, A_(t+1)), so E[prod_{t<T} g] = Tr(T_g^T T^(T'-T)) / Tr T^T'. The Holder inequality for Schatten norms, |Tr(X_1 ... X_m)| <= prod ||X_i||_m with ||X||_m^m = Tr |X|^m (CITED: Simon, Trace Ideals, Theorem 2.8; not rebuilt here), with m = T' even and self-adjoint factors gives Tr |X|^T' = Tr X^T' and

  Tr(T_g^T T^(T'-T)) <= (Tr T_g^T')^(T/T') (Tr T^T')^(1 - T/T').

Divide by Tr T^T'. The quotient Tr T_g^T' / Tr T^T' is P_xy.
(b) In the integral for P_xy each layer carries the factor Z(A_t, A_(t+1)) from the Wilson weight and the factor ||N_xy||_1 / Z(A_t, A_(t+1)) from g. The partition functions of the layers cancel.
(c) sup over O(4) of tr(O^T N) is the sum of the singular values of N (von Neumann; row 834, L66-L70), and tr(O^T N_xy) = int <u_x, O u_y> exp(...) by linearity. QED

**Reading.** (b) is the exact place where the integration of the background enters. Under the Wilson law a pair of neighbouring slices has the density prop. to the layer partition function, so the denominator of each quenched expectation is cancelled once, exactly. This is the planted (Nishimori-type) structure that row 936 names in (M5) for a cut. After the cancellation the object is an integral of norms of unnormalised layer integrals. By (c) it is the partition function of the model in which each layer carries the two time-like links at x and y joined by a rotation O_t, and O_t is chosen best for each pair of slices in place of the true transports.

**(DIA-abs), the named input (OPEN).** There are C and m > 0 such that for all even T', all n >= n_0 and all x, y: P_xy <= (C exp(-m d(x, y)))^T'.

**Corollary A1 (PROVED given Theorem A).** (DIA-abs) at beta gives |E W| <= (C exp(-m d(x, y)))^T for every rectangle: an area law with string tension at least m - (log C)/d.

**Corollary A2 (PROVED given Theorem A; a ceiling on m).** P_xy^(1/T') >= |E W|^(1/T) for every 0 < T < T'. So (DIA-abs) is false at every coupling, for every group and in every dimension, where the Wilson loops gamma x [0, T] have a perimeter-law lower bound exp(-mu (2 d + 2 T)); and where an area law holds, m is at most the string tension.

**Sanity check in two dimensions (PROVED).** For a two-dimensional lattice the layer is an open chain or a cycle. On an open chain the change of variables phi_k = (R_(k-1) ... R_0)^(-1) u_k removes R, so G_xy = (rho^d / 4) R_gamma with rho = E_vMF(beta)[u_0], and g_xy = rho^d for every pair of slices. With free boundary conditions the bound prod_t g = rho^(dT) is then the exact two-dimensional area law (on a torus the cycle adds the wrap terms of Lemma NCYC). So neither Lemma R nor Theorem A loses anything when the layers are trees.

**What (DIA-abs) is and is not (ARGUED).**
- It is implied by the background-uniform slab bound of rows 825 and 834 (their N_k), which is false above 4 G_3. It needs no bound for a single pair of slices: the flat pair has g near 1 and enters (b) with the weight of a flat pair.
- It is a statement about a pressure (a large-deviation rate per layer), not about a typical pair of slices. A bound g <= eps with probability near one for one layer does not give it: the product over T' layers can be carried by pairs of slices that are flat near gamma in every layer. The cost of such slices is exponential in d(x, y) per layer, which is the same order as the claim. So constants decide, and the rare regions of Remark G of row 1967 enter through their free energy.
- It is not equivalent to the seed, as far as I can show: it gives an area law, and an area law does not give (EC) or (M-1r). It is stronger than the area law at the same coupling (Corollary A2 gives one direction; I know no converse, because P_xy drops the phases of the N_xy). So (DIA-abs) is the form of the non-linear half that row 859's bootstrap consumes. It is not the form that row 1967's entry (EC) consumes. I found no reduction of (EC) to a layer statement, and I do not claim one.
- Repo search: `grep -n -i "nuclear norm\|prod_k N_k\|chessboard for typical" library/gap-*.md` and the files of rows 825, 834, 845, 936 show the quenched product (Lemma R), the uniform target N_k, and the dynamic annealed conversion (Theorem AG). I found no line with the cancellation (b) or with the pressure form. `library/open-core.md` has no match for (DIA), "diamagnetic" or the layer.

## 3. The non-linear cycle (Lemma NCYC) and what it says about (DIA-q)

Written 2026-12-01T03:51Z (date -u). Hand proofs, checked by no one. This is the non-linear counterpart of Lemma CYC of row 1967. Repo search: `grep -n -i "twisted chain\|cycle with holonomy\|chi_j(h)\|character expansion" library/gap-*.md` gave character expansions of plaquette weights (many rows) and no two-point function of the O(4) layer on a cycle with an SO(4) holonomy.

### 3.1 Setting

Cycle Z_N, N >= 3, energy F_R(u) = sum_{k in Z_N} <u_k, R_k u_(k+1)>, R_k in SO(4), holonomy h = R_0 R_1 ... R_(N-1) (in the fibre at 0). With phi_k = R_0 ... R_(k-1) u_k,

  F_R = sum_{k=0}^{N-2} <phi_k, phi_(k+1)> + <phi_(N-1), h phi_0>,

and for the arc gamma = (0, 1, ..., d), 0 < d < N: <u_0, R_gamma u_d> = <phi_0, phi_d>, and E[u_0 (x) u_d] = E[phi_0 (x) phi_d] (1 (x) R_gamma), so g_0d is the nuclear norm of E[phi_0 (x) phi_d]. Let theta_1, theta_2 be the eigen-angles of h on its planes P_1, P_2 (for h = L_a R_b^(-1) they are alpha - gamma and alpha + gamma, Lemma ROT of row 1967), and D_i in [0, pi] the distance of theta_i to 2 pi Z. Then D of row 1967 is min(D_1, D_2).

### 3.2 Lemma NCYC (PROVED)

(i) *Exact form at every beta.* Let k_beta(u, v) = exp(beta <u, v>) = sum_j lambda_j(beta) Pi_j(u, v) be the expansion in the projections Pi_j on the spherical harmonics of degree j on S^3 (lambda_j > 0), chi_j(h) the trace of v -> h v on degree j, and M_a the multiplication by the coordinate u^a. Then

  Z_N(h) = sum_j lambda_j^N chi_j(h),
  Z_N(h) E[phi_0^a phi_d^b] = sum_{|j - j'| = 1} lambda_j'^d lambda_j^(N-d) C_jj'(h)_ab,   C_jj'(h)_ab = Tr(Pi_j M_a Pi_j' M_b Pi_j U_h),

with (U_h f)(v) = f(h^(-1) v). The two leading terms are C_01 = 1/4 (the unit matrix over 4; it does not depend on h) and C_10(h) = h^T/4. Every term that depends on h carries lambda_j^(N-d) with j >= 1 on the long arc.

(ii) *Zero temperature.* Let D_1 < D_2. Then max F_R = N cos(D_1/N). The maximisers are exactly phi_k = exp((k D_1/N) J) phi_0 with phi_0 on the unit circle of P_1, where J is the generator of the rotation of P_1 with h = exp(D_1 J) on P_1. As beta -> infinity, for every 0 < d < N,

  E[<u_0, R_gamma u_d>] -> cos(d D_1/N),    E[phi_0 (x) phi_d] -> (1/2) exp(-(d D_1/N) J) on P_1 (zero on P_2),    g_0d -> 1.

*Proof.* (i) Integrate the product of the kernels around the cycle. The last bond gives k(phi_(N-1), h phi_0), and int k(w, h v) f(v) dv = (K U_h f)(w). So Z_N = Tr(K^N U_h) and the two-point integral is Tr(M_a K^d M_b K^(N-d) U_h). U_h commutes with K and with each Pi_j, and M_a maps degree j to degrees j - 1 and j + 1. This gives the sums. For C_01: Pi_0 M_a Pi_1 M_b Pi_0 is the constant function times int u^a u^b = delta_ab/4. For C_10: on degree 1 the operator is f -> <u^b, U_h f> u^a, with trace int u^b (h^(-1) u)^a = (h^(-1))_ab/4 = h_ba/4. A term with j = 0 has j' = 1, so it is the first one.

(ii) Put psi_k in [0, pi] for the angle between phi_k and phi_(k+1) (k < N - 1) and psi_(N-1) for the angle between phi_(N-1) and h phi_0. Then F_R = sum cos psi_k. The angle is a metric on S^3, so sum psi_k is at least the angle between phi_0 and h phi_0. For a unit v = v_1 + v_2 in P_1 + P_2, <v, h v> = |v_1|^2 cos theta_1 + |v_2|^2 cos theta_2 <= cos D_1, with equality exactly for v in P_1 (because cos D_1 > cos D_2). So sum psi_k >= D_1, and D_1 < pi because D_1 < D_2 <= pi. Claim: sum cos psi_k <= N cos(D_1/N), with equality exactly when every psi_k = D_1/N. Since cos decreases on [0, pi], lowering the angles until their sum is D_1 does not lower the sum of cosines, and raises it if anything was lowered. On the compact set {psi_k >= 0, sum = D_1} a maximum exists; for two indices, cos psi_i + cos psi_j = 2 cos((psi_i + psi_j)/2) cos((psi_i - psi_j)/2), and (psi_i + psi_j)/2 <= D_1/2 < pi/2, so the first factor is positive and the pair is equal at the maximum. In the case of equality the angle between phi_0 and h phi_0 is D_1, so phi_0 is in P_1, and the points phi_0, ..., phi_(N-1), h phi_0 are equally spaced on a minimal geodesic from phi_0 to h phi_0. For D_1 > 0 that geodesic is unique (D_1 < pi) and is the arc of the circle of P_1; for D_1 = 0 all points are equal. This gives the maximisers. They form one orbit of the circle group S of the rotations of P_1 (acting on every phi_k), which commutes with h and so preserves F_R and the product measure. For a neighbourhood V of the orbit, F_R <= max - delta off V, and the law gives V^c a mass of at most exp(-beta delta/2) / sigma^N{F_R > max - delta/2}, which tends to 0. Every weak limit is an S-invariant probability measure on one S-orbit, so it is the uniform measure on it. With phi_0 = g e, phi_d = g exp((d D_1/N) J) e, g uniform in S and e a unit vector of P_1, the mean of phi_0 (x) phi_d is the average over g of g e e^T exp(-(d D_1/N) J) g^T, which is the projection of e e^T exp(-(d D_1/N) J) on the commutant of S in P_1: (1/2) exp(-(d D_1/N) J). Its singular values are 1/2 and 1/2, and its trace is cos(d D_1/N). QED

**Comparison with the linear model (PROVED).** On the same cycle the linear operator Delta_R has least eigenvalue 2 - 2 cos(D_1/N) (Lemma CYC). For D_1 > 0 its Green function on the P_1 sector, f = Delta_R^(-1) delta_0, is f(d)/f(0) = ((N - d) + d e^(i D_1))/N for 0 <= d <= N (complex notation on P_1). (Check: f is affine in d on [0, N], f(N) = e^(i D_1) f(0), and the equation at 0 fixes the slope.) Its modulus is below 1 for 0 < d < N; at d = N/2 it is cos(D_1/2).

### 3.3 Proposition ROT-ND (rotation, not damping). PROVED.

(a) For every N >= 3, every holonomy with D_1 < D_2 and every 0 < d < N: sup_beta g_0d = 1. So there is no bound g_0d <= Phi(h, N, d) with Phi < 1 that holds at every beta, although the linear Green function of the same cycle has modulus cos(D_1/2) < 1 at d = N/2. The mismatch turns the pair (u_0, R_gamma u_d) by the angle d D_1/N; it does not shorten it.

(b) For a finite connected graph and a connection R whose energy F_R has, up to the global sign, one maximiser u^0: g_xy -> ||u^0_x (x) u^0_y||_1 = 1 as beta -> infinity, for every pair x, y. (Same proof: concentration on {u^0, -u^0}, and the law is even.)

(c) At a fixed beta, by (i), the holonomy of a cycle enters its two-point function only through terms with lambda_j^(N-d), j >= 1: the interference of the short arc with the long arc. At fixed d, as N -> infinity, E[phi_0 (x) phi_d] = (rho^d/4)(1 + o(1)) times the unit matrix, uniformly in the holonomy: |chi_j| and the entries of C_jj' are at most (j + 1)^2, rho_j = lambda_j/lambda_0 < 1 for j >= 1 (k_beta is positive), and sum_j (j + 1)^2 rho_j^2 is finite (k_beta is square integrable), so sum_{j>=1} (j + 1)^2 rho_j^(N-d) -> 0. So on one long cycle the decay rate of the non-linear model is that of the open chain, at every mismatch.

**Consequences for (DIA-q) (ARGUED from (a) to (c)).**
1. A quenched bound for the nuclear norm (the quantity that Lemma R consumes) with a mass that is a function of the mismatch field alone is false. Any mass in a non-linear (DIA-q) must fall as the stiffness of the block at that scale rises. In the linear model the mass D/l of Lemma FLOOR-C has no such factor.
2. Where a block is stiff, the mismatch acts on the phase of G_xy, not on its norm. The phase is lost in g_xy, in Lemma R and in Theorem A. A gain from the phases must come from the average of the product of the matrices G_xy(A_t, A_(t+1)) over the slices, that is, from the true transfer operator in the sector with two static charges, not from its entrywise norm. Neither row 859 nor row 1967 states (DIA) for that object.
3. Where a block is not stiff (N - d above the correlation length), a single cycle gives no mass at all, only interference. A mass from frustration must then come from many cycles, and the path form of that statement is the sum that row 1985 has bounded from below (radius 1/5).

## 4. The best frustrated layer on file, and the ceiling of every linear criterion

Written 2026-12-01T03:53Z (date -u). Hand proofs, checked by no one. The exact identities of Proposition FF were also run in integers on the tori of side 4 and 6 (`ym4d-dia/ff_check.py`, part 1, output in `ym4d-dia/ff_check.out`: all pass). The run is a guard against a sign error. It is not a proof step.

### 4.1 Proposition FF (the fully frustrated layer). PROVED.

Let n be even, A = 1 on every bond, and B_(x,1) = 1, B_(x,2) = (-1)^(x_1), B_(x,3) = (-1)^(x_1 + x_2) (values in the centre of SU(2)). Then:

(a) R_xy = B_xy, every spatial plaquette of the layer has holonomy -1, and D_P = pi at every P.
(b) sigma(R) = ||A_R|| = 2 sqrt 3 exactly, on every even torus.
(c) By Theorem LAYER and Corollary DECAY of row 1967 (CITED; checked by row 1983), this layer has a Langevin gap of at least 3 - 2 sqrt 3 beta and exponential decay of its covariances for beta < sqrt 3 / 2 (0.866...).

*Proof.* (a) The plaquette (1,2) at x has the product (-1)^(x_1 + 1) (-1)^(x_1) = -1; (1,3): (-1)^(x_1 + 1 + x_2) (-1)^(x_1 + x_2) = -1; (2,3): (-1)^(x_1) (-1)^(x_1 + x_2 + 1) (-1)^(x_1) (-1)^(x_1 + x_2) = -1. The field is periodic because n is even. The class angle of -1 is pi and that of 1 is 0. (b) Put (T_i psi)(x) = B_(x,i) psi(x + e_i). T_i is unitary and T_i T_j = -T_j T_i for i != j, by (a). Multiply this relation by T_i^* on both sides: T_j T_i^* = -T_i^* T_j. So X_i = T_i + T_i^* obey X_i X_j = -X_j X_i, and A_R = X_1 + X_2 + X_3 gives A_R^2 = sum X_i^2 = sum (2 + T_i^2 + T_i^(*2)) <= 12. And T_i^2 is the shift by 2 e_i (the signs B_(x,i) B_(x+e_i,i) are 1 for the three directions), so a constant field psi has A_R^2 psi = 12 psi. So ||A_R||^2 = 12. The torus is bipartite, so the top of the spectrum equals the norm (Proposition LIMIT of row 1967). (c) is the cited theorem with sigma = 2 sqrt 3. QED

**Reading.** The plaquette floor of row 1967 gives this layer only 6 - min V_R = 3 sqrt 2 (range 0.7071). The exact edge is lower, because the anticommutation removes all turning two-step paths. The range 0.866 is above the flat Dobrushin range 2/3, the star bound 0.7385 of row 834 and the floor range 0.7071. It is below the flat order threshold 4 G_3 (CITED, about 1.0109) and below 1. So this is a proved case in which frustration extends the decay range of the non-linear layer. It does not show decay at a coupling where the flat layer is ordered. I know no background for which that is proved at any beta >= 1 (see 4.2).

### 4.2 Proposition LIN (ceiling of every criterion that reads the edge). PROVED given the inequality of check 1983.

Call an *edge criterion with constant c* any statement of the form "if beta sigma(R) < c, then the layer in the connection R has exponential decay of its two-point function, with constants that depend on beta sigma(R) and c only". Check 1983 proves sigma(R) >= 3 (1 - 5^(-j)) for every orthogonal connection on a cubic torus of side 2^j b, b >= 3 (CITED: `gap-direction-fable-check-astra62.md` L50-L64). So an edge criterion with constant c certifies no connection on such a torus at beta >= c / (3 (1 - 5^(-j))).

- c = 2 is the criterion of Bauerschmidt and Bodineau as cited in row 936 (for a symmetric spectrum). c = 3 is Theorem LAYER.
- c = 4 is the constant of the one-site heuristic (the covariance of the one-site law at zero field is 1/4). No theorem with c = 4 is on file, and I have none. It would certify the fully frustrated layer up to 2/sqrt 3 (1.1547), and nothing at beta >= 4/3 on large tori.
- Every *valid* edge criterion has c <= 24 G_3 (about 6.07), given the Frohlich-Simon-Spencer bound as used in row 834, 6.4 (CITED): the flat layer has sigma = 6 and no torus-uniform decay above 4 G_3. So no valid edge criterion certifies any connection on large tori at beta >= 8 G_3 (about 2.02).
- With c = 3: the best certified background lies between Proposition FF (beta < 0.866) and the ceiling (beta < 1). The value of inf over R of sigma(R), between 3 and 2 sqrt 3, is open. For connections with X_i X_j = -X_j X_i and constant fibre rotations the squares commute, so the two-step connection is flat and sigma is 2 sqrt 3 again (ARGUED).

**Consequence.** With the constants on file (c <= 3), no background is certified at any beta >= 1; with any valid constant, none at beta >= 8 G_3. The upper part of the band (bare beta up to about 2.2, row 1867) is out of reach of every criterion that reads the edge, for every background, flat or not. This is a statement about the tools. The obstruction of check 1983 is not caused by rare flat regions; it holds for the best exterior. So the non-linear half of (DIA) must use that the response of a spin to its local field saturates: the one-site law at field F has tangential covariance r(|F|)/|F| and not 1/4. I found no way to use this pointwise (Section 7, attempt 2). The decimals of G_3 are guides; no step here rests on them.

## 5. One layer: the overlap form (OD-L), and why one layer is not enough

Written 2026-12-01T03:53Z (date -u).

**Lemma OV (PROVED; the layer form of the quantity in (OD) of row 936).** For every pair of slices, ||G_xy(A, B)||_HS^2 = E_R (x) E_R [<u_x, u'_x> <u_y, u'_y>], with u, u' two independent copies of the layer in the same background. And g_xy <= 2 ||G_xy||_HS.

*Proof.* tr(G^T G) = sum_ab E[u_x^a u_y^b] E[u'_x^a u'_y^b]. The nuclear norm of a 4 x 4 matrix is at most 2 times its Hilbert-Schmidt norm. QED

So (DIA-typ) for one layer follows from the decay of the annealed overlap correlation, **(OD-L)**: E_Wilson[ E_R (x) E_R <u_x, u'_x> <u_y, u'_y> ] <= C exp(-2 m d(x, y)), by Chebyshev. (OD-L) is the layer form of (OD) of row 936 (CITED: `gap-cuttyp-max.md` L369-L370, L428; OPEN there, for a cut). It is a correlation of the field o_x = u_x^(-1) u'_x, which transforms in the adjoint of the gauge group of the upper slice.

**(OD-L) does not feed Theorem A (ARGUED).** Theorem A reads P_xy, the mean of a product over all layers. The Holder step reduces a product over T layers to P_xy and to nothing smaller. A bound on one layer under the Wilson law gives E[g] and E[g^2] for one layer; the product over the layers of a period can be carried by an event of small probability in each layer. To use a second moment for all layers at once one would bound int prod_t ||N_t||_1 by Cauchy-Schwarz over the slices; this replaces the Wilson partition function by the geometric mean of a doubled-layer partition function and a product of three-dimensional ones, and the quotient of these grows exponentially in the volume (attempt 5 of Section 7). So (OD-L) is a necessary guide for (DIA-typ), and it is not an input of the consumer.

## 6. Attack on (DIA-abs)

Written 2026-12-01T03:53Z (date -u). Hand proofs, checked by no one.

### 6.1 Proposition SCH (a Schur test with the vacuum; the half-annealed form). PROVED given Jentzsch's theorem.

Fix the spatial torus. K is continuous and strictly positive on a compact space, so T has a simple largest eigenvalue lambda_0 = ||T|| with a continuous, strictly positive eigenfunction Omega (CITED: Jentzsch's theorem; not rebuilt). The stationary chain of slices has the transition law p(A, dB) = K(A, B) Omega(B) dB / (lambda_0 Omega(A)). Put

  q_xy(A) = int g_xy(A, B) p(A, dB),

the conditional mean of g_xy given the lower slice, in the state with infinite time period. Then ||T_g|| <= lambda_0 sup_A q_xy(A), and in the limit T' -> infinity, |E W| <= (sup_A q_xy(A))^T for the rectangle gamma x [0, T].

*Proof.* (T_g Omega)(A) = lambda_0 Omega(A) q_xy(A) <= lambda_0 (sup q) Omega(A). For f in L^2, with K g >= 0 and 2ab <= a^2 + b^2 applied to a = |f(A)|/Omega(A), b = |f(B)|/Omega(B): |<f, T_g f>| <= int (T_g Omega)(A) Omega(A) (f(A)/Omega(A))^2 dA <= lambda_0 (sup q) ||f||^2. In the limit T' -> infinity, Tr(T_g^T T^(T'-T))/Tr T^T' -> <Omega, T_g^T Omega>/(lambda_0^T ||Omega||^2) <= (||T_g||/lambda_0)^T, and Theorem A (a) gives the rest. QED

**(DIA-H), a second named input (OPEN): sup_A q_xy(A) <= C exp(-m d(x, y)), uniformly in the spatial torus.** It implies the area law in the states with infinite time period. It is the exact sense in which one slice may be taken in the worst case and the other must be integrated: (DIA-H) at A = 1 asks for the mean of g_xy(1, B) over the upper slice B drawn from p(1, .), and for B = 1 the layer is the flat O(4) model. So a proof of (DIA-H) passes test (k1) exactly at the step that integrates B. I have no estimate of p(1, .) beyond the one-link density bounds exp(-12 beta) and exp(12 beta) used in row 1985.

### 6.2 Proposition GB (good and bad pairs). PROVED given the trace inequality of Theorem A.

Let Bad be a measurable symmetric set of pairs of slices, eps = sup of g_xy off Bad, and b = P(every layer of the period is in Bad)^(1/T'). Then P_xy^(1/T') <= eps + b. Conversely, for Bad = {g_xy >= eps}: b <= P_xy^(1/T') / eps.

*Proof.* g <= eps + 1_Bad. Expand the product over the layers. For a set S of layers, E[prod_{t in S} 1_Bad] = Tr(prod X_t)/Tr T^T' with X_t = T_Bad (kernel K 1_Bad, self-adjoint) on S and T off S, and the trace inequality gives at most b^|S|. Sum: (eps + b)^T'. The converse is Markov's inequality for prod_t g >= eps^T'. QED

So, up to a factor 2 in C and in m, (DIA-abs) is equivalent to the large-deviation statement

  **(LD)**: P( g_xy(A_t, A_(t+1)) >= exp(-m d) in every layer of the period )^(1/T') <= C exp(-m d).

This splits the non-linear half into two parts.
- **(STRUCT), the quenched part:** a description of the pairs of slices with g_xy >= eps. By Proposition ROT-ND it is not {mismatch small}: it contains every pair for which the layer between x and y is stiff, whatever the mismatch. By (k1) and the Frohlich-Simon-Spencer bound (CITED through row 834) it contains the flat pairs above 4 G_3. By Proposition FF it does not contain the fully frustrated pair below 0.866.
- **(PRESS), the annealed part:** the free-energy cost per layer of that set. For a set defined by finitely many links per unit length near gamma lying in a small ball U, the density bound of row 1985 (marginal density of h links at most exp(12 beta h)) gives b <= (exp(12 beta) |U|)^(links per slice), with no further work. So (PRESS) is not the hard part for sets of small entropy.

**Where it stops.** (STRUCT) at any beta >= 1. I have no proof that g_xy(A, B) is small for any single pair of slices at any beta >= 1 (Section 4), and no description of the stiff pairs at a fixed beta. Every estimate I can write for g_xy at beta >= 1 is either a linear criterion (dead by Proposition LIN) or a path sum (in the class of row 1985 once the absolute value is taken term by term).

### 6.3 Where the argument stands against the obstruction of row 1985

Row 1985 proves that an annealed sum of signed non-backtracking paths with a deterministic weight of at least c z^|omega|, z > 1/5, diverges, and that whole-slice product comparisons pay information linear in the number of plaquettes. Theorem A is neither: it is an identity and a trace inequality for the transfer operators, and (DIA-abs) is a bound on a pressure. No per-bond weight occurs in the statement. But a *proof* of (STRUCT) that expands N_xy over paths and takes norms term by term is inside the class of row 1985 as soon as beta/4 > 1/5. The cancellation of Theorem A (b) changes one thing for such a proof: N_xy has an exact expansion with no partition function in a denominator, so no cluster expansion of 1/Z is needed, and the only loss is the norm. It does not remove the loss. The escape named in row 1985's last paragraph (a weight that falls with repeated visits) is, in the terms of this note, the saturation r(|F|)/|F| of Section 4.2; it is not built here.

### 6.4 The scale step

Theorem A has a scale structure in the time direction for free: P_xy^(1/T') is the T'-th root of a trace, and the bound for T layers is its T-th power. In the direction of gamma I found none. For a ferromagnet the step from scale l to 2l is the Simon-Lieb inequality (row 834, 6.2, GUIDE there), which needs Griffiths inequalities in a common frame. For a frustrated background the only general substitute on file is a Dobrushin-Shlosman condition with the worst spin boundary condition on a block, and then with rare bad blocks (Remark G of row 1967; rows 845, 1858). No block estimate for g_xy in a frustrated background exists on file above the one-site range, and Proposition LIN shows that it cannot be a linear one above beta = 1.

## 7. Attempts that gave nothing

Written 2026-12-01T03:54Z (date -u). Each line is ARGUED; none is a proof. They are listed so that they are not repeated.

1. *The dual (Hubbard-Stratonovich) form.* With C = beta (A_R + s) > 0 the layer is a mixture over a field phi with potential (1/2) <phi, C^(-1) phi> - sum_x psi(phi_x), psi the log-moment function of the sphere, Hess psi <= 1/4. If C < 4 the potential is convex and Brascamp-Lieb gives the operator bound E[u (x) u] <= (4 - C)^(-1). The shift needs s >= -inf spec A_R = sigma(R), so the range is beta sigma(R) < 2. This is the criterion cited in row 936. It gains nothing over Theorem LAYER.
2. *A field-dependent one-site constant in the Bochner argument.* The one-site gap at field F is above 3 for F != 0 and grows like |F| for large F. In the proof of Theorem LAYER this replaces 3 by lambda(|F_x|) under the integral. A bound then needs the fields beta (A_R u)_x to be large at every site for every configuration, and they can vanish. An averaged form is not a Bochner argument and I did not find one.
3. *Blocks in the Bochner argument.* For a partition into blocks, int (L f)^2 >= sum over blocks of (block gap) int |grad_block f|^2 - beta int <grad f, A_inter grad f>, with A_inter the bonds between blocks. A block gap is at most 3 and the norm of A_inter is at least 1. So this is weaker than Theorem LAYER at every beta.
4. *Localisation by the Markov property.* G_xy is the mean over the spins outside a set Lambda of the two-point function in Lambda. A supremum over the outer spins is useless: the outer spins polarise u_x and u_y, and the supremum of the untruncated function is near 1. Only an influence (Dobrushin) form localises, and its coefficients are scalars that lose the rotations (row 834, Proposition B (i)).
5. *A second moment over the slices.* See Section 5: Cauchy-Schwarz over the slices loses a factor exponential in the volume.
6. *Reflection positivity of a quenched layer.* A fixed background is reflection symmetric through every plane between sites only if every plaquette holonomy is trivial, because every plaquette is cut by such a plane and the crossing term must have the form F theta(F). So the infrared bound is available for the flat layer only. (Consistent: Gaussian domination in a background with Delta_R >= m^2 > 0 would give 1 = E|u_x|^2 <= (1/beta) times the fibre trace of the diagonal block of Delta_R^(-1) at every beta, which is false for large beta.)
7. *A counterexample background at a fixed beta.* A regular array of centre vortices, or the fully frustrated layer at large beta, should have an ordered texture, so g_xy near M^2 at every distance with every loop at every larger scale carrying mismatch pi or 0 (GUESSED). A proof needs long-range order of a frustrated O(4) model, and no tool for that is on file (attempt 6 removes the infrared bound). So the counterexample to (DIA-q) at a fixed beta is not proved; Proposition ROT-ND proves it only in the limit beta -> infinity on a finite graph.

## 8. The kill tests and the twin test

Written 2026-12-01T03:54Z (date -u). No proof of the non-linear half is given, so the tests are applied to what is proved and to the two named inputs.

| Item | Twin (U(1), other dimensions) | (k1) flat exterior | (k6) rare flat regions |
|---|---|---|---|
| Theorem A, Lemma SYM, Propositions SCH and GB | hold in the same form for every compact group with a reflection-positive plaquette weight and in every dimension; not gate instances | no supremum over slices in A and GB; SCH takes it over one slice only | enter through the pressure P_xy |
| Lemma NCYC, Proposition ROT-ND | hold for circle spins on a cycle with flux D (same proof with one plane) | not used | not used |
| Proposition FF | holds for the U(1) layer with flux pi (same T_i; the one-site constant of the circle replaces 3); in a slice of dimension k, sigma = 2 sqrt k against 2k | a named background, not a supremum | a statement for one periodic background |
| Proposition LIN | group-blind | holds for the best exterior | not the cause |
| (DIA-abs), (DIA-H) (OPEN) | must fail for weak four-dimensional U(1) and wherever a perimeter law holds (Corollary A2); so a proof must read the group and the dimension inside (STRUCT) or (PRESS) | (DIA-H) passes at the step that integrates the upper slice | are the content of (PRESS) |

(k2) (TWIN weights): Theorem A holds for every reflection-positive weight, so it cannot separate Wilson from a twin; (DIA-abs) for a twin weight is a separate open statement. (k3): the perimeter law for weak U(1) is recalled (Guth; Frohlich and Spencer; on file as a citation in `library/prior/gap-lit-u1.md`, not read for this note). It is used only to say where (DIA-abs) must fail. (k4), (k5): nothing here reads the dimension or uses a spin twin. By the card's twin test no proved item of this note is a gate instance.

## Summary

**Verdict: the non-linear half of (DIA) is NOT proved and NOT refuted.** The note sharpens the statement, proves what the consumer reads, and proves three limits on any proof.

| Item | Statement | Label |
|---|---|---|
| Theorem A | For the rectangle gamma x [0, T]: abs(E W) <= P_xy^(T/T'), P_xy the Wilson mean of the product over all layers of the nuclear norms g_xy; and P_xy = (1/Z) int prod exp(beta S_3) prod_t of the nuclear norm of the unnormalised layer integral N_xy. The layer partition functions cancel exactly | PROVED (trace Holder inequality CITED; Lemma R of row 825 CITED) |
| (DIA-abs) | P_xy <= (C exp(-m d))^T'. Gives an area law (Corollary A1). False wherever a perimeter law holds (Corollary A2). Equivalent to the large-deviation form (LD) (Proposition GB) | OPEN; named input |
| Proposition SCH, (DIA-H) | With the vacuum chain: abs(E W) <= (sup_A q_xy(A))^T, q_xy(A) the conditional mean of g_xy given the lower slice. One slice worst case, one slice integrated | PROVED given Jentzsch (CITED); (DIA-H) OPEN |
| Lemma NCYC | O(4) spins on a cycle with SO(4) holonomy: exact trace formula; at beta = infinity the maximum is N cos(D_1/N), the two-point matrix is half the rotation by d D_1/N on a plane, and g -> 1 | PROVED |
| Proposition ROT-ND | No bound on g by a function of the mismatch alone holds at all beta; the mismatch rotates, it does not damp; on a long cycle the decay rate does not depend on the holonomy | PROVED |
| Proposition FF | Fully frustrated layer (A = 1, B a centre field with every plaquette -1): sigma = 2 sqrt 3 exactly; gap and decay for beta < 0.866 by Theorem LAYER of row 1967 | PROVED given Theorem LAYER (CITED, checked by row 1983) |
| Proposition LIN | An edge criterion with constant c certifies no connection on large tori at beta >= c/3; valid criteria have c <= 24 G_3, so none at beta >= 8 G_3 | PROVED given check 1983's inequality and, for the second part, the Frohlich-Simon-Spencer bound (both CITED) |
| Lemma OV, (OD-L) | Hilbert-Schmidt norm of G_xy as a two-copy overlap correlation; (OD-L) gives (DIA-typ) for one layer and does not feed Theorem A | PROVED; (OD-L) OPEN, the layer form of (OD) of row 936 |
| Counterexample background at a fixed beta | An ordered texture in a regularly frustrated layer | GUESSED; no proof (attempts 6, 7) |

**What this says about the line of row 1967 (ARGUED).**
1. The literal (DIA) of row 859, a quenched bound with a mass from the mismatch at the scale abs(x - y), is not the right statement: in a stiff block the mismatch acts on the phase of G_xy and not on its norm, and the consumer (Lemma R, Theorem A) reads the norm.
2. The statement that the area-law consumer reads is a pressure, (DIA-abs). Its quenched part (STRUCT) is open at every beta >= 1 for every single background. That is the smallest open unit: **one pair of slices and one beta >= 1 with a proved exponential bound on g_xy**. Proposition LIN shows that it cannot come from a criterion that reads the linear operator with the constants on file.
3. The line reaches an area law, not (EC) or (M-1r). I found no reduction of the time covariance of spatial observables to a layer statement; check 1983 (L117) names the same gap.
4. A gain from the phases needs the transfer operator with two static charges itself, not its entrywise norm. No statement of that kind is on file in this line.

**Not done.** No proof of (DIA-abs), (DIA-H), (STRUCT) or (OD-L). No Lean was written: the note has no finite computational proof step. One script ran (`ym4d-dia/ff_check.py`, under the numeric lock, holder gap-dia-fable-1984, acquired 03:52Z and released, memory free 66 percent): exact integer checks of the identities of Proposition FF on tori of side 4 and 6 (all pass), and a float guide that compares a random-restart maximum of the cycle energy with N cos(D_1/N) for N = 3, 5, 8 (agreement to ten digits). Neither is a proof step. The Schatten Holder inequality, Jentzsch's theorem and the Frohlich-Simon-Spencer bound are cited and not rebuilt. Rows 845, 936, 1858, 1949 were read at their statement lines only; row 1949 (Theorem GD) was not used. I did not read `library/gap-m1r2-astra62.md` (row 1990) beyond its RESULT line. The Sussman-Alpoge repository was not opened in this run: nothing here uses a statement of the account beyond the transfer operator form already on file.

**Credits.** Sussman and Alpoge (with Claude and Codex) for the account, the transfer operator and the consumer; Balaban for the method of the account. Row 825 (Claude Opus) for the layer law and Lemma R; row 834 (Claude Opus) for the nuclear-norm target and the open diamagnetic comparison; row 859 (Claude Fable, Claude Opus) for (DIA); row 936 (Claude Fable) for the cut law, the planted structure and (OD); row 1967 (Claude Fable) for the SO(4) form, Lemmas ROT, CYC, FLOOR-C and Theorem LAYER; check 1983 (gpt-6.2-astra) for the bound sigma >= 3 (1 - 5^(-j)); row 1985 (gpt-6.2-astra) for the path obstruction and the density bounds; row 1986 (gpt-6-luna) for the literature. Frohlich, Simon and Spencer for the infrared bound; Bauerschmidt and Bodineau for the criterion with constant 2; Brascamp and Lieb; Jentzsch; Simon for the trace inequality.

RESULT: NOT SOLVED: the non-linear half of (DIA) is neither proved nor refuted, and no band endpoint moved. PROVED by hand (unchecked): Theorem A (the area-law consumer reads the pressure P_xy = Wilson mean of the product over all layers of the nuclear norms of the layer two-point matrices; the layer partition functions cancel exactly, so P_xy is an integral of norms of unnormalised layer integrals) with Propositions SCH (vacuum Schur test: one slice worst case, one integrated) and GB (equivalence with a large-deviation form); Lemma NCYC and Proposition ROT-ND (on a cycle the mismatch rotates the non-linear two-point matrix and does not damp it: nuclear norm -> 1 as beta -> infinity at every holonomy, so no quenched bound by the mismatch alone exists); Proposition FF (fully frustrated layer: edge exactly 2 sqrt 3, decay for beta < 0.866 via Theorem LAYER); Proposition LIN (no criterion that reads the linear edge certifies any background at beta >= 1 with the constants on file, nor at beta >= 8 G_3 with any valid constant). All proved items are group-blind and dimension-blind (not gate instances). OPEN: (DIA-abs) and (DIA-H) (named inputs; they give an area law, not (EC)); their quenched core (STRUCT), whose smallest unit is one pair of slices and one beta >= 1 with a proved exponential bound on the layer two-point norm; (OD-L); a counterexample background at fixed beta (GUESSED only); (M-1r), (W), (PUR-io), (CUB-SEED), (EC) unchanged.
