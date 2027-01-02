# Row 1862: estimate (E1) of row 1859, a background-uniform fluctuation bound for the cell-averaged block at weak coupling

Status: done 2026-11-29 (author only: Claude Fable 5.2, laptop lead subagent; not checked by another model; no Lean check). Pinned commit b59f4a96b.

Credit. The block average, the background-field method and the renormalization method are Tadeusz Balaban's. The account and the Lean release are by Ethan Sussman and Levent Alpoge (with Claude and Codex as authors of their text). Lemma A, the block and the statement (E1) are row 1859's.

## Summary

- **(E1) is proved at every regular critical point, with numbers.** For the cell-averaged polar-kernel block (soft kernel or delta kernel), every background V, every torus: the joint exponent grows at least like y |B|^2/500 around a critical point whose fine plaquettes all have |1 - U_p| <= 10^(-5), for fluctuations up to 1/40 per link, in the block tree gauge (L = 2, d = 4). The Hessian is at least y/250. For the abelian quadratic model the bound holds at every background with 1/192.
- **Second wells.** A background has at most one regular critical point. Every field outside the ball of radius 1/40 carries a mark (a fine plaquette with q > 1.25 x 10^(-7) or a kernel bond with q_c > 5 x 10^(-5)). The barrier is at least y/800000.
- **Not proved.** That a small-field background has a regular critical point (E1-reg); the regional form; the probability of the marks. So the complement of the set of good backgrounds is not paid. The weak endpoint does not move.
- **Twins.** Every proved line holds verbatim for U(1) and in 5D. (E1) is a supporting lemma. It is not a purity input.

## 0. Plan

1. Read row 1859 in full and state (E1) exactly, in the form (W-C) consumes.
2. Read the band ledger, ladder SU2 (rungs G-k, SW-a to SW-e, LV5), rows 1801/1806, 1808/1816, 1812/1819, 1849/1856 and the Lean well certificates.
3. Fix the set of backgrounds. Account for the second wells: at large beta their barriers scale with beta.
4. Prove (E1) with explicit constants on that set and pay the complement, or exhibit the slow mode.
5. Give the U(1) twin, the 5D SU(2) reading and the K7 reading of every claim.
6. Ladder update and RESULT line.

Labels: PROVED (written in full), CITED (exact reference), ARGUED, GUESSED.

Plan check: steps 1, 2, 5, 6 done. Step 3: the set of backgrounds is Bg(delta_0) of section 8; the wells are accounted for the action (section 7), not for the measure. Step 4: (E1) proved on Bg(delta_0); the complement is NOT paid (section 8). Guide scripts (python3 -I; floats and exact integers) were kept in a scratch directory outside the clone; no proof step uses them.

## 1. Reading log (step 1 and 2 done)

Read in full: row 1859 (`library/gap-weak-step2-fable.md`), the crux card, `library/ladders/README.md`, `library/ladders/SU2.md`, the band ledger (`library/gap-band-ledger-opus.md`). Read in part (theorem statements, RESULT lines, the check verdicts): rows 1801/1806 (Theorems POS, T, TE, SHEET), 1808/1816 (kernel-bond marks; the local absorption (8) is a capacity bound only), 1812/1819 (BLOCH-GAP is the Hessian at U = V = I only; curvature methods fail above beta = 17/9), 1849/1856 (PLAQ-GAP, CHIM-1W), the headers of `lean/well/WellCert.lean` and `lean/well/ChimneyCert.lean`. I rely on the partial reads only for CITED lines.

**(E1) as row 1859 states it.** For V in a small-field set, at the minimiser U_0(V) of the Wilson action on the fibre {W^(U) = V}: the Hessian of the action on the tangent space of the fibre, modulo the gauge transformations that fix V, is at least gamma_0 y, with gamma_0 and the field radius explicit.

**Plan of the proof (written before the proof).** (a) Fix the gauge by a tree in each block; in that gauge every link is an ordered product of plaquette variables, with no conjugation. (b) From (a), a two-point inequality: the distance between two configurations is bounded by the differences of their plaquettes and of their block averages. (c) A second-order Taylor step for the action with the soft kernel or the delta kernel. (d) (b) + (c) give quadratic growth at every regular critical point, hence the Hessian bound, the one-well statement and a barrier that scales with y. (e) State what is not proved.

## 2. Setting and conventions (step 3 of the plan starts here)

**Lattice and block.** d >= 2, L >= 2. The fine torus has all periods in L Z and at least 2 L. Blocks B(y), contours Gamma(y, x), the cell average W_c(U) and its polar part W^_c(U) are those of row 1859 section 3. For a coarse link c = (y, mu) put y' = y + L e_mu.

**Group and norm.** SU(2) is the group of unit quaternions. |.| is the quaternion norm. It is multiplicative. Re and Im are the scalar and the vector part. su(2) is the space of pure quaternions. For U in SU(2): q(U) = 1 - Re U = (1/2) |1 - U|^2. This is the Wilson cost of row 1859. <.,.> is the real inner product of R^4. For A in su(2), |e^A - 1| = 2 sin(|A|/2) when |A| <= pi.

**Plaquette variables.** For a plaquette p = (x; k < j) the standard form is U_p = U(x, k) U(x + e_k, j) U(x + e_j, k)^(-1) U(x, j)^(-1). Other base points and the other orientation give conjugates and inverses. The numbers |1 - U_p|, q(U_p), |Im U_p| do not depend on the form. For two fields U_0, U_1 put P_p = |U_(1,p) - U_(0,p)| in standard form. An inverse has the same P_p.

**The function.** Fix a coarse field V and a ratio kappa' in [1, infinity]. For kappa' finite,

  F_V(U) = sum over plaquettes p of q(U_p) + kappa' sum over coarse links c of q(V_c^* W^_c(U)).

The joint weight of row 1859 with Wilson coupling y and kernel exp(a tr(V^* W^)) is a constant times exp(-y F_V(U)) with kappa' = 2 a/y. The design rule (T2d) of row 1859 (quadratic strength 2 a >= 250 y^2) gives kappa' >= 250 y. For kappa' = infinity (the delta kernel) F_V = f = sum over p of q(U_p), on the fibre Fib(V) = {U : W^(U) = V}. Note q(V^* W^) = (1/2) |V - W^|^2.

