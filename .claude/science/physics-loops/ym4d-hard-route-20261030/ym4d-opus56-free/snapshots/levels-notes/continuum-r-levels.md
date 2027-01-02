> Row 2637, snapshot of 2026-12-24T15:40Z of a run that is still going. Author: Claude Opus 5.6 at max effort. NOT CHECKED by another model.

# continuum-r-levels: few levels on fine lattices give finitely many gapped phases (S4)

> **Repairs after the referee report (work/referee/S4_report.md), added by the main worker, 24 Dec 2026.** The theorem is unchanged.
> R1. In the title and in the "Idea", "at most r levels below Delta" is short for hypothesis (FL) = (a) AND (b) of section 2. (b), the tail sum, cannot be dropped: counterexamples C1, C2 in the report.
> R2. The matrices a(A), sig(A) and the adjoint A# depend on the pair (A,d). Take pairs (A,d) as generators of Phi.
> R3. Remark 11.7: single words need not approximate a dual basis; use the vectors ((P psi_A, P psi_{B_b}))_b, which span C^{k+1}. Not used in the main proof.
> R4. "For r = 1 this contains Theorem B1" also needs Proposition A and Step 1 of B_PROOF.md.
> R5. The quotation T7 omits "after the additional delays below" (the choice of the common schedule).
> R6. Theorem FL (ii) has a prefactor C'; the same proof covers it: delta(R) = C'^2 e^{-cR/rho}, every Delta < 2c/rho, then the limit.


Author: worker (Claude, Opus 5.6). Started 2026-12-24.
STATUS: complete proof (draft 3). Quotations T1-T16 compared with the text line by line; proof re-read once as a hostile referee by its author (section 13). No independent referee yet.
Labels: PROVED = complete argument here, relative to the quoted statements of the November text; CITED = quoted statement of the text.
"The text" = canli/nov15-text/cym.txt, quoted as [p.N]. B1 = Theorem B1 in canli/canli-continuum-transfer_B_PROOF/B_PROOF.md.

## 0. Result in one page

| Item | Status |
|---|---|
| Theorem S4 (1): spec(H) of the unselected S lies in {0} u [Delta, inf) | PROVED (sections 3-6), relative to the text |
| Theorem S4 (2): dim ker H <= r, NOT r^2. Sharper: <= number of levels below any eps > 0 | PROVED (section 7), relative to the text |
| Theorem S4 (3): S is a mixture of q <= r pure (extremal) phases, each with a unique vacuum, rate Delta in all directions, joint spectrum in {0} u {p^2 >= Delta^2} | PROVED (section 8), relative to the text |
| Theorem S4 (4): in every phase the complement of the vacuum is non-zero; no phase is a free (Wick polynomial) theory | first part PROVED from class retention [p.20, 23, 327]; second part CITED [p.749-754] |
| Weaker hypothesis is enough: tail sum at time R/a_N (not R/(2a_N)); for each R only infinitely many N | PROVED |
| Lattice companion: U_r(m; sides in [m,4m]) <= exp(-c_r m/n), n a_N <= ell, gives (S4) with Delta = c_r/ell exactly; cubes alone suffice | PROVED (section 10) |

Idea. The light levels are kept as r x r matrices <e_i, A e_j>. They are bounded uniformly in N and R (slab operators, Schatten norm), so they converge along
subsequences although the levels differ at different N, R. Levels whose energy tends to 0 carry the vacuum space (whatever E_i R does). Euclidean covariance
excludes eigenvalues in (0, Delta). The count r instead of r^2 comes from commutativity of the ground algebra [p.380] and the Cayley-Hamilton theorem.

## 1. Facts of the text that are used

In terms of F1-F8 of B1: F1, F2 = T1, T2; F3 = T5; F4 = T6; F5 = T7; F6 = T3, T4; F7 = T10-T15; F8 is not used. T8, T9, T16 are in addition.

T1 [p.14]. a_0 = 1, a_m = a_{m-1}/L_m, L_m odd >= 3; "The admitted periods form an unbounded list of integers divisible by four"; the lattice is
(a_N Z/RZ)^4; "The bare parameter beta_N may depend on N and R". omega_{N,R} is the Wilson expectation (3.1).
T2 [p.22, Theorem 4.2(2)]. "At every prescribed period, the mesh limit exists along the full cutoff sequence for every finite family of the prescribed fields.
From every strictly increasing sequence of the prescribed periods one can select a common subsequence R_k -> infinity such that (3.6) exists for every finite label
list and every compact smooth separated test." (3.6) [p.18] is lim_k lim_N, mesh first. "Unselected hierarchy" = this S.
T3 [p.326, Corollary 29.4]. At fixed R "the cutoff Wilson moments G^N_R have a common smooth periodic limit G_R on configurations of points distinct modulo R";
"The same convergence holds along any sequence of lattice configurations tending to a separated point, with cutoff indices tending to infinity."
T4 [p.573, Proposition 69.1]. "Along this subsequence the fixed-period kernels converge to the unselected correlations uniformly on every compact set of mutually
distinct points in (R^4)^n." The subsequence is taken from any given sequence (R_j), and: "If the full fixed-period limits of the tested Wilson moments already converge along
(R_j), their limiting values are precisely the unselected correlations on this refinement." So if S is extracted along (R_j), every subsequence of (R_j) has a further one with pointwise
convergence to S, i.e. the pointwise convergence holds along (R_j) itself. (If one prefers to use only the older Lemma 23.4 [p.270], generic points, see 11.7.)
T5 [p.266]. T = one-step operator on the gauge-invariant slice space; "At fixed cutoff, T is positive and Hilbert-Schmidt. The partition integral is
Z = Tr T^{R/a_N}."
T6 [p.266-267]. For a gauge-invariant cylinder F strictly inside a time slab of width 2s centred at a site slice, "Assume s/a_N is an integer and p_s = R/(2s) is an
even integer", the slab operator B(F,s) is Hilbert-Schmidt; "Its adjoint is the slab operator for the conjugate of F reflected through the center slice";
"Cyclic compositions of slab operators and intervening powers of T recover the cutoff expectations multiplied by Z"; and
 (23.16)  ||B(F,s)||_{p_s} <= Z^{1/p_s} z*_s(F)   (Schatten norm; z*_s = largest one-cell seminorm of the symmetry variants of F that occur).
