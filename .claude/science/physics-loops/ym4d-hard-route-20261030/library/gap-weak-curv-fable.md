lead: anthropic/claude-fable-5-2/medium mac-mini-worker
lease_until: 2026-11-30T10:16:59Z

# Row 1901, `gap-weak-curv-fable`: Lemma CV check and Lemma PC with kappa

Status: DONE 2026-11-29T23:54Z (date -u). Started 2026-11-29T22:16:59Z, pinned commit `a2130a5f1`, branch `claude/ym4d-hard-route`. Author only: Claude Fable 5.2 (medium), Mac mini worker. No second reader. No Lean. Not committed (this machine has no push rights). The sections are in the order written: 3 (Lemma CV), 4 (object), 6 (Brascamp-Lieb), 5.1-5.5 (Lemma PC, with the float log in three parts), 7 (twins), 8 (price), 9 (labels), RESULT.

Labels: PROVED (here, by hand, author only, unless a check is named), CITED (file and line), ARGUED, GUESSED. Floats guide only; they are never proof steps.

Credit: the ternary block and its carry are row 1860 (Astra, `library/gap-weak-tool-astra62.md`). The exterior coordinates are row 1878 (Astra, `library/gap-weak-exterior-astra62.md`). Lemma CV and Lemma PC as targets are row 1895 (Fable, `library/gap-weak-design-fable.md`). Tree marginality is Lemma T of row 1859. Balaban's block averaging and the Sussman-Alpoge account (Claude and Codex as authors of their text) stand behind the block and the Brascamp-Lieb use, as those rows cite them.

## 0. Plan

1. Read the design file sections 5, 6, 9 (done) and the definitions in rows 1860 and 1878 that the two lemmas read.
2. Part 1: check Lemma CV (a), (b), (c) line by line. Redo the count.
3. Part 2: Lemma PC. Write the exact object. Prove or refute. Float guide if memory allows.
4. Brascamp-Lieb step rebuilt.
5. Price, twin readings, RESULT.

## 1. Reading log

- Read in full: `library/gap-weak-design-fable.md` (178 lines), `library/ladders/README.md`, GOAL.md, FINISH.md head and row texts 1895, 1901.
- Read in full: `library/gap-weak-tool-astra62.md` (row 1860, 270 lines). Read lines 1-260 of `library/gap-weak-exterior-astra62.md` (row 1878): (1)-(2), the regularity proofs, (9)-(16), the fold.

## 2. Repo search

- `grep -i "curvature covariance|Lemma CV|Lemma PC|Brascamp"` in `library/open-core.md`: 0 hits. In FINISH.md the labels CURV-L, Lemma CV, Lemma PC occur only in rows 1895 and 1901 (the other hits are unrelated "Lemma PC" / "CV" strings of older rows). So neither lemma is attacked elsewhere.
- Brascamp-Lieb is named in about 34 files. None rebuilds it. `library/convex-maximal-correlation.md` L21-L31 uses it and Prekopa by name only. Section 6 below rebuilds the step this row needs, down to Prekopa's theorem.
- Lemma T of row 1859 (`library/gap-weak-step2-fable.md` L83-L96, check 1866 HOLDS) is the cell-mean form of Lemma CV (a). CITED, as the design file says.

## 3. Part 1. Lemma CV: verdict HOLDS (PROVED, author only; this is a second derivation by the same model, not an independent check)

Setting. d >= 2 (used for d = 4, 5). Fine torus with all periods divisible by 3. Roots R = 3 Z^d. Norms count plaquettes (or links), per real colour. d is the fine curl, d_c the coarse curl on 2-cochains and the coarse gradient on 0-cochains. The flat derivative of the block of row 1860 on the positive coarse bond c = (y, y + 3 e_mu) is

  (Q a)(c) = E_t [ pathsum(a; y -> y+t) + sum_{i=0,1,2} a_mu(y + t + i e_mu) - pathsum(a; y + 3e_mu -> y + 3e_mu + t) ],

t uniform in {-1,0,1}^d, the same order of steps in the two path sums. So Q = S - d_c sigma, with (S a)(c) = E_t sum_i a_mu(y + t + i e_mu) and sigma(a)(y) = E_t pathsum(a; y -> y+t). This is CITED from `library/gap-weak-tool-astra62.md` L27 and L198. I checked it against L27: the block is the normalised mean of the path words, and at the identity its derivative is the weighted path sum (L29).

**(a) PROVED.** For every fine 1-cochain a: ||d_c Q a||^2 <= 3^(4-d) ||d a||^2.

Proof, redone. (1) d_c d_c sigma = 0, so d_c Q a = d_c S a. (2) Fix a coarse plaquette P = (y; mu, nu) and t. The four terms of (d_c S a)_P at this t are a_mu summed on the 3 links from y + t, a_nu summed on the 3 links from y + t + 3 e_mu, minus a_mu on the 3 links from y + t + 3 e_nu, minus a_nu on the 3 links from y + t. This is the circulation of a round the 3 x 3 square with base y + t in the (mu, nu) plane. By the discrete Stokes identity it equals the sum of the 9 fine curls (d a)_p in that square. (3) So (d_c S a)_P = E_t sum_{p in Sq(y+t)} (d a)_p. Jensen in t and Cauchy-Schwarz on 9 terms give |(d_c S a)_P|^2 <= 9 E_t sum_{p in Sq(y+t)} |(d a)_p|^2. (4) Count. Every site z has exactly one representation z = y + t with y in R and t in {-1,0,1}^d. A fine (mu, nu) plaquette based at x lies in Sq(z) for exactly the 9 sites z = x - i e_mu - k e_nu, 0 <= i, k <= 2. Each pair (y, t) has weight 3^(-d). Summing over P of all orientations: sum_P |(d_c S a)_P|^2 <= 9 . 9 . 3^(-d) sum_p |(d a)_p|^2 = 3^(4-d) ||d a||^2. QED

