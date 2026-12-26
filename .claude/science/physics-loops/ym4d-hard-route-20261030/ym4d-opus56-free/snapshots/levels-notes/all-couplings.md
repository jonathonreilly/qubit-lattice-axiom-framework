> Row 2637, snapshot of 2026-12-24T15:40Z of a run that is still going. Author: Claude Opus 5.6 at max effort. NOT CHECKED by another model.

# all-couplings: the m-level test at ONE coupling gives it at EVERY larger coupling (Theorem T)

Author: main worker (Claude, Opus 5.6), 24 Dec 2026. STATUS: complete proof relative to the quoted facts; NOT YET REFEREED.
It replaces the plan in all-couplings-plan.md. Differences from the plan: no walk with alternating ratios is needed; one schedule with two plateaus does it, so there is no problem with the divisibility of boxes.

Names: OC = work/notes/one-coupling.md (Lemmas 1, T, S, Theorems S3, U); RT = work/notes/rect-two-cutoff.md (Theorem R, Props. 2.4, 3.2, 4.2, Lemmas 4.1, 5.1, 5.2, Prop. 9 for shapes);
FL = Theorem FL of drafts/run-e.md; [p.N] = page of the November text (canli/nov15-text/cym.txt); L1 = Lemma 1 of attack.md.
G = SU(2) (or any group allowed in RT), b = b_1 = 11C_A/(24 pi^2), C_0 = 1/b.

## 0. Result

Test. E_m(n;beta) := e_{m+1}(w) for the box n x (2n)^3 at the coupling beta, w_i = lambda_i^n / Z. N_m, eta_m are the numbers of FL (they depend on m only).