T7 [p.262, Lemma 23.2, (23.12)]. For the normalised cylinders of maximal weight D, labels |v| <= 1 ("all symmetry images are allowed"), a centred cylinder in the
link-seam tiling of side s = a_m satisfies z_{s,N,R} <= C_{eps,D} a_m^{-D-eps} "uniformly for m >= max_d m_d, for sufficiently fine N at each fixed side so that the
literal microscopic supports fit, and uniformly in admitted R". (I allow the threshold on N to depend on R, as in Hypothesis 5.4 [p.27].)
T8 [p.247, Lemma 22.2]. Exactly at the cutoff: U_sigma O^N(v;y) = O^N(rho(sigma)v; sigma y) for signed coordinate maps sigma, and conj O^N(v;y) = O^N(conj v; y).
T9 [p.265, Lemma 23.3]. |Tr(M_1...M_q)| <= prod ||M_i||_{p_i} if sum 1/p_i = 1.
T10 [p.350, Theorem 36.1; p.376]. "the entire hierarchy is Euclidean covariant"; "The hierarchy now has continuous Euclidean covariance before any vacuum is selected."
S(gA) = S(A), g in O(4) acting on positions and labels (labels in the finite-dimensional quotients W_{<=d}).
T11 [p.351-352, 377]. H_0 = completion of the words strictly in x_4 > 0 with (psi_A, psi_B) = S((Theta A)B), vacuum Omega; contractions e^{-tH}, H >= 0,
e^{-tH} psi_B = psi_{tau_t B}; "Transverse translations are strongly continuous unitaries commuting with E_t". K = ker H, P_vac its projection.
T12 [p.378, Lemma 42.1]. Bounded slab operators I_A(d) on H_0, I_A(d) psi_B = psi_{A tau_d B}, norm bound (42.4) depending only on the label family, the number of points,
their spacing and boundary distance; I_A(d)* = I_{A#}(d), A# = tau_d Theta A; I_A(d) I_B(d') = I_{A tau_d B}(d+d'), e^{-uH} I_A(d) = I_{tau_u A}(d+u).
T13 [p.379-380]. M_A = P_vac I_{A'}(d)|_K, independent of the shift A -> A' into a slab, norm-continuous in the positions, M_A* = M_{Theta A}; and
 (42.8)  lim_{t->inf} S(prod_j tau_{t b_j} A_j) = (Omega, M_{A_1}...M_{A_m} Omega) for b_1^4 < ... < b_m^4;
"Density proves [M_A, M_B] = 0. Let A_0 be the unital commutative C*-algebra they generate. The vector Omega is cyclic and separating" for A_0 on K.
T14 [p.381-382]. X = spectrum of A_0, mu = the measure of the vector state Omega, "every nonempty open subset of X has positive measure",
S(A) = int alpha(M_A) dmu(alpha), S_alpha(A) := alpha(M_A) ("vacuum phase"); X_C := I_C(d)|_K satisfies M_{(Theta C)D} = X_C* X_D. Also [p.380, (42.9)] M_{gA} = M_A for
g in SO(4) and [p.380, Cor. 43.1] for g in O(4): every S_alpha has "full O(4) covariance with the same label action" [p.381].
T15 [p.388-391, Theorem 46.1]. For every alpha in X: ker H_alpha = C Omega_alpha; the Wightman space of the phase carries a strongly continuous unitary representation
V(Lambda,b) of the proper orthochronous Poincare group with spectrum in the closed forward cone, and is mapped onto H_alpha by a unitary J_alpha intertwining translations.
For the unselected S the text gives the same boundary theory but no statement on the vacuum [p.392]: "it is not asserted for S".
T16 [p.23, Theorem 4.2(3); p.20]. "Each phase retains those symmetries, positivity, separated identities, inclusion maps, and every nonzero local field class";
retention means "that every nonzero class in W is detected by some finite separated exterior correlation in that phase". [p.327, Theorem 30.1]: "W_{<=D} has the same
dimension ... as W^0_{<=D}", the space of colour-invariant free Maxwell Wick polynomials of weight <= D modulo null labels.

## 2. Statement

Notation. M = R/a_N; lambda_1 >= lambda_2 >= ... the eigenvalues of T on the cube of side R at the coupling beta_N(R), with multiplicity; mu_i = lambda_i/lambda_1;
E_i^{N,R} = -(1/a_N) log mu_i in [0,inf] (physical energies); W = Z/lambda_1^M = sum_i mu_i^M >= 1; n_eps(N,R) = #{i : E_i^{N,R} < eps}.

**Hypothesis (FL) (few levels).** An integer r >= 1, Delta > 0 and an unbounded set calR of admitted periods are given. For every R in calR there is an INFINITE set calN(R)
of cutoffs such that for N in calN(R):  (a) mu_i <= e^{-Delta a_N} for all i > r;  (b) sum_{i>r} mu_i^M <= delta(R) <= 1, with delta(R) -> 0 as R -> infinity in calR.

The hypothesis of (S4) in the task implies (FL): there calN(R) = {N >= N(R)}, "at most r eigenvalues in (e^{-Delta a_N} lambda_1, lambda_1]" is (a), and
sum_{i>r} mu_i^M <= sum_{i>r} mu_i^{M/2} <= delta(R) because mu_i <= 1. (Drop the finitely many small R with delta(R) > 1.)

**Theorem S4.** Assume (FL). Let S be any infinite-volume continuum hierarchy (T2) extracted along periods R_j -> infinity in calR. Then:
(1) On the space H_0 of the unselected S: spec(H) is contained in {0} u [Delta, infinity).
(2) q := dim ker H <= r. More precisely, for every eps > 0:  q <= liminf_j liminf_{N in calN(R_j)} n_eps(N,R_j).
(3) The ground algebra A_0 has exactly q characters alpha_1,...,alpha_q, and S = sum_a w_a S_a with w_a > 0, sum w_a = 1, S_a = S_{alpha_a} distinct. For every a:
   (i) ker H_a = C Omega_a and spec(H_a) is contained in {0} u [Delta, infinity);
   (ii) for separated clusters A, B there are C, b_0 with |S_a(A tau_b B) - S_a(A) S_a(B)| <= C e^{-Delta |b|} for ALL b in R^4, |b| >= b_0 (|b| Euclidean);
   (iii) the joint energy-momentum spectrum of the Wightman theory of S_a lies in {0} u {p^0 > 0, p^2 >= Delta^2}, with 0 a simple eigenvalue;
   (iv) S_a is pure: it is an extreme point of the convex set of all normalised hierarchies which are reflection positive in time and invariant under time translations.
(4) For every a, H_a is not C Omega_a; so m_a := inf spec(H_a on the complement of Omega_a) is a finite number >= Delta. By [p.749-754] no S_a is a theory of Wick
   polynomials of free fields of the types listed there.

For r = 1 this contains Theorem B1 (with the weaker input (b), and only infinitely many N for each R).

## 3. Lattice estimates (order of limits: nothing is taken to a limit here)

D := union of the groups a_m Z, a countable dense subgroup of R. A *word of width d* (d in D, d > 0) is A = O_1(x_1)...O_n(x_n), n >= 0, O_i = (d_i,v_i) any labels,
x_i in D^4, 0 < x_1^4 < x_2^4 < ... < x_n^4 < d. Spatial coordinates may coincide. calW(d) = set of these words, calW = union over d. The points of A are sites of the lattice
for all large N; A^N is the product of the cutoff cylinders O_i^N(x_i). For A in calW(d) put A# := tau_d Theta A in calW(d) (tau_t = translation by t e_4).

For A in calW(d) fix once for all a level m = m(A), depending only on the points and the weights d_i of A and beyond the reference levels of the labels, such that s := a_m has 2s < min{x_1^4, x_{i+1}^4 - x_i^4, d - x_n^4}. For N large put
 bbA := T^{g_0} B(O_1^N(x_1),s) T^{g_1} B(O_2^N(x_2),s) ... B(O_n^N(x_n),s) T^{g_n},   bbA^ := lambda_1^{-d/a_N} bbA,                                  (3.0)
where the integers g_i > 0 fill the slab: 2sn/a_N + sum g_i = d/a_N. (Empty word: bbA = T^{d/a_N}.) By T6, if A_l in calW(d_l), t_l in D, t_l > 0,
sigma_1 = 0, sigma_{l+1} = sigma_l + d_l + t_l, ell := sigma_k + d_k < R, then for N large
 omega_{N,R}( prod_l tau_{sigma_l} A_l^N ) = Z^{-1} Tr( bbA_1 T^{t_1/a_N} bbA_2 ... T^{t_{k-1}/a_N} bbA_k T^{(R-ell)/a_N} ).                            (3.1)

**Lemma 1 (PROVED).** For A in calW there is a number c(A), independent of N and R, and for each admitted R > d an N_0(A,R), such that for N >= N_0(A,R):
 (i) ||bbA^|| <= W^{2sn/R} c(A) (operator norm on the slice space);
 (ii) if P is the spectral projection of T on a set of eigenvectors e_i, i in F, then in the situation of (3.1)
   Z^{-1} | Tr( bbA_1 T^{t_1/a_N} bbA_2 ... bbA_k P T^{(R-ell)/a_N} ) | <= prod_l c(A_l) * ( W^{-1} sum_{i in F} mu_i^M )^{1-ell/R}.
Proof. s = a_m = 1/(L_1...L_m). Since R is divisible by 4, p_s = R/(2s) = (R/2) L_1...L_m is an even integer and R/s is even; s/a_N = L_{m+1}...L_N is odd. So T6 and T7 apply (link
seams, slab centred at the site slice of the insertion): ||B(O_i^N(x_i),s)||_{p_s} <= Z^{1/p_s} c_i with c_i := C_{1,d_i} |v_i| a_m^{-d_i-1}. Put c(A) = prod c_i.
(i) Operator norm <= Schatten norm, ||T|| = lambda_1, and M/p_s = 2s/a_N, so lambda_1^{-2s/a_N} ||B(O_i^N,s)|| <= (Z/lambda_1^M)^{2s/R} c_i. Multiply over i.
(ii) Use T9 with exponent R/(2s) for each slab operator, M/g for each factor T^g (||T^g||_{M/g} = (Tr T^M)^{g/M} = Z^{g/M}) and M/m for P T^m, m = (R-ell)/a_N, whose norm is
(sum_F lambda_i^M)^{m/M}. The reciprocal exponents add up to one. The powers of Z are Z^{-1} Z^{ell/R}, so the bound is prod c(A_l) (sum_F lambda_i^M / Z)^{1-ell/R}. QED

No norm of an unregularised lattice field or vector occurs: a local field enters only through the operator B(O^N,s), which contains the time evolution s on both sides.

Let e_1, e_2, ... be an orthonormal system of eigenvectors, T e_i = lambda_i e_i, and for i,j <= r
 a^{N,R}(A)_{ij} := <e_i, bbA^ e_j>,   D(t) := diag(e^{-t E_j^{N,R}})_{j<=r},   rho^{(ell)} := W^{-1} diag(e^{-(R-ell) E_i^{N,R}})_{i<=r}.
**Lemma 2 (PROVED).** Assume (FL), R in calR, N in calN(R) large, R >= 2 ell. Then |a^{N,R}(A)_{ij}| <= (r+1) c(A), a^{N,R}(A#) = a^{N,R}(A)*, and
 | omega_{N,R}(prod_l tau_{sigma_l} A_l^N) - Tr( rho^{(ell)} a(A_1) D(t_1) a(A_2) ... D(t_{k-1}) a(A_k) ) |
     <= prod_l c(A_l) * [ delta(R)^{1/2} + r(r+1) sum_{l<k} e^{-Delta t_l} ],                                                                      (3.2)
where a = a^{N,R}; for k = 1 the second term is absent.
Proof. W <= r + delta(R) <= r+1 and 2sn <= d <= R give the first claim. The adjoint relation is exact on the lattice: T6 and T8 (the same s serves A and A#).
Let Q be the projection on e_1,...,e_r and T^ = T/lambda_1. In (3.1) insert 1 = Q + (1-Q) in front of the last power of T. The part with 1-Q is at most prod c(A_l) delta(R)^{1-ell/R} by
Lemma 1(ii), (b) and W >= 1. The part with Q equals W^{-1} sum_{i<=r} mu_i^{(R-ell)/a_N} <e_i, bbA_1^ T^^{t_1/a_N} bbA_2^ ... bbA_k^ e_i>. Replace the inner powers T^^{t_l/a_N} by Q T^^{t_l/a_N} one
after the other. Each replacement changes the operator by at most e^{-Delta t_l} prod_l ||bbA_l^||, because ||(1-Q) T^^m|| = mu_{r+1}^m <= e^{-Delta a_N m} by (a). By Lemma 1(i)
prod_l ||bbA_l^|| <= W^{ell/R} prod c(A_l) <= (r+1) prod c(A_l), and W^{-1} sum_{i<=r} mu_i^{...} <= r. QED

## 4. Passage to the limit: N -> infinity at fixed R, then R -> infinity

**Lemma 3 (limit formula; PROVED).** Let S be as in Theorem S4 and eps > 0. There are numbers 0 = E_1 <= E_2 <= ... <= E_r <= infinity, weights rho_i >= 0 with sum_{i<=r} rho_i = 1, and
matrices a(A) in M_r(C), A in calW, multilinear in the labels, with a(A#) = a(A)*, such that
 (i) rho_i > 0 implies E_i = 0;     (ii) #{i : E_i = 0} <= liminf_j liminf_{N in calN(R_j)} n_eps(N,R_j);
 (iii) for all k, A_l in calW(d_l), t_l in D, t_l > 0 (sigma_l as in section 3; e^{-tE} := diag(e^{-tE_j}), e^{-t inf} := 0; rho := diag(rho_i)):
 | S( A_1 tau_{sigma_2}A_2 ... tau_{sigma_k}A_k ) - Tr( rho a(A_1) e^{-t_1 E} a(A_2) e^{-t_2 E} ... a(A_k) ) | <= C sum_{l<k} e^{-Delta t_l},  C = r(r+1) prod_l c(A_l).      (4.1)
Proof. Choose first a subsequence of (R_j) and then, for each R = R_j, an infinite subset of calN(R) along which n_eps(N,R) is constant in N and equal to the double liminf in (ii) for all j
(possible because n_eps is integer valued; if the liminf is infinite there is nothing to do; (ii) is only needed when it is finite, and it is <= r if eps <= Delta).
Words whose labels are taken from fixed bases of the spaces E^ref_d form a countable set. For such words and i,j <= r the numbers a^{N,R}(A)_{ij} are bounded for N >= N_0(A,R) (Lemma 2),
and E_i^{N,R} lies in the compact set [0,inf]. A diagonal choice gives, for each R = R_j, an infinite set of N along which a^{N,R}(A) -> a^R(A) for all A with 2d <= R, E_i^{N,R} -> E_i^R and
W -> W^R in [1,r+1]. A second diagonal choice gives a subsequence of (R_j) along which a^R(A) -> a(A) for all A, E_i^R -> E_i and R E_i^R -> kappa_i in [0,inf]. These choices do not
change S: at fixed R the mesh limit exists along the full sequence (T2, T3), and S is the limit along all the R_j (T4). By multilinearity a(A) is defined for all labels.
By (b), |W - sum_{i<=r} e^{-R E_i^{N,R}}| <= delta(R), so W^R -> W_inf := sum_{i<=r} e^{-kappa_i} >= 1 (kappa_1 = 0). Put rho_i := e^{-kappa_i}/W_inf.
If rho_i > 0 then kappa_i < infinity and E_i = lim kappa_i/R = 0: (i). If E_i = 0, then E_i^{R_j} < eps for large j, so E_i^{N,R_j} < eps for the chosen large N, i.e. i <= n_eps(N,R_j): (ii).
In (3.2): D(t) -> e^{-tE} (t > 0); rho^{(ell)}_i -> e^{-(R-ell)E_i^R}/W^R -> rho_i, because (R-ell)E_i^R = R E_i^R (1 - ell/R) -> kappa_i. The left side of (3.2) converges to
S(prod tau_{sigma_l}A_l) by T3 and T4: all points have different times, so they are mutually distinct, and they are lattice sites for all large N. Finally delta(R) -> 0. QED

*The three kinds of light levels.* E_i R -> kappa_i < infinity: the level carries weight rho_i in the state and has E_i = 0. E_i R -> infinity but E_i -> 0: weight 0 in the state, but the level
counts as an intermediate state with factor e^{-tE_i} = 1. E_i -> a positive limit: weight 0 and factor e^{-tE_i}. All three are covered by (4.1) with no further distinction.
Put I := {i : rho_i > 0}, J_0 := {j : E_j = 0}, n_0 := |J_0|. Then I is contained in J_0 and 1 <= |I| <= n_0 <= r.

## 5. Below Delta the spectrum of H is finite

**Lemma 4 (PROVED).** calE := {E_j : E_j < Delta} (at most r numbers). Then spec(H) is contained in calE u [Delta, inf), and dim Ran 1_{[0,Delta)}(H) <= |I| #{j : E_j < Delta} <= r^2.
Proof. (a) The vectors psi_A, A in calW, span a dense subspace of H_0. Indeed ||psi_A - psi_{A'}||^2 is a sum of four values of S at configurations (theta x, x') which stay separated when the points
of A' are close to those of A (reflected points lie in x_4 < 0, the others in x_4 > 0), so psi_A depends continuously on the points, and points in D^4 with different times are dense.
(b) Let A in calW(d), B in calW. For t in D, t > 0, by T11 and translation invariance (psi_A, e^{-tH} psi_B) = S(Theta A tau_t B) = S(A# tau_{d+t} B). So (4.1) with k = 2 and a(A#) = a(A)* give
 | (psi_A, e^{-tH} psi_B) - sum_{j<=r} c_j(A,B) e^{-tE_j} | <= C_{AB} e^{-Delta t},   c_j(A,B) := sum_{i<=r} rho_i conj(a(A)_{ji}) a(B)_{ji},                        (5.1)
first for t in D and by continuity for all t > 0.
(c) Let nu(.) = (psi_A, 1_.(H) psi_B), a complex measure of finite variation on [0,inf), and nu' := nu - sum_{E_j < Delta} c_j delta_{E_j}. Then h(t) := int e^{-tE} dnu'(E) = O(e^{-Delta t}), t > 0. The function
G(z) := int dnu'(E)/(z+E) is holomorphic on C minus (-inf,0], and for Re z > 0 it equals int_0^inf e^{-zt} h(t) dt, which is holomorphic for Re z > -Delta. By uniqueness of continuation G has a
holomorphic extension to C minus (-inf,-Delta]. Hence for x < Delta the difference G(-x+i eta) - G(-x-i eta) = -2i int eta/((E-x)^2+eta^2) dnu'(E) tends to 0 as eta -> 0+, locally uniformly in
x < Delta. Integrated against a continuous f with compact support in (-inf,Delta) the right side tends to -2 pi i int f dnu'. So nu' vanishes on [0,Delta), including at 0:
 (psi_A, 1_F(H) psi_B) = sum_{E_j in F} c_j(A,B)   for all Borel sets F in [0,Delta).                                                       (5.2)
(d) For F = [0,Delta) minus calE this is 0 for all A,B, so 1_F(H) = 0 by (a). For P := 1_{[0,Delta)}(H), (5.2) says (P psi_A, P psi_B) = <w(A),w(B)> with w(A) := (rho_i^{1/2} a(A)_{ji})_{i in I, E_j<Delta} in C^k,
k = |I| #{j : E_j < Delta}. So P psi_A -> w(A) extends to a linear isometry from span{P psi_A}, which is dense in Ran P, into C^k. QED

## 6. No eigenvalue in (0,Delta)

This is NOT a soft consequence of (FL), see 11.3. It uses that S is covariant under rotations which mix time and space.

**Lemma 5 (PROVED).** 1_{(0,Delta)}(H) = 0, and the spatial translations U(x) act trivially on K = ker H.
Proof. P H_0 (P as above) is finite-dimensional and invariant under H and the strongly continuous commuting unitaries U(x), x in R^3 (T11). So it is the orthogonal sum of joint eigenspaces with projections
G_lam, lam = (e_lam, k_lam): H = e_lam in calE, U(x) = e^{i k_lam . x}, finitely many lam. Suppose lam_1 = (e_1,k_1) occurs. By Lemma 4(a) there is a word A in calW with G_{lam_1} psi_A not 0.
Let c_lam := ||G_lam psi_A||^2 >= 0, c_{lam_1} > 0. For b = (x,t), t >= 0, splitting 1 = P + (1-P),
 S(Theta A tau_b A) = (psi_A, e^{-tH} U(x) psi_A) = sum_lam c_lam e^{-e_lam t + i k_lam . x} + O(e^{-Delta t}), uniformly in x.                                          (6.1)
Let g = g_theta be the rotation by the angle theta in the (x_1,x_4) plane with g e_4 = n := (sin theta,0,0,cos theta). For 0 < theta < theta_0 (theta_0 < pi/2 depends on A) the cluster g^{-1}Theta A lies strictly in x_4 < 0 and
A' := g^{-1}A strictly in x_4 > 0. By covariance (T10), for s >= 0, with C' := Theta(g^{-1}Theta A),
 S(Theta A tau_{sn} A) = S( g^{-1}Theta A  tau_{s e_4} g^{-1}A ) = (psi_{C'}, e^{-sH} psi_{A'}) = sum_{E in calE} gamma_E(theta) e^{-sE} + O(e^{-Delta s})                (6.2)
with complex gamma_E(theta), because spec(H) is contained in calE u [Delta,inf) (Lemma 4). Put b = sn in (6.1) and compare. For each such theta, as s -> inf,
 sum_lam c_lam e^{-s z_lam(theta)} - sum_{E in calE} gamma_E(theta) e^{-sE} = O(e^{-s Delta cos theta}),  z_lam(theta) := e_lam cos theta - i k_lam^1 sin theta.
*An exponential sum sum_m C_m e^{-z_m s} with distinct z_m which is O(e^{-eta s}) has C_m = 0 whenever Re z_m < eta.* [Otherwise let x be the least Re z_m with C_m not 0, x < eta. Multiplying by e^{xs} gives
sum_{Re z_m = x} C_m e^{-i s Im z_m} -> 0, but the mean over [0,L] of the squared modulus of the left side tends to sum_{Re z_m = x} |C_m|^2 > 0.]
Here Re z_{lam_1}(theta) = e_1 cos theta < Delta cos theta. The total coefficient of e^{-s z_{lam_1}(theta)} in the first sum is a sum of c_lam >= 0 containing c_{lam_1}, so it is > 0 and must be cancelled by
the second sum: z_{lam_1}(theta) is in calE for every theta in (0,theta_0). A continuous function on an interval with values in a finite set is constant, so e_1 sin theta + i k_1^1 cos theta = 0 on the
interval, hence e_1 = 0 and k_1^1 = 0. With rotations in the (x_2,x_4), (x_3,x_4) planes: k_1 = 0. So every joint eigenvalue on P H_0 is (0,0). QED

This proves **(1)**. The argument is for the unselected S; it uses neither Wightman functions nor the choice of a phase.

*Second, independent proof of 1_{(0,Delta)}(H) = 0, through the phases and Lorentz boosts (PROVED from T14, T15).* (A) Let V be a strongly continuous unitary representation of the proper orthochronous
Poincare group and H its energy operator. Then H has no eigenvalue E not 0: let Hv = Ev, ||v|| = 1, let pi_v be the joint spectral measure of (H,P) in v, carried by {p^0 = E}, and let L_s be the boost of rapidity s in
direction 1. The spectral measure of V(L_s)v is the image of pi_v under L_s, so ||1_{E}(H)V(L_s)v||^2 = pi_v{p : p^0 = E, E cosh s + p^1 sinh s = E} = pi_v{p^1 = -E tanh(s/2)}. For different s not 0 these sets are
disjoint, so all but countably many s give 0. Take such s_n -> 0: V(L_{s_n})v -> v, hence ||1_{E}(H)v|| = 0, a contradiction. (B) By T15 this applies to every H_alpha. For A in calW let
nu_A, nu_A^alpha be the spectral measures of psi_A in H_0 and H_alpha. T14 for the word Theta A tau_t A gives int e^{-tE}dnu_A(E) = int dmu(alpha) int e^{-tE} dnu_A^alpha(E), t >= 0. Polynomials in e^{-E} are uniformly dense in
the continuous functions of e^{-E} in [0,1], so nu_A(f) = int nu_A^alpha(f) dmu(alpha) for f(E) = f_1(e^{-E}), f_1 continuous (the integrand is continuous in alpha), and then by monotone limits for f = 1_{E}. So
nu_A({E}) = 0 for all E > 0 and all A. With Lemma 4 the spectral measure of every psi_A on [0,Delta) sits at 0, and the psi_A span a dense set.

## 7. The dimension of ker H is at most r

By Lemmas 4, 5 the ground space K is finite-dimensional, dim K <= |I| n_0 <= r^2. This is all that the matrix argument gives (11.1). Now use T13.

**Lemma 6 (PROVED).** X, the spectrum of A_0, has at most n_0 points. Hence q := dim K = |X| <= n_0 <= r, and (2) holds.
Proof. Let Phi be the free unital algebra (over C) generated by the symbols A in calW. Define homomorphisms
 pi : Phi -> A_0, pi(A) = M_A;     sig : Phi -> M_{n_0}(C), sig(A) = (a(A)_{jj'})_{j,j' in J_0},     and rho_0 := diag(rho_j)_{j in J_0}, a density matrix because I is contained in J_0.
In (4.1) let all t_l -> infinity (take A_l placed at time t l, i.e. t_l = t - d_l, t in D). The matrix e^{-t_l E} tends to the projection on J_0, the error tends to 0, and by (42.8) with b_l = l e_4 the left side tends to
(Omega, M_{A_1}...M_{A_k} Omega). So
 (Omega, pi(y) Omega) = Tr( rho_0 sig(y) )   for all y in Phi.                                                                                   (7.1)
Let x in Phi and let f be the characteristic polynomial of the n_0 x n_0 matrix sig(x). By Cayley-Hamilton f(sig(x)) = 0. For every y in Phi, (7.1) for the element y f(x) gives
(Omega, pi(y) f(pi(x)) Omega) = Tr(rho_0 sig(y) f(sig(x))) = 0. The operators pi(y), y in Phi, form a *-algebra (M_A* = M_{Theta A} = M_{A#}, A# in calW) which is norm dense in A_0 (M_A is norm-continuous in the points),
so the vectors pi(y)* Omega are dense in K. So f(pi(x)) Omega = 0, and f(pi(x)) = 0 because Omega is separating. Thus alpha(pi(x)) is a zero of f for every alpha in X: *the function alpha -> alpha(pi(x)) takes at most n_0 values.*
If X had n_0+1 different points alpha_0,...,alpha_{n_0}, choose h in C(X) with h(alpha_a) = a and x in Phi with ||pi(x) - h|| < 1/4 in A_0 = C(X). Then pi(x) takes n_0+1 different values. Contradiction.
So A_0 = C(X) has dimension |X| <= n_0. The map A_0 -> K, M -> M Omega, is injective (separating) with dense, hence full, range (cyclic). So dim K = |X|. The bound with n_eps is Lemma 3(ii): the
data E_i, rho_i, a(A) depend on eps through the chosen subsequences, but q = dim ker H depends on S only, so the bound holds for each eps > 0 separately. QED

*Recheck of the one input that turns r^2 into r, [M_A,M_B] = 0 [p.380].* Put F(A_1..A_m) := (Omega, M_{A_1}...M_{A_m}Omega). (42.8) holds because S(prod tau_{t b_j}A_j) is the vacuum expectation of slab operators with factors
e^{-uH}U(x) between them, u -> inf, and ||(e^{-uH}U(x) - P_vac)v|| = ||(e^{-uH} - P_vac)v|| -> 0 uniformly in x. (α) For g in SO(4) near 1 the order of the times of g e_4 l, l = 1..m, is kept, so covariance gives F(gA_1..gA_m) = F(A_1..A_m), and
then for all g in SO(4). (β) Given a permutation, choose a small rotation g in the (x_1,x_4) plane and b_l = (y_l,0,0,l) such that the times (g b_l)^4 = l cos theta + y_l sin theta are in the permuted order. The same number
S(prod tau_{t b_l}A_l) = S(prod tau_{t g b_l} gA_l) then tends to F(A_1..A_m) and, products in S being symmetric, to F(gA_{p(1)}..gA_{p(m)}) = F(A_{p(1)}..A_{p(m)}). So F is symmetric, and
(M_C Omega, M_A M_B M_D Omega) = F(Theta C,A,B,D) is symmetric in A,B; density gives commutativity. So "r and not r^2" rests on rotations mixing time with space and on the symmetry of Euclidean correlations.

## 8. The phases: proof of (3)

By Lemma 6, X = {alpha_1..alpha_q}, A_0 = C(X). Let p_a in A_0 be the indicator function of alpha_a, w_a := ||p_a Omega||^2 = mu({alpha_a}) > 0 (Omega separating), Omega_a := w_a^{-1/2} p_a Omega. The Omega_a form an orthonormal basis of
K, M Omega_a = alpha_a(M) Omega_a for M in A_0, and by T14 S = sum_a w_a S_a, S_a(A) = alpha_a(M_A) = (Omega_a, M_A Omega_a). The S_a are distinct because the M_A generate A_0.
(i) For positive-time clusters C, D: (X_C Omega_a, X_D Omega_a) = (Omega_a, M_{(Theta C)D} Omega_a) = S_a((Theta C)D). So psi^a_C -> X_C Omega_a extends to an isometry V_a : H_a -> H_0. By T12, e^{-tH} X_C = X_{tau_t C}, and
U(x) X_C = X_{tau_x C} (Lemma 5: U(x) = 1 on K). So V_a intertwines e^{-tH_a} with e^{-tH} and U_a(x) with U(x), Ran V_a reduces H, and spec(H_a) is contained in spec(H), which is contained in {0} u [Delta,inf) by (1). Moreover
P_vac X_C Omega_a = M_C Omega_a = alpha_a(M_C) Omega_a, so P_vac Ran V_a = C Omega_a, i.e. ker H_a = C Omega_a. (So for finite X the unique vacuum of each phase follows here directly; it agrees with Theorem 46.1.)
Also Ran V_a is orthogonal to Ran V_b for a not b (M_{(Theta C)D} is diagonal in the basis Omega_a), and psi_C = X_C Omega = sum_a w_a^{1/2} X_C Omega_a. So H_0 is the orthogonal sum of the Ran V_a.
(ii) Let the points of A and B lie in the ball |x| < c, d := 2c+2, |b| >= d, b/|b| = g e_4 with g in SO(4). By covariance S_a(A tau_b B) = S_a(g^{-1}A tau_{|b|} g^{-1}B) and S_a(g^{-1}A) = S_a(A), by (42.9). Both rotated clusters lie in |x_4| < c. Shifting by d/2 into slabs,
S_a(A tau_b B) = (Omega_a, I_1 e^{-(|b|-d)H} I_2 Omega_a) with I_1 = I_{tau_{d/2} g^{-1}A}(d), I_2 = I_{tau_{d/2} g^{-1}B}(d). Since P_vac I_2 Omega_a = S_a(B) Omega_a and (Omega_a, I_1 Omega_a) = S_a(A),
S_a(A tau_b B) - S_a(A)S_a(B) = (Omega_a, I_1 e^{-(|b|-d)H}(1-P_vac) I_2 Omega_a), and by (1) this is at most ||I_1|| ||I_2|| e^{Delta d} e^{-Delta |b|}. By (42.4) the norms are bounded uniformly in g: the
spacings (in (42.4): distances in the max norm of R^4, so equal times are allowed) and boundary distances of the rotated clusters are bounded below, the rotated labels stay in a compact set of a finite-dimensional space. |b| is the Euclidean length, no constant is lost.
(iii) By T15 the Wightman space of S_a is unitarily H_a with the same translations, so the spectrum of P^0 is contained in {0} u [Delta,inf) and 0 is a simple eigenvalue. The joint spectrum is closed, lies in the forward cone and is
invariant under proper orthochronous Lorentz maps (V(L) conjugates translations into translations). If p not 0 is in it and p^2 = M^2 > 0, it contains (M,0), so M >= Delta. If p^2 = 0, p not 0, boosts along p give points with p^0 > 0
arbitrarily small, which is impossible.
(iv) Let S_a = l S' + (1-l) S'', 0 < l < 1, with S', S'' in the convex set of (iv). For finite combinations A of positive-time words l S'((Theta A)A) <= S_a((Theta A)A). So there is a bounded operator B >= 0 on H_a with
S'((Theta A)C) = (psi_A, B psi_C). Time translation invariance, S'((Theta A) tau_t C) = S'((Theta tau_t A) C), says that B commutes with e^{-tH_a}. So B Omega_a lies in ker H_a = C Omega_a, B Omega_a = c Omega_a, and
S'(C) = (Omega_a, B psi_C) = c S_a(C) for positive-time words C, hence for all words. The empty word gives c = 1, S' = S_a. QED (3)

For the unselected S: S(A tau_b B) - sum_a w_a S_a(A) S_a(B) = O(e^{-Delta|b|}) in all directions, and the joint spectrum of (H,P) on H_0 lies in the same set, with multiplicity q at 0.

## 9. Non-triviality: proof of (4)

**(4), first part (PROVED from T16).** Suppose H_a = C Omega_a. By covariance the reflection-positive space for every direction e is then one-dimensional [p.394: rotations give "a unitary equivalence of their completions"]. Let v be a label, x a point, and
Y a list of insertions at other points, all mutually distinct. Choose a direction e in which the coordinate of x differs from those of the points of Y; Y = Y_1 Y_2 (before / after x). In the space for e all operators are numbers, so
S_a(v(x) Y) = S_a(Y_1) S_a(v) S_a(Y_2) = S_a(v) S_a(Y), i.e. the class of v - S_a(v) 1 is not detected by any separated exterior correlation in the phase. By class retention (T16) it is zero in the field space W of S. So W = C 1.
But by [p.327] dim W_{<=4} equals the dimension of the free space W^0_{<=4}, which contains 1 and the Wick square sum :F F: (non-zero two-point function, zero one-point function), so dim W_{<=4} >= 2. Contradiction. So the complement of the
vacuum is non-zero in every phase; with (3)(i) m_a = inf spec(H_a on it) is in [Delta, inf).

**(4), second part (CITED).** Section 92 of the text applies "to the constructions in that theorem in every vacuum phase" [p.749]. Proposition 92.1(2) [p.750]: the centred trace Theta_c of the stress tensor has two-point function asymptotic to
a s^{-8} (log 1/s)^{-2}, a > 0, as s -> 0+. So psi_{Theta_c} is a non-zero vector orthogonal to the vacuum in each phase (a second proof of the first part), with spectral weight at arbitrarily high energy; and (3) of the same proposition excludes
a vacuum-, spacetime- and correlation-preserving identification of the local fields with Wick polynomials of free Maxwell fields, or of finitely many free fields with masses in the sense stated there. Proposition 93.1 [p.754] extends this to some
non-polynomial fields. Not claimed anywhere: that m_a is an eigenvalue of the mass operator (a particle), scattering, or that different phases are different as theories up to symmetry. Phases agree at short distance, difference O(r^gamma), gamma < 4 [p.605].

## 10. The lattice companion

U_r(m;w) = sum_{i>r} mu_i(w)^m for the transfer operator with transverse sides w (SETUP).
**Proposition L (PROVED).** Let r >= 1, c > 0, ell > 0 be fixed and calR an unbounded set of admitted periods. Suppose for every R in calR and all N >= N(R) (or only infinitely many N) there is an integer n = n(N,R) with n a_N <= ell such that at the coupling
beta_N(R)     (L)  U_r(m;(m_1,m_2,m_3)) <= exp(-c m/n) for all integers m >= n and all m_i in [m,4m].
Then, for R >= 2 ell in calR and these N, with Delta := c/ell: T on the cube of side R/a_N has at most r eigenvalues in (e^{-Delta a_N} lambda_1, lambda_1], and
 sum_{i>r} mu_i^{R/(2a_N)} <= exp(-c R/(2 ell)) -> 0. So the hypothesis of (S4) holds, and Theorem S4 gives gap >= c/ell and at most r phases. No factor is lost.
If (L) is known only on cubes, U_r(m;(m,m,m)) <= exp(-c m/n) for m >= n, then (FL) still holds for R >= ell with the same Delta = c/ell and delta(R) = exp(-c R/ell).
Proof. M = R/a_N = R L_1...L_N is divisible by 4. Take m = M/2, m_i = M = 2m. Since M/2 = R/(2a_N) >= ell/a_N >= n, (L) gives sum_{i>r} mu_i^{M/2} <= exp(-cM/(2n)) and M/n = R/(n a_N) >= R/ell. Each term is at most the sum: mu_{r+1}^{M/2} <= exp(-cM/(2n)),
so mu_{r+1} <= e^{-c/n} <= e^{-(c/ell) a_N}, because 1/n >= a_N/ell. For cubes take m = M = m_i >= n: sum_{i>r} mu_i^M <= exp(-cM/n) <= exp(-cR/ell) and again mu_{r+1} <= e^{-c/n}. QED

- r and c may depend on (N,R) as long as r(N,R) <= r_* and c(N,R) >= c_* > 0: use U_{r_*} <= U_r.
- Each R has its own coupling beta_N(R). Nothing is compared between different periods; (L) is used at the coupling beta_N(R) on the box R only. What is needed is (L) at ALL these couplings, for an unbounded set of R, with r, c, ell independent of N and R.
- The cube version is what S1 in SETUP.md produces ("U_r(m;(m,m,m)) <= exp(-c_r m/n) for all m >= n"). It is enough because Lemma 1(ii) needs the tail sum only at the full time R/a_N.

**Corollary (S1 + L + S4; PROVED relative to the text and to Theorem 499 of run 2453).** Let B >= 2 and ell_0 > 0. Suppose that for every R in calR there are infinitely many N for which there are integers u >= 3, L >= L_0(B) with L a_N <= ell_0,
L/u >= C B^2 and M(u;L^3) <= B at the coupling beta_N(R). Then every S extracted along calR has gap >= 1/(C(B) ell_0) and at most ceil(16 B) pure phases. [Theorem 499, build.md l.17243, as stated in the check of another worker, work/notes/check-499.md
(I did not check it): there is n' in [L, C(B)L] with U_r(m;(m,m,m)) <= exp(-c_r m/n') for all m >= n', r = ceil(16B), c_r >= 1. Use the cube version of L with n = n', ell = C(B) ell_0.] Here C(B), L_0(B) are those of Theorem 499; B must not depend on N, R.

## 11. Remarks, sharpness, counterexamples

11.1 (r^2 is the right bound without commutativity.) H = 0 on C^r, observables = all matrices, state = tr/r = lim Tr(T^R .)/Tr T^R. The vacuum space of this state is M_r(C), of dimension r^2 = |I| n_0. So Lemma 4 alone cannot give r. The bound r uses T13. The bound r
is attained in the soft setting: r superselected sectors (direct sum of r gapped theories) have r levels and r phases.
11.2 (Phases are not counted by the levels with bounded E_i R.) C^2, H_R = eps_R (1 - sigma_x)/2, eps_R -> 0, R eps_R -> infinity, observables = functions of sigma_z (tensored with any gapped theory). The state is carried by one level, |I| = 1, but correlations of
sigma_z do not decay and there are two phases, q = 2 = n_0. So "q <= number of levels with E_i = O(1/R)" does NOT follow from (FL) by operator arguments; what follows is q <= number of levels with E_i -> 0.
(A counterexample to the soft implication only: the model has no rotations mixing time and space. I do not know a covariant one.)
11.3 (Covariance is needed for (1).) Tensor a gapped theory with one quantum mechanical two-level system with energies 0 and E, 0 < E < Delta. It has a transfer operator, reflection positivity in time and (FL) with r = 2, but E is an eigenvalue of H. So a proof of (1) that
does not use rotations mixing time with space is wrong.
11.4 (Invisible levels.) By (5.2) and Lemma 5, c_j(A,A) summed over a value E in (0,Delta) is 0, so a(A)_{ji} = 0 for all words A, all i in I and all j with 0 < E_j < Delta. Light levels with a positive limit energy may exist on the lattice, but local fields do not connect them to
the levels that carry the state. This is one reason why r may be larger than the number of phases. Another one (heuristic, GUESS): for G = SU(2)/Z_2 the eight magnetic flux sectors on the 3-torus should have energies exponentially small in R^2, and local fields
act in the same way in all of them: r = 8, q = 1. S4 as a theorem does not ask for a simply connected group; the one-level test does (B_PROOF.md, section 10, item 1).
11.5 (r must not depend on R.) Free Maxwell fields on tori of side R have finitely many levels below Delta for each R, their number grows with R, and the limit has no gap. For weakly coupled compact U(1) (Coulomb phase, known, not re-proved here) hypothesis
(a) fails for every r as R -> infinity: this is the step that fails in test (1) of SETUP.
11.6 (Weaker forms of (b).) If for some 0 < theta < 1, log sum_i mu_i^{theta M} = o(R) uniformly in N, then (a) implies (b): for i > r, mu_i^M <= mu_i^{theta M} e^{-(1-theta) Delta R}.
11.7 (Using only generic point convergence, Lemma 23.4 [p.270], instead of T3, T4.) Then (4.1) is known only if all coordinates of all points differ in each axis. Take
calW := words which are generic in themselves; the psi_B with B generic relative to finitely many given words are still dense. So (5.1), (5.2) hold for relatively generic pairs, and 1_F(H) = 0 for F = [0,Delta) minus calE follows. Rank: if dim Ran P >= k+1, choose words
B_0..B_k with P psi_{B_b} linearly independent, then words A_0..A_k generic relative to all B_b with P psi_{A_a} so close to the dual basis that the matrix (P psi_{A_a}, P psi_{B_b}) is non-singular. By (5.2) this matrix is (<w(A_a),w(B_b)>), of rank <= k: contradiction. Lemma 5 is
unchanged. In Lemma 6 choose the e_j as joint eigenvectors of T and of the lattice translations in space, and the subsequences such that their characters converge: chi_j(y), y in D^3. Then a(tau_y A)_{jj'} = chi_j(y) conj(chi_{j'}(y)) a(A)_{jj'}, while
M_{tau_y A} = M_A. For arbitrary A_1..A_k apply (4.1), t_l -> inf, to tau_{y_1}A_1..tau_{y_k}A_k and average over y_1,...,y_k in a large box of a_m Z^3, m large. The tuples with a coincidence have density 0. So (7.1) holds with sig(A) replaced by its part
(a(A)_{jj'} 1[chi_j = chi_{j'}]), which again defines a homomorphism, and the rest of the proof is unchanged.
11.8 (Theorem 144 of run 2453, build.md l.7140-7185.) Different method: one field X (a shear component of the stress), non-atomic spectral measure by boosts (its Lemma 143, the same idea as (A) in section 6), then a separate theorem (its Theorem 1 / Proposition 2) from one field to the
full spectrum. I read the part specific to few levels and found no error in it; I did not check its Theorem 1 and Proposition 2, on which it depends. It gives c_r/(2R) where Proposition L + Theorem S4 give c_r/ell, and it gives no bound on the number of phases. It is not used here.
11.9 What is not used: convergence of any partition function, any comparison of two periods or two couplings, any norm of an unregularised lattice field, simplicity of lambda_1, any property of the r light eigenvectors.

## 12. Weak points

- Everything is relative to the statements T1-T16 of the text, which were not rechecked here except [M_A,M_B] = 0 (section 7). The most loaded ones are T7 (one-cell bounds uniform in N and R at the couplings beta_N(R)) and T10 (rotations for the unselected S).
- The hypothesis is needed at the couplings beta_N(R) of an unbounded set of periods, with r, Delta independent of R. Passing from one coupling or one period to these is S2, S3, not this note.
- Without T10 (rotations) what remains is Lemma 4: spec(H) in calE u [Delta,inf) with at most r values below Delta and total multiplicity <= r^2. Without T13 the count is r^2 instead of r.
- Uniqueness is not touched: different subsequences of periods can give different S, with different q <= r. Different phases of one S may or may not be related by a symmetry.

## 13. Checks run

- Quotations: T1-T16 compared with cym.txt at the pages given (14, 18, 20, 22, 23, 27, 247, 262, 265-267, 270, 326, 327, 350-352, 376-382, 388-392, 394, 573, 574, 605, 749, 750, 754). Changes made: T4 (second sentence of Prop. 69.1 added), T14 ((42.9), Cor. 43.1 added).
- continuum-r-levels/check_lemmas.py: Lemma 1(i), (ii) and (3.2) on 3000 random finite matrix models. The first run showed a ratio 9e34 for (3.2) in cases where the bound itself is about 1e-50: I took this for rounding error and put a floor of
  1e-12 x prod c in the denominator; then the largest ratios (left side / bound) are 1.0, 0.73, 0.72. Because a floor can hide a violation, check_lemma2_highprec.py recomputes, with 150 digits and no floor, all 267 models of the same run in which
  the bound is below 1e-9 x prod c: largest ratio 0.62. So the first result was rounding error and there is no violation. A sanity check, not a proof.
- continuum-r-levels/check_soft_models.py: the models 11.1 (dimensions 4, 9 for r = 2, 3) and 11.2 (one level carries the state, dim ker H = 2, <sigma_z sigma_z(t)> -> 1 while eps_R R -> infinity) behave as claimed.
- By hand, once, by the author: all exponents in Lemma 1, the trace identity with the slabs, signs in Lemma 5, the commutativity proof of [p.380]. Not done: a check by somebody else; a check of the proofs of T1-T16 in the text.