The constant is sharp: for a(x) = e_nu-directed plane wave with momentum k -> 0 the 9 curls in a square agree and the coarse plaquette count is 3^(-d) times the fine count, so the ratio tends to 81 . 3^(-d). The design file's float guide (0.849 at period 18) agrees.

**Flat quadratic forms.** Define K_0 = d^* d and K_(j+1)[b, b] = inf{K_j[a, a] : Q a = b} (the level-(j+1) lattice is the root lattice of level j; the infimum over the empty set is + infinity). Then, by (a) and induction, K_j[b, b] >= 3^(j(d-4)) ||d b||^2 for every j >= 0 and every level-j cochain b: K_(j+1)[b,b] >= 3^(j(d-4)) inf ||d a||^2 >= 3^(j(d-4)) 3^(d-4) ||d_c Q a||^2 = 3^((j+1)(d-4)) ||d_c b||^2. PROVED.

Scope note (ARGUED, not needed for (b), (c) as stated). That K_j so defined is the Hessian at the flat field of the classical action A_j of row 1860 L53 needs: A_j is C^2 near the flat field, the constrained minimiser at flat V is the flat field, and the minimiser is non-degenerate modulo the root-fixed gauge. Then the multiplier vanishes at the flat field (the gradient of A_j is zero there), the second derivative of the constraint drops out, and the value function has Hessian inf{K_j[a,a] : Q a = b}. At j = 1 this is the implicit function theorem for the Wilson action with the flat covariance bound (5) of row 1860. At j >= 2 the C^2 property of A_j on its regular branch is an input of row 1860's design (L53, L67), UNVERIFIED there. So for j >= 2 read (b), (c) as statements about the recursively defined K_j.

**(b) PROVED.** Let y > 0, j >= 0, and let K be a linear subspace of level-j cochains (per colour) on which d is injective. The centred Gaussian on K with density proportional to exp(-(y/2) K_j[a, a]) has Cov(d a) <= 3^(-j(d-4)) I / y as operators on plaquette cochains. For j = 0, Cov(d a) = P_(dK)/y.

Proof. Let i_K be the inclusion. Cov(a) = (i_K^* K_j i_K)^(-1)/y. The compression keeps the order: i_K^* K_j i_K >= c i_K^* d^* d i_K > 0 with c = 3^(j(d-4)). Inversion reverses the order of positive definite forms. So Cov(d a) = d i_K Cov(a) i_K^* d^* <= (cy)^(-1) T (T^* T)^(-1) T^* with T = d i_K, and T (T^* T)^(-1) T^* is the orthogonal projection on dK. If K_j is + infinity somewhere on K the Gaussian lives on the subspace where it is finite and the same proof applies there. QED

Use on the fibre. On the fibre {Q a = 0}, d a = 0 forces a = d_0 phi + h with h harmonic. On a torus h is constant and S h = 3h, sigma-part zero, so Q h = 3h and h = 0; Q d_0 phi = d_c(phi|_R) = 0 makes phi constant on R (torus connected in coarse steps), a root-fixed gauge direction up to a global constant. So d is injective on every linear slice of the fibre transverse to the root-fixed gauge directions, and d a does not depend on the slice. Remark (ii) of the design file HOLDS.

**(c) PROVED.** m colours, independent, each as in (b). For any k distinct plaquettes, P(|(d a)_p| >= s for all k) <= xi_m(sigma)^k with sigma = y s^2 3^(j(d-4)) > m and xi_m(sigma) = (sigma/m)^(m/2) exp(-(sigma - m)/2).

Proof. The mk real coordinates (d a)_p^colour have covariance at most (v/y) I with v = 3^(-j(d-4)), by (b). The proof of `library/gap-weak-tool-astra62.md` L224-L230 uses only this operator bound: for 0 < lambda < 1/2, E exp[(lambda y/v) sum |.|^2] <= (1 - 2 lambda)^(-mk/2); Markov with lambda = (1 - m/sigma)/2 gives exp(-lambda sigma k)(1 - 2 lambda)^(-mk/2) = xi_m(sigma)^k. I rechecked the algebra: (1 - 2 lambda) = m/sigma and lambda sigma = (sigma - m)/2. QED

**Mark budget, 4D SU(2).** Join two distinct plaquettes if they share a link. A plaquette has 4 links and each link lies in 2(d - 1) = 6 plaquettes, so the degree is D = 4 . 5 = 20, the same number as the link graph of row 1860 (6d - 4 = 20). So (6) of row 1860 holds verbatim: B(sigma) <= 1/64 when xi_3(sigma) <= 1/1856, which holds at sigma = 25 (CITED: L240, with 24 < s_* < 25). Hence the bare Gaussian plaquette-mark budget is paid at y >= 25/s^2 in 4D, at every depth j. PROVED, with two reservations:
- The adjacency "share a link" is a choice of this row and of the design. If the consumer joins plaquettes that share only a 3-cube face-opposite or a vertex, D grows and the number 25 moves by a logarithm (for D = 24, xi_3 <= 1/2560 needs sigma about 25.1; float arithmetic, GUIDE).
- In 5D, D = 4 . 7 = 28 and the budget is paid at y >= 26 . 3^(-j)/s^2 (xi_3(26) < 1/3392: (26/3)^(3/2) e^(-23/2) = 25.5 . 1.01e-5 = 2.6e-4 < 2.95e-4; float arithmetic, GUIDE only).