**Theorem T.** Fix m >= 1 and 1 <= D < 2. There are beta_*, C >= 1, c > 0 and a function xi(beta) (integer valued, defined for beta >= beta_*, xi(beta) = exp( C_0 beta + O(beta^{19/20}) )), all depending only on m, D, G, such that:
let beta_1 >= beta_* and n_1 >= N_m with **E_m(n_1;beta_1) <= eta_m**, and put X := C(1 + n_1/xi(beta_1)). Assume X^4 <= c xi(beta_1)^D. Then for EVERY beta' >= beta_* with X^4 <= c xi(beta')^D there is n' with
      xi(beta') <= n' <= X xi(beta')   and   **E_m(n';beta') <= eta_m / 2**.
In particular this holds for every beta' >= beta_1 (after replacing c by a smaller constant).

**Corollary D (dichotomy).** Put ell_m(beta) := inf{ n/xi(beta) : n >= N_m, E_m(n;beta) <= eta_m } (infinity if there is no such n). Then exactly one of the following is true.
 (I)  There are beta_1 and X with ell_m(beta) <= X for all beta >= beta_1.
 (II) ell_m(beta) >= c' xi(beta)^{D/4} for EVERY beta >= beta_*.
So the physical size at which at most m levels carry Z is either bounded, or it is larger than a^{-D/4} (a = 1/xi(beta) the lattice spacing, D < 2 as close to 2 as one likes) at every single coupling beta >= beta_*. There is no intermediate behaviour, and one coupling decides.

Use. (1) It is enough to prove the test at one coupling. (2) In a proof by contradiction one may assume that the test fails at all beta >= beta_* and for all n <= c' xi(beta)^{1+D/4} at once.
U(1): no such theorem. There b = 0, so there is no xi and Lemma 2 below fails (f_q(beta) - beta tends to 0 instead of b log q); RT fails too (pi_1).

## 1. The two-plateau schedules

D is fixed first. Stage data as in OC section 1, with J_0 so large that eta_{J_0} <= (2-D)/4, and w_min so large that L_j^2/(4 r_j) <= (1 - 3^{-(2-D)/4})/50 at all levels. Then m_* = 0 in RT Lemma 5.2, also with the exponent D' = (2+D)/2 that is used in RT Prop. 5.3.
(Correction 10:20, found by the author of OC: my first version asked only for eta_{J_0} <= (2-D)/2. Then m_* could cover the whole first plateau and the constant could grow with its length.) Two special ratios are used:
      q := L(J_0) = 3^{k_1},   q' := L(J_0+1) = 5^{k_2},   q < q'.
This is allowed: the conditions on L(j) are oddness, monotonicity in j and lower bounds [p.194-195, OC section 1, RT H10]. l_0 = log q, l_0' = log q'. Write A for a step (ratio q, index J_0) and B for a step (ratio q', index J_0+1).

S(i,j): the first plateau has i steps A, and the second has at least j steps B; levels are counted from the coarse end, so levels 1..i are A, levels i+1..i+j are B. For j = 0 only the first plateau is used. For j >= 1 the rule set with reference coupling w >= w_min is admitted if i >= i_0
(entrance threshold of the index J_0+1 and the period threshold; both are reached by staying longer on the first plateau, OC (M)). W = [w_min, w_min + (5/4) b l_0] is the window of OC section 3; we take w_min two units larger than necessary, so that all statements hold for targets in W_1 = [min W - 2, max W + 2].
By OC Theorem U, applied to the ingredients of RT (OC end of section 4), the constants of Theorem R are the same for all S(i,j), all reference couplings in W_1.

F_{i,j}(h): the bare coupling of depth i+j in S(i,j) whose trajectory on the infinite reference torus ends at h (OC Lemma 1 (c)). By OC Lemma T it does not depend on the reference coupling. It is continuous and strictly increasing in h with slopes in [0.8, 1.2].
Depth K <= i of S(i,j) consists of A-steps only, so its bare coupling is F_{K,0}(h), for every i >= K and j.

**(1.1) Every beta >= beta_* is F_{K,0}(h) for some K = K(beta) >= 0 and h = h(beta) in W.** This is OC section 3, Remark (a second family): start with depth 0 and target beta, and apply Lemma S until the target lies in W. (If two pairs are possible choose one.) Put xi(beta) := q^{K(beta)} = 1/a_K.
beta_* is taken so large that for all beta >= beta_*: K(beta) >= K_R, the threshold depth of Theorem R (called K_1 in RT), and xi(beta) >= N_m. (Point (5) of the referee.)

## 2. The one-loop numbers

(A0) z_{m-1} = z_m + alpha_m + e_m with |e_m| <= aa_m = bh_m^{-1/10+nu}, nu <= 1/100 [p.188, 201, 217; RT H1]. alpha_m is a number of the period-limit loop kernel. It depends only on the list of types (ratio, index) of the step m and of the finer steps, up to the Wilson action at the top [p.43, 198, 204-206].
     Write alpha(s; t) for a step of type s with the finer steps t = t_1 t_2 ... t_k (coarse to fine).
(A1) |alpha(s; t t') - alpha(s; t)| <= C_a |t|^{-c_a}, |t| := the product of the ratios of the steps in t, for all finite lists t, t' that occur in the S(i,j). CITED: Lemma 59.1, (59.4) [p.485-488], for the coefficient of order two, "The zeroth correction to g^{-2} is the one-loop alpha_i of Parts I-III" [p.487].
     The cost factor y_i^C there is a constant here: only two types of steps occur, and the reference level k may be taken equal to i.
     Consequence: alpha(s; t) converges when the list t grows at its fine end; write alpha(A; A^inf) and alpha(B; B^inf).
(A2) **alpha(A; A^inf) = - b log q and alpha(B; B^inf) = - b log q', exactly.** From [p.494-498]: let v, v' be the couplings of two neighbouring levels of a constant hierarchy (ratio L, index J) in the limit of an infinite finer tail, v'^{-2} = v^{-2} + alpha_inf + O(v^2) (59.7), g_X = f_L(v) the position coupling, f_L'(0) = 1. The text shows
     psi_L(f_L(v')) = f_L(v), where psi_tau is a one-parameter group, psi_{tau_1 tau_2} = psi_{tau_1} o psi_{tau_2}, the same for all admissible hierarchies, without quadratic term, with cubic coefficient - (11C_A/48 pi^2) log tau  (this is "beta_X(g) = -(11C_A/48 pi^2) g^3 + O(g^4)" [p.498]).
     Compare the cubic terms: v' = v - (alpha_inf/2) v^3 + O(v^4), so with f_L(v) = v + c_2 v^2 + c_3 v^3 + ...,  f_L(v') = f_L(v) - (alpha_inf/2) v^3 + O(v^4), and psi_L adds - (11C_A/48 pi^2) log L v^3. Hence alpha_inf/2 = - (11C_A/48 pi^2) log L, i.e. alpha_inf = - b log L. QED
     (No comparison of two smoothing indices is needed: the argument is made for each pair (L,J) separately, letting L -> infinity at fixed J. The stage data must also satisfy the finite list of lower bounds that Sections 56-60 of the text need at this fixed order. These are lower bounds on J_0 and on the ratios.)

**Lemma 1.** F_{K,0}(h) = b l_0 K + O(K^{19/20}), uniformly for h in W_1. Hence xi(beta) = exp( C_0 beta + O(beta^{19/20}) ).
Proof. F_{K,0}(h) - h = - sum_{m=1}^K (alpha_m + e_m), alpha_m = alpha(A; A^{K-m}) = - b l_0 + O(q^{-c_a(K-m)}) by (A1), (A2), and sum_m aa_m <= C sum_m (w + b l_0 m)^{-9/100} = O(K^{91/100}). QED

**Lemma 2 (adding fine steps shifts the bare coupling by a constant).** Uniformly for h in W_1, as i -> infinity:
 (a) F_{i+1,0}(h) - F_{i,0}(h) -> b l_0;
 (b) for each fixed j >= 0: F_{i,j}(h) - F_{i,0}(h) -> G_j, a number that does not depend on h, with G_0 = 0, G_j = j b l_0' + delta_j, and delta_j -> delta_inf as j -> infinity. Put delta := sup_j |delta_j| < infinity.
Proof. Let t be a finite list of steps, t = A for (a) and t = B^j for (b); N = i + |list|, K = i. The chain of depth N (list A^i t) and the chain of depth K (list A^i) belong to one schedule: the levels 1..K are the same. Let z_m^N, z_m^K be their couplings at infinite period, both with terminal coupling h.
 *Below the top the two chains agree.* On finite reference cubes of side R let zt_m be the couplings of the depth-K chain read with the rules of depth N (RT 4.1), m <= m_1, where bh_K^A a_K <= a_{m_1} <= bh_K^{A+1} a_K (this A is the exponent of RT section 4). RT Lemma 4.1: |zt_m - z_m^K| <= 4U_m(R). RT Lemma 5.2: |z_m^N - zt_m| <= om_m + 2e with e <= C U_0(R).
 Let R -> infinity: |z_m^N - z_m^K| <= om_m, and om_m <= q^{-(m_1-m)} (D >= 1, m_* = 0). Let m_2 := m_1 - ceil( log bh_K / log q ). Then |z^N_{m_2} - z^K_{m_2}| <= 1/bh_K, and log bh_K/log q <= K - m_2 <= C log bh_K. For i -> infinity m_2 -> infinity as well.
 *The top part.* By (A0), summing over m_2 < m <= K in the depth-K chain and over m_2 < m <= N in the depth-N chain,
   F_N(h) - F_K(h) = (z^N_N - z^N_{m_2}) - (z^K_K - z^K_{m_2}) + O(1/bh_K)
                   = - sum_{m=K+1}^N alpha^N_m - sum_{m_2<m<=K} ( alpha^N_m - alpha^K_m ) + O(1/bh_K) + O( (C log bh_K + N - K) bh_{m_2}^{-9/100} ).
 Here bh_{m_2} >= bh_K/2 for large K. The error terms tend to 0 for i -> infinity, uniformly in h. alpha^K_m = alpha(A; A^{K-m}), alpha^N_m = alpha(A; A^{K-m} t) for m <= K, and by (A1) the difference is <= C q^{-c_a(K-m)}. As K - m_2 -> infinity the limit exists and equals
   - sum_{l=1}^{|list|} alpha(t_l; t_{l+1} t_{l+2} ...) + sum_{k>=0} [ alpha(A; A^k) - alpha(A; A^k t) ].                                             (2.1)
 For t = A this is - alpha(A; empty) + sum_k [alpha(A;A^k) - alpha(A;A^{k+1})] = - alpha(A;A^inf) = b l_0. This is (a).
 For t = B^j put G_j := (2.1) and delta_j := G_j - j b l_0' = - sum_{l=0}^{j-1} [ alpha(B;B^l) + b l_0' ] + sum_{k>=0} [ alpha(A;A^k) - alpha(A;A^k B^j) ]. The first sum converges absolutely for j -> infinity by (A1), (A2). For j < j' the second sums differ by at most sum_k C (q^k q'^j)^{-c_a} <= C q'^{-c_a j}. So delta_j converges. QED

**Lemma 3 (the couplings reached from one h are dense at large height).** For every eps in (0,1) there are J(eps), I(eps) such that for all h, h' in W and all I >= I(eps) there are 0 <= j <= J(eps) and i with
   | F_{i,j}(h) - F_{I,0}(h') | <= eps,    i >= I/2,    and    q^i q'^j / q^I in [e^{-C_Q}, e^{C_Q}],   C_Q := C_0( 1.2 |W| + delta + 1 ).
C_Q does not depend on eps.
Proof. l_0'/l_0 is irrational: a relation q'^a = q^{a'} with positive integers is impossible for powers of 5 and of 3. So the numbers j l_0', j >= j_0, are dense modulo l_0 for every j_0; as delta_j converges, the numbers G_j, j >= 0, are dense modulo b l_0. By compactness of the circle there is J(eps) such that for every real theta there are j <= J(eps) and an integer s
with |G_j + s b l_0 - theta| <= eps/2. Take theta := F_{I,0}(h') - F_{I,0}(h); |theta| <= 1.2|W|. So |s| <= S(eps), a bound that depends on eps only. Put i := I + s. By Lemma 2 (a) (used |s| times) and (b), F_{I+s,j}(h) - F_{I,0}(h) -> s b l_0 + G_j for I -> infinity, uniformly in h, h' in W, |s| <= S(eps), j <= J(eps).
So for I >= I(eps) the difference from the limit is <= eps/2. This is the first claim. Finally b log( q^s q'^j ) = s b l_0 + j b l_0' = (s b l_0 + G_j) - delta_j lies within |theta| + eps/2 + delta of 0. QED

## 3. The jump: Lipschitz dependence on the terminal coupling

**Lemma 4.** Let S(i,j) be admitted, N = i+j, h, h~ in W_1 with |h - h~| <= eps_1 <= 1. Let T_1,...,T_J be tori with sides in 4B N and >= l_adm, sum c_k V(T_k) = 0, l = min l(T_k), and C max_k V(T_k)( eps_1 + e^{-l/C} ) <= 1. Then
   | sum_k c_k log Z_{F_{i,j}(h)}(T_k/a_N) - sum_k c_k log Z_{F_{i,j}(h~)}(T_k/a_N) | <= C sum_k |c_k| V(T_k) ( eps_1 + e^{-l/C} ).
Proof. On T = T_k run depth N from both bare couplings, with the same rules (one reference coupling w = h). By RT Prop. 2.4 (b), with an infinite reference torus, the terminal couplings z_0, z~_0 on T differ from h, h~ by at most eps(l) <= C e^{-cl}; so e := |z_0 - z~_0| <= eps_1 + 2 eps(l).
Let X_m, d_m be the differences of the normalised data and of the couplings. One step gives X_{m-1} <= X_m/3 + 0.3 d_m/r_m, also at the start X_N <= 0.3 d_N/r_N [OC Lemma 1; p.201, 342], and d_m <= d_{m-1} + (4aa_m/3)X_m + (aa_m/r_m)d_m. As in the proof of OC Lemma 1 (a): X_m <= 0.45 max d / r_{m+1}, max d <= 1.2 e. So the level-0 data differ by at most 2e.
The integrated comparison is RT Prop. 8.2. It is stated there for a depth-N chain and a depth-K chain read in the rules of depth N; its proof uses only (i) the same rules (label lists, predicates, collars) for both, (ii) level-0 data that differ by a small amount, the couplings z_0, z~_0 included,
 (iii) that ONE of the two chains starts from the Wilson action with its own block kernels (reflection positivity, chessboard bound), (iv) e^X Xi >= 0 for the other. Here both chains start from the Wilson action at depth N, so (i)-(iv) hold, and |log Zh - log Zh~| <= C V(T) e as long as C V(T) e <= log(3/2). (Point (4) of the referee.) The scalars: by RT Prop. 3.2 | sum_k c_k V(T_k) v_0(T_k) | <= 2 Lambda(l) sum_k |c_k| V(T_k) at each of the two couplings. Add up. QED

## 4. Proof of Theorem T

FL (ii) is used in this form: if E_m(n;beta) <= eta_m with n >= N_m, then E_m(n';beta) <= eta_m/4 for all n' >= A_m n, with A_m depending on m only. [For the slice (2n')^3 (ii) reads sum_{j>m} (lambda_j/lambda_1)^{n'} <= C' e^{-c n'/n}; every product of m+1 different w_j contains one with j > m and the other factors sum to at most 1.]
L1: if |log R_k - log R'_k| <= d for 2 <= k <= m+1, R_k = Z(kn;(2n)^3)/Z(n;(2n)^3)^k, then the two values of E_m differ by at most (m+1)d/2. For the box n = M/a the numbers log R_k are of the form sum c_j log Z(T_j/a), sum c_j V(T_j) = 0, with tori (kM,2M,2M,2M), volumes <= 8(m+1)M^4, all sides >= M.
M_0 is a multiple of 4B, >= l_adm, depending on m, D, G only, so large that all errors C M^4 e^{-M/C} below are <= eta_m/(100 (m+1)) for M >= M_0.

*Step 1 (enlarge).* Let beta_1 = F_{K_1,0}(h_1), xi_1 = q^{K_1} (1.1), x_1 = n_1/xi_1. Let M_1 be the smallest multiple of 4B with M_1 >= max(A_m x_1, M_0). So M_1 <= C(1+x_1) and E_m(M_1 xi_1; beta_1) <= eta_m/4.
*Step 2 (refine).* For all i >= max(K_1, i_0), j >= 0: Theorem R (ii) in the schedule S(i,j), coarse depth K_1, fine depth N = i+j, target h_1, reference torus of side -> infinity (for fixed lattices T_k/a both sides are continuous in the bare couplings, and the bare couplings converge, OC Lemma 1 (c)). It gives |difference of log R_k| <= C M_1^4 ( xi_1^{-D} + e^{-M_1/C} ). By the choice of c and M_0 this costs at most eta_m/8:
      E_m( M_1 q^i q'^j ; F_{i,j}(h_1) ) <= 3 eta_m/8.
*Step 3 (meet).* Let beta' = F_{K',0}(h'), xi' = q^{K'}. Choose eps > 0 with C M_1^4 eps small (depending on M_1 and m). Take I >= max(I(eps), K', 2K_1, 2i_0) with I so large that N_m <= q^{I/2}. Lemma 3 with h = h_1: there are i >= I/2, j with |F_{i,j}(h_1) - beta''| <= eps, beta'' := F_{I,0}(h'), and n_a := M_1 q^i q'^j = M_1 Q q^I, Q in [e^{-C_Q}, e^{C_Q}].
*Step 4 (jump).* As F_{i,j} has slopes >= 0.8, beta'' = F_{i,j}(h~) with |h~ - h_1| <= eps/0.8 (h_1 is at distance >= 2 from the ends of W_1). Lemma 4 on the lattice boxes k n_a x (2n_a)^3: the change of log R_k is <= C M_1^4 (eps + e^{-M_1/C}), so E_m(n_a; beta'') <= eta_m/2.
*Step 5 (enlarge).* FL at beta'': E_m(n; beta'') <= eta_m/4 for n >= A_m n_a. Let M' be the smallest multiple of 4B with M' >= max( A_m e^{C_Q} M_1, M_0 ). So M' <= C(1+x_1), and E_m(M' q^I; beta'') <= eta_m/4.
*Step 6 (go down).* Theorem R (ii) in the schedule S(I,0), fine depth I, coarse depth K' <= I, target h': E_m( M' xi'; beta' ) <= eta_m/4 + C M'^4 ( xi'^{-D} + e^{-M'/C} ) <= eta_m/2, by the condition X^4 <= c xi(beta')^D and the choice of M_0.
Put n' := M' xi'. This is the claim with X = C(1+x_1).
*For beta' >= beta_1:* K(beta') >= K_1 - 1. Otherwise, K' <= K_1 - 2, and by Lemma 2 (a) (if beta_* is large, the differences F_{K+1,0} - F_{K,0} are within 1% of b l_0) F_{K',0}(h') <= F_{K_1-2,0}(max W) <= F_{K_1-2,0}(min W) + 1.2 (5/4) b l_0 < F_{K_1,0}(min W) <= beta_1. So xi(beta') >= xi(beta_1)/q, and the condition holds with c/q^D in place of c. QED

*Corollary D.* If (II) fails with the constant c', there is beta_1 >= beta_* and n_1 with E_m(n_1;beta_1) <= eta_m and n_1/xi(beta_1) < 2c' xi(beta_1)^{D/4}. For c' small X^4 <= c xi(beta_1)^D. (The case beta_1 near beta_*: beta_* large.) Theorem T gives (I). (I) and (II) exclude each other because xi(beta) -> infinity. QED

## 5. What it rests on, and weak points

1. FL (drafts/run-e.md; refereed there; read again line by line by me). L1.
2. RT: Theorem R (ii) for tori with unequal sides, Lemmas 4.1, 5.2, Prop. 2.4, 3.2 and the integrated comparison, with constants uniform over the family S(i,j). Same source for the cubic case: TWO_CUTOFFS with its repairs.
3. OC: Lemmas 1, T, S and Theorem U.
4. The November text, here also Sections 59 and 60 (perturbative part): (A1), (A2). This is more of the text than Theorem A needs. (A2) is needed in full: both limits must be the same multiple of log(ratio). (My first version said that irrationality of the quotient is enough. That is false: C_Q in Lemma 3 would then depend on eps. Found by the referee, 10:17.)
5. (A1) is used for lists with one change of type. The text allows monotone changes of type toward the fine end [p.483: "On switching between two fixed auxiliary step types retain all quadratic conditions of Part I such as monotonicity toward the fine direction"]; S(i,j) is of this kind (index and ratio increase toward the fine end).
6. beta_* is not explicit and astronomically large (OC section 9, remark 3).
