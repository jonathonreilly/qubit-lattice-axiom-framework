> Row 2637, snapshot of 2026-12-24T17:55Z of a run that is still going. Author: Claude Opus 5.6 at max effort. NOT CHECKED by another model.

# box-axioms: do the box axioms B1-B4 of blackbody.md hold for the construction of the November text?

> **Repairs after the referee report (work/referee/BA_report.md: no fatal error; Theorems A and B proved relative to the text, to BB and, for Theorem A, to (AB)), added by the main worker, 24 Dec 2026.**
> P1. (Theorem A, B1; lines on Tr e^{-tH_L} <= liminf_N M) Read "N in the subsequence chosen in section 5", not "in the infinite set". Theorem B does not use the clause: there (AB) bounds M for every N of the set.
> P2. (Section 9, "EVERY limit S") u_0 and c depend on (C_F,p), which belong to S. They can be chosen the same for all limits S of one schedule and target. Proof in the report, P2; re-derived by the main worker: the set of limits is compact; if the labels t(S_n) of the normalised stress tensors were unbounded, a limit point u of t(S_n)/|t(S_n)| would represent a conserved tensor that is not zero
>   (null spaces have one dimension, minimal representatives are orthogonal to them), hence a nonzero multiple of T^E(S) by Corollary 31.1, but with zero flux. Different schedules or targets are not covered.
> P3. (Lemma 1(ii), not used in Theorem B) (Q14) is applied to trajectories with a target near bbar (its proof uses only bands and caps), and eps(R') must be small for ALL R' >= P_0 (true, theta_m decreases in R).
> P4. (Section 12, remark 6) Wrong reason: there are no other lattice reflection planes than x_i = const and x_i = +-x_j. P5. (Lemma 11) The approximating points need all coordinates on a common grid, the (t,x_nu) ones even; B_* is the supremum over Delta' in [Delta/2,Delta].
> S2. (Strengthening) L_0 may depend on k: Theorem A needs (AB) only with l_0 = R_k.

Author: worker (Claude, Opus 5.6), 2026-12-24. Labels as in SETUP.md. STATUS: complete, NOT refereed (the referee of blackbody.md read Lemmas 5-7 and "saw no error", but gave no verdict on this file).
"The text" = canli/nov15-text/cym.txt, cited [p.N l.LINE] (page of the paper, line of the file); its theorems are taken as given.
BB = work/notes/blackbody.md. RC = work/notes/rect-construction.md. ML1 = canli/canli-two-periods_ML1_PROOF/ML1_PROOF.md, B_PROOF = canli/canli-continuum-transfer_B_PROOF/B_PROOF.md.
R = record/ym4d-fresh-attack-astra63/build.md.

## 0. Result in short

**Yes.** Boxes: the periods L = R_k along which the text extracts its infinite-volume theory. Bare coupling: the text's own beta_N(R_k), the same in the states and in M(u/a;(L/a)^3).
State: the Gibbs state of the cubic torus L^4 (tau_L = L). Field: q_L = sqrt(-1) times the literal lattice cylinder whose label is ONE fixed representative of the text's T^E_{41}.

| Axiom | What is proved (Theorem A) | Inputs |
|---|---|---|
| B1 | H_L >= 0, inf spec = 0, discrete spectrum; Tr e^{-tH_L} <= liminf_N M(t/a_N;(L/a_N)^3), finite for t >= t_0; unitary translations by the dense subgroup U_m a_mZ^3/LZ^3 | (AB) |
| B2 | ||P_y q_L(0) P_y|| <= C (1+y)^5, C independent of L | cell bound (23.12) on the CUBIC torus, (AB) |
| B3 | exact commutation for dist(x,y) > v|s-t|, v = 140 for all boxes | (23.12), Corollary 29.4, (AB) at the one box L |
| B4' | moments bounded uniformly in L; convergence to the mixture over the characters alpha of the text | (23.12), (23.16), Corollary 29.4, Proposition 69.1, sections 44-46 |

(AB) is one bound on partition functions: log Z - (volume) f <= K (physical volume) for tori with one side >= t_0 and three sides >= l_0, f = the infimum of log Z/volume at the same bare coupling.
- It is NOT an extra hypothesis for the black-body application: the smallness of log M(u;L_0^3) in ONE small box implies it, by the soft Theorem 3 of BB (Lemma 1(i)).
- Without that smallness it follows from the bounds [p.197] of the text together with ML1 (Lemma 1(ii)). The text alone does not give it, because it excludes the field-independent scalar.

**Theorem B (consequence; every hypothesis is listed).** For eps in (0,1) there are u_0 >= 1 and c > 0 - u_0 depends only on eps and the constants (C_F,p) of (44.3) for the three fields T_{0i}, c only on (eps,p) - such that:
if for ONE u >= u_0, ONE L_0 > 3u (u, L_0 multiples of some a_m) and ONE mu_0 in [u^{-eps/8}, 1]
        liminf_{N->inf} log M(u/a_N; (L_0/a_N)^3; beta_N(R_k))  <=  c mu_0^8 (1-3u/L_0) (L_0/u)^3 u^{-eps}      for infinitely many k,
then mu{ alpha : spec H_alpha meets (0,u^{-1-eps}) } < mu_0. (S = int S_alpha dmu(alpha) is the text's infinite-volume limit along R_k.)
- If this holds along a sequence u_j -> inf (each u_j with its own box L_0) with mu_0 = u_j^{-eps/8}, that is with the right side c (1-3u_j/L_0)(L_0/u_j)^3 u_j^{-2eps}, then mu-almost every phase has a gap.
- If mu-almost every phase has a gap >= m, then every phase has (BB_report P3: the phases with spectrum in (0,m) form an open set, and nonempty open sets of phases have positive weight).

So the list (i)-(iii) of BB section 8 is closed relative to the text; nothing else is needed. The proof is much shorter than R sections 82-84, 500-503, 518-520, 535, 538: the new points are
- a transfer principle (Lemmas 2-4): z(F)^{#cells} Z is a trace of a power in each of the four directions, so the cell bound (23.12) passes from the cubic torus to every larger torus and to the operator norm in the box, with a constant independent of L;
- an elementary diagonal transfer matrix for the Wilson action (Lemma 9): cut the plaquettes of the plane (t,x) along their diagonal and write exp(beta Re tr AB^{-1}/d) as a convolution square; the tilted torus is an ordinary torus (L/2) x 2L x L x L with a translation inserted;
- only bounds at FIXED L are needed for B3 (any size), so R's second removal of constants (its Theorem 936) is not needed.

## 1. Conventions and quoted statements

### 1.1 Quoted from the text (wording of the text; formulas re-set in ASCII)

(Q1) Lattice. "The lattice spacings satisfy a_0 = 1 and a_m = a_{m-1}/L_m down to 0, with odd integers L_m >= 3. This sequence is independent of the physical period R. The admitted periods form an unbounded list of
  integers divisible by four. At cutoff N and period R, the lattice is Lambda_{N,R} = (a_N Z/RZ)^4." [p.14 l.730-734]. Weight exp(-beta_N sum_p s(U_p)), s(U) = 1 - (1/d) Re tr U, d = d_rep, probability Haar measure [p.14 l.719-745].
  "The bare parameter beta_N may depend on N and R." [p.14 l.745-746]. "With s_m = log a_m^{-1}, they satisfy log L_m = o(s_{m-1}) as m -> inf. The schedule is independent of R" [p.22 l.1184-1186].
(Q2) Fields. (3.5): O_N(v;0) = F^N_{c}, c = N_{N,R}^{-1} v, for labels v in E^ref_{d,C}, F^N_c a fixed finite combination of gauge invariant functions of the links of one stencil [p.18 l.931-950; (22.3) p.247].
  "At another anchor x in Lambda_{N,R}, O_N(v;x) is the translate of the same cylinder, with its coefficients held fixed." [p.18 l.952-953]. "a support radius O(a_N) with a fixed stencil constant suffices" [p.27 l.1483].
(Q3) Symmetries. For sigma in H (signed coordinate permutations): "The Wilson law and ordinary conjugation give U_sigma O_N(v;y) = O_N(rho(sigma)v; sigma y), conj O_N(v;y) = O_N(conj v; y)." [Lemma 22.2, p.247 l.14780-14783]
(Q4) Transfer matrix. For the slice functions invariant under slice gauge transformations: "At fixed cutoff, T is positive and Hilbert-Schmidt. The partition integral is Z = Tr T^{R/a_N}. Multiplying the averaged kernels cyclically gives exactly the Wilson integral."
  [p.266 l.15893-15898]. The one-step kernel "including half of each endpoint weight" is bounded, symmetric [l.15882-15892] and continuous.
(Q5) Slab operators. "Let a gauge-invariant cylinder F lie strictly inside a time slab of physical width 2s, centered at a lattice-site slice. ... Define B(F,s) by fixing the two transverse endpoint fields and integrating F against the Wilson action in the slab, with half
  of each endpoint weight." "Its adjoint is the slab operator for the conjugate of F reflected through the center slice". "Cyclic compositions of slab operators and intervening powers of T recover the cutoff expectations multiplied by Z." [p.266 l.15902-15911]
(Q6) Cell seminorm. Link seams: the cell side s is an odd number of cutoff steps, the centers are lattice sites [p.261 l.15600-15611]. z_{s,N,R}(F) = ( omega_{N,R}( prod_{i in cells} R_iF ) )^{(s/R)^4}. "The map R_i copies F by successive seam reflections and translations, with
  conjugation for each reflection. In each axis its orientation parity is the cell-index difference modulo two from the initial cell." [(23.9), p.261 l.15612-15622]
(Q7) Lemma 23.2. "Fix a family of physical cylinders O_N from section 22.1, with maximal engineering weight D, reference levels m_d, and reference labels |v| <= 1. Fixed finite linear combinations with uniformly bounded coefficients and all symmetry images are allowed. For every eps > 0,
  after the additional delays below, a centered cylinder in the link-seam tiling of side s = a_m satisfies (23.12) z_{a_m,N,R}(F_center) <= C_{eps,D} a_m^{-D-eps} uniformly for m >= max_d m_d, for sufficiently fine N at each fixed side so that the literal microscopic supports fit,
  and uniformly in admitted R." [p.262 l.15657-15665]. "At a fixed side, including m < m_d, the finite stopping level gives fixed finite constants." [p.263 l.15722-15723]
(Q8) Trace Hoelder, Lemma 23.3 [p.265 l.15830-15837]: |Tr(M_1...M_q)| <= prod ||M_i||_{p_i} if sum 1/p_i = 1. Complex powers: "Allow complex G_i with the same sum and positive real parts ... Define spectral powers of T to be zero on its kernel." [p.267 l.15944-15949]
(Q9) Corollary 29.4. "Fix any prescribed period R and finite tuple of field labels. The cutoff Wilson moments G^N_R have a common smooth periodic limit G_R on configurations of points distinct modulo R. ... the multilinear interpolants ... converge, along the full mesh sequence, uniformly on each
  compact subset of this domain ... The same convergence holds along any sequence of lattice configurations tending to a separated point, with cutoff indices tending to infinity." [p.326 l.19495-19505]
(Q10) Volume limit. "From every strictly increasing sequence of the prescribed periods one can select a common subsequence R_k -> inf such that (3.6) exists for every finite label list and every compact smooth separated test." [Theorem 4.2(2), p.22 l.1221-1223]. Proposition 69.1: "Along this subsequence
  the fixed-period kernels converge to the unselected correlations uniformly on every compact set of mutually distinct points in (R^4)^n, for each finite field tuple of length n." [p.573 l.33607-33609]
(Q11) Phases. "Let mu be the probability measure representing the vector state of Omega." "For every separated whole word A, S(A) = (Omega, M_A Omega) = int_X alpha(M_A) dmu(alpha)", S_alpha(A) = alpha(M_A), X compact and metrizable [p.381 l.22680-22690]
(Q12) "(44.3) ||I^o_A(a)|| <= C a^{-K} (0 < a < 1)", I^o_A(a) the slab operator of width 2a with the point in the center [p.383 l.22788-22794]. (45.1): F_{A_1...A_n}(z,x) = <Omega, I^o_{A_1}(a) prod_j e^{-(y_{j+1}-y_j-2a)H + i(t_{j+1}-t_j)H} U(x_{j+1}-x_j) I^o_{A_{j+1}}(a) Omega>, z = t+iy; on t = 0 it is S(A_1(y_1,x_1)...A_n(y_n,x_n)).
  (45.2) |F| <= C ( min{1, min_j (y_{j+1}-y_j)} )^{-K_word}, "uniform in all real times and spatial positions" [p.384 l.22817-22842]. "The slab estimate has the same constants in every phase, so the bound is independent of alpha in X. At fixed spatial positions the continuation is also continuous in alpha." [p.384 l.22843-22844]
(Q13) Stress tensor. "choose the conserved tensor T of Corollary 31.1, represented by a fixed real weight-four reference label" [p.332 l.19895-19896]; normalised by one constant and an average over O(4) of labels in Theorem 36.1 [p.350 l.20875-20880]; so T^E_{41} is an element of the real form of W_{<=4} = E^ref_{4,C}/N_4.
  Proposition 46.4: 0^ = 4, j^ = j, zeta_0 = -i, zeta_j = 1, T^M_{alpha beta} = - zeta_alpha zeta_beta Phi_{T^E_{alpha^ beta^}}, "a Hermitian covariant tensor field" with the charges (46.14) [p.396 l.23497-23532]. So T^M_{01} = i Phi_{T^E_{41}}.
(Q14) "Partition bounds at a fixed level. Fix m, factor out the actual scalar v_m, and write n_m = |Lambda_m| = (R/a_m)^4 ... The remaining integral against product probability Haar lies between e^{-C_m n_m} and e^{C_m n_m}", C_m "uniform over finer cutoffs and admitted periods" [p.197 l.11870-11876].
  "The per-site scalar v' retains the actual normalization; the theorem makes no thermodynamic or large-volume assertion about it." [p.47 l.2615-2616]

### 1.2 Quoted from BB (one referee: work/referee/BB_report.md, verdict "No false step in sections 3 and 4")

(BB1) Section 3. For one bare coupling let Z(n) = Z(n_0,...,n_3) be the partition function of the torus with n_i sites per side (n_i >= 3), f = inf_n log Z(n)/(n_0n_1n_2n_3), e(n) = log Z(n) - n_0n_1n_2n_3 f >= 0. Then e/n_i is nonincreasing in n_i, e is symmetric, and for w = (n_1,n_2,n_3):
   log lambda_1(w) = |w| f + k(w), 0 <= k(w) <= e(n;w)/n, 0 <= log M(n;w) <= e(n;w).                                                                                  (1.1)
  Step 4 of the proof of Theorem 3: e(u,L,L,L) <= (1-3u/L)^{-1} log M(u;L,L,L) for u < L/3.                                                                              (1.2)
(BB2) Theorem 5(c) with 2(b), in the form P4, S1 of BB_report: under V1-V6 in each phase, B1-B3 and B4', for eps in (0,1) there are u_0 = u_0(eps,p,C_F), c_BB = c_BB(eps,p,v) > 0 such that for every u >= u_0 and every mu_0 in [u^{-eps/8},1]:
  either lambda{a : spec(H_a) meets (0,u^{-1-eps})} < mu_0, or liminf_L (u/L)^3 log Tr e^{-uH_L} >= c_BB mu_0^8 u^{-eps}. (BB itself has this with an unspecified dependence of u_0, c on a fixed mu_0; this weaker form is enough if mu_0 is kept fixed.)
  V1-V6 hold in every phase of the text with C_F, p independent of the phase (BB section 1, last paragraph; quotations checked in section 4 of BB_report).
Three points of BB_report concern the box axioms, and all are respected here. P1: all boxes must be compared at ONE bare coupling; here everything belonging to the box R_k is at beta_N(R_k). P2: the trace is needed only for t >= u, and translations by a dense subgroup suffice.
P7: for Gibbs states H_L must be complete; here H_L is spanned by the limits of ALL lattice eigenvectors, and Tr e^{-LH_L} = lim_N M(L/a_N;(L/a_N)^3).

### 1.3 Notation

- Period L = R_k, spacing a = a_N, bare coupling beta = beta_N(L). All lengths are physical (a_0 = 1) unless "sites" or "steps" are mentioned. n = L/a (divisible by 4). L/a_m is divisible by 4 and a_m/a_N is odd for N >= m.
- (Schedule.) For every eps' > 0 there is c(eps') > 0: the largest a_m <= sigma satisfies a_m >= c(eps') sigma^{1+eps'}, 0 < sigma <= 1 (and the same with a_m < sigma).                       (1.3)
  Proof. m = 0 only if sigma = 1. Otherwise a_{m-1} > sigma and a_m = a_{m-1}/L_m >= c a_{m-1}^{1+eps'} by (Q1). []
- e_0 = time direction, e_1, e_2, e_3 space. (The text calls the time coordinate x_4; by H-symmetry this is a matter of names.) T_w, lambda_1(w), M(n;w) as in SETUP.md. T_w has a continuous kernel on a compact group and T_w >= 0, so it is trace class (Mercer).
  (Q4), (Q5) use nothing about the lengths of the other three sides; we use them on every torus, in every direction.
- Gamma = U_m a_m Z^3/LZ^3, a dense subgroup of the space torus. |x|_L = distance of x in R to LZ.
- THE FIELD. Let v be a real label in E^ref_4 in the class T^E_{41} (Q13). N_4 is invariant under H, and rho(theta) T^E_{41} = -T^E_{41} (one time index). Replace v by (v - rho(theta)v)/2: same class, real, and rho(theta)v = -v EXACTLY. v is chosen once, after the extraction R_k, and does not depend on N and k.
  F_N := O_N(v;0). m_* := a fixed integer >= 1, not smaller than the reference level(s) of the label v (max_d m_d in (Q7)). C_1 := a constant with
        z_{s,N,L}(O_N(rho(sigma)v;0)) <= C_1 s^{-17/4}   for s = a_m, m >= m_*, sigma in H, N >= N_0(m,L)     ((Q7) with D = 4, eps = 1/4); C_1 does not depend on m and L.                    (1.4)
  Below, the width s of a layer that contains the field is always one of the a_m with m >= m_*. In (1.3) one may take only such m (c(eps') then depends also on m_*).

## 2. Statements

**(AB) with constants (t_0, l_0, K)** (t_0, l_0 in U_m a_mZ; at a given spacing a_N and bare coupling): e(n) <= K a_N^4 n_0n_1n_2n_3 for every torus with one side >= t_0 and three sides >= l_0.

**Theorem A.** Let S be a hierarchy of Theorem 4.2 of the text with periods R_k -> inf, and let KK be an infinite set of k with R_k >= max(3t_0, l_0). Assume: for every k in KK, (AB) with constants (t_0,l_0,K) holds at the bare coupling beta_N(R_k) for infinitely many N; t_0, l_0, K do not depend on k and N.
Then for L in {R_k : k in KK} there are H_L, q_L with
 B1  H_L >= 0 with discrete spectrum, inf spec H_L = 0, Tr e^{-tH_L} <= liminf_N M(t/a_N;(L/a_N)^3;beta_N(L)) for every t > 0 (N in the infinite set just named, t in a_NZ), Tr e^{-tH_L} <= e^{KtL^3} for t >= t_0; H_L commutes with a unitary representation of Gamma, x -> U(x);
 B2  a hermitian form q_L(0), ||P_y q_L(0) P_y|| <= C_3 (1+y)^5 with C_3 independent of L; q_L(x) = U(x) q_L(0) U(x)^{-1};
 B3  q_L(h,x) q_L(k,y) = q_L(k,y) q_L(h,x) on D_L if x,y in Gamma and dist(x,y) > 140 |s-t| for s in supp h, t in supp k;
 B4' with tau_L = L: |omega_L(q_L(h_1)...q_L(h_J))| <= C_J prod ||h_j||_(5J+1) for L >= 2J, and omega_L(q_L(h_1)...q_L(h_J)) -> int dmu(alpha) omega_alpha(q_alpha(h_1)...q_alpha(h_J)), q_alpha = T^M_{01} in the phase alpha.
The Euclidean correlations of (H_L, q_L, omega_L) are the fixed-period correlations G_L of the text (Corollary 29.4). If K depends on k, everything remains true except that C_3 depends on L.

*What BB needs.* BB uses B1 only for the t of Lemma A (there t = u' >= u) and for tau_L = L; so finiteness of the trace for t >= t_0 = u suffices. It uses translations only to choose N points of the torus with mutual distances >= 5 v r_0 (4.5(d)); they can be chosen in Gamma. B2 may depend on L.

**Theorem B.** As in section 0.

## 3. The a-priori bound (point (a))

**Lemma 1.** (i) PROVED (from (BB1)). If u < L_0/3 and log M(u/a_N;(L_0/a_N)^3;beta) <= B, then (AB) holds at (a_N, beta) with t_0 = u, l_0 = L_0, K = (1-3u/L_0)^{-1} B/(u L_0^3).
(ii) PROVED relative to the text AND ML1/Lemma P1 of B_PROOF. There are an admitted period P_0 and K_0 such that (AB) holds with t_0 = l_0 = P_0, K = K_0 at the bare couplings beta_N(R_k), for all large k and all N.
Proof. (i) By (1.2) e(u,L_0,L_0,L_0) <= (1-3u/L_0)^{-1} B = K u L_0^3. By (BB1) e/(volume) is nonincreasing in every side and e is symmetric; so e <= K Vol for every torus with one side >= u and three sides >= L_0.
(ii) Let P_0 be an admitted period above the threshold of ML1 with U_0(P_0) small, beta = beta_N(R_k), R_k >= P_0. By Lemma P1 of B_PROOF the trajectory started at beta on the torus of any admitted period R' >= P_0 stays in the coupling bands. With the scalar v_0^N(R') of B_PROOF (4.1),
log Z(R'^4) = R'^4 v_0^N(R') + log Z^_0(R'), |log Z^_0(R')| <= C_0 R'^4 by (Q14), and |v_0^N(P_0) - v_0^N(R')| <= Lambda(P_0) by ML1 (c), (e) at ONE bare coupling. So log Z(P_0^4)/P_0^4 - log Z(R'^4)/R'^4 <= 2C_0 + Lambda(P_0) =: K_0. Let R' -> inf: by monotonicity log Z/(number of sites)
tends to its infimum f when all sides grow. So e(P_0^4) <= K_0 P_0^4, and monotonicity in every side gives the claim. []

*Which statement of the text gives (a)?* None alone. (Q14) bounds the unit-scale integral after the scalar v_0 has been taken out, and the text says that nothing is claimed about the scalar at large volume. R uses its Theorem 210 (two cubes), the bounds (540)-(543), (1692) and Lemma 502 at this place.
For Theorem B none of this is needed, because of (i): the hypothesis itself bounds all larger boxes. Observe how small K is there: K = (3/2) c mu_0^8 u^{-4-eps} (section 9).

## 4. Layers, chessboard on every torus, and the transfer from the cubic torus to the box (points (b), (c))

Let ell >= 3 be odd, s = ell a. A *layer* in direction i consists of the ell site slices with x_i = -(ell-1)/2, ..., (ell-1)/2 (in steps, about a site slice) and the links between them; consecutive layers are joined by one link: these are the link seams of (Q6). Let Phi be a bounded gauge invariant
function of links strictly between the two end slices, B_Phi the slab operator (Q5) with ell-1 steps, T = T_w the transfer matrix in direction i, w = the other three sides, and
        W(Phi) := T^{1/2} B_Phi T^{1/2},     W(1) = T^ell,     W(Phi)^* = W(Phi^+),     Phi^+ := complex conjugate of the reflection of Phi in the middle slice.
For functions Phi_j in consecutive layers j = 0..n-1 of a torus with n ell sites in direction i:  Z omega(Phi_0 Phi_1 ... Phi_{n-1}) = Tr W(Phi_0) W(Phi_1) ... W(Phi_{n-1});  a gap of g extra steps after layer j inserts T^g.      (4.1)

**Lemma 2 (chessboard on every torus with even numbers of cells). PROVED.** Let the torus have n_i ell sites in direction i, n_i even, and be tiled by the |n| = n_0n_1n_2n_3 cells of side s with link seams. Put z_n(F) := omega_n( prod_c R_cF )^{1/|n|} with R_c as in (Q6). This is well defined (the
expectation is >= 0), and |omega_n(prod_c F_c)| <= prod_c z_n(F_c) for bounded gauge invariant F_c strictly inside the cell c.
Proof. Direction i, layers Phi_j: by (4.1), Lemma 23.3 with all exponents n_i, and ||W(Phi)||_{n_i}^{n_i} = Tr (W(Phi)W(Phi)^*)^{n_i/2} = Z omega(Phi Phi^+ Phi Phi^+ ...) >= 0,
        |omega(prod_j Phi_j)| <= prod_j omega( Phi_j^{(i)} )^{1/n_i},   Phi_j^{(i)} = the array which has Phi_j in layer j and is continued by alternating reflection and conjugation in direction i.
Apply this with i = 0 to prod_c F_c, then with i = 1 to each of the resulting arrays, then i = 2, 3. The reflections in different directions commute, so the final arrays are prod_{c'} R_{c'}F_c. []

**Lemma 3 (transfer to larger tori). PROVED.** zeta_n(F) := ( Z(ell n) omega_n( prod_c R_cF ) )^{1/|n|} is nonincreasing in each (even) n_i. Consequently, if P = L/s is even and n_i >= P for all i, then z_n(F) <= z_{s,N,L}(F) exp( e(L^4) (s/L)^4 ), where e(L^4) is e of the cubic torus with side L.
Under (AB) (L >= t_0, l_0) the exponential is <= e^{K s^4}.
Proof. In direction i the bracket is Tr (W W^*)^{n_i/2} = ||W||_{n_i}^{n_i} for one operator W that does not depend on n_i. So bracket^{1/n_i} = ||W||_{n_i}, a Schatten norm, is nonincreasing in n_i. For the second claim: z_n = zeta_n Z(ell n)^{-1/|n|}, zeta_n <= zeta_{(P,P,P,P)}, log Z(ell n)/|n| >= ell^4 f and
log Z(L^4)/P^4 = ell^4 f + e(L^4)/P^4. []

**Lemma 4 (operator norm in the box). PROVED.** Let (AB) hold, L >= t_0, l_0, and let w be a space torus with sides in {L, 2L}. Let F be a cylinder at the center of a cell of side s = a_m, W(F) the layer operator on w (identity in the other cells). Then
        ||W(F)|| <= lambda_1(w)^{s/a} e^{K s^4} z_{s,N,L}(F).                                                                                                                (4.2)
Proof. For even 2q >= L/s: ||W(F)||_{2q}^{2q} = Tr (W(F)W(F)^*)^q = Z omega( 2q copies of F, F^+ in one time column ) <= Z(2q ell;w) z_{(2q,w/s)}(F)^{2q} by Lemma 2 with F_c = 1 in the other cells (z(1) = 1), and z_{(2q,w/s)}(F) <= e^{Ks^4} z_{s,N,L}(F) by Lemma 3 (L/s and 2L/s are even).
Take the 2q-th root and let q -> inf: ||.||_{2q} -> ||.||, Z(2q ell;w)^{1/2q} -> lambda_1(w)^ell. []
With (1.4): for the field and all its symmetry images, ||W(O_N(rho(sigma)v;x))|| <= lambda_1(w)^{s/a} C_2 s^{-17/4}, C_2 = C_1 e^K, for s = a_m, m >= m_*, N >= N_0(m,L), at every space point x.                                                  (4.3)

*Remarks.* (1) No limit and no property of the interaction enters Lemmas 2-4 except positivity of T in the four directions. Different insertions may use different tilings, since (4.2) concerns one operator; so only the CENTERED bound (23.12) is used.
(2) Point (b): (23.16) of the text, ||B||_{p} <= Z^{1/p} z*, p = L/(2s), gives only ||B|| <= lambda_1^{2s/a} M(L;L^3)^{2s/L} z*, a factor e^{2sKL^3} that depends on L. Lemma 3 removes it.
(3) Point (c): the field of the text is not a block average and has no flow time. It is a literal function of the links in a stencil of a fixed number of sites (Q2). For N >= N_0(m,L) it lies strictly inside the layer of width a_m about its anchor; to move it by g steps means to change the powers
of T on its two sides by +g and -g, with the same coefficients (Q2).

## 5. N -> infinity at fixed L: B1, B2

Fix k in KK, L = R_k, w = (L,L,L), and let N run through the infinite set of (AB). HH_N = gauge invariant slice functions, T^_N := T_w/lambda_1(w), U_N(x) = translation of the slice by x in Gamma_N := a_NZ^3/LZ^3 (Gamma = U_N Gamma_N). Let psi^N_1, psi^N_2, ... be orthonormal joint
eigenvectors of T^_N and U_N(x), x in Gamma_N, for the eigenvalues > 0 of T^_N (commuting operators, finite dimensional eigenspaces), complete in the closure of the range of T^_N and ordered so that the eigenvalues decrease; if there are only finitely many, continue the list with vectors of the kernel
of T^_N, E^N_p = inf. (Positive powers of T^_N and the operators W(F) = T^{1/2}B_F T^{1/2} vanish on this kernel and map into its complement, so it plays no role.)
        T^_N psi^N_p = e^{-a_N E^N_p} psi^N_p,  0 = E^N_1 <= E^N_2 <= ... <= infinity,      U_N(x) psi^N_p = chi^N_p(x) psi^N_p.
Since t_0 is a multiple of a_N for large N, (1.1) and (AB) give
        p e^{-t_0 E^N_p} <= sum_{p'} e^{-t_0E^N_{p'}} = M(t_0/a_N; w) <= exp(e(t_0,L,L,L)) <= A_L := e^{K t_0 L^3}.                                                                (5.1)
So for t > t_0:  sum_{p>r} e^{-tE^N_p} <= sum_{p>r} (A_L/p)^{t/t_0} -> 0 as r -> inf, uniformly in N.                                                                             (5.2)
For s = a_m, m >= m_*, put W^_N(s) := lambda_1(w)^{-s/a_N} W(F_N), w^N_{pp'}(s) := <psi^N_p, W^_N(s) psi^N_{p'}>. By (4.3) ||W^_N(s)|| <= C_2 s^{-17/4} for N >= N_0(m,L). For m' > m the difference (a_m - a_{m'})/(2a_N) is an integer (both quotients are odd), and F_N lies in the thinner layer, so
        W^_N(a_m) = T^_N^{(a_m-a_{m'})/2a_N} W^_N(a_{m'}) T^_N^{(a_m-a_{m'})/2a_N},   w^N_{pp'}(a_m) = e^{-(a_m-a_{m'})(E^N_p+E^N_{p'})/2} w^N_{pp'}(a_{m'}).                       (5.3)
Moreover W^_N(s)^* = - W^_N(s): F_N is real, its reflection in the middle slice is O_N(rho(theta)v;0) = -F_N by (Q3) and the choice of v.                                        (5.4)

**Limit objects.** Choose a subsequence of N (depending on k) such that E^N_p -> E_p in [0,inf], chi^N_p(x) -> chi_p(x) for x in Gamma, w^N_{pp'}(a_m) -> w_{pp'}(a_m) for all p,p',m. (5.3) passes to the limit with e^{-inf} = 0; so w_{pp'}(a_m) = 0 if E_p or E_{p'} is infinite. Define
        I = {p : E_p < inf},  H_L (space) = l^2(I),  H_L = diag(E_p),  U(x) = diag(chi_p(x)) (x in Gamma),  W^(s) = (w_{pp'}(s))_{p,p' in I},
        <psi_p, q_L(0) psi_{p'}> := i e^{s(E_p+E_{p'})/2} w_{pp'}(s),   independent of s in {a_m : m >= m_*} by (5.3).
In short: e^{-sH_L/2} q_L(0) e^{-sH_L/2} = i W^(s). Put q_L(x) = U(x) q_L(0) U(x)^{-1}; it belongs in the same way to the cylinder i O_N(v;(0,x)) = i U_N(x)F_NU_N(x)^{-1}.

**B1. PROVED.** H_L >= 0, E_1 = 0. By Fatou sum_p e^{-tE_p} <= liminf_N sum_p e^{-tE^N_p} = liminf_N M(t/a_N;w), for every t > 0. For t >= t_0 the right side is <= exp(e(t,L,L,L)) <= e^{KtL^3}; in particular the spectrum is discrete. Each chi_p is a character of Gamma, so U is a unitary representation of Gamma, and it
commutes with H_L. For t > t_0 (5.2) gives convergence: Tr e^{-tH_L} = lim_N M(t/a_N;w). []

**B2. PROVED.** W^(s) is bounded by C_2 s^{-17/4} (every finite section is a limit of finite sections), and W^(s)^* = -W^(s) by (5.4); so q_L(0) is hermitian and ||P_y q_L(0) P_y|| <= e^{sy} C_2 s^{-17/4} for every s = a_m <= 1/(1+y), m >= m_*. Take the largest one; by (1.3) with (17/4)(1+eps') = 5 it is
>= c (1+y)^{-1-eps'}, so ||P_y q_L(0) P_y|| <= C_3 (1+y)^5. C_3 depends on C_1, K and the schedule, not on L. []

**Lemma 5 (traces and Gibbs state). PROVED.** Let s = a_m, m >= m_*, x_1..x_J in Gamma, g_j complex, Re g_j > 0, G := sum Re g_j > t_0. Then
        Tr prod_{j=1}^J [ U_N(x_j)W^_N(s)U_N(x_j)^{-1} T^_N^{g_j/a_N} ]   ->   Tr prod_{j=1}^J [ U(x_j)W^(s)U(x_j)^{-1} e^{-g_jH_L} ]     (absolutely convergent).                        (5.5)
Proof. Let Pi_r = projection on psi^N_1..psi^N_r. Replace one after the other each T^_N^{g_j/a_N} by Pi_r T^_N^{g_j/a_N}. By Lemma 23.3 with the exponents G/Re g_j for the powers (norm ||.||_{G/Re g_j} of T^_N^{g_j/a_N} = (sum_p e^{-GE^N_p})^{Re g_j/G}) and the operator norm for the W^_N(s), the total error is at most
(C_2 s^{-17/4})^J sum_j ( sum_{p>r} e^{-GE^N_p} )^{Re g_j/G} ( sum_p e^{-GE^N_p} )^{1-Re g_j/G}, which tends to 0 as r -> inf uniformly in N by (5.2). The same estimate holds for the limit objects. The truncated traces are finite sums of products of convergent numbers. []

*Consequence.* Let M_L := Tr e^{-LH_L} = lim_N M(L/a_N;w) in [1,inf) and omega_L(X) = M_L^{-1} Tr e^{-LH_L}X. For times t_1 < ... < t_J < t_1+L in U_m a_mZ, x_j in Gamma, and s = a_m smaller than all gaps t_{j+1}-t_j (t_{J+1} := t_1+L), (4.1) gives
omega_{N,L}( prod_j O_N(v;(t_j,x_j)) ) = [Tr T^_N^{L/a_N}]^{-1} Tr prod_j [ U_N(x_j)W^_N(s)U_N(x_j)^{-1} T^_N^{(t_{j+1}-t_j-s)/a_N} ]; the total free time is L - Js > t_0 for small s. With (5.5) and Corollary 29.4:
        i^J G_L((t_1,x_1),...,(t_J,x_J)) = M_L^{-1} Tr prod_j [ e^{-sH_L/2} q_L(x_j) e^{-sH_L/2} e^{-(t_{j+1}-t_j-s)H_L} ]   = "M_L^{-1} Tr q_L(x_1)e^{-(t_2-t_1)H_L}q_L(x_2)...q_L(x_J)e^{-(t_1+L-t_J)H_L}".                (5.6)
Both sides are continuous in the times, so (5.6) holds for all real t_1 < ... < t_J < t_1+L. Here G_L is the text's fixed-period kernel for the label v; it does not depend on the subsequence chosen above.
In the same way traces of products with fewer total free time make sense: a product A = prod_j [bounded . e^{-g_jH_L}] is a Hilbert-Schmidt operator if 2 sum Re g_j > t_0.                       (5.7)

## 6. B4' for the Gibbs state of the cubic torus

For complex zeta = (zeta_1..zeta_J), Re zeta_j > 0, sum zeta_j = L, put (all insertions at the space point 0)
        F_L(zeta) := M_L^{-1} Tr prod_{j=1}^J [ e^{-sH_L/2} q_L(0) e^{-sH_L/2} e^{-(zeta_j-s)H_L} ],    s = a_m < min_j Re zeta_j  (the value does not depend on s).
**Lemma 6 (uniform bound). PROVED.** Let L >= 2J and L >= 3t_0. Then |F_L(zeta)| <= C_J delta^{-5J}, delta := min(1, min_j Re zeta_j), with C_J independent of L, k and of Im zeta. F_L is holomorphic.
Proof. At finite N, with W = W(F_N) for the layer of width s: by Lemma 23.3 with the exponents L/s for the J layers and L/(Re zeta_j - s) for the powers (their inverses add up to 1),
        Z^{-1} |Tr prod_j [ W T^{(zeta_j-s)/a_N} ]| <= Z^{-1} prod_j ||W||_{L/s} ||T^{(zeta_j-s)/a_N}||_{L/(Re zeta_j-s)} <= Z^{-1} prod_j ( Z^{s/L} z_{s,N,L}(F_N) ) Z^{(Re zeta_j-s)/L} = z_{s,N,L}(F_N)^J <= (C_1 s^{-17/4})^J;
here ||W||_{L/s}^{L/s} = Z omega(L/s copies in one time column) <= Z z_{s,N,L}(F_N)^{L/s} (Lemma 2 on the cubic torus; this is (23.16) of the text). By (5.5) the bound passes to F_L (total free time L - Js >= L/2 > t_0). Take the largest a_m < delta and (1.3) with (17/4)(1+eps') = 5. []
No bound on partition functions enters here: Z cancels exactly, because the time period of the state is the period of the cubic torus.

**Lemma 7 (real time). PROVED.** Let h_1..h_J in C_c^inf(R), L >= 2J, L >= 3t_0, 0 < delta <= 1 and
        I_L(delta;h) := int prod_j h_j(t_j) F_L( delta+i(t_1-t_2), ..., delta+i(t_{J-1}-t_J), L-(J-1)delta+i(t_J-t_1) ) dt.
Then |I_L(delta;h)| <= C'_J prod_j ||h_j||_(5J+1), |I_L(delta;h) - I_L(delta';h)| <= C'_J |delta-delta'| prod_j ||h_j||_(5J+2), constants independent of L, and I_L(delta;h) -> omega_L(q_L(h_1)...q_L(h_J)) as delta -> 0.
Proof. Write m_delta(t) for the function F_L(...) under the integral; min Re zeta_j >= delta, so |m_delta(t)| <= C_J delta^{-5J} for all t. The operator i sum_j j d/dt_j maps delta+i(t_j-t_{j+1}) to 1 and L-(J-1)delta+i(t_J-t_1) to -(J-1); as F_L is holomorphic, d/d delta m_delta = i sum_j j (d/dt_j) m_delta.
Hence d/d delta I_L(delta;h) = I_L(delta;Dh), Dh := -i sum_j j dh/dt_j (h = prod h_j; I_L is defined in the same way for sums of products). Taylor's formula at delta = 1 with M = 5J+1:
        I_L(delta;h) = sum_{l<M} (delta-1)^l/l! I_L(1;D^l h) + int_1^delta (delta-x)^{M-1}/(M-1)! I_L(x;D^M h) dx,       |delta-x|^{M-1} |I_L(x;D^Mh)| <= x^{5J} C_J x^{-5J} ||D^M h||_{L^1}  (delta <= x <= 1).
This gives the first bound; the second follows by applying it to Dh. For the limit: conjugating with e^{it_jH_L},
        I_L(delta;h) = M_L^{-1} Tr e^{-(L-(J-1)delta)H_L} q_L(h_1) e^{-delta H_L} q_L(h_2) e^{-delta H_L} ... q_L(h_J).
By (0.2) of BB the diagonal matrix elements of the product of the q_L(h_j) and e^{-delta H_L} between psi_p are bounded by C(1+E_p)^{C} uniformly in delta and converge as delta -> 0, and L-(J-1) >= L/2+1 > t_0 makes the sum over p dominated by sum_p e^{-(L/2+1)E_p}(1+E_p)^C < inf. []

**Proposition 8 (B4'). PROVED (relative to (Q7), (Q9)-(Q12)).** Let L = R_k -> inf, k in KK. Then omega_L(q_L(h_1)...q_L(h_J)) -> int dmu(alpha) omega_alpha(q_alpha(h_1)...q_alpha(h_J)), with q_alpha = T^M_{01} = i Phi_{T^E_{41}} in the phase alpha.
Proof. 1. Let zeta_1..zeta_{J-1} > 0 be real, t_1 = 0, t_{j+1} = t_j + zeta_j. By (5.6) F_L(zeta_1..zeta_{J-1}, L-sum) = i^J G_L((t_1,0),...,(t_J,0)). The points are mutually distinct, so by Proposition 69.1 (Q10) this converges to i^J S(T^E_{41}(t_1,0)...T^E_{41}(t_J,0)); separated correlations of S depend only on the class of v.
2. By Lemma 6 the functions F_L(zeta_1..zeta_{J-1}, L-sum) are bounded on compact subsets of {Re zeta_j > 0, j < J}, uniformly in large L. By Vitali's theorem they converge there locally uniformly to a holomorphic F_inf, |F_inf| <= C_J delta^{-5J}.
3. In the phase alpha put F_alpha(zeta) := i^J times (45.1) with equal space points and (y_{j+1}-y_j) - i(t_{j+1}-t_j) = zeta_j. It is holomorphic, bounded by C delta^{-K_word} uniformly in alpha, continuous in alpha (Q12), and equals i^J S_alpha(...) at real zeta. So int F_alpha dmu(alpha) is holomorphic and equals F_inf at real zeta
(Q11: S(A) = int S_alpha(A) dmu(alpha) for words A at separated points), hence everywhere.
4. For fixed delta in (0,1]: I_L(delta;h) -> I_inf(delta;h) := int prod h_j(t_j) F_inf(delta+i(t_1-t_2),...,delta+i(t_{J-1}-t_J)) dt = int dmu(alpha) I_alpha(delta;h) (dominated convergence, h has compact support). By Lemma 7 the limit delta -> 0 is uniform in L, so
        lim_L omega_L(q_L(h_1)...q_L(h_J)) = lim_{delta->0} int dmu(alpha) I_alpha(delta;h).
5. The proof of Lemma 7 with K_word in place of 5J (and only J-1 variables zeta_j) bounds I_alpha(delta;h) and its Lipschitz constant in delta uniformly in alpha, and I_alpha(delta;h) -> omega_alpha(q_alpha(h_1)...q_alpha(h_J)) as delta -> 0 (Lemma 0 of BB and (44.3)). So the right side is int dmu(alpha) omega_alpha(...). []
The family alpha -> S_alpha is continuous on the compact metrizable space X, so it is a measurable family as required in B4'.

*Remarks.* Point (e): N -> inf first at fixed k (correlations: full sequence, Corollary 29.4; spectral data: a subsequence that may depend on k), then k -> inf along the text's extraction. No exchange of limits is used. Point (f): the normalisation of T_01 is fixed by the Ward identity only in the limit S. It enters
only through the choice of the label v, which does not depend on N and L; q_L is the field with this label at period L (coefficients N_{N,L}^{-1}v). No Ward identity at finite L is needed: BB uses in the box only B1-B4.

## 7. A positive transfer matrix along the diagonal of a (time, space) plane (point (d))

Fix a space direction nu; sites are (t,x,y), x the coordinate in direction nu, y the other two, all in steps in this section. Height h(t,x,y) = t+x. d_+ = e_0+e_nu has height 2, d_- = e_0-e_nu has height 0. n = L/a, divisible by 4. Two tori Z^4/Lam with n^4 sites:
- straight: Lam_str = n Z^4;
- tilted:   Lam_til generated by (n/2)d_+, n d_-, and n times the other two unit vectors.
In both the period vectors of height 0 form the same group Lam_0 = <n d_-, n e_{nu'}, n e_{nu''}>, and the heights of the period vectors are the multiples of n. (n^2 = |det(((n/2,n/2),(n,-n)))| sites per plane.)
Links in the directions 0 and nu go from height h to h+1 ("strip links"); links in the other two directions lie in a slice Sig_h = {height h}/Lam_0 ("transverse"). Plaquettes:
 (P1) transverse plaquettes, in a slice; (P2) one side in direction 0 or nu, the other transverse: in one strip; (P3) plaquettes P in the plane (0,nu): corners p, p+e_0, p+e_nu, p+d_+ with p in Sig_{h-1}: "centered at height h". Let A_P = the holonomy of the UPPER path p+e_0 -> p+d_+ -> p+e_nu
 (links of the strip h,h+1) and B_P = that of the LOWER path p+e_0 -> p -> p+e_nu (links of the strip h-1,h). The holonomy of P based at p+e_0 is A_P B_P^{-1}.
**The cut.** phi(U) := exp(-beta s(U)) = sum_lam c_lam chi_lam(U) with c_lam >= 0 (power series of exp((beta/d) Re tr U), products of characters are sums of characters), c_lam = c_{conj lam}, rapidly decreasing (phi is smooth). Put kap := sum_lam (c_lam d_lam)^{1/2} chi_lam: continuous, real, kap(g^{-1}) = kap(g).
Because int chi_lam(Ag^{-1}) chi_mu(gB^{-1}) dg = delta_{lam,mu} chi_lam(AB^{-1})/d_lam,
        phi(AB^{-1}) = int_G kap(A g^{-1}) kap(g B^{-1}) dg.                                                                                                             (7.1)
**Spaces and strips.** FF_h := L^2( transverse links of Sig_h ; one variable g_P in G for each plaquette P of type (P3) centered at height h ), product Haar measure. For (X,g) at height h and (X',g') at height h+1
        S_h(X,g|X',g') := rho(X)^{1/2} rho(X')^{1/2} int prod_{strip links} dU  prod_{(P2) in the strip} phi(U_Q)  prod_{P centered at h} kap(A_P g_P^{-1})  prod_{P' centered at h+1} kap(g'_{P'} B_{P'}^{-1}),        (7.2)
rho(X) = product of phi over the (P1) plaquettes of the slice. The kernel is real, bounded and continuous; S_h : FF_{h+1} -> FF_h is Hilbert-Schmidt. Translation by a lattice vector b is a unitary V_b : FF_h -> FF_{h+h(b)}, V_bS_h = S_{h+h(b)}V_b. Put
        D_h := S_h S_{h+1} V_{d_+} : FF_h -> FF_h,      so D_h^m = S_h S_{h+1} ... S_{h+2m-1} V_{m d_+}.

**Lemma 9. PROVED.** (a) Z(n,n,n,n) = Tr( D_h^{n/2} V ), V := V_{(n/2)d_-} unitary on FF_h, commuting with D_h; and Z_til = Tr D_h^{n/2}, Z_til the partition function of the tilted torus. (b) D_h = S_h S_h^* >= 0; D_h is trace class.
(c) Z_til = Tr( T_{w'}^{n/2} U ) <= Z(n/2;2n,n,n), w' = (2n,n,n) (2n in direction nu), U = translation of the slice by n/2 in direction nu.
Proof. (a) Multiply the kernels of S_h ... S_{h+n-1}, identify the slice h+n with the slice h by a period vector b of height n, and integrate: each strip link and each transverse link occurs once, transverse weights are rho^{1/2}rho^{1/2}, and the g-integrals give the weights of the (P3) plaquettes by (7.1). So the partition
function of Z^4/Lam is Tr S_h...S_{h+n-1}V_b. For Lam_til take b = (n/2)d_+; for Lam_str take b = n e_0 = (n/2)d_+ + (n/2)d_-.
(b) Let RR be the reflection (t,x,y) -> (h+1-x, h+1-t, y), a lattice symmetry in H up to a translation. It maps height h' to 2(h+1)-h', fixes Sig_{h+1} pointwise, and on Sig_{h+2} it coincides with the translation by -d_+ (if t+x = h+2, then h+1-x = t-1, h+1-t = x-1). It maps the strip (h+1,h+2) onto the strip (h,h+1).
S_{h+1}V_{d_+} has the kernel S_{h+1}(X',g'|(X,g) moved by d_+). Change the integration variables (strip links of (h+1,h+2)) by RR; Haar measure is invariant under inversion, phi and kap are central and invariant under inversion. (P2) plaquettes go to (P2) plaquettes. For P centered at h+1 the points p+e_0, p+e_nu are fixed and
the upper path goes to the lower path, so kap(A_P g'_P^{-1}) becomes kap(B_P g'_P^{-1}) = kap(g'_P B_P^{-1}). For P' centered at h+2 with lowest corner p' (height h+1, fixed) the lower path p'+e_0 -> p' -> p'+e_nu goes to p'-e_nu -> p' -> p'-e_0, the upper path of the plaquette P'-d_+ centered at h, from its corner "+e_0" to its
corner "+e_nu"; so kap(g_{P'}B_{P'}^{-1}) becomes kap(g A^{-1}) = kap(A g^{-1}) for that plaquette. Altogether the kernel is S_h(X,g|X',g'). As it is real, S_{h+1}V_{d_+} = S_h^*.
 [The same in coordinates, for a quick check. Label the sites of Sig_h by (x,y) mod n and a (P3) plaquette by its lowest corner; U_0(x,y), U_nu(x,y) are the strip links that start at the site (x,y) of the lower slice. Then for P centered at h and P' centered at h+1
        A_P(x) = U_nu(x)U_0(x+1)^{-1},   B_{P'}(x) = U_0(x)^{-1}U_nu(x),   V_{d_+} = the shift x -> x+1,   and the substitution is   U~_nu(x,y) = U_0(x,y)^{-1},  U~_0(x+1,y) = U_nu(x,y)^{-1}.
 So A~(x) = B(x), B~(x+1) = A(x), and the (P2) plaquettes U~_0(x+1,y) X_j(x,y) U~_0(x+1,y+j)^{-1} X'_j(x+1,y)^{-1} and U_nu(x,y) X'_j(x+1,y) U_nu(x,y+j)^{-1} X_j(x,y)^{-1} are conjugate up to inversion; likewise with 0 and nu exchanged. The two INTEGRANDS agree at every point.]
(c) Read the tilted torus with e_0 as time. Lam_til contains 2(n/2)d_+ - n d_- = 2n e_nu; its elements with time component 0 are generated by 2n e_nu, n e_{nu'}, n e_{nu''}, and the smallest positive time component is n/2, that of (n/2)d_+ = (n/2)e_0 + (n/2)e_nu. So Z_til = Tr(T_{w'}^{n/2}U), and |Tr(T^{n/2}U)| <= Tr T^{n/2}. []

**Insertions.** Let ell >= 1, Phi a bounded function of the links strictly between the heights c-ell and c+ell. B^d(Phi) := (the integral of S_{c-ell}...S_{c+ell-1} with Phi inserted) V_{ell d_+} on FF_{c-ell}. So B^d(1) = D^ell. By the argument of (b) with the reflection RR_c: (t,x,y) -> (c-x,c-t,y),
        B^d(Phi)^* = B^d(Phi^#),   Phi^# := complex conjugate of Phi o RR_c.    RR_c fixes every point of height c.                                                                                    (7.3)
Let Phi_1..Phi_J sit in disjoint slabs with centers c_1 < ... < c_J < c_{J+1} := c_1+n and half-width ell, all c_j of the same parity, g_j := (c_{j+1}-c_j)/2 - ell >= 0. Transport all slabs to the first one by powers of V_{d_+}. Then
        Z omega_str( prod_j Phi_j ) = Tr( B_1 D^{g_1} B_2 D^{g_2} ... B_J D^{g_J} V ),     B_j := B^d( Phi_j translated by -((c_j-c_1)/2) d_+ ),     sum_j (ell+g_j) = n/2.                                  (7.4)
Moving Phi_i by r d_+, r an integer, does not change B_i; it changes g_{i-1} to g_{i-1}+r and g_i to g_i-r.                                                                                         (7.5)

**Lemma 10 (norm of a diagonal slab). PROVED.** Let (AB) hold, L >= max(3t_0,l_0). Let F = O_N(rho(sigma)v;p_0), sigma in H, lam = a_m, ell = lam/a (odd), s = a_{m'} <= lam/3, m' >= m_*, N >= N_0(m',L), kq := L/(2 lam) (an even integer). Then for the slab with center c = h(p_0)
        ||B^d(F)||_{kq} <= C_F ( e^{n^4 f + 2KL^4} )^{1/kq},     C_F := C_2 s^{-17/4}.                                                                                                       (7.6)
Proof. kq slabs of ell D-steps fill kq ell = n/2 D-steps, so by (7.3) and Lemma 9(a) (tilted torus) ||B^d(F)||_{kq}^{kq} = Tr( B^d(F)B^d(F)^* )^{kq/2} = Z_til omega_til( prod_{j=0}^{kq-1} F_j ), F_j = O_N(rho(sigma_j)v; p_0 + j ell d_+) with sigma_j in H (p_0 is fixed by RR_c, F is real, (Q3)).
In the reading of Lemma 9(c) these are cylinders at the times t(p_0) + j ell, j = 0..kq-1, one in each of kq layers of width s, consecutive layers separated by ell - s/a > 0 extra steps:
        Z_til omega_til(prod F_j) = Tr( prod_j [ W(F_j) T_{w'}^{ell-s/a} ] U ) <= prod_j ||W(F_j)|| . || T_{w'}^{ell-s/a} ||_{kq}^{kq} <= ( lambda_1(w')^{s/a} C_F )^{kq} lambda_1(w')^{kq(ell-s/a)} M( kq(ell-s/a); w' )
by (4.3) on w' = (2L,L,L). The powers of lambda_1(w') add up to n/2. By (1.1) and (AB): log lambda_1(w')^{n/2} = n^4 f + (n/2)k(w') <= n^4 f + e(n/2;w') <= n^4f + KL^4, since L/2 >= t_0, L >= l_0; and log M(kq(ell-s/a);w') <= e(...) <= KL^4, since its time length is (L/2)(1-s/lam) >= L/3 >= t_0. []

**Lemma 11 (analyticity in diagonal displacements). PROVED.** Let (AB) hold at the bare coupling beta_N(L) for infinitely many N, L >= max(3t_0,l_0). Let P_1..P_J be points of (R/LZ)^4 (physical units), tau = + or -, h_j := t_j + tau x_j, and |h_i-h_j|_L >= Delta > 0 for i != j, Delta <= L/2. Let b = e_0 + tau e_nu.
Then for each i the function u -> G_L(P_1,...,P_i+ub,...,P_J) (labels rho(sigma_j)v with any sigma_j in H at the points, below always v; u real, |u| < 15 Delta/32) extends to a holomorphic function on the disk |u| < 15 Delta/32, bounded by a constant B_* depending on (L,Delta,J) and the constants of (AB), (1.4), but not on the points.
Proof. tau = -: reflect the direction nu, a symmetry of the Wilson measure, which only changes the labels to other images of v (Q3). Let tau = +. Let lam = a_m be the largest a_m <= Delta/32 and s = a_{m'}, m' := max(m+1,m_*); so s <= lam/3.
First let the P_j have coordinates (t_j,x_j) in 2a_{m''}Z for some m''. For N >= m'' the heights in steps are even, all differences c_{j+1}-c_j are even, and with ell = lam/a the g_j are integers with a g_j >= Delta/2 - lam >= 15 Delta/32. Define
        Phi_N(u) := Z^{-1} Tr( ... B_{i-1} D^{g_{i-1}+u/a} B_i D^{g_i-u/a} ... V ).
For |u| < 15 Delta/32 - 2a the exponents have real parts >= 2, D is trace class and D^g is holomorphic in g in the trace norm for Re g > 1; so Phi_N is holomorphic. By (7.4), (7.5) it equals omega_{N,L}(prod O_N(v;...)) at the points P_i+ub if u is in aZ. Trace Hoelder with the exponents kq = L/(2lam) for the slabs and (n/2)/Re(...) for the powers
of D (the inverses add up to (2/n) sum(ell+g_j) = 1), (7.6) and Tr D^{n/2} = Z_til <= exp(n^4 f + KL^4) (Lemma 9(c), (AB)), Z >= e^{n^4 f}, V unitary:
        |Phi_N(u)| <= Z^{-1} C_F^J e^{n^4f+2KL^4} <= C_F^J e^{2KL^4} =: B_*,     C_F = C_2 s^{-17/4}.                                                                                    (7.7)
By Montel a subsequence of Phi_N converges locally uniformly on the disk; at real u the limit is G_L(...,P_i+ub,...) by Corollary 29.4 (lattice configurations tending to a separated point). General points: approximate them by points of this kind (with Delta replaced by Delta(1-eps'')), use Montel again and the continuity of G_L, and let eps'' -> 0. []

## 8. B3: finite speed

**Lemma 12 (separate analyticity on real slices gives joint analyticity; first half of R Lemma 227). PROVED.** Let Phi be continuous on [-rho,rho]^2. Suppose for every real v0 in [-rho,rho] the function Phi(.,v0) extends to a holomorphic function on |u| < 4rho bounded by B, and for every real u0 in [-rho,rho] the function
Phi(u0,.) extends in the same way. Then Phi extends to a holomorphic function on {|u| < rho, |v| < rho}, bounded by 150 B.
Proof. g(th,ph) := Phi(rho cos th, rho cos ph) is continuous on the torus, even in th and in ph. For real ph the function g(.,ph) is holomorphic and bounded by B for |Im th| <= 2, since |cos th| <= cosh 2 < 4. Shifting the contour of the th-integral, its Fourier coefficients satisfy |g^(j,l)| <= B e^{-2|j|}; likewise <= B e^{-2|l|}.
So g = sum_{j,l in Z} g^(j,l) cos(j th) cos(l ph) = sum g^(j,l) T_{|j|}(u/rho) T_{|l|}(v/rho), |g^(j,l)| <= B e^{-2 max(|j|,|l|)}. If z = cos(a+ib) then |z|^2 = cos^2 a + sinh^2 b; so |z| <= 1 implies |b| <= eta := arsinh 1 = 0.8814 and |T_j(z)| <= e^{eta j}. There are 8M pairs with max(|j|,|l|) = M >= 1, so the series is
bounded by B (1 + sum_M 8M e^{-(2-2 eta)M}) <= 143 B on the closed bidisk and converges uniformly. []

**Lemma 13 (Gram; first half of R Lemma 934). PROVED.** Let XX be a Hilbert space, 0 < rho_0, V : (-rho_0,rho_0)\{0} -> XX, and K holomorphic and bounded by B_1 on |s'|,|s| < rho_0 with <V(s'),V(s)> = K(s',s) for real s,s' != 0. Then V extends to a holomorphic function on |s| < rho_0 with values in XX.
Proof. ||V(s)-V(s')||^2 = K(s,s)-K(s,s')-K(s',s)+K(s',s') -> 0 as s-s' -> 0, so V extends continuously to s = 0, and the identity holds for all real s,s'. Applying the same to difference quotients, V is C^inf on (-rho_0,rho_0) and <V^{(j)}(s'),V^{(l)}(s)> = d_{s'}^j d_s^l K(s',s). By Cauchy ||V^{(j)}(0)||^2 <= (j!)^2 B_1 rho_0^{-2j}.
So V~(s) := sum_j s^j V^{(j)}(0)/j! is holomorphic on |s| < rho_0. For real s, s': <V(s'),V~(s)> = sum_j (s^j/j!) d_s^jK(s',0) = K(s',s) = <V(s'),V(s)>, and both V(s) and V~(s) lie in the closed span of the values of V. So V~ = V on the real interval. []

**Proposition 14 (B3). PROVED (relative to (Q3)-(Q9)).** Let L = R_k, k in KK (only (AB) at this one L is used; the size of K is irrelevant). Let x,y in Gamma, r := max_nu |x_nu-y_nu|_L > 0. Then, with q_L(t,x) := e^{itH_L}q_L(x)e^{-itH_L},
        <psi_p, [q_L(t_1,x), q_L(t_2,y)] psi_{p'}> = 0   for |t_1-t_2| < r/80, as distributions, for all p,p' in I;                                                                      (8.1)
hence q_L(h,x)q_L(k,y) = q_L(k,y)q_L(h,x) on D_L if dist(x,y) > 140|s-t| for all s in supp h, t in supp k (dist = euclidean distance on the torus).
Proof. *Step 1: four points.* Let the maximum be attained in direction nu; by translation x_nu = 0, y_nu = r or -r, r in (0,L/2]. We write the case +r; for -r exchange the roles of t+x_nu and t-x_nu below. Put b_- := L/4 if r <= 3L/8, b_- := L/8 if r > 3L/8, b_+ := L/2 - b_-. For real s, 0 < |s| < L/16, let
        V(s) := e^{-b_-H}q(x)e^{-sH}q(y)e^{-(b_+-s)H}  (s > 0),      V(s) := e^{-(b_--|s|)H}q(y)e^{-|s|H}q(x)e^{-b_+H}  (s < 0)          (H = H_L, q = q_L):
the operator of the time interval [-b_-,b_+] with q(x) at time 0 and q(y) at time s. More exactly each q is written as e^{s_0H/2}(e^{-s_0H/2}qe^{-s_0H/2})e^{s_0H/2} with s_0 = a_m small, as in (5.6); V(s) is Hilbert-Schmidt by (5.7), since 2(b_-+b_+) = L > t_0. By (5.6), for real s,s' != 0,
        Tr V(s')^*V(s) = M_L G_L(P_1,P_2,P_3,P_4),   P_1 = (0,x), P_2 = (s,y), P_3 = (-2b_-,x), P_4 = (-2b_--s',y)   (times mod L; i^4 = 1).                                                    (8.2)
[V(s')^* is the operator of the interval reflected at -b_-; for example for s,s' > 0 the trace is Tr e^{-(b_+-s')H}q(y)e^{-s'H}q(x)e^{-2b_-H}q(x)e^{-sH}q(y)e^{-(b_+-s)H}.]
*Step 2: heights.* At s = s' = 0 the numbers t+x_nu of the four points are 0, r, -2b_-, r-2b_-, and the numbers t-x_nu are 0, -r, -2b_-, -r-2b_-. In both cases the differences are r, 2b_-, r-2b_-, r+2b_- up to sign. Their distances to LZ are >= r/4:
 if r <= 3L/8 (2b_- = L/2): r; L/2; L/2-r >= L/8 >= r/3; L/2-r. If 3L/8 < r <= L/2 (2b_- = L/4): r; L/4 >= r/2; r-L/4 > L/8 >= r/4; |r+L/4|_L = 3L/4-r >= L/4.
*Step 3: moving y along two diagonals.* Fix a real s' with |s'| <= r/64 and let Phi(u,v0) := G_L(P_1, P_2 + u(e_0+e_nu) + v0(e_0-e_nu), P_3, P_4) with P_2 = (0,y). For real v0 the number t+x_nu of the second point at u = 0 is r, independent of v0, and the four numbers t+x_nu have mutual distances >= r/4-r/64 = 15r/64. So by Lemma 11 (tau = +) Phi(.,v0)
extends holomorphically to |u| < (15/32)(15r/64), in particular to |u| < r/10, bounded by B_*. For real u the number t-x_nu of the second point at v0 = 0 is -r, independent of u, and Lemma 11 (tau = -) gives the same for Phi(u,.). Lemma 12 with rho = r/40: Phi is holomorphic and bounded by 150B_* on |u|,|v0| < r/40.
At u = v0 = s/2 the second point is (s,y). So for every real s', |s'| <= r/64, the function s -> G_L(P_1,P_2(s),P_3,P_4(s')) extends holomorphically to |s| < r/20, bounded by 150B_*. The same argument with P_4 moving and P_2 = (s,y) fixed, |s| <= r/64, gives the extension in s' to |s'| < r/20.
Lemma 12 once more, with rho = r/80 <= r/64: M_LG_L is the restriction to real s,s' of a function K(s',s) holomorphic and bounded on |s'|,|s| < rho_0 := r/80.
*Step 4.* By Lemma 13 (XX = Hilbert-Schmidt operators) V extends to a holomorphic function on |s| < rho_0. Let p,p' in I and f(s) := e^{b_-E_p+b_+E_{p'}} <psi_p,V(s)psi_{p'}>, holomorphic on |s| < rho_0. For real s
        s > 0:  f(s) = A_+(s) := sum_{p''} q(x)_{pp''} e^{-s(E_{p''}-E_{p'})} q(y)_{p''p'},          s < 0:  f(s) = A_-(s) := sum_{p''} q(y)_{pp''} e^{s(E_{p''}-E_p)} q(x)_{p''p'}.
By B2 sum_{E_{p''} <= z}|q(x)_{pp''}|^2 <= C(1+z)^{10} for z >= E_p, so A_+ is holomorphic for Re s > 0 and A_- for Re s < 0; hence f = A_+ on the right and f = A_- on the left half of the disk. Let phi in C_c^inf(-rho_0,rho_0). As eps -> 0+
        int f(i th)phi(th)dth = lim int A_+(eps+i th)phi(th)dth = sum_{p''} q(x)_{pp''}q(y)_{p''p'} int e^{-i th(E_{p''}-E_{p'})}phi(th)dth = int <psi_p, q(0,x)q(-th,y)psi_{p'}> phi(th)dth,
and from the left = lim int A_-(-eps+i th)phi(th)dth = int <psi_p, q(-th,y)q(0,x)psi_{p'}> phi(th)dth (the integrals over th decay faster than any power of E_{p''}, so the sums converge absolutely). This is (8.1) for t_1 = 0; conjugation with e^{it_1H} gives (8.1) for all t_1.
*Step 5.* dist(x,y) <= 3^{1/2} r, so dist(x,y) > 140|s-t| implies |s-t| < 3^{1/2}r/140 < r/80. Smearing (8.1) gives <psi_p,[q(h,x),q(k,y)]psi_{p'}> = 0 for all p,p'. By (0.2) of BB both products are continuous from D_L (norms ||B^j . ||) to H_L, and the finite linear combinations of the psi_p are dense in D_L in all these norms. []

*Remark.* The constant 140 is what this argument gives without optimisation; the true value should be 1. BB needs only that v is the same for all L.

## 9. Proofs of Theorems A and B

**Theorem A. PROVED (relative to the quotations (Q1)-(Q13) of the text and to (AB)).** B1, B2: section 5. B3: Proposition 14. B4': Lemmas 6, 7 (bound), Proposition 8 (limit). []
With Lemma 1(ii): for ALL large k and without any smallness assumption, B1 (trace finite for t >= P_0), B2, B3, B4' hold for L = R_k. PROVED relative to the text AND ML1/P1.

**Theorem B. PROVED (relative to the text, to (BB1) and (BB2)).** Let S, R_k, mu be as in section 0. Let (C_F, p) be the constants of V2 for the three fields T_{0i}, i.e. those of (44.3) (Q12), which do not depend on the phase; let u_0, c_BB be the constants of (BB2) for eps, with v = 140, and c := c_BB/2.
Let u >= u_0, L_0 > 3u, u, L_0 in U_m a_mZ, mu_0 in [u^{-eps/8},1], and let KK_0 be infinite with
        liminf_{N->inf} log M(u/a_N;(L_0/a_N)^3;beta_N(R_k)) <= X for k in KK_0,     X := c mu_0^8 (1-3u/L_0)(L_0/u)^3 u^{-eps}.                                                       (H)
Then mu{alpha : spec H_alpha meets (0,u^{-1-eps})} < mu_0.
Proof. For k in KK_0 there are infinitely many N with log M <= (3/2) X. For these N Lemma 1(i) gives (AB) at beta_N(R_k) with t_0 = u, l_0 = L_0 and K = (1-3u/L_0)^{-1}(3/2)X/(uL_0^3) = (3/2) c mu_0^8 u^{-4-eps}, the same for all k and N. Theorem A applies to KK = {k in KK_0 : R_k >= L_0}: the boxes L = R_k,
k in KK, satisfy B1 (for t >= u), B2, B3 with v = 140, and B4' with lambda = mu. By B1  log Tr e^{-uH_L} <= K u L^3 = (3/4) c_BB mu_0^8 u^{-eps} (L/u)^3 for all these L. So the second alternative of (BB2) fails for this sequence of boxes, and the first one holds. []

*The two additions in section 0.* Sequence u_j: a phase without gap belongs to the set {spec H_alpha meets (0,u_j^{-1-eps})} for every j, and these sets have weight < u_j^{-eps/8} -> 0. Every phase: this is P3 of BB_report (CITED; it uses only [p.381] and the continuity of S_alpha in alpha).

*Every hypothesis of Theorem B:* (H) for one u >= u_0(eps,p,C_F), one L_0 > 3u, one mu_0; for infinitely many periods R_k of the extraction, and for each of them for infinitely many cutoffs N; at the text's own bare couplings beta_N(R_k). Since log M <= p <= 2 log M, the number p(u;L_0^3) = 2 log Z(u) - log Z(2u) may stand in place
of log M in (H). If (H) holds at beta_N(R) for all large admitted R (for each R for infinitely many N), the conclusion holds for EVERY limit S of the text. Not covered: phases without gap of total weight < mu_0.

## 10. The six points

(a) *Bound on log M(t;b_1,b_2,b_3) uniform in the cutoff.* The text gives it only for the unit-scale integral without the scalar (Q14). Needed: (AB). It follows from the hypothesis of Theorem B (Lemma 1(i)), or from text + ML1 (Lemma 1(ii)). Used in: B1, B2 (Lemma 4), tails in Lemma 5, B3 (Lemmas 10, 11). Not used for the uniform bound in B4 (Lemma 6).
(b) *Cell bound on the cubic torus.* Transferred by Lemmas 3, 4; constant e^{Ks^4} C s^{-4-eps}, independent of L. For B4 even this is not needed: in the state on L^4 the cubic bound applies directly (Lemma 6).
(c) *Localisation.* The field is a literal microscopic cylinder (support O(a_N)), strictly inside one layer of any fixed width a_m for N large; time translation = shift of powers of T (4.1), (5.3); diagonal translation = shift of powers of D (7.5). No flow time, no block average.
(d) *Finite speed.* The Wilson action has a positive diagonal transfer matrix, D = S S^* (Lemma 9): cut the plaquettes of the plane (t,x) along the diagonal, exp(beta Re tr AB^{-1}/d) is a convolution square. The tilted torus that occurs is, as a lattice, the torus (n/2) x 2n x n x n with a translation inserted; its partition function is
 <= Z(n/2;2n,n,n) (soft), and (AB) bounds that. No sheared torus has to be constructed in the text's sense.
 *Approximate commutation* (not needed any more). Lemma A of BB uses commutation at one place: Tr rho W^*(W_i^*B_iW_i-B_i)W is replaced by Tr rho (W_i^*B_iW_i-B_i) for a product W of the unitaries of the other copies. With W_j = e^{iu_jG_j} the error in D_i(u_i) is at most 2 sum_{j<i} |u_j| ( |u_i| ||[G_j,G_i]|| + ||[G_j,B_i]|| ). So one needs
 that this sum is <= a small constant UNIFORMLY in the number of copies: a bound on the commutators of the bounded box operators that is summable over the sites of a lattice in R^3 with large fixed spacing (faster than |x|^{-3}), uniform in L. "Error -> 0 as L -> inf at fixed separation" gives only a number of copies that tends to infinity
 in an unknown way, hence log Tr e^{-uH_L} -> inf; this does not contradict log M(u;L^3) <= const (L/L_0)^3. So O(4) covariance of the limit alone does not give B3 in a usable form. (ARGUED; only a remark.)
(e) *Order of limits.* N -> inf at fixed k; the spectral data need a subsequence of N that depends on k, the correlations do not (Corollary 29.4). Then k -> inf along the extraction of the text (Proposition 69.1).
(f) *Normalisation.* By the choice of one fixed label v of the class T^E_{41}, made in the limit theory (Q13), averaged so that rho(theta)v = -v exactly; then i O_N(v;.) is hermitian at every N and L. The Ward identities are used only in the phases (V5, V6 of BB).

*Why Gibbs states and not ground states.* The text's fixed-period limits are the Gibbs states with tau_L = L, and (23.12) is a statement on the cubic torus, so the partition function cancels exactly (Lemma 6). For the ground state of the box one would need the convergence, as L -> inf, of correlations on tori tau x L^3 with tau -> inf first; the text has no such statement
(its extraction uses cubic periods), so the limit state would not be known to be the text's S. With (AB) the bounds would be fine (B2 is uniform in L), but the identification of the limit would be missing.

## 11. Comparison with R (read, not verified line by line; no error seen in the parts used here)

| R (build.md) | here | difference |
|---|---|---|
| Theorem 210, (540)-(543) (l.8990-9045), Lemma 502 (l.17285), (1692) (l.26709), used as (1938) | (AB), Lemma 1 | R needs two cubes of comparable size at one bare coupling. Here (AB) comes from the hypothesis of Theorem B, or from ML1 |
| Theorem 913, (1939) (l.30238); Theorem 914, (1941) (l.30275) | Lemmas 3, 4 | same idea (Schatten norms of one layer in each direction); with R_k/a_m divisible by 4 no empty strips are needed, so the proof is an exact monotonicity |
| "Lean" input (1944) (l.30326) | (23.12) of the text, (Q7) | the only renormalisation-group input |
| Lemma 915, (1945), Theorem 916 (l.30332-30370) | (5.6), Lemmas 5-7 | one field per time slab, all at one space point; no placement lemma needed |
| section 84, Lemma 222, (556)-(560) (l.9237-9340); (1950) (l.30417) | Lemmas 9, 10 | same geometry; R uses a real Gaussian variable per plaquette, here a group variable and a class function kap |
| Lemma 227 (l.9460) | Lemma 12 | only its first half |
| Lemma 934, first half; Lemma 935 (l.30949-31000) | Lemma 13, steps 1-3 of Proposition 14 | same four-point function and the same cuts L/4 or L/8 |
| Lemma 934, second half; Theorem 936 | not needed | R removes the dependence of the bound on L and on the energies. B3 needs only that the RADIUS r/80 of the disk is independent of L and of the energies; the size of the bound is irrelevant |
| Theorems 937, 961 (l.31018, 31741) | step 4 of Proposition 14, section 5 | |
(1943) of R (l.30316), an assumption on the first excitation in large boxes, is used in R sections 502-517; R drops it from section 518 on, and nothing like it is used here.

## 12. Remarks

1. *More fields.* Everything holds, with the same proofs, for any finite family of labels of weight <= d (exponent d+1 instead of 5, uniform in L), for moments at several space points of Gamma, and for commutators of two different fields of the family. BB needs only T_01.
2. *One bare coupling.* If (H) is known at one bare coupling b_K of one finite lattice, it has to be carried to beta_N(R_k). attack.md, Theorem C, does this with Theorem R (p changes by at most C u L^3 (a_K^D + e^{-R/C})); its conclusion is (H) for every R >= R_1 and every N >= K, so Theorem B applies to every limit S.
   Points to match there: u and L_0 must be multiples of some a_m (they are: multiples of 4B, a_0 = 1), and (C_F,p), hence u_0 and c, must belong to the hierarchy S for which the conclusion is drawn. Whether C_F can be chosen the same for different hierarchies (schedules, targets) is not examined here. CITED/ARGUED.
3. *Without smallness.* With Lemma 1(ii) in place of (i), Theorem A holds for all large k. So "the boxes satisfy B1-B4'" does not depend on any hypothesis about levels; it depends on ML1/P1.
4. *Ground states.* B4' for the ground states of the boxes is not proved (end of section 10). It is not needed.
5. *What B4' does not say.* The limit of the box states is a mixture over the phases with the weight mu of the text; whether a single box has one or many low states plays no role.
6. *Sharper speed.* With more diagonals (planes at rational slopes) the constant 140 could be lowered; the value 1 would need O(4)-type information. Not needed: c in Theorem B is proportional to v^{-3} (BB_report), a fixed number.
7. *Tori with unequal sides (item R11 of RC).* No field theory on unequal tori is used here: only the CUBIC cell bound (23.12) of the text. Lemma 3 gives more than was needed: at the bare coupling beta_N(L), on every torus whose sides are even multiples of s = a_m and >= L, the cell seminorm is
   <= e^{e(L^4)(s/L)^4} times the cubic one, so the bound of Lemma 23.2 holds there with the constant C e^{K s^4} as soon as (AB) is known. (PROVED relative to the text and (AB). The other parts of R11 - Lemma 23.4, Theorem 4.2 on unequal tori - are not touched.)

## 13. What was checked and what was not

Checked:
- Every step of sections 3-9 was gone through twice, the second time as a hostile reader (exponents in the trace Hoelder inequalities, parities, distances on the circle, signs in Lemma 7 and in step 4 of Proposition 14, numerical constants 143, 15/32 x 15/64 > 1/10, 3^{1/2}/140 < 1/80).
- Lemma 9(b) for SU(2) in four dimensions with all plaquette types: box-axioms/check_reflection_su2.py (1 second). At random SU(2) links the integrand of S_{h+1}V_{d_+} at the substituted links equals the integrand of S_h, difference <= 3e-14, for slices 3x2x2, 4x3x2, 5x1x3;
  with the shift x -> x-1 in place of x -> x+1 the logarithms differ by more than 10, so the test is sensitive.
- Lemma 9 (a), (b), (c) as statements about matrices: box-axioms/check_diagonal.py, log box-axioms/check_diagonal.log (20 seconds). Finite gauge groups Z_3 (beta = 0.7, 2) and S_3 (non-abelian, 2-dimensional representation, beta = 0.8), three-dimensional lattice, n = 2, period 1 in the third direction:
  (7.1) to 3e-16; S_{h+1}V_{d_+} = S_h^T to 1e-18; smallest eigenvalue of D >= -4e-19; Tr(D^{n/2}V) = Z of the straight torus and Tr D^{n/2} = Z of the tilted torus, both against direct summation, to 10 digits; Z_til <= Z(n/2;2n,..).
- The quotations (Q1)-(Q14) were opened at the lines given. cym.txt is a lossy text extraction; displayed formulas were re-set by me.
Not checked:
- The proofs of the text (Lemma 22.2, Lemma 23.2, Corollary 29.4, Proposition 69.1, sections 42-46, Proposition 46.4). They are taken as given, as the task says.
- BB: I use its statements; it has been refereed once.
- ML1 and Lemma P1 of B_PROOF: used only in Lemma 1(ii) and in remark 12.3, not in Theorem B.
- The size of u_0 and c (finite, not computed; BB calls c astronomically small).
- This file has not been refereed. The steps that deserve a second reader most: Lemma 3 (monotonicity), Lemma 9(b), Lemma 10, and steps 3-4 of Proposition 14.