At s = 1/16 the price is 6400. This is a price for the Gaussian with form y K_j. It is not a bound on a Wilson history (same caveat as row 1860 L238).

**What Part 1 does not show.** The interacting fibre law at depth j has quadratic part y_j K_j plus one-loop terms and is not Gaussian. (b) says nothing about it. That is Lemma PC (depth 0) and the hypothesis (RF_j) (depth j).

## 4. Part 2. Lemma PC: the object, and the float guide's build (step log)

**Object (CITED: `library/gap-weak-exterior-astra62.md` L34-L52, L132-L134, L199).** Per cell: 80 tree links set to 1 (root paths in increasing axis order); 136 free internal links, each tied to the parallel link one step nearer the root in its largest displaced higher direction by a plaquette variable G_i; on each positive face 27 crossings U_e = T_near(e)^(-1) w_c S_e T_far(e), with S_e a product of at most 3 tree increments H (26 per face, far-root frame). So 240 group coordinates G_i = exp(X_i) per cell. w_c solves V_c = D_c w_c/|D_c w_c|. -log F = y S(X, V) - sum_c log J_c, S = sum_p q_p. Plaquettes per cell: 216 uncut, 216 single-cut, 54 double-cut.

**Float guide code (GUIDE only).** Scratch folder `/tmp/curv1901` on the Mini (outside the clone): `blk.py` builds the 9^4 torus (81 cells, 58320 real coordinates, 39366 plaquettes) in torch float64 with autograd; `an.py` runs the tests. Checks passed at 22:3xZ: (i) the fine field built from (X, V) has block value V to 3e-16, also by an independent explicit walk over all 633 path words on the global field; (ii) the 240 selected plaquettes per cell have deficit exactly 1 - cos|X_i| (1.6e-15); (iii) plaquette counts 216, 216, 54 per cell; (iv) Hess_X S(0; V = 1) = W^T W to 2e-16. On random vectors ||W xi||^2 is about 10.5 |xi|^2.

**Exact Hessian identity (PROVED, elementary).** Along X + t xi write eta_p = F_p^(-1) dF_p/dt (imaginary quaternion, body velocity of the plaquette holonomy F_p). Then

  d^2/dt^2 S = sum_p [ Re(F_p) |eta_p|^2 + <Im F_p, d eta_p/dt> ].      (H)

Proof: dF/dt = F eta, d^2F/dt^2 = F eta^2 + F eta', Re(F eta^2) = -|eta|^2 Re F, Re(F eta') = -<Im F, eta'>, and q = 1 - Re F. At X = 0 and a flat coarse field, F_p = 1 and (H) is ||W xi||^2.

## 6. The Brascamp-Lieb step, rebuilt down to Prekopa's theorem (PROVED given Prekopa; Prekopa CITED from the literature, recalled, not rebuilt on file: a gap of the routine kind)

(Section 5, the verdict on Lemma PC, is written after the float guide and stands below.)

**Lemma BL-lin.** Let P in R^n be convex with non-empty interior. Let A be a symmetric positive definite matrix. Let Phi : P -> R be such that psi = Phi - (1/2) x^T A x is convex on P. Let mu be the probability density proportional to exp(-Phi) on P. Then for every l in R^n

  log E_mu exp(l . (x - E_mu x)) <= (1/2) l^T A^(-1) l,   and so   Cov_mu(x) <= A^(-1).

For a matrix W with W^T W invertible and A = k W^T W, k > 0: Cov_mu(W x) <= W (W^T W)^(-1) W^T / k, a projection over k, and every linear functional r . W x has the Gaussian exponential moment bound with variance proxy |Pi r|^2/k, Pi the projection on the range of W.

Proof. Extend psi by + infinity off P; it is convex on R^n. A convex function has an affine minorant, so exp(-psi) <= exp(c + b . x) and every integral below converges. Put L(l) = log int exp(l . x - (1/2) x^T A x - psi(x)) dx. Complete the square and shift x = z + A^(-1) l:

  L(l) - (1/2) l^T A^(-1) l = log int exp(-(1/2) z^T A z - psi(z + A^(-1) l)) dz.

The exponent (z, l) -> (1/2) z^T A z + psi(z + A^(-1) l) is convex on R^n x R^n. By Prekopa's theorem (the marginal of a log-concave function is log-concave; A. Prekopa 1973, also in H. Brascamp and E. Lieb 1976) the right side is concave in l. So G(l) = L(l) - (1/2) l^T A^(-1) l is concave and smooth, grad G(0) = grad L(0) = E_mu x. Concavity gives G(l) <= G(0) + l . E_mu x, which is the first claim. Expanding it to second order in l gives the covariance bound. The W form follows from l = W^T r and W A^(-1) W^T = W (W^T W)^(-1) W^T / k. QED