**The tree and the slice.** In the block B(y), a link (z, z + e_k) with both ends in B(y) is a tree link when z_j = y_j for every j > k. The tree links of B(y) are exactly the links of the contours Gamma(y, x), x in B(y). They form a spanning tree of B(y) (count: sum over k of L^k (L - 1) = L^d - 1). The other links with both ends in one block are the internal free links. A link (z, z + e_mu) with z in B(y) and z + e_mu in B(y') is a crossing link of c = (y, mu); z runs over the L^(d-1) points with z_mu = y_mu + L - 1. The base crossing link c_0 of c is the one at z^0 = y + (L - 1) e_mu. Free links = internal free links and crossing links.

  S = {U : U_l = 1 on every tree link},  G_0 = {gauge maps g with g = 1 at every coarse site}.

**Regular points.** U_0 in S is delta-regular for (V, kappa') when
- (R1) |1 - U_(0,p)| <= delta for every plaquette p (so q(U_(0,p)) <= delta^2/2);
- (R2) Re(V_c^* W^_c(U_0)) >= 0 for every c when kappa' is finite; W^_c(U_0) = V_c for every c when kappa' = infinity.

A critical point is a point of S where the derivative of F_V along every curve U_0 e^(t B) vanishes (B supported on the free links); for kappa' = infinity, a critical point of f on the manifold Fib(V) ∩ S (Lemma MU item 1 shows it is a manifold near a regular point).

**Combinatorial constants.** They are defined in Lemma TG. General bounds, and the values for L = 2, d = 4 (hand counts; an exact integer enumeration in a guide script gave the same eight numbers):

| Constant | Meaning | General bound | L = 2, d = 4 |
|---|---|---|---|
| n_I | longest ribbon of an internal free link | (d - 1)(L - 1) | 3 |
| m_I | most ribbons through one plaquette | (L - 1) L^(d-2) | 4 |
| N_E | most plaquette factors in E_z | (L - 1) L (d - 1) | 6 |
| m_E | most E_z through one plaquette, for one c | (L - 1) L^(d-2) | 4 |
| N_a | most plaquette factors in a_x (and in b_x) | (L - 1)^2 (d - 1) | 3 |
| N_M | most plaquette factors in M_x = a_x E | (L - 1) L (d - 1) | 6 |
| N_T | N_M + N_a | (L - 1)(2 L - 1)(d - 1) | 9 |
| nbar | mean over x of the number of factors of M_x and b_x | N_T | d - 1 = 3 (L = 2) |
| f_* | largest frequency of one plaquette among the x | 1 | 1/2 (L = 2) |
| m_P | most coarse links c whose lists contain one plaquette | 3 | 3 |

## 3. Lemma TG: in the tree gauge every link is a product of plaquette variables

**Lemma TG. PROVED (hand; the identities 2, 3, 4 were also confirmed in floats on random SU(2) fields, L = 2, d = 4, error below 10^(-14); the floats prove nothing).**

1. Every U has exactly one g in G_0 with U^g in S. W_c, W^_c and F_V are invariant under G_0. So Fib(V)/G_0 = Fib(V) ∩ S, and a bound in S is a bound "modulo the gauge maps that fix V".
2. (Internal links.) Let U be in S and l = (z, z + e_k) an internal free link of B(y). Put w_0 = (z_0, ..., z_k, y_(k+1), ..., y_(d-1)) and let w_0, w_1, ..., w_n = z be the path that raises the coordinates k + 1, k + 2, ... in this order, one unit per step. Here n = n(l) = sum over j > k of (z_j - y_j) >= 1. Let l_i = (w_i, w_i + e_k) and let p_i be the plaquette with corners w_(i-1), w_(i-1) + e_k, w_i + e_k, w_i (the ribbon of l). Then, with p_i in standard form based at w_(i-1),

  U(l_i) = U_(p_i)^(-1) U(l_(i-1)),  U(l_0) = 1,  so  U(l) = U_(p_n)^(-1) ... U_(p_1)^(-1).

3. (Crossing links.) Let U be in S and c = (y, mu). For z in the face of c, let z^0 = v_0, v_1, ..., v_m = z be the path that raises the transverse coordinates j != mu in increasing order of j. For a step v -> v + e_j let P be the plaquette with corners v, v + e_mu, v + e_mu + e_j, v + e_j, and s = (v, v + e_j). Then

  U(v + e_j, mu) = U_s^(-1) U_P^(-1) U(v, mu),  U_P = U(v, mu) U(v + e_mu, j) U(v + e_j, mu)^(-1) U(v, j)^(-1).

 Here U_s = 1 when j > mu, and U_s is the product of item 2 with L - 1 factors (plaquettes of the plane (j, mu) in B(y)) when j < mu. So U(z, mu) = E_z U(c_0), where E_z is an ordered product of at most N_E plaquette variables and inverses, with no conjugation, and E_(z^0) = 1.
4. (The average.) For U in S and x in B(y), the term of x in W_c is T_x = a_x U(x_perp, mu) b_x = M_x U(c_0) b_x, with M_x = a_x E_(x_perp). Here a_x is the ordered product of the links (x + i e_mu, mu) of B(y) from x to the face, b_x is the same in B(y') from the face to x + L e_mu, and x_perp is the face point above x. By item 2, a_x and b_x are ordered products of plaquette variables and inverses with no conjugation: at most N_a factors each. No plaquette occurs twice in the three lists of one x. W_c = L^(-d) sum over x of T_x.
5. Put R_x = U(c_0)^(-1) M_x U(c_0) b_x and Rbar = L^(-d) sum over x of R_x. Then W_c = U(c_0) Rbar, r_c = |W_c| = |Rbar|, and W^_c = U(c_0) R^ with R^ = Rbar/|Rbar|.
6. If |1 - U_p| <= delta for all p, then |1 - U_l| <= n_I delta on internal links, |1 - M_x| <= N_M delta, |1 - a_x| <= N_a delta, |1 - b_x| <= N_a delta, |T_x - U(c_0)| <= N_T delta, r_c >= 1 - N_T delta and |W^_c - U(c_0)| <= 2 N_T delta.

*Proof.* 1. g(x) = U(Gamma(y, x)) for x in B(y) is forced, step by step along the contour, by U^g = 1 on the contour and g(y) = 1; it works because the contours are the paths of a tree. Each term of W_c is a path product from y to y', so it is multiplied by g(y) on the left and g(y')^(-1) on the right, which are 1. The plaquette terms are gauge invariant.

2. The link (w_(i-1), w_i) has a direction j > k and starts at a point whose coordinates above j equal those of y. So it is a tree link. The link (w_(i-1) + e_k, w_i + e_k) has the same direction j and the same coordinates above j (k < j). So it is a tree link too; it lies in B(y) because l does. In S both are 1, and the standard form of p_i reads U_(p_i) = U(l_(i-1)) U(l_i)^(-1). The link l_0 starts at a point whose coordinates above k equal those of y: it is a tree link.

3. The displayed formula is the definition of U_P solved for U(v + e_j, mu), provided U(v + e_mu, j) = 1. The point v + e_mu lies in B(y') with mu-coordinate y'_mu, and on the path the coordinates of v above j, other than mu, equal those of y. So (v + e_mu, v + e_mu + e_j) is a tree link of B(y'). The link s = (v, v + e_j) lies in B(y). Its coordinates above j equal those of y except the coordinate mu when mu > j, where v_mu - y_mu = L - 1. So s is a tree link for j > mu, and for j < mu it has n(s) = L - 1 and its ribbon lies in the plane (j, mu). U_P is the standard form or its inverse. Count: at most (L - 1) steps for each of the d - 1 directions j, each with 1 + (L - 1) [j < mu] factors: at most (L - 1)(d - 1 + mu (L - 1)) <= N_E.

4. In S the two contours of the term of x are 1, so T_x is the product of the L links of the straight path. Exactly one of them is a crossing link, the one at x_perp. Each link of a_x has n <= (d - 1 - mu)(L - 1), and there are at most L - 1 of them; the same for b_x. With item 3, the number of factors of M_x is at most (L - 1)^2 (d - 1 - mu) + (L - 1)(d - 1 + mu (L - 1)) = (L - 1) L (d - 1). The ribbons of two links of one line are different plaquettes (different mu-coordinates), the ribbons in a_x lie in planes (mu, m) with m > mu, those in E in planes (j, mu) with j < mu, the face plaquettes of the steps are distinct, and b_x lies in another block.

5. Algebra. 6. For unit quaternions |1 - A B| <= |1 - A| + |1 - B|. T_x - U(c_0) = (M_x - 1) U(c_0) b_x + U(c_0)(b_x - 1). W_c is a mean of the T_x. W^_c is the unit quaternion nearest to W_c, so |W^_c - W_c| = 1 - r_c <= |U(c_0) - W_c|. QED.

**Counts for L = 2 (hand).** a_x is not 1 only if x_mu = y_mu; it is then one link with n = #{m > mu : x_m != y_m}. b_x is not 1 only if x_mu = y_mu + 1, with the same n. E_(x_perp) has sum over j != mu with x_j != y_j of (1 + [j < mu]) factors. The mean over the 2^d points x is (d - 1 - mu)/2 + (d - 1)/2 + mu/2 = d - 1 = nbar. Each plaquette of a list needs one fixed coordinate of x to differ from y, so its frequency is at most 1/2 = f_*. For d = 4: N_a = 3 (mu = 0), N_E = 6 (mu = 3), N_M = 6 (every mu), n_I = 3, m_I = m_E = 4.

**m_P <= 3.** A plaquette of the lists of c = (y, mu) is a ribbon plaquette of a mu-link of B(y) (plane (mu, m), m > mu), or the same in B(y'), or a face plaquette of c, or a ribbon plaquette of a side link (plane (j, mu), j < mu, in B(y)). A face plaquette belongs to one c. A plaquette of the plane (k, m), k < m, inside a block B with base y_B is of the first kind only for c = (y_B, k), of the second only for c = (y_B - L e_k, k), of the last only for c = (y_B, m).

**m_I and m_E.** The plaquette p_i of item 2, in the plane (k, j) at w, lies on the ribbon of l = (z, z + e_k) only if z_m = w_m for m < j, z_j > w_j: at most (L - 1) L^(d-1-j) <= (L - 1) L^(d-2) links. The same count holds for the steps of item 3.

## 4. Lemma CO: a two-point inequality (distance <= plaquette differences + block-average differences)

Notation for two fields U_0, U_1 in S: D_l = |U_(1,l) - U_(0,l)| on free links, P_p as in section 2, Omega_c = |W^_c(U_1) - W^_c(U_0)|.

**Lemma CO. PROVED (hand).** Let U_0, U_1 be in S with r_c(U_i) >= r > 0 for all c and i = 0, 1. Let |1 - M_x(U_0)| <= eps_M for all c and x, and theta = 1 - 2 eps_M/r > 0. Then

- (i) D_l <= sum over the ribbon of l of P_p, for every internal free link l;
- (ii) D_(c(z)) <= D_(c_0) + sum over the factors p of E_z of P_p, for every crossing link c(z) of c;
- (iii) theta D_(c_0) <= Omega_c + (1/r) sum over p of f_c(p) P_p, where f_c(p) = L^(-d) #{x in B(y) : p is a factor of M_x or b_x};
- (iv) sum over free links of D_l^2 <= K_P sum over p of P_p^2 + K_Omega sum over c of Omega_c^2, with

  K_P = n_I m_I + 3 m_P L^(d-1) nbar f_*/(theta^2 r^2) + 3 N_E m_E,  K_Omega = 3 L^(d-1)/theta^2.

For L = 2, d = 4: K_P = 84 + 108/(theta^2 r^2), K_Omega = 24/theta^2.

*Proof.* For unit quaternions, |A_1 B_1 - A_0 B_0| <= |A_1 - A_0| + |B_1 - B_0|, and |A_1^(-1) - A_0^(-1)| = |A_1 - A_0|. So the difference of two ordered products of plaquette variables and inverses is at most the sum of the P_p of the factors. (i) is this with Lemma TG item 2. (ii) is this with item 3: U_1(c(z)) - U_0(c(z)) = (E_(1,z) - E_(0,z)) U_1(c_0) + E_(0,z) (U_1(c_0) - U_0(c_0)).

(iii) By Lemma TG item 5, W^_i = U_i(c_0) R^_i. So Omega_c >= D_(c_0) - |R^_1 - R^_0|. The map R -> R/|R| is Lipschitz with constant 1/r on {|R| >= r} (the radial projection to the ball of radius r is 1-Lipschitz). So |R^_1 - R^_0| <= (1/r) L^(-d) sum over x of |R_(1,x) - R_(0,x)|. With X = M_(0,x) - 1,

  R_(1,x) - R_(0,x) = U_1^(-1) (M_(1,x) - M_(0,x)) U_1 b_(1,x) + [U_1^(-1) X U_1 - U_0^(-1) X U_0] b_(1,x) + U_0^(-1) M_(0,x) U_0 (b_(1,x) - b_(0,x)),

where U_i = U_i(c_0). The bracket has norm at most 2 |X| D_(c_0) <= 2 eps_M D_(c_0). So |R_(1,x) - R_(0,x)| <= 2 eps_M D_(c_0) + sum over the factors p of M_x and b_x of P_p. Take the mean over x.

(iv) Internal links: by (i) and Cauchy-Schwarz, D_l^2 <= n_I sum over the ribbon of P_p^2; each plaquette lies on at most m_I ribbons. Crossing links of one c: by (ii), (iii), D_(c(z)) <= theta^(-1) Omega_c + (theta r)^(-1) sum_p f_c(p) P_p + sum over E_z of P_p. Square with (a + b + c)^2 <= 3 (a^2 + b^2 + c^2). By Cauchy-Schwarz with the weights f_c, (sum_p f_c(p) P_p)^2 <= (sum_p f_c(p)) (sum_p f_c(p) P_p^2) <= nbar f_* sum over the plaquettes p of the lists of c of P_p^2. Also (sum over E_z of P_p)^2 <= N_E sum over E_z of P_p^2. Sum over the L^(d-1) points z: a plaquette lies in at most m_E of the E_z. Sum over c: a plaquette lies in the lists of at most m_P coarse links, and in the E-lists of at most one. QED.

Remark. Nothing in (i) and (ii) is small. Only (iii) uses a small quantity, eps_M: it measures the rotation of the block average by the base crossing link through the non-abelian conjugation U^(-1) M U. For U(1) it is absent (theta = 1).

## 5. Lemma TA (Taylor step) and Lemma MU (the multiplier at a critical point)

**Lemma TA. PROVED (hand; confirmed in floats on random pairs, as a guide).** Let U_0 be in S, B supported on the free links, U(t) = U_0 e^(t B), U_1 = U(1). Assume |W_c(U(t))| >= r > 0 for all c and t in [0, 1]. Then

1. |d^2 U_p/dt^2| <= (sum over the links l of p of |B_l|)^2 <= 4 sum over l in p of |B_l|^2.
2. |dW_c/dt|^2 <= L^(2-d) |B|^2_(N(c)) and |d^2 W_c/dt^2| <= L^(2-d) |B|^2_(N(c)), where N(c) is the set of free links of direction mu in B(y), in B(y') and across the face of c, and |B|^2_(N(c)) is the sum of |B_l|^2 over N(c). Every free link lies in at most two sets N(c).
3. |d^2 W^_c/dt^2| <= (1/r + 2/r^2) L^(2-d) |B|^2_(N(c)).
4. For kappa' finite, and every U_0 in S (critical or not), with delta_0' = max over p of |1 - U_(0,p)| and s = max over c of |W^_c(U_0) - V_c|:

  F_V(U_1) - F_V(U_0) - dF_V(U_0)[B] >= (1/2) sum_p P_p^2 + (kappa'/2) sum_c Omega_c^2 - [4 (d - 1) delta_0' + kappa' s L^(2-d) (1/r + 2/r^2)] |B|_2^2.

 Here dF_V(U_0)[B] is the derivative of F_V(U(t)) at t = 0 and |B|_2^2 is the sum of |B_l|^2 over the free links.
5. For f alone (kappa' = infinity): f(U_1) - f(U_0) - df(U_0)[B] >= (1/2) sum_p P_p^2 - 4 (d - 1) delta_0' |B|_2^2.

*Proof.* 1. U_p(t) is a product of four factors g_i(t) = U_l e^(t B_l) or its inverse. |dg_i/dt| = |B_l| and |d^2 g_i/dt^2| = |B_l|^2. The product rule gives the square of the sum. 2. In S the term T_x(t) is a product of L such factors, the links of the straight path of x. So |dT_x/dt| <= sum over the path of |B_l| and |d^2 T_x/dt^2| <= (sum over the path of |B_l|)^2 <= L sum over the path of |B_l|^2. A link of N(c) lies on the paths of at most L points x. So the mean over the L^d points x of sum over the path of |B_l|^2 is at most L^(1-d) |B|^2_(N(c)). Use |mean|^2 <= mean of squares for the first derivative. A free mu-link in the block B lies in N(y_B, mu) and N(y_B - L e_mu, mu); a crossing link lies in one N(c). 3. Write W = rho n with rho = |W| and n = W^. Then n' = (W' - <n, W'> n)/rho and

  n'' = [P W'' - 2 rho' n']/rho - |n'|^2 n,  P the projection orthogonal to n.

 |rho'| = |<n, W'>| and rho |n'| = |P W'|, so 2 |rho'| |n'| <= |W'|^2/rho and |n'|^2 <= |W'|^2/rho^2. Hence |n''| <= |W''|/rho + 2 |W'|^2/rho^2. Use item 2 and rho >= r.

4. q(U_p) = (1/2) |1 - U_p|^2 gives the exact identity

  q(U_(1,p)) - q(U_(0,p)) - dq/dt(0) = (1/2) P_p^2 + <U_(0,p) - 1, U_(1,p) - U_(0,p) - dU_p/dt(0)>.

 The last vector is the integral of (1 - t) d^2 U_p/dt^2, so its norm is at most (1/2) sup |d^2 U_p/dt^2| <= 2 sum over l in p of |B_l|^2. A link lies in 2 (d - 1) plaquettes. So the plaquette error is at most delta_0' 2 . 2 (d - 1) |B|_2^2. In the same way, with q(V^* W^) = (1/2) |V - W^|^2,

  q_c(1) - q_c(0) - dq_c/dt(0) = (1/2) Omega_c^2 + <W^_c(U_0) - V_c, W^_c(U_1) - W^_c(U_0) - dW^_c/dt(0)>,

 and the last vector has norm at most (1/2)(1/r + 2/r^2) L^(2-d) |B|^2_(N(c)) by item 3. Sum over c with the factor two of item 2. 5. The plaquette part of item 4. QED.

**Lemma MU. PROVED (hand).** Let U_0 in S satisfy (R1) with N_T delta < 1, and put r_0 = 1 - N_T delta, mu_* = 1 - 2 N_a delta/r_0 > 0 and

  G(delta) = 2 (d - 1) L^(d-2) delta + 2 n_I (d - 1)(L - 1) L^(d-2) delta^2.

1. For each c, the map xi -> (derivative of W^_c along the curve that multiplies every crossing link of c by e^(t xi) on the left) is, after right multiplication by W^_c^(-1), within 2 N_a delta/r_0 of the identity of su(2). It moves no other W^_c' (a crossing link of c lies only on the straight paths of W_c). So W^ : S -> SU(2)^(coarse links) is a submersion at U_0, and Fib(V) ∩ S is a manifold near U_0.
2. If kappa' is finite and U_0 is a delta-regular critical point of F_V, then kappa' |W^_c(U_0) - V_c| <= sqrt 2 G(delta)/mu_* for every c.
3. If kappa' = infinity and U_0 is a delta-regular critical point of f on Fib(V) ∩ S, then df(U_0)[B] = sum over c of <lambda_c, dW^_c(U_0)[B]> for all B, with multipliers lambda_c tangent to SU(2) at V_c and |lambda_c| <= G(delta)/mu_*.

*Proof.* 1. Fix c and a unit xi in su(2). Along U_t(c(z)) = e^(t xi) U_0(c(z)) for all z in the face (all other links fixed), T_x(t) = a_x e^(t xi) U(x_perp, mu) b_x, so dW_c/dt(0) = L^(-d) sum_x (a_x xi a_x^(-1)) T_x = xi W_c + e_1 with |e_1| <= 2 max |1 - a_x| <= 2 N_a delta. Hence dW^_c/dt(0) = P(dW_c/dt)/r_c = xi W^_c + P e_1/r_c, because xi W^_c is orthogonal to W^_c. The straight paths of W_c' for c' = (y'', mu') use only links of direction mu' inside B(y''), inside B(y'' + L e_mu') and across the face of c'. So no other W_c' moves.

 The plaquettes that move are those that contain a crossing link of c. A face plaquette (two crossing links of c) becomes e^(t xi) U_P U_s e^(-t xi) U_s^(-1) in the form of Lemma TG item 3, so dU_P/dt(0) = xi U_P - U_P xi', xi' = U_s xi U_s^(-1), and dq(U_P)/dt(0) = -Re(U_P (xi - xi')) = <Im U_P, xi - xi'>. Its size is at most |Im U_P| 2 |1 - U_s| <= 2 n_I delta^2. A plaquette with one crossing link of c has |dq/dt(0)| = |<Im U_P, xi~>| <= delta (xi~ a conjugate of xi). There are (d - 1)(L - 1) L^(d-2) face plaquettes and 2 (d - 1) L^(d-2) plaquettes of the second kind. So |df/dt(0)| <= G(delta).

 2. Let sigma = |P V_c|, the norm of the part of V_c orthogonal to W^_c. If sigma = 0 there is nothing to prove ((R2) then gives W^_c = V_c). Else take xi = -(P V_c) W^_c^(-1)/sigma; it is a unit pure quaternion because P V_c is orthogonal to W^_c. Then dq_c/dt(0) = -<V_c, dW^_c/dt(0)> = sigma - <P V_c, e_1>/r_c >= sigma mu_*. Criticality gives kappa' sigma mu_* <= G(delta). With (R2), V_c^* W^_c = cos phi + (unit) sin phi with phi in [0, pi/2], sigma = sin phi and |W^_c - V_c| = 2 sin(phi/2) <= sqrt 2 sin phi.

 3. By item 1 the constraint is regular, so the Lagrange rule holds. Take xi = lambda_c V_c^(-1)/|lambda_c|: then df/dt(0) = <lambda_c, xi V_c + P e_1/r_c> >= |lambda_c| mu_*. QED.

## 6. Theorem E1

**Theorem E1 (quadratic growth and Hessian bound at every regular critical point, uniform in the background). PROVED (hand; author only).** Let d >= 2, L >= 2, any torus as in section 2, any coarse field V, any kappa' in [1, infinity]. Let delta > 0 and 0 < rho <= 1 satisfy

  r_* = 1 - N_T delta - L rho > 0,  theta_* = 1 - 2 N_M delta/r_* > 0,  mu_* = 1 - 2 N_a delta/(1 - N_T delta) > 0.

Put chi = 1 - rho^2/24, K = max(K_P, K_Omega)/chi^2 with r = r_*, theta = theta_* in Lemma CO, Lambda = c_kappa G(delta)/mu_* with c_kappa = sqrt 2 for kappa' finite and 1 for kappa' = infinity, and

  gamma = 1/K - 8 (d - 1) delta - 2 Lambda L^(2-d) (1/r_* + 2/r_*^2).

Let U_0 in S be a delta-regular critical point for (V, kappa'). Then for every B on the free links with max |B_l| <= rho (and with W^(U_0 e^B) = V when kappa' = infinity),

  F_V(U_0 e^B) - F_V(U_0) >= (gamma/2) sum over free links of |B_l|^2.

In particular the second derivative of t -> F_V(U_0 e^(t B)) at 0 (for kappa' = infinity: the Hessian of f on the fibre, in the slice S) is at least gamma |B|_2^2. The constants do not depend on V, on kappa', on the torus or on y.

**Numbers for L = 2, d = 4.** With delta <= 10^(-5) and rho <= 1/40: r_* >= 0.9499, K <= 204, Lambda <= 3.4 x 10^(-4), gamma >= 1/250. So

  F_V(U_0 e^B) - F_V(U_0) >= |B|_2^2/500,  Hessian of y F_V >= y/250.

(Exact rational arithmetic with sqrt 2 < 14143/10000 confirms K < 203.74, 1/(2K) > 0.0024542, error terms < 0.0003975, gamma/2 > 0.002056.) The regular set is: every fine plaquette has q <= 5 x 10^(-11), and no kernel bond is frustrated.

*Proof.* Put U_1 = U_0 e^B and U(t) = U_0 e^(t B). On the line, |W_c(U(t)) - W_c(U_0)| <= sup |dW_c/dt| <= max over x of the sum of |B_l| over the path of x <= L rho. With Lemma TG item 6, |W_c(U(t))| >= r_*. Lemma CO applies with eps_M = N_M delta and r = r_*. On a free link D_l = 2 sin(|B_l|/2) >= chi |B_l|. So

  |B|_2^2 <= K (sum_p P_p^2 + sum_c Omega_c^2).  (1)

Case kappa' finite. dF_V(U_0)[B] = 0. By Lemma MU item 2, kappa' s <= Lambda. Lemma TA item 4 and kappa' >= 1 give F_V(U_1) - F_V(U_0) >= (1/2)(sum P^2 + sum Omega^2) - [4 (d - 1) delta + Lambda L^(2-d)(1/r_* + 2/r_*^2)] |B|_2^2. Use (1).

Case kappa' = infinity. Omega_c = 0 for all c. By Lemma MU item 3, df(U_0)[B] = sum_c <lambda_c, dW^_c/dt(0)>. Since W^_c(U_1) = W^_c(U_0), dW^_c/dt(0) = -(integral of (1 - t) d^2 W^_c/dt^2), of norm at most (1/2)(1/r_* + 2/r_*^2) L^(2-d) |B|^2_(N(c)) by Lemma TA item 3. So |df(U_0)[B]| <= Lambda L^(2-d)(1/r_* + 2/r_*^2) |B|_2^2. Lemma TA item 5 and (1) with Omega = 0 give the claim.

Hessian. For kappa' finite apply the bound to t B and let t -> 0. For kappa' = infinity, a tangent vector B of Fib(V) ∩ S at U_0 is the velocity of a curve U_0 e^(B(t)) in the fibre with B(t) = t B + O(t^2) (Lemma MU item 1); apply the bound to B(t). QED.

**Proposition SC (the same inequality away from critical points). PROVED: it is Lemma TA item 4 with (1).** For kappa' finite, any U_0 in S with (R1) and kappa' max_c |W^_c(U_0) - V_c| <= Lambda', and any B with max |B_l| <= rho:

  F_V(U_0 e^B) >= F_V(U_0) + dF_V(U_0)[B] + (1/(2K) - 4 (d - 1) delta - Lambda' L^(2-d)(1/r_* + 2/r_*^2)) |B|_2^2.

So the Hessian of F_V in the exponential chart at U_0 is bounded below at every such point, critical or not.

## 7. Consequences: one well, marks, the barrier, flat backgrounds

All statements of this section are for L = 2, d = 4 with delta_0 = 10^(-5), rho_0 = 1/40, unless a general form is given. "Critical point" means: of F_V on S for kappa' finite, of f on Fib(V) ∩ S for kappa' = infinity.

**Lemma LOC (fields without marks are close). PROVED.** Let U_0, U_1 be in S with |1 - U_(i,p)| <= delta_i for all p (N_T delta_i < 1) and |W^_c(U_i) - V_c| <= s_i for all c. Then on every free link

  D_l <= (2 N_T + N_E)(delta_0 + delta_1) + s_0 + s_1  (= 24 (delta_0 + delta_1) + s_0 + s_1 for L = 2, d = 4).

*Proof.* P_p <= delta_0 + delta_1. Lemma CO (i): D_l <= n_I (delta_0 + delta_1) on internal links. Lemma TG item 6: |U_i(c_0) - W^_c(U_i)| <= 2 N_T delta_i, so D_(c_0) <= 2 N_T (delta_0 + delta_1) + s_0 + s_1. Lemma CO (ii) adds N_E (delta_0 + delta_1). QED.

**Corollary 1 (one well in the regular set). PROVED.** For every V and every kappa' in [1, infinity], F_V has at most one delta_0-regular critical point in S, that is, at most one modulo G_0.

*Proof.* Let U_0, U_1 be two. By Lemma MU, s_i <= Lambda/kappa' <= 3.4 x 10^(-4). Lemma LOC gives D_l <= 48 x 10^(-5) + 6.8 x 10^(-4) < 2 sin(1/80). So U_1 = U_0 e^B with max |B_l| <= rho_0. Theorem E1 at U_0 gives F_V(U_1) - F_V(U_0) >= |B|^2/500. Theorem E1 at U_1 with -B gives F_V(U_0) - F_V(U_1) >= |B|^2/500. So B = 0. QED.

**Corollary 2 (what lies outside the well carries a mark). PROVED.** Let U_0 be a delta_0-regular critical point for (V, kappa'). Let U_1 be in S, U_1 = U_0 e^B with |B_l| <= pi, and max |B_l| > rho_0. Then U_1 has a fine plaquette with |1 - U_p| > 1/2000 (q > 1.25 x 10^(-7)), or a kernel bond with |W^_c - V_c| > 1/100 (q_c > 5 x 10^(-5)), or a coarse link with W_c = 0 (then some plaquette has |1 - U_p| >= 1/9).

*Proof.* If not, Lemma LOC with delta_1 = 1/2000, s_1 = 1/100, s_0 <= 3.4 x 10^(-4) gives D_l <= 0.02258 < 0.024999 < 2 sin(1/80) on every free link. QED.

**Corollary 3 (the barrier scales with y). PROVED.** Let U_0 be as in Corollary 2. On the set {max |B_l| = rho_0}, F_V - F_V(U_0) >= rho_0^2/500 = 1/800000. So every continuous path in S (in Fib(V) ∩ S for the delta kernel) from U_0 to a field outside the ball {max |B_l| <= rho_0} passes a point where the exponent y F_V exceeds its value at U_0 by at least y/800000. Inside the ball y (F_V - F_V(U_0)) >= y |B|^2/500, so U_0 is the only minimum point of the ball. A second critical point inside the ball is not excluded by this row; by Corollary 1 it is not delta_0-regular (it has a plaquette with q > 5 x 10^(-11) or a frustrated kernel bond), and it lies above U_0 by at least y |B|^2/500.

**Second wells: the account asked for.** On file: Theorem WELL (row 1753, check 1757, Lean `lean/well/WellCert.lean`), a strict local maximum of the weight that is not global, in the frustrated coarse-plaquette block with a fixed exterior; CHIMNEY-WELL (row 1783, check 1786, Lean `lean/well/ChimneyCert.lean`), a fixed-exterior second well at V = I with one fine plaquette at -1; the wells of row 1804 (check 1807), with all fine traces positive, where the planar ones are kernel-frustrated (c(conj(V) W) <= -0.843). Their barriers are small multiples of beta (row 1807: planar <= 1.9 x 10^(-4) beta, chimney <= 0.097 beta; row 1816: escape losses <= 7 beta/80 and <= 9 beta/100). These are wells of the straight-path blocks with L_c = 2, 4 and a frozen exterior. For the cell-averaged block of Lemma A the corollaries say:

- A background V that has a delta_0-regular critical point has exactly one of them. This is the well of the fluctuation integral.
- Every other critical point of F_V is not delta_0-regular (Corollary 1). Every field outside the ball of Corollary 2 carries a mark: a fine plaquette with q > 1.25 x 10^(-7), or a kernel bond with q_c > 5 x 10^(-5). Inside the ball every other point lies strictly above U_0. All certified wells on file carry such a mark in their own blocks: a plaquette at -1 (q = 2), a kernel bond at c <= -0.843 (q_c >= 1.843), or a frustrated coarse plaquette (then V has no regular critical point).
- In the exponent a mark costs at least y x 1.25 x 10^(-7) (plaquette) or 2 a x 5 x 10^(-5) (kernel bond), and the barrier around the regular well is at least y/800000. Both scale with y. This is the sense in which the second wells are harmless at weak coupling.
- NOT proved here: a bound on the probability of the marks (section 8, (N3)). The corollaries bound the action, not the measure.

**Theorem FG (flat backgrounds: a global bound with no small parameter). PROVED (hand).** Let V be a coarse field whose coarse plaquette products are all 1, and Ubar(V) the field of S with every internal link 1 and every crossing link of c equal to V_c. Then F_V(Ubar(V)) = 0, and for every U in S with all W_c(U) != 0, every kappa' in [1, infinity] (U in Fib(V) for kappa' = infinity):

  F_V(U) >= (1/(2 K_fl)) sum over free links of |U_l - Ubar_l(V)|^2,  K_fl = max(n_I m_I + 12 m_P L^(d-1) nbar f_* + 3 N_E m_E, 3 L^(d-1)).

For L = 2, d = 4: K_fl = 516, so F_V(U) >= dist^2/1032. This holds at every coupling and for every U, also at every second well of a flat background.

*Proof.* The plaquettes of Ubar are 1 (inside blocks and on faces trivially; on the seams they are the coarse plaquettes), and W_c(Ubar) = V_c. So F_V(U) = (1/2) sum_p |1 - U_p|^2 + (kappa'/2) sum_c Omega_c^2 exactly, with Omega_c = |W^_c(U) - V_c|. Lemma CO (i), (ii) hold with P_p = |1 - U_p|. In place of (iii): D_(c_0) <= Omega_c + |1 - R^|, and R^ is the unit quaternion nearest to Rbar, so |1 - R^| <= 2 |1 - Rbar| <= 2 sum_p f_c(p) |1 - U_p|. Repeat (iv) with 1/(theta r) replaced by 2. QED.

**Corollary L (the abelian quadratic model: (E1) complete, every background). PROVED.** For real link fields theta in the tree gauge (theta = 0 on tree links), with Q the linear block map of row 1859 section 4:

  |theta|^2 <= K_lin (|d theta|^2 + |Q theta|^2),  K_lin = max(n_I m_I + 3 m_P L^(d-1) nbar f_* + 3 N_E m_E, 3 L^(d-1))  (= 192 for L = 2, d = 4).

So d^* d + Q^* Q >= 1/192 on tree-gauge fields, and d^* d >= 1/192 on ker Q. In the model of row 1859 section 4 the fibre is affine and the action is quadratic. So for every coarse v, with theta_0(v) the minimiser on the fibre: S_y(theta) - S_y(theta_0(v)) = (y/2) |d(theta - theta_0)|^2 >= (y/384) |theta - theta_0|^2 in the tree gauge, hence also for the distance modulo the gauge maps that vanish on coarse sites. No small-field condition is needed. There is no slow mode.

*Proof.* The linear form of Lemma CO: relations (i), (ii) are the abelian Stokes sums; in (iii) theta = r = 1 and Omega_c = |(Q theta)(c)|. The cross term of the quadratic action vanishes because theta_0 is the minimiser on an affine space with direction ker Q. QED.

**Guide values (floats; not proof steps).** A Bloch computation for L = 2, d = 4 (49 free links per block; grids of 2^4, 4^4 and 6^4 coarse momenta; inverse iteration) gave: lowest eigenvalue of d^* d + Q^* Q in the tree gauge 0.0942 (at momentum 0); of d^* d on ker Q in the tree gauge 0.1075; of d^* d on ker Q orthogonal to the gauge directions 1.4228. The proved 1/192 = 0.0052 is a factor 18 below the first. The non-negative matrix of relations (i)-(iii) at a flat point has exact row-sum bound 10 and column-sum bound 16 (integer enumeration), so a Schur test would give K <= 160; its l^2 norm squared is near 41.6 (float power iteration). A certified enumeration could therefore replace K = 204 by a number near 42, and delta_0 by about 5 x 10^(-5). Random tests of Lemma TA item 4 and of (1) on a 4^4 torus found no violation.

## 8. What is not proved (the complement, and the form (W-C) consumes)

Theorem E1 is the estimate (E1) at every delta_0-regular critical point. Its set of backgrounds is

  Bg(delta_0) = {V : F_V has a delta_0-regular critical point}.

Bg(delta_0) contains every flat V (Theorem FG) and is open (the Hessian is non-degenerate, so the implicit function theorem applies). The following items are open. I did not prove that the complement of Bg(delta_0) is paid.

- **(N1) Existence, or background regularity (E1-reg). OPEN.** Statement: there are explicit delta_1 > 0 and C such that, if some U in S has |1 - U_p| <= delta_1 for all p and W^(U) = V, then F_V has a C delta_1-regular critical point (C delta_1 <= delta_0). Row 1859 states (E1) "at the minimiser" for V in a set {q(coarse plaquette) <= eps^2}; the inclusion of that set in Bg(delta_0) is (E1-reg) with one more step. Route (ARGUED): Proposition SC bounds the Hessian below at every nearby point, so a continuation along -H^(-1) grad F reaches a critical point if H^(-1) is bounded in the sup norm; H has range two blocks, so its inverse decays exponentially (Neumann series), but the rate must be uniform in kappa', which needs the constraint directions removed first. I did not do this. GUESSED: the sup-norm constant is of order (Lambda_H/gamma)^5, about 10^17 to 10^20 with gamma = 1/250, and far smaller with a sharp gamma. This is Balaban's regularity of the background field. It is the first missing piece.
- **(N2) Localisation. OPEN.** Theorem E1 assumes (R1), (R2) on the whole torus. The consumer needs it on a region with the rest of the field held. Every relation of Lemmas TG, CO, TA, MU involves two neighbouring blocks only, so a regional form is expected (ARGUED). It is not written.
- **(N3) Payment of the marks. OPEN.** The marks of Corollary 2 are at small thresholds: q > 1.25 x 10^(-7) on a plaquette, q_c > 5 x 10^(-5) on a kernel bond. Theorem T of row 1801 (check 1806) bounds P(Gamma bad) by exp(-2 beta (1 - delta) |Gamma|) for plaquettes with c(U_p) <= -1 + delta, that is q >= 2 - delta. Its second line, E exp(-tau sum c) <= 1, gives exp(-tau (t - 1) |Gamma|) for the event q >= t, which is no bound for t < 1. So SHEET does not pay these marks. Needed: (PAY-t) P(q_p >= t on Gamma) <= (C_1 y^(a_1) e^(-c_1 y t))^|Gamma|, uniformly in the volume, for the bare Wilson law. It needs the entropy factor of the Gaussian regime (a ratio of partition functions, not a sign flip). Not on file. The kernel-bond marks are paid exactly by the kernel when the coarse links are integrated (row 1816 item (1): Haar independence): P(q_c > t) <= exp(-2 a t)/(normalisation), ARGUED from that row, not re-derived for the polar kernel.
- **(N4) Later steps.** For step 2 and later the fine law is not Wilson. (E1) for a blocked action needs its Hessian, which is (E2)/(E3) of row 1859. Not touched. Row 1861 (read after it was written) shows that (E3) in row 1859's form is false for the exactly carried readout; (E1) is a statement about the blocked action and is not affected, but its consumer (W-C) must be restated first.
- **(N5) Checks.** No other model checked this row. No Lean. The explicit numbers rest on hand counts for L = 2, d = 4 (confirmed by an integer enumeration, as a guide).

**Sizing of the weak floor from the proved constants (GUESSED; a guide for the lead).** Typical fine plaquettes have q of order 1/y (3/(4 y) at leading order, recalled), so (R1) needs y delta^2 well above 1. With delta_0 = 10^(-5) for the critical point and the mark threshold 1/2000: y above about 10^10 to 10^11 from (R1) at the critical point, and above A x 8 x 10^6 from the marks (A the entropy exponent of (PAY-t), not known). (N1) with its guessed constant would raise this by many orders. With the guide value of K the first number drops by a factor of about 25. Row 1859 guessed 10^4 to 10^6; the proved constants here do not reach that range. All of these lie far below the release floor 2^2800.

## 9. Twins

| Claim | Label | 4D U(1) twin | 5D SU(2) | K7 (mixed weight near (1.5, 0.9)) |
|---|---|---|---|---|
| Lemma TG: tree gauge; every link an ordered product of plaquette variables with no conjugation | PROVED | holds verbatim (it is the abelian Stokes sum) | holds verbatim; counts with d = 5: n_I = 4, m_I = m_E = 8, N_E = N_M = 8, N_a = 4, N_T = 12, nbar = 4 | no weight in it |
| Lemma CO: two-point inequality, K_P = 84 + 108/(theta^2 r^2) | PROVED | holds verbatim with theta = 1 (no conjugation term) | holds; K_P = 224 + 288/(theta^2 r^2) | no weight in it |
| Lemma TA: Taylor step | PROVED | holds verbatim | holds with 4 (d - 1) = 16 and L^(2-d) = 1/8 | ARGUED: for the cost q - a_K q^2 with a_K = (4 beta_A/3)/(beta_F + 8 beta_A/3) <= 1/2, the identity e(q_1) - e(q_0) - de/dt = (1 - 2 a_K q_0)(q_1 - q_0 - dq/dt) - a_K (q_1 - q_0)^2 and (q_1 - q_0)^2 <= (delta + 2 rho)^2 P_p^2 change 1/2 into at least 0.497 at rho = 1/40 |
| Lemma MU: multiplier <= sqrt 2 G(delta)/mu_* | PROVED | holds with mu_* = 1 and no face term | holds; G = 64 delta + 256 delta^2 | ARGUED: same, the gradient of the cost changes by a factor in [1 - 2 a_K q, 1] |
| Theorem E1: quadratic growth gamma/2 >= 1/500, Hessian >= y/250, at every delta_0-regular critical point | PROVED | holds verbatim with the same or better constants. Correct: the fluctuation operator of free photons under a block constraint is also stable. So (E1) does not read the group | holds with gamma >= 1/1300 at delta <= 10^(-5), rho <= 1/40 (K <= 544; same exact arithmetic). So (E1) does not read the dimension | ARGUED: holds with y = beta_F + 8 beta_A/3 and gamma near 1/252. It reads only this stiffness. At the K7 point y is about 3.9 and the regular set (q <= 5 x 10^(-11) on every plaquette) has negligible weight, so (E1) is void there and claims nothing about the first-order line |
| Corollaries 1-3: one regular well; marks outside it; barrier y/800000 | PROVED | hold verbatim. The U(1) second wells on file (row 1783: two wells at zero staples, barrier above 17 b/100) carry a plaquette with flux near pi, a mark | hold with the d = 5 numbers | ARGUED as for Theorem E1 |
| Theorem FG: F_V >= dist^2/1032 at flat V, every U, every coupling | PROVED | holds verbatim | holds with K_fl = 32 + 1152 + 192 = 1376 | fails as stated for the mixed cost (q - a_K q^2 is not bounded below by a multiple of q on [0, 2] when a_K = 1/2); holds on {q <= 1} with half the constant (ARGUED) |
| Corollary L: d^* d + Q^* Q >= 1/192; (E1) complete for the abelian quadratic model | PROVED | it is the U(1) (non-compact) statement | 1/512 | reads only the stiffness |
| (N1) existence, (N2) localisation, (N3) payment of marks | OPEN | the same gaps | the same gaps | - |

Twin verdict (crux card section 3). Every proved line of this row holds verbatim for the U(1) twin and in 5D. (E1) is a tree-level stability statement of the block constraint. It reads the block map, not the group, the dimension or the weight. It is a supporting lemma for a weak step. It is not an input to the purity bound.

## Ladder update

**PROVED in this row (hand; author only; not checked by another model; no Lean).**

- Lemma TG: in the tree gauge of the blocks every internal link, every crossing link relative to the base crossing link, and every term of the cell average is an ordered product of plaquette variables with no conjugation; explicit counts.
- Lemma CO: sum of |Delta U_l|^2 <= K_P sum |Delta U_p|^2 + K_Omega sum |Delta W^_c|^2 for two fields of the slice; K_P = 84 + 108/(theta^2 r^2), K_Omega = 24/theta^2 for L = 2, d = 4.
- Lemma TA, Lemma MU, Proposition SC: second-order control of the Wilson cost and of the polar kernel along e^(t B); the kernel gradient at a regular critical point is at most sqrt 2 G(delta)/mu_*, uniformly in the kernel strength.
- Theorem E1: at every delta-regular critical point U_0 of the joint exponent y F_V (soft polar kernel with 2 a >= y, or the delta kernel), for every V, every torus: F_V(U_0 e^B) - F_V(U_0) >= (gamma/2) |B|^2 for max |B_l| <= rho; L = 2, d = 4: delta_0 = 10^(-5), rho_0 = 1/40, gamma >= 1/250. So the Hessian of the action on the fibre modulo the gauge maps that fix V is at least y/250.
- Corollaries 1-3: at most one regular critical point per background; every field outside the ball rho_0 has a plaquette with q > 1.25 x 10^(-7) or a kernel bond with q_c > 5 x 10^(-5); barrier at least y/800000.
- Theorem FG: at flat V, F_V(U) >= dist^2/1032 for every U at every coupling. Corollary L: d^* d + Q^* Q >= 1/192 in the tree gauge, so (E1) holds for the abelian quadratic model at every background with gamma_0 >= 1/192.

**CITED.** Row 1859 (Lemma A, the block, (W-C), (E1)); rows 1801/1806 (Theorem T, SHEET); rows 1808/1816; rows 1753/1757, 1783/1786, 1804/1807 and the two Lean well files (the wells and their marks); row 1861 (the form of (E3)). Balaban's block average and background-field method (not read in the primary text in this row).

**ARGUED.** The K7 column. The route to (N1) and (N2). The kernel-bond payment in (N3).

**GUESSED.** The sup-norm constant of (N1). The floor sizing of section 8.

**Not done.** (N1) existence of the regular critical point on a small-field set of V; (N2) the regional form; (N3) the probability of the marks at small thresholds; (N4) blocked actions. Constants for L > 2 are given only by the general formulas. No cross-provider check, no Lean.

**Band ledger, for the lead.**

| Entry | Now on file | After this row |
|---|---|---|
| Weak endpoint | existential y_F > 2^2800 | unchanged. No endpoint moved |
| (E1) of row 1859 | open, no number; float guide not run | proved at regular critical points with gamma_0 >= 1/250 (L = 2, d = 4), delta_0 = 10^(-5); complete for the abelian quadratic model (1/192); float guide run: 0.094 (tree gauge), 1.42 (gauge-orthogonal, on ker Q). Open: (N1), (N2), (N3) |
| SU2 rungs SW-a to SW-e, weak-coupling reading | wells certified at order-one beta in straight blocks | for the cell-averaged block: one regular well per background, all else marked, costs proportional to y (Corollaries 1-3). Not group-reading |
| G-k | open at order-one coupling | not touched: Theorem E1 is void at beta in [2, 8] (regular set negligible, consistent with REG-RARE of row 1812) |

**Next rungs (proposed).**

1. A cross-provider check of Lemmas TG, CO, TA, MU and Theorem E1 (short, all hand algebra), with a Lean or exact-integer certificate of the relation matrix to replace K = 204 by its l^2 norm (guide 41.6) or its Schur bound 160.
2. (N1): the sup-norm bound for the inverse Hessian on the fibre, uniform in kappa' (first for the abelian quadratic model, where Corollary L gives the l^2 gap 1/192 and the operator is explicit and periodic).
3. (N3): (PAY-t), a small-threshold Peierls bound for the bare Wilson law with the Gaussian entropy factor.
4. Before 2 and 3: restate (W-C) after row 1861, because its item (iii)/(iv) and (E3) changed.

RESULT: (E1) PROVED in conditional form, weak endpoint unmoved: for the cell-averaged polar-kernel block of Lemma A (soft kernel with 2a >= y, or delta kernel), at every delta-regular critical point U_0 of the joint exponent (every fine plaquette |1 - U_p| <= delta, no frustrated kernel bond), for every background V, torus and kernel strength, F_V(U_0 e^B) - F_V(U_0) >= (gamma/2)|B|^2 for max|B_l| <= rho in the block tree gauge, so the Hessian on the fibre modulo gauge is >= gamma y, with explicit constants for L = 2, d = 4: delta_0 = 10^-5, rho_0 = 1/40, gamma >= 1/250 (hand proof via an exact tree-gauge calculus, a two-point inequality with K <= 204, a Taylor step and a kappa-uniform multiplier bound; author only, unchecked, no Lean). Second wells accounted for the action: at most one regular critical point per background, every field outside the rho_0-ball has a fine plaquette with q > 1.25e-7 or a kernel bond with q_c > 5e-5, barrier >= y/800000; at flat V, F_V >= dist^2/1032 for every U at every coupling; for the abelian quadratic model (E1) is complete at every background (d*d + Q*Q >= 1/192 in the tree gauge; float guide 0.094, and 1.42 gauge-orthogonal on ker Q): no slow mode. NOT proved: existence of the regular critical point on a small-field set of V (E1-reg, Balaban's background regularity), the regional form, and the probability of the marks (Theorem T/SHEET pay only plaquettes near -1, not thresholds 1e-7), so the complement is not paid. Every proved line holds verbatim for U(1) and in 5D (gamma >= 1/1300), K7 reading ARGUED: a group-blind supporting lemma, not a purity input.