Use here. X are exponential coordinates of the 240 group variables per cell. Product Haar has Lebesgue density prod_i (sin|X_i|/|X_i|)^2 on |X_i| < pi. Its negative logarithm is a sum of radial functions phi(r) = -2 log(sin r / r) with phi' = 2(1/r - cot r) >= 0 and phi'' = 2(1/sin^2 r - 1/r^2) >= 0 on (0, pi). A radial function with phi' >= 0 and phi'' >= 0 is convex (its Hessian has eigenvalues phi'' and phi'/r). So Haar only adds convexity, and a bound Hess_X(-log F) >= k W^T W on a convex window gives Cov(W X | window, V) <= Pi / k for the conditional law of row 1878 (2) restricted to that window. The mark estimate of Part 1 (c) then holds with v/y replaced by 1/k, because its proof reads the law only through exponential moments of |W X|^2 on mk coordinates, and those follow from the Gaussian exponential-moment bound of linear functionals by the usual Gaussian averaging (E exp(lam k |c|^2) = E_g E exp(sqrt(2 lam k) g . c), g standard Gaussian; then E <= E_g exp(lam |Pi g|^2) <= (1 - 2 lam)^(-mk/2)). The centring matters: the bound is for W X minus its conditional mean. The conditional mean of W X given V is not zero when V is not flat; it is the classical response, and it has to be inside the window with room. PROVED given the Hessian bound.

## 5. Part 2. Lemma PC: verdicts (written step by step)

### 5.1 The statement as written is false: W must move with V. REFUTED (ARGUED mechanism; one float Rayleigh quotient as GUIDE)

Read literally, W is the linearisation at the flat field V = 1, and V is any coarse field with plaquette chords at most s. Take X = 0 and V a pure coarse gauge, V_c = h_y h_(y')^(-1). Its coarse chords are 0, so it is admitted for every s > 0.

Covariance (PROVED from row 1878 L41, L112: "a gauge change acts on all crossings of a face by the same two root rotations"). A root rotation h acts on the coordinates by X_i -> Ad(h_y) X_i on the 136 internal coordinates of cell y and X_i -> Ad(h_(y')) X_i on the 26 increments of a face whose far root is y'. Call this orthogonal map R_h. Then S(X; V^h) = S(R_h X; V), the same for J_c, and Hess_X S(0; V^h) = R_h^T W^T W R_h. Lemma PC at X = 0, s -> 0, y -> infinity would need R_h^T W^T W R_h >= W^T W for every h, hence equality (use h and h^(-1)). Equality for a rotation at one root forces the block of W^T W between the coordinates in that root's frame and all others to vanish. It does not vanish: a single-cut plaquette on a non-tree pair of crossings has linearised chord (increment terms, far-root frame) + (near-layer loop, near-root frame) - (far-layer loop), so one row mixes two frames. Example: face mu = 4, near-layer link l from offset (0,1,0) to (1,1,0); its coordinate X_l and the increment H_(1,0,0) share that row with product +1; the other shared rows go through the collective rotation with weights of order 1/324.

GUIDE (float, explicit vector, 9^4 torus): h = exp(0.7 T) at one root, 1 elsewhere, X = 0. An explicit unit vector xi has xi^T Hess S(0; V^h) xi / xi^T W^T W xi = 0.0658. So the literal inequality loses 93 percent at s = 0. (This number is an upper bound on the least eigenvalue of the pencil from an unconverged LOBPCG run; as a Rayleigh quotient of a stored vector it is still a valid float counterexample.)

**Repaired statement (PC_V).** Replace W by W_V, the linearisation at (X = 0, V): (W_V xi)_p = Im(F_p(0; V)^(-1) dF_p(0; V)[xi]). Replace P(s) by P_V(s) = {X : |(W_V X)_p| <= s for all p}; it is still a convex set, and W_V^T W_V >= I still holds (the 240 selected rows are the identity for every V). W_(V^h) = (row rotations) W_V R_h, so PC_V is gauge covariant, and each local term may be estimated in a coarse gauge in which V is within s of 1 on its four cells. The Brascamp-Lieb step of Section 6 is unchanged: it gives Cov(W_V X) <= Pi_V/k, the covariance of the linearised chords in their own frames. This is the object the design wants. All statements below are for PC_V.

### 5.2 PC_V holds with finite constants. PROVED (existence of s_0, kappa, kappa'; the constants of this proof are not explicit)

**Proposition PC_V-q.** 4D SU(2), ternary block, coordinates of Section 4. There are s_0 in (0, 1/228], kappa and kappa' finite, depending only on the stencil, such that for every y > 0, every admitted torus, every s <= s_0, every coarse V with plaquette chords at most s, and every X in P_V(s):

  Hess_X(-log F(b(X), V)) >= y (1 - kappa s) W_V^T W_V - kappa' I  >=  [y (1 - kappa s) - kappa'] W_V^T W_V.

Proof.
1. Size of the links. X in P_V(s) gives |X_i| <= s for all i (selected rows of W_V are the identity). An internal link is a product of at most 3 variables G_i (the chain of Section 4: one per displaced higher coordinate). So |U_e - 1| <= 3s on internal links, at most 9s on the tree transports T_near, T_far (3 links), 3s on S_e, 12s on a prefix (4 links), 6s on the internal part of a straight segment. A path word is A_P w B_P with |A_P - 1| <= 27 s and |B_P - 1| <= 30 s. Hence ||D_c - I|| <= 57 s <= 1/4 for s <= 1/228, D_c is invertible with ||D_c^(-1)|| <= 4/3, and D_c does not depend on V.
2. Locality and gauge. A plaquette holonomy F_p depends on the X of at most 4 cells (the cells round one coarse plaquette, for a double cut) and on the V of at most 4 coarse links. There are 486 translation types. By the covariance of 5.1, a root rotation moves F_p by conjugation, X by R_h and W_V by the matching rotations. Round one coarse plaquette choose h with V^h = 1 on three links; the fourth is the coarse holonomy, within s of 1. So each type is one function Phi_tau on the compact set K = {|X_i| <= s_0 on 4 cells, |V_4 - 1| <= s_0}. On K every D_c involved is invertible by step 1, so Phi_tau is real analytic on a neighbourhood of K (products of exponentials, a 4 x 4 inverse, a normalisation of a vector of length at least 3/4). Its derivatives of order 1, 2, 3 are bounded on K. Call the bounds C_1, C_2, C_3 (Euclidean operator norms on the 2880 real coordinates; maximum over the 486 types).
3. The identity (H). On X + t xi: Hess S[xi, xi] = sum_p [Re(F_p) |eta_p|^2 + <Im F_p, eta_p'>], eta_p = eta_p(X; V)[xi].
4. The three estimates. Write xi_N(p) for the part of xi in the cells of p; |X_N(p)| <= sqrt(960) s < 31 s. (I1) |eta_p(X; V)[xi] - (W_V xi)_p| <= (C_2 + C_1^2) 31 s |xi_N(p)| (the first derivative of F^(-1) dF in X). (I2) |eta_p'| <= (C_2 + C_1^2) |xi_N(p)|^2. (I3) |Im F_p| <= |Im F_p(0; V)| + 31 C_1 s <= (1 + 31 C_1) s, and Re F_p >= 1 - (1 + 31 C_1)^2 s^2.
5. Sum. A cell lies in the neighbourhood of at most m = 16 . 486 plaquettes. So sum_p |xi_N(p)|^2 <= m |xi|^2 <= m ||W_V xi||^2. By (I1) and the triangle inequality in l^2 over p, ||eta|| >= (1 - 31 (C_2 + C_1^2) sqrt(m) s) ||W_V xi||. With (I2), (I3): Hess S >= (1 - kappa s) W_V^T W_V with kappa = 62 (C_2 + C_1^2) sqrt(m) + (1 + 31 C_1)(C_2 + C_1^2) m + (1 + 31 C_1)^2 s_0.
6. The Jacobians. log J_c = -4 log|D_c^(-1) V_c| - log|det D_c| depends on the X of 2 cells and on V_c; by covariance (D'(A q B^(-1)) = A (D q) B^(-1), CITED: `library/gap-weak-exterior-astra62.md` L112) V_c may be set to 1. It is real analytic on the compact set of step 1, so its Hessian is bounded by a constant C_J. A cell meets 8 faces. So |Hess sum_c log J_c| <= 16 C_J = kappa'.
7. The last inequality of the statement uses W_V^T W_V >= I. QED

What this proof does not give: numbers. C_1, C_2, C_J exist by compactness. A hand count with the word lengths of step 1 (up to 57 variables in a word, 16 . 486 plaquettes per cell neighbourhood) gives kappa far above 43; I did not carry it out, because the float guide below decides the design first and a proof-grade kappa needs the certificate of 5.5 in any case.

### 5.3 Float guide for kappa at V = 1 (GUIDE; floats never prove). Step log

Method. 9^4 torus, V = 1. B = W^T W is translation invariant; its 81 Bloch blocks (720 x 720) were diagonalised once. Spectrum of W^T W: least eigenvalue 1.000000, greatest 245.1. So the coordinates X are far from isometric for the chords: P(s) is 15 times thinner than the box |X_i| <= s in some directions. For a point X the loss is L(X) = greatest eigenvalue of B^(-1/2) (B - Hess_X S(X)) B^(-1/2), by Lanczos (scipy eigsh, tolerance 1e-4) with autograd Hessian-vector products; kappa_eff = L/s. Lemma PC_V at y -> infinity is L(X) <= kappa s on P(s). The first run of a batched dense Hessian reached 5.5 GB resident and was stopped (above the 2 GB rule; my error); every later job carries a 2 GB guard and ran at about 1.1 GB.

- Random cell-periodic X, scaled to the boundary of P(s) (one chord of 486 at s, max |X_i| = 0.24 s): s = 1/16: L = 0.5397, kappa_eff = 8.64. s = 1/256: L = 0.03347, kappa_eff = 8.57. The gain side is symmetric (-8.61). So the loss is linear in s, as the cubic term of S predicts, and a random interior point already costs 8.6 s.
- Adversarial search over cell-periodic X (the same X in every cell; this is a restriction, so every number is a LOWER bound on the true kappa). Each step: Lanczos for the worst direction xi, gradient in X of xi^T Hess S(X) xi, then a linear programme (HiGHS, with cutting planes for the 486 chord balls) for the point of P(s) that maximises the first-order loss. At s = 1/256, seed 1: kappa_eff = 8.57, 29.49, 36.81, 38.84, 40.78 on successive steps; the opposite point -X gives 41.68 at the last step. About 400 of the 486 chords per cell are within 5 percent of s at these points, max |X_i| = 0.99 s, greatest true chord 1.0008 s. The sequence is still rising at step 4 (23:11Z). More steps follow below.

### 5.4 Where the loss comes from (PROVED structure; ARGUED reading)

At V = 1 the holonomies are analytic in X near 0 and S(X) = (1/2)||W X||^2 + S_3(X) + O(|X|^4), with S_3 a cubic form. So Hess S(X) = W^T W + D^2 S_3(X) + O(s^2) on P(s), D^2 S_3(X) is linear in X, P(s) = s P(1) is symmetric, and

  kappa(s) = kappa_1 + O(s),   kappa_1 = sup over X in P(1) of the greatest eigenvalue of B^(-1/2) (-D^2 S_3(X)) B^(-1/2),   B = W^T W.      (K1)

PROVED (Taylor's theorem; the O-terms are the constants of 5.2). S_3 is not zero for SU(2): a plaquette whose holonomy is a word exp(X_1) exp(X_2) exp(X_3) has chord X_1 + X_2 + X_3 + (1/2)([X_1, X_2] + [X_1, X_3] + [X_2, X_3]) + ..., and the cross term of |chord|^2/2 contains the triple product of X_1, X_2, X_3 with coefficient 1/2 in commutator units (the three commutator pairings give +1, -1, +1). In (H) these are the terms <Im F_p, eta_p'> and the first-order change of eta_p. Of the 486 plaquettes of a cell only 240 are single variables. The other 246 are words in several variables, and the 54 double cuts also contain four collective rotations, each a function of all 480 group variables of two cells.

ARGUED reading. (i) kappa_1 counts non-commuting word length per plaquette, summed over the plaquettes that share a coordinate. It is a property of the chart, not of the Wilson law alone: the cubic Taylor form at a critical point changes under a quadratic change of coordinates X -> X + Q(X, X) by Hess(X, Q(X, X)). (ii) It cannot be removed for free. A chart with S exactly quadratic (Morse chart) has kappa = 0 but exists only on a region of size about 1/kappa_1 in the old chart, and its Jacobian moves into kappa'. The price formula 25/((1 - kappa s) s^2) with best s = 2/(3 kappa) has the same scaling. So kappa_1 is a fair first measure of the radius of ANY convex window in plaquette marks for this block; a better chart can lower the number but I have no estimate by how much. (iii) The worst points of P(s) have about 400 of 486 chords per cell at the bound. Under the Gaussian at y s^2 = 25 such a cell costs about exp(-y 400 s^2/2) = exp(-5000). The Brascamp-Lieb step pays for them all the same, because it needs the Hessian bound at every point of the convex window. A typical point of the window (one chord at s, the rest small) costs 8.6 s. The gap between 8.6 and the worst case is the price of the sup-norm window.

## 7. Twin readings (library/ladders/README.md)

| Piece | 4D U(1) | 5D SU(2) | K7 (mixed action, first-order line) |
|---|---|---|---|
| Lemma CV (a)-(c) | PROVED verbatim with m = 1. It reads the block only. xi_1(sigma) = sigma^(1/2) exp(-(sigma-1)/2); the same D = 20 | PROVED: K_j >= 3^j d^* d, Cov(d a) <= 3^(-j) I/y, marks at y >= 26 . 3^(-j)/s^2 with D = 28 (float arithmetic for the 26; 25.7 would do) | Holds for the quadratic form with Y = beta_F + 8 beta_A/3. It prices only fluctuations round U_p = 1. The well at U_p = -1 (cost 2 beta_F) is outside every window and is not priced (CITED: `library/gap-weak-tool-astra62.md` L242) |
| Literal PC (W at flat) | TRUE in the frame sense: the rotations R_h are trivial, W_V = W | false for the same reason as in 4D | false for the same reason |
| PC_V, the loss kappa s | kappa_1 = 0. ARGUED with steps: all words commute, so uncut and single-cut angles are exactly linear in X. A double-cut angle is linear plus the four terms -arg(sum_P pi_P exp(i phi_P(X))), phi_P linear. The first derivative of arg E exp(i phi) is E phi' + Re(i Cov(phi', phi)) + O(s^2) = E phi' + O(s^2), and its second derivative vanishes at X = 0. So eta_p(X) - W_p = O(s^2), eta_p' = O(s), and (H) gives Hess S >= (1 - c s^2) W^T W. The Jacobian is 1 (CITED: `library/gap-weak-exterior-astra62.md` L54), so kappa' = 0. The constant c is not computed | PC_V-q holds with its own constants (81 crossings per face, 968 coordinates and 2430 plaquettes per cell, s_0 smaller). kappa_1 not computed; GUESSED larger than in 4D (more word plaquettes per coordinate) | Inside the window PC_V reads Y: the action is f(q) = Y q - (4 beta_A/3) q^2 per plaquette, Hess = sum f'(q_p) Hess q_p + f''(q_p) dq_p dq_p, with f' >= Y (1 - s^2/2 . 8 beta_A/(3Y)) and |f''| |dq|^2 <= (8 beta_A/3) s^2 |eta|^2 on chords at most s. So kappa moves by O(s) and kappa' is unchanged. This says nothing at the guide point Y = 3.9, where y >= price is false, and nothing about the second well |
| What the loss reads | kappa_1 reads the group: it is the commutator (cubic) term. It is zero for U(1) and positive for SU(2). This is a loss term, not a decrement, so the twin rule is not violated: Lemma PC is a supporting lemma and makes no claim that separates SU(2) from U(1). The design file's line "Lemma CV, PC and the marks do not read the group" is right for CV and the marks and wrong for the constant of PC | | |

### 5.3 continued: float results at 23:26Z (GUIDE)

- Steps 5 to 10 of the adversarial search at s = 1/256 (cell-periodic X, V = 1): kappa_eff = 41.20, 42.12, 42.23, 41.52, 42.04, 41.12. The search has stalled between 41 and 42.3. **Float lower bound: kappa_1 >= 42.2 on cell-periodic points.** The kill line of the row is 43. Points that are not cell-periodic, and V not flat, were not searched; they can only raise the number.
- Independent check of one value by a different data path (forward evaluations of S only, second differences in t, no autograd Hessian): at the last point and its worst direction, xi^T Hess S(X) xi / xi^T Hess S(0) xi gives loss 0.160606 (h = 3e-4) and 0.160603 (h = 1e-3); the Lanczos value was 0.160606.
- Finite s at that same point X (rescaled, not re-optimised): s = 1/64: loss 0.520 (kappa_eff 33.3), true chords up to 1.09 s. s = 1/32: loss 0.804 (kappa_eff 25.7), true chords up to 1.26 s. So the Hessian is still positive at this point at s = 1/32, the fourth-order terms help on the loss side, and the linear law kappa_1 s overstates the loss at the sizes of interest. The adversary is being rerun at s = 1/64 and s = 1/40 (below).
- kappa' (GUIDE). Hess_X(-sum_c log J_c) at V = 1 by Lanczos (tolerance 1e-3; Ritz values, so inner bounds on the true range): at X = 0 its eigenvalues lie in [-3.70, 3.40]; relative to W^T W in [-0.78, 0.43]. At the adversarial point at s = 1/32: [-3.71, 3.41] and [-0.78, 0.46]. So kappa' is about 3.7 against I and about 0.8 against W^T W. It is not zero at X = 0 (the Jacobian has a genuine second-order term). It is negligible against y of order 10^5. The Haar factor adds convexity (Section 6) and is not counted.

### 5.5 What a proof-grade kappa would need (gap: computation specified, not run, not checked)

1. Lower bound (enough to close the design's kill test formally). Statement: there are a rational cell-periodic X in P(1) and a rational xi with -D^2 S_3(X)[xi, xi] > 42 ||W xi||^2. Method: W at V = 1 has rational entries (path weights 3^(-4)/k!, k <= 4, and signs); S_3 is the cubic Taylor form of sum_p (1 - Re F_p), a polynomial with rational coefficients in the entries of W, the second-order terms of the holonomies (half-commutators, and the second-order term of w_c = D_c^(-1) 1/|D_c^(-1) 1|). Round the float pair (X, xi) of 5.3 to rationals, rescale X into P(1) by exact comparison of squared chord norms, and evaluate both sides in exact rational arithmetic. Cost: one evaluation of a trilinear form with about 58320 x 720 nonzero blocks; minutes. Trusted base: the evaluator of the trilinear form (Lean kernel if ported; else a second implementation). The float pair is on the Mini in `/tmp/curv1901` (X_a_final.npy, xi_a_final.npy; scratch, not kept by git).
2. Upper bound. Statement: kappa_1 <= K for an explicit K. This is the maximum of a convex function (greatest eigenvalue of a matrix linear in X) over a polytope, so the float search gives no upper bound. A rigorous K needs either a bound term by term with the Schur test on the exact rows of D^2 S_3 (my estimate: several hundred, useless for the price), or a branch-and-bound over the faces of P(1) with interval eigenvalue bounds (cost unknown, large). Then the O(s) remainder of (K1) needs the constants C_1, C_2, C_3 of 5.2 explicitly.
3. I did neither. The design decision does not need item 2: a valid upper bound is at least the lower bound, and the lower bound already puts the linear-law price at the level of row 1860.

### 5.3 final: the adversary at finite s (GUIDE), 23:53Z

Same method, cell-periodic X, V = 1, started from step 4 of the s = 1/256 run. L(s) is the loss at the point found; every value is a lower bound on sup over P(s).

| s | L(s) on successive steps | kappa_eff = L/s | greatest true chord at the point | 25/((1 - L) s^2) |
|---|---|---|---|---|
| 1/256 | ..., 0.1650 (best) | 42.2 | 1.01 s | (linear law) |
| 1/64 | 0.519, 0.528, 0.523, 0.532, 0.520 | 34.0 | 1.17 s | 218,700 |
| 1/40 | 0.711, 0.745, 0.775, 0.774, 0.803 (still rising) | 32.1 | 1.74 s | 203,000 |
| 1/32 | 0.804 (point of the 1/256 run, not re-optimised) | 25.7 | 1.26 s | 130,600 (not a search value) |
| 1/16 | 0.540 at a random point only | 8.6 | 1.00 s | - |

Readings.
- The linear coefficient is kappa_1 >= 42.2. At the sizes of interest the fourth-order terms lower the loss: L(1/64) is about 0.53, not 0.66.
- At s = 1/40 the search was still gaining when I stopped it, and the points it finds have true chords up to 1.74 s. So P_V(s), which bounds the LINEARISED chords, stops controlling the true chords near s = 1/40: the window and the mark "true chord at least s" no longer match there. A proof must either define the window by true chords (not convex in X) or keep s where the two agree to a few percent (s <= 1/64 on these points).
- I did not search s = 1/16, 1/32 with the adversary. The row's test "is the Hessian positive at s = 1/64" passes on this search (least pencil eigenvalue 0.47). At s = 1/40 it is at most 0.20.
- Lock and memory: all jobs ran under `scripts/lab_ops.py numeric-lock` (holder row1901-curv-fable, released 23:53Z), one job at a time, memory free 61 to 70 percent. One job reached 5.5 GB resident before the guard existed (reported above).

## 8. The price

**Formula (PROVED given PC_V and Section 6).** If Hess_X(-log F) >= [y (1 - L(s)) - kappa'] W_V^T W_V on P_V(s), then the conditional curvature covariance on the window is at most Pi_V/(y (1 - L(s)) - kappa'), and the mark budget of Part 1 (c) (sigma = 25, D = 20) is paid when y (1 - L(s)) - kappa' >= 25/s^2, that is

  y >= [25/s^2 + kappa'] / (1 - L(s)).

With the linear law L = kappa s the minimum over s is at s = 2/(3 kappa) and equals (675/4) kappa^2 = 168.75 kappa^2 (plus 3 kappa'). The kill line 43 of the row is where this equals 312,019, the level of row 1860's 313,600.

**Numbers.**
| Input | Price | Label |
|---|---|---|
| Bare Gaussian only (Lemma CV (c)), s = 1/16 | 6,400 | PROVED as a Gaussian price. It needs no convexity. It is not a price for the Wilson law |
| Lemma PC as written (W at flat, all V) | none | REFUTED (5.1) |
| PC_V with proved constants | finite, not explicit | PROVED existence only (5.2) |
| PC_V, linear law, float kappa_1 >= 42.2, s = 1/63.3 | >= 300,500 | GUIDE. 4 percent under 313,600; inside the float and search error of the kill line |
| PC_V, finite-s float losses | >= 218,700 at s = 1/64; >= 203,000 at s = 1/40 | GUIDE; lower bounds on the price (the adversary is restricted); needs a non-perturbative Hessian certificate to become a proof |
| kappa' | about 3.7, adds about 10 to the price | GUIDE |

**Verdict on the design test.** kappa is at the kill line. The best that the float guide allows for CURV-L in the on-file chart is a conditional repeat price of about 2 x 10^5, a factor of about 1.5 to 1.7 under row 1860's 313,600 on the points searched (s between 1/64 and 1/40 was not searched), and not the 7 x 10^3 to 7 x 10^4 that the design file hoped for (its GUESSED kappa between 5 and 50 was right at the top of the range). The route through a convex window in the relative-plaquette chart is therefore not a way to a floor far below 3 x 10^5. I call it dead as a route to a much lower floor, and alive only as a second derivation of the same level with no gauge-fixing determinant. ARGUED from GUIDE numbers; a formal refutation of "kappa <= 42" is item 1 of 5.5.

**What could still lower it (GUESSED, not tested).** (a) A different chart with shorter words (the loss counts non-commuting word length; the tree-gauge chart has W^T W up to 245). (b) A window in a local energy norm instead of the sup norm: the worst points have 400 of 486 chords at the bound, a typical boundary point costs 8.6 s. I estimated this by hand in the run and found no gain (the chi-square price of a cell-energy mark rises from 25 to about 1800 while kappa falls by about sqrt(400)); not written out, GUESSED. (c) Replacing the worst-case convexity by a statement on typical points (a Brascamp-Lieb substitute that tolerates rare non-convex cells) is the interacting return again (F1 of the design file, rows 1899, 1900).

## 9. Labels, and what I did not do

- PROVED here (hand, author only, no second reader): Lemma CV (a), (b), (c) and the 4D mark budget y >= 25/s^2 (Section 3); the identity (H); the covariance of 5.1; Proposition PC_V-q (5.2, constants not explicit); the expansion (K1); Lemma BL-lin given Prekopa's theorem, and its use with Haar (Section 6); the price formula (Section 8).
- CITED: the block, the coordinates, (14) and the Jacobian facts, with file and line where used. Prekopa's theorem from the literature, recalled, not opened, not rebuilt: a gap of the routine kind.
- REFUTED: Lemma PC with W fixed at the flat field (mechanism ARGUED, one float Rayleigh quotient 0.0658; the non-vanishing of the mixed block of W^T W is not proved by an exact computation).
- ARGUED: the readings of 5.4; the U(1) reading kappa_1 = 0; the K7 reading; the verdict of Section 8.
- GUIDE (floats, never proof): W^T W in [1, 245.1]; kappa_1 >= 42.2; L(1/64) about 0.53; L(1/40) >= 0.80; kappa' about 3.7; all at V = 1 on cell-periodic X on the 9^4 torus.
- GUESSED: the three items at the end of Section 8; that 5D has a larger kappa_1.
- Not done: no explicit proved kappa or kappa' (the row asked for them; I give existence and float values instead, and the specification 5.5). No search over V with curvature, over points that are not cell-periodic, or at s = 1/16 and 1/32 with the adversary. No exact rational certificate. No 5D or U(1) run. Lemma CV for j >= 2 is a statement about the recursively defined K_j (scope note in Section 3). The adjacency for plaquette marks is a choice. The scratch code is in `/tmp/curv1901` on the Mini (blk.py, pc.py, run_adv.sh, run_more.sh, logs advA.log, advA2.log, advBC.log, post.log) and is not in git; Section 4 and 5.3 describe it well enough to rebuild.
- Band endpoints: both moved by zero. The interacting return (rows 1899, 1900) stays open.

RESULT: price 25/s^2 = 6400 at s = 1/16 for the bare Gaussian plaquette marks (Lemma CV (a)-(c) HOLDS, PROVED by hand, author only: ||d_c Q a||^2 <= 3^(4-d) ||d a||^2, K_j >= 3^(j(d-4)) d^* d, Cov(d a) <= 3^(-j(d-4)) I/y); for the interacting bare entry the price is not below about 2 x 10^5 (float guide: 218,700 at s = 1/64, 203,000 at s = 1/40, 300,500 on the linear law), so CURV-L gives a factor of about 1.5 to 1.7 under row 1860's 313,600 at best, not the factor 5 to 45 hoped. Lemma PC as written is REFUTED (W fixed at the flat field fails for pure-gauge V by a frame rotation; float Rayleigh quotient 0.066); the repaired PC_V (W_V, P_V(s)) is PROVED with finite but non-explicit s_0 <= 1/228, kappa, kappa'; the Brascamp-Lieb step is rebuilt down to Prekopa's theorem (cited). Float guide on the 9^4 torus, V = 1, cell-periodic adversary: kappa_1 >= 42.2 (kill line 43), kappa' about 3.7, W^T W spectrum [1, 245]; U(1) has kappa_1 = 0, so the loss is the commutator term and reads the group. Open: an explicit proved kappa (specified in 5.5, not run), the search over curved V and non-periodic points, a better chart, and the interacting return of rows 1899 and 1900; both band endpoints moved by zero.
