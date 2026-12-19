lead: anthropic/claude-fable-5-2/medium mac-mini-worker
lease_until: 2026-12-01T20:43Z

# gap-bntyp-fable (FINISH row 1995): typical-neighbour form of Theorem BN'

Worker: Claude Fable 5.2, medium effort, Mac mini. Start 2026-12-01T08:43Z (from `date -u`), pinned at commit 90723a64c.
Status of this file: written step by step. Each step gives the statement, the argument, what failed and what is left.
Labels: PROVED, CITED, ARGUED, GUESSED. Nothing in this file is checked by another model.

Credit. Prior rows are cited by number (first of all row 1992, Theorem BN', and row 941). The account of Ethan Sussman and Levent Alpoge (with Claude and Codex) and the papers of Balaban are credited where they are used.

## 0. Target (from the row)

A typical-neighbour, matrix-valued form of Theorem BN' of row 1992: a gradient contraction for the vacuum slice chain in which the constant is a response matrix R_theta averaged over the integrated neighbour slice in BOTH terms of the recursion. State the averaged hypothesis exactly, prove the contraction, prove that it gives (M-1r) in the infinite-volume form along the time axis, and give its floors. Or prove an obstruction for an exactly quantified class of averaged recursions.

## 1. Reading log and prior-work matches (step 1, written 08:57Z by `date -u`)

Read in full: GOAL.md; FINISH.md sections Working efficiently and Rules, rows 1992 to 2002; `briefs/items/gap-m1r2-astra62.item`; `library/gap-ec-fable.md` (row 1992, all); `library/gap-ec-fable-check-astra62.md` (check 1993, all); `library/gap-bn-lit-luna.md` (row 1996, all); row 941 (`library/gap-lsivac-max.md`) Steps 1, 2 and 5. Read at the RESULT line only: rows 1994, 1998, 1999, 2000, 2001 (FINISH rows). Row 2002 (`gap-bndense-astra62`) has no file at the pin.

Matches (keyword counts over `library/*.md`, then the hit lines):

| Idea of this file | On file as | Where |
|---|---|---|
| average of the response matrix over the second neighbour in the first term | Attack 4 of row 1992; check 1993 Section 9 (HOLDS, first term only; "locality claim has a GAP if read as a theorem") | `gap-ec-fable.md` L233-L237; `gap-ec-fable-check-astra62.md` L84-L88 |
| trajectory-averaged constants as the spectral radius of a weighted operator g -> c P g | (W') of row 941 5.2 | `gap-lsivac-max.md` L311-L320 |
| slice-averaged scalar constants are the sup form again on a large torus | 5.5 of row 941 (ARGUED) | `gap-lsivac-max.md` L376-L384 |
| the averaged inequality (GC) is false for double-well rotors that one step can jump | row 941 Run 4; row 947 (`gap-fc-max.md` L110, L211, L286-L313) | GUIDE there |
| gradient-influence matrix criterion (Dobrushin type, Lipschitz or L^2 form) | Wu 2006 as a method, `gap-novelty-opus.md` L197-L230; Chazottes-Collet-Redig averaged influence matrix, `gap-dia-lit-luna.md` L35, L76 | CITED there, not for the slice chain |
| pinned-end comparison that gives every Gibbs limit | check 1993 Section 10 | `gap-ec-fable-check-astra62.md` L90-L114 |

`library/open-core.md` has no line on a typical-neighbour form, on an influence matrix for the slice chain or on (BN') (grep `typical neighbour`, `typical-neighbour`, `influence matri`: no hit). The phrase "typical neighbour" occurs only in rows 1992, 1993, 1996 and in this row.

Not found on file (so stated here as new, unchecked): a matrix form of the recursion of Theorem BN' in which the second neighbour is integrated in both terms (Section 3), and a counterexample to the form in which both neighbours are typical (Section 4).

## 2. The exact obstacle, and the choice of attack (step 2)

Notation of row 1992, Sections 3.1 and 3.5. Q_n(x, .) = M_(n-1)^x is the law of the first free slice y_1 when the slice y_0 = x is pinned and n free slices follow, the last one with a free end. For a smooth f put G_2(x, y_2) = m_(beta(x + y_2))(f). The proof of Theorem BN' rests on the exact identity (y_2 has the law H_x := (Q_n Q_(n-1))(x, .))

    grad Q_n f(x) = T1 + T2,   T1 = E[ grad_x G_2(x, y_2) | y_0 = x ],   T2 = grad ( Q_n Q_(n-1) phi_x )(x),   phi_x(y_2) := G_2(x, y_2) with x frozen.     (2.1)

For theta = beta(x + y_2) let c_theta = Cov_(m_theta)(f, w) (a vector of (R^4)^E), R_theta the response matrix, D_theta(f) = E_(m_theta) abs(grad f)^2. Duality gives <c_theta, R_theta^(-1) c_theta> <= D_theta(f), and E[D_theta(f) | x] = Q_n abs(grad f)^2 (x).

- **T1 separates.** <v, T1> = beta E<v, c_theta>, and E<v, c>^2 <= E<v, R v> E<c, R^(-1) c>. The matrix R is averaged alone; the energy of f is averaged alone. This is Attack 4 of row 1992.
- **T2 does not separate.** T2 is a gradient of the two-step kernel applied to phi_x, and abs(grad phi_x(y_2))^2 = beta^2 abs(c_theta^tan)^2 <= beta^2 norm(R_theta) D_theta(f). After the two contraction steps the quantity to bound is

      E[ norm(R_(beta(x + y_2))) D_(beta(x + y_2))(f) | y_0 = x ]  =  E[ alpha(x, y_1) abs(grad f(y_1))^2 | y_0 = x ],   alpha(x, y_1) := E[ norm(R_(beta(x + y_2))) | y_0 = x, y_1 ].     (2.2)

  The response constant and the energy of f stand under one expectation. The test function f can put its energy on those y_1 for which the second neighbour y_2 is bad. So the constant that (2.2) allows is sup over y_1 of alpha(x, y_1): **the mean over the second neighbour y_2 given the integrated slice y_1, and the supremum over y_1 and over the pin x.** A mean over y_1 too is not available from (2.2).

This is not a defect of the proof. Section 4 gives a chain of the same class (bilinear coupling, slice law an exponential family) in which the mean over both y_1 and y_2 of the response is below the threshold with room, for every pin x, and the chain has an arbitrarily small gap. So the form asked for in the row (the response averaged over the integrated neighbour in both terms, so that the hypothesis reads a typical neighbour pair) is false as an implication in that class.

**Attack chosen.** (a) Section 3: prove the form that (2.2) allows, in a matrix (link by link) version, Theorem TN: the second neighbour is integrated in both terms; the pin and the middle slice are worst case. State the hypothesis exactly, prove the contraction, and prove (M-1r) in the infinite-time form from it. (b) Section 4: prove the obstruction for the forms with a mean over the middle slice. (c) Section 5: floors and twins. (d) Section 6: GUIDE numbers.

Status: steps 1 and 2 done.

## 3. Theorem TN: the second neighbour integrated in both terms (PROVED by hand; unchecked; step 3, written 08:59Z)

Credit. The recursion (2.1), its two terms and the limit are Theorem BN' of row 1992 (checked by row 1993). The pinned-end kernels and the passage to every Gibbs limit are check 1993, Section 10. The chain and its exponential-family form are row 941 (A1) to (A3); the transfer operator is that of Ethan Sussman and Levent Alpoge (with Claude and Codex). Gradient-influence matrices of this kind are the method of Wu 2006 (`gap-novelty-opus.md` L197) and, with averaged entries, of Chazottes, Collet and Redig (row 1996); neither treats a response recursion. New here: the link-by-link (matrix) form of the recursion, the average over the second neighbour in both terms, and the weak base condition (3.4).

### 3.1 Definitions

Setting and notation of row 1992, Section 3.1: Lambda a finite three-dimensional torus, E its links, M = (S^3)^E, m_theta for theta in (R^4)^E, D_theta(g) = E_(m_theta) sum_e abs(grad_e g)^2, L_theta the generator of this Dirichlet form (self-adjoint in L^2(m_theta), with a spectral gap because the density is smooth and positive on a compact connected manifold).

**Influence coefficients of the both-neighbours law.** For a link e and a unit vector c of R^4 let u_(e,c) = <c, w_e> - m_theta(<c, w_e>) and psi_(e,c) = (-L_theta)^(-1) u_(e,c). For links e, e' put

    rho_theta(e, e') := sup over abs(c) = 1 of ( E_(m_theta) abs(grad_(e') psi_(e,c))^2 )^(1/2).

It is the size, in the energy norm at the link e', of the linear response to a field at the link e. psi_(e,c) is linear in c, so the square of rho_theta(e, e') is the largest eigenvalue of a positive 4 x 4 matrix, and sum over e' of rho_theta(e, e')^2 <= 4 Lambda(theta) (trace against largest eigenvalue; Lambda(theta) as in row 1992, 3.5). rho_theta(e, e') is continuous in theta: for theta' -> theta the densities have ratio tending to 1 uniformly, and the weak equations D_theta(psi, g) = Cov_theta(u, g) for the two parameters give D_theta(psi_theta - psi_theta') -> 0.

**(I1)** For smooth g and zeta in (R^4)^E:  abs( Cov_(m_theta)(g, <zeta, w>) ) <= sum over e, e' of abs(zeta_e) rho_theta(e, e') ( E_(m_theta) abs(grad_(e') g)^2 )^(1/2).
Proof. Cov(g, <zeta_e, w_e>) = E[ g (-L_theta) psi_(e, zeta_e) ] = sum over e' of E< grad_(e') g, grad_(e') psi_(e, zeta_e) >; use the Cauchy-Schwarz inequality in each term. QED

**Kernels.** For n >= 1 and an end condition z (a point of M, or "free") let L_n^(x,z) be the law on M^n with density proportional to

    exp( beta <x, y_1> + beta sum_(j <= n) S(y_j) + beta sum_(j < n) <y_j, y_(j+1)> + beta <y_n, z> )      (the last term is absent for the free end),

and Q_n^z(x, .) the law of y_1 under it. Q_n^free is the Q_n of row 1992; Q_1^z(x, .) = m_(beta(x + z)); Q_1^free(x, .) = m_(beta x). Read off the density, for n >= 2: (i) y_1 given (y_2, ..., y_n) has the law m_(beta(x + y_2)); (ii) y_2 given y_1 has the law Q_(n-1)^z(y_1, .). Let Qfam be a family of these kernels that is closed under (n, z) -> (n - 1, z). Two families are used: Qfam_free = { Q_n^free : n >= 1 } and Qfam_all = { Q_n^z : n >= 1, z in M or free }.

**Admissible matrices.** A matrix kappa = (kappa(e, e')) with entries >= 0 is admissible for a kernel Q if for every smooth f, every x and every link e

    abs(grad_e Q f)(x) <= sum over e' of kappa(e, e') ( Q abs(grad_(e') f)^2 (x) )^(1/2).            (MC)

(C1) If kappa is admissible for Q and kappa' for Q', then the matrix product kappa kappa' is admissible for Q Q'. Proof: apply (MC) to Q with the function Q' f, then (MC) to Q' under the integral, and Minkowski's inequality in L^2(Q(x, .)). QED
(C2) If kappa is admissible for Q, then abs(grad Q f)(x) <= norm(kappa) ( Q abs(grad f)^2 (x) )^(1/2), with the operator norm on l^2(E) and abs(grad f)^2 = sum_e abs(grad_e f)^2. Proof: the vector X_(e') = (Q abs(grad_(e') f)^2)^(1/2) has l^2 norm (Q abs(grad f)^2)^(1/2). QED
(C3) Entrywise limits of admissible matrices are admissible.

**The two matrices of the hypothesis** (both depend on beta, Lambda and the family):

    abar(e, e') := beta sup { ( integral of Q(y, dy_2) rho_(beta(x + y_2))(e, e')^2 )^(1/2) : x, y in M, Q in Qfam },
    bbar(e, e') := beta sup { rho_theta(e, e') : theta = beta(x + z) for a kernel Q_1^z of Qfam (theta = beta x for the free end), x in M }.

In abar the second neighbour y_2 is integrated: it is drawn in one step of a kernel of the family from the slice y. The pin x and the slice y are worst case and are not linked to each other. bbar is the supremum form (for Qfam_free it reads only the fields beta x, of strength exactly beta on every link; for Qfam_all it reads every field of strength at most 2 beta, and bbar is then the matrix analogue of beta Lambda_BN^(1/2)). Put

    alpha := norm(abar),    b_0 := norm(bbar),    kappa_- := (1 - (1 - 4 alpha^2)^(1/2))/(2 alpha),    kappa_+ := (1 + (1 - 4 alpha^2)^(1/2))/(2 alpha)    (for alpha < 1/2).

kappa_- < 1 < kappa_+ are the two roots of alpha k^2 - k + alpha = 0, and kappa_- kappa_+ = 1.

### 3.2 Statement

**Theorem TN.** Fix beta > 0, Lambda and the family Qfam. Assume

    (TN-a)  alpha = norm(abar) < 1/2,        (TN-b)  b_0 = norm(bbar) < kappa_+.

Define k_1 := max(b_0, alpha) and k_n := alpha/(1 - alpha k_(n-1)). Then k_n is well defined, k_n -> kappa_- geometrically (with a ratio that depends only on alpha and k_1), and:

(a) every kernel Q_n^z of the family has an admissible matrix of norm at most k_n; so abs(grad Q_n^z f)^2 <= k_n^2 Q_n^z(abs(grad f)^2) pointwise;
(b) if Qfam contains Qfam_free, the vacuum chain P of row 1992 has abs(grad P f)^2 <= e^(-2 omega) P(abs(grad f)^2) pointwise, with cosh(omega) = 1/(2 alpha), so e^(-omega) = kappa_-; hence the spectrum of P on the mean-zero part of L^2(nu) lies in [0, e^(-omega)] and abs(Cov(F(X_0), G(X_t))) <= norm(F)_2 norm(G)_2 e^(-omega t) for the stationary chain.

If (TN-a) holds for a family of tori with one alpha_0 < 1/2 in place of alpha, and (TN-b) with one b_00 < kappa_+(alpha_0), the constants are uniform in the family.

Remarks. (1) The supremum form enters only through (TN-b), and there it must be below kappa_+ = e^(omega) > 1, not below 1/2. Example: alpha = 0.35 gives kappa_- = 0.408, kappa_+ = 2.45; the supremum-form norm may be seven times alpha. (2) abar(e, e') <= bbar'(e, e') := beta sup over all fields of strength at most 2 beta of rho_theta(e, e'), so norm(bbar') < 1/2 implies (TN-a) and (TN-b): the theorem contains a matrix supremum form. (3) It does not contain Theorem BN' itself: beta Lambda(theta)^(1/2) <= beta norm(rho_theta), and the inequality can be strict, because rho_theta takes one norm per pair of links. For a Gaussian slice law with precision matrix A, rho(e, e') = abs(A^(-1)(e, e')); the theorem is exact when A^(-1) has entries >= 0 (scalar ferromagnetic modes) and loses for sign-changing A^(-1). This is the price of the link-by-link average.

### 3.3 Proof

*Recursion.* Let n >= 2, Q_n^z in Qfam, kappa_(n-1) admissible for Q_(n-1)^z and kappa_n admissible for Q_n^z (a finite admissible matrix exists for every kernel of the family: the kernel has a smooth positive density, so the law Q_n^z(x, .) has a Poincare inequality with a constant uniform in x, and grad_e Q_n^z f(x) = beta Cov(f, w_e)^tan under that law). Claim: abar + kappa_n kappa_(n-1) abar is admissible for Q_n^z.

Use (2.1) with H_x = (Q_n^z Q_(n-1)^z)(x, .), which is the law of y_2 by (ii); (2.1) holds by (i) and smoothness on the compact slab. Fix x and a link e.

T1. By the exponential-family derivative and (I1) with zeta supported on e, abs(grad_(x_e) G_2(x, y_2)) <= beta sum_(e') rho_theta(e, e') (m_theta abs(grad_(e') f)^2)^(1/2), theta = beta(x + y_2). Take the expectation over y_2 and use the Cauchy-Schwarz inequality for each e':

    abs(T1_e) <= sum_(e') beta ( E[ rho_theta(e, e')^2 | x ] )^(1/2) ( Q_n^z abs(grad_(e') f)^2 (x) )^(1/2) <= sum_(e') abar(e, e') ( Q_n^z abs(grad_(e') f)^2 (x) )^(1/2),

because E[ . | x] is the mean over y_1 of the integral against Q_(n-1)^z(y_1, dy_2), and E[ m_theta(g) | x ] = Q_n^z g(x) by (i).

T2. By (C1), kappa_n kappa_(n-1) is admissible for Q_n^z Q_(n-1)^z, so abs(T2_e) <= sum_(e'') (kappa_n kappa_(n-1))(e, e'') ( H_x abs(grad_(e'') phi_x)^2 )^(1/2). The derivative of phi_x(y_2) = m_(beta(x + y_2))(f) in y_2 is again beta times a covariance, so by (I1) abs(grad_(e'') phi_x(y_2)) <= beta sum_(e') rho_theta(e'', e') (m_theta abs(grad_(e') f)^2)^(1/2). Minkowski's inequality in L^2(H_x), then (i), (ii) and the tower property:

    ( H_x abs(grad_(e'') phi_x)^2 )^(1/2) <= sum_(e') beta ( E[ rho_theta(e'', e')^2 abs(grad_(e') f(y_1))^2 | x ] )^(1/2)
        = sum_(e') beta ( E[ ( integral of Q_(n-1)^z(y_1, dy_2) rho_(beta(x + y_2))(e'', e')^2 ) abs(grad_(e') f(y_1))^2 | x ] )^(1/2)
        <= sum_(e') abar(e'', e') ( Q_n^z abs(grad_(e') f)^2 (x) )^(1/2).

Here the supremum over y = y_1 in abar is used, as (2.2) requires. Adding T1 and T2 gives the claim.

*Closing the recursion.* Suppose kappa_(n-1) is admissible for Q_(n-1)^z with alpha norm(kappa_(n-1)) < 1. Start from any finite admissible kappa^(0) for Q_n^z and iterate kappa^(j+1) := abar + kappa^(j) kappa_(n-1) abar. Every kappa^(j) is admissible (claim). The map is an affine contraction in operator norm, so kappa^(j) converges to abar (1 - kappa_(n-1) abar)^(-1), which is admissible by (C3) and has norm at most alpha/(1 - alpha norm(kappa_(n-1))).

*Base and induction.* For n = 1, (I1) gives that beta rho_(beta(x + z)) (or beta rho_(beta x)) is admissible for Q_1^z at the point x; so bbar is admissible, with norm b_0 <= k_1. The map g(k) = alpha/(1 - alpha k) is increasing on [0, 1/alpha), fixes kappa_- and kappa_+, and kappa_+ < 1/alpha (since kappa_+ = 1/alpha - kappa_-). If kappa_- <= k_1 < kappa_+ then k_n decreases to kappa_-; if k_1 < kappa_- then k_n increases to kappa_-; in both cases alpha k_n < alpha kappa_+ < 1, and the convergence is geometric: g(k) - kappa_- = alpha^2 (k - kappa_-)/((1 - alpha k)(1 - alpha kappa_-)) = g(k) kappa_- (k - kappa_-), so the error is multiplied by k_(n+1) kappa_-, which is below 1 from the first step (k_(n+1) < kappa_+ = 1/kappa_-) and tends to kappa_-^2. Induction with the closing step gives (a).

*(b).* As n -> infinity at fixed Lambda, grad_e Q_n^free f(x) and Q_n^free abs(grad_(e') f)^2 (x) converge to the same quantities for P (row 1992, 3.3 Limit; check 1993, Sections 3 and 6). The admissible matrices of (a) have bounded norms; a limit point is admissible for P by (C3) and has norm at most lim k_n = kappa_-. Then (C2) gives the pointwise contraction with factor kappa_-^2, and kappa_- + 1/kappa_- = 1/alpha gives kappa_- = e^(-omega) with cosh(omega) = 1/(2 alpha). The spectral bound and the covariance bound follow as in Theorem BN (c), (d) of row 1992 (integrate the contraction against nu for an eigenfunction). QED

### 3.4 The scalar forms (PROVED, same proof without the link index)

With the scalar response Lambda(theta) of row 1992 put

    a_2^2 := beta^2 sup { integral of Q(y, dy_2) Lambda(beta(x + y_2)) : x, y in M, Q in Qfam },      a_1^2 := beta^2 sup over x, n, z of norm( E[ R_(beta(x + y_2)) | y_0 = x ] )_op   (y_2 with the law (Q_n^z Q_(n-1)^z)(x, .)).

a_1 <= a_2 (the norm is convex, and norm(R_theta) = Lambda(theta)). The best scalar constants obey kappa_n <= a_1 + a_2 kappa_n kappa_(n-1) for n >= 2 (first term: Attack 4 of row 1992; second term: (2.2)), and kappa_1 <= a_sup := beta Lambda_BN^(1/2) (for Qfam_free: beta sup_x Lambda(beta x)^(1/2)).

**Corollary TN-S.** If 4 a_1 a_2 < 1 and a_sup is below the larger root of a_2 k^2 - k + a_1 = 0, then abs(grad P f)^2 <= kappa_*^2 P abs(grad f)^2 with kappa_* the smaller root; in particular this holds if 4 a_2^2 < 1 and a_sup < (1 + (1 - 4 a_2^2)^(1/2))/(2 a_2).

**Corollary MIX (a statement that uses only the supremum constant and Attack 4).** Since a_2 <= a_sup, the recursion holds with a_sup in place of a_2: kappa_n <= a_1/(1 - a_sup kappa_(n-1)), kappa_1 <= a_sup. The larger root of a_sup k^2 - k + a_1 = 0 exceeds a_sup when a_sup^2 <= 1/2 (then 2 a_sup^2 - 1 <= 0 < (1 - 4 a_1 a_sup)^(1/2)). So: **if 4 a_1 a_sup < 1 and a_sup^2 <= 1/2, the contraction holds with the smaller root of a_sup k^2 - k + a_1 = 0.** In terms of the constants, with Lambda_AV := a_1^2/beta^2 (the largest averaged response: one neighbour worst, the other drawn from the chain):

    4 beta^2 (Lambda_AV Lambda_BN)^(1/2) < 1   and   beta^2 Lambda_BN <= 1/2      imply the gradient contraction, hence the cylinder decay.

So the supremum constant enters only through its geometric mean with the averaged one. (At beta = 51/50 the second condition reads Lambda_BN <= 0.4805; row 1992's GUIDE value for pattern a is 0.139.) Lambda_AV still has a supremum over one neighbour; no value of it is known.

**Why the matrix form is the one to use (ARGUED; this is 5.5 of row 941 for this setting).** In a_2 the mean is taken of the operator norm of the whole-slice matrix R_theta. On a large torus a slice y_2 drawn from a kernel contains, somewhere, every local pattern of positive density, and the operator norm of R_theta is at least the response of the worst local pattern that is present. So as the torus grows, a_2 tends to a supremum over local patterns, and Corollary TN-S is not uniform in the torus with a constant better than the supremum form. In abar the mean is taken entry by entry: a pattern of density p near the links e, e' changes abar(e, e')^2 by at most p times the supremum. Theorem TN is the statement with volume-uniform content.

Status: step 3 done. Left: the implication to (M-1r) with its quantifiers (Section 3.5, next step), the obstruction (Section 4), floors (Section 5).

### 3.5 From Theorem TN to (M-1r) in the infinite-time form (PROVED implication; step 4, written 09:00Z)

**The hypothesis (TN)(beta_1), stated exactly.** There are a rational beta_1 > 1011/1000, an integer n_0 >= 4 and numbers alpha_0 < 1/2 and b_00 < kappa_+(alpha_0) such that, for every three-dimensional torus Lambda with even periods at least n_0 (rectangular tori included) and for the family Qfam_all of Lambda at beta_1:

    norm(abar) <= alpha_0    and    norm(bbar) <= b_00.

(For the family Qfam_free the same two bounds are called (TN-free)(beta_1).)

**Theorem TN-M1r.** (1) (TN-free)(beta_1) implies: for every Lambda of the family, the Gibbs state of Lambda x Z (the limit of the tori with spatial section Lambda as the time period grows) has abs(Cov(F, G o tau_t)) <= norm(F)_2 norm(G)_2 e^(-omega_0 abs(t)) for all gauge-invariant F, G in L^2 of one slice, cosh(omega_0) = 1/(2 alpha_0). (2) (TN)(beta_1) implies (M-1r) in the infinite-volume form along the time axis with the quantifiers of `briefs/items/gap-m1r2-astra62.item`: for every Gibbs state that is a limit of four-dimensional tori with all periods even and at least n_0, and all bounded gauge-invariant F, G of the spatial links of one time slice with finite support, abs(Cov(F, G o tau_t)) <= sup abs(F) sup abs(G) e^(-omega_0 abs(t)) for every integer t. So m = omega_0 and C(F, G) = sup abs(F) sup abs(G), independent of the torus and of the limit. It gives nothing on a torus with a finite time period.

Proof. (1) Theorem TN (b), uniform in Lambda, and the identification of the stationary chain of P with the gauge-invariant slice process of Lambda x Z (CITED: check 1993, Section 1; row 941 (A1); row 700 Lemma T). (2) Follow check 1993, Section 10 (CITED; I re-read each step against the present hypothesis and state the changes). Its step 1 needs a bound abs(grad Q_n^z f) <= rho_n (sup abs(grad f)), uniform in the pin z, in n and in the transverse torus. Theorem TN (a) with (C2) gives this with rho_n = k_n, and k_n -> kappa_-(alpha_0) < 1; fix m_0 (a function of alpha_0 and b_00 only) with k_n <= kappa' := (1 + kappa_-)/2 < 1 for n >= m_0. Its step 2 multiplies one factor for each transition between the left pin and the observable; every one of these transitions is a kernel Q_m^z whose right pin is at distance m >= d, so for d >= m_0 each factor is at most kappa', and the oscillation bound of step 2 holds with kappa'^d in place of rho^d. Steps 3 and 4 use only that this bound decays exponentially in d and that the hypothesis holds for every rectangular torus and every coordinate axis (the Wilson action is invariant under permutations of the axes, so the slice laws for a spatial axis are the laws m_theta of a three-dimensional torus whose periods are three of the four periods). They give: every limit of the tori agrees, on smooth local gauge-invariant observables, with a limit of time cylinders, and the bound of (1) passes to the limit and to bounded Borel F, G. The rate of the covariance bound is omega_0 from (1); kappa' enters only in the comparison errors, which vanish in the limit. QED

Note on what (2) costs. The family Qfam_all contains Q_1^z, the both-neighbours law itself, so its bbar reads every field of strength at most 2 beta_1; it is needed only below kappa_+ > 1 (Remark 1). Its abar contains the mean over y_2 drawn from m_(beta(y + z)) with y and z worst case. For statement (1) the family Qfam_free is enough; there bbar reads only fields of strength exactly beta_1, and the smallest n in abar draws y_2 from m_(beta y).

Status: step 4 done.

## 4. Theorem OBS: the mean over the middle slice cannot replace the supremum (PROVED by hand; unchecked; step 5, written 09:03Z)

**Class.** A chain of class C is given by a Riemannian manifold M embedded in a Euclidean space, a smooth slice weight e^(-V) on M and beta > 0, with W_n = exp( -sum_j V(y_j) + beta sum_j <y_j, y_(j+1)> ) and a compact transfer operator with simple top eigenvalue. The both-neighbours law is m_theta(dw) proportional to exp(<theta, w> - V(w)) dw, theta = beta(x + y_2). The proofs of Theorem BN' (row 1992) and of Theorem TN use only this structure. The Wilson slice chain and the free field of row 1992, 3.4, are in C.

**Averaged constants.** For a chain of class C with free-end kernels Q_n let, as in 3.4,

    Lambda_AV := sup over n >= 2 and x in M of norm( E[ R_(beta(x + y_2)) | y_0 = x ] ),     y_2 the second slice of the free-end chain L_n^(x, free),

(one neighbour worst case, the other drawn from the chain: the constant of the first term, Attack 4 of row 1992), and Lambda_stat := norm( E[ R_(beta(y_0 + y_2)) ] ) for the stationary chain (both neighbours typical).

**Theorem OBS.** For beta > 0 and b > 0 let C(beta, b) be the chain with one real variable per slice (M = R) and slice weight

    e^(-V(y)) = e^(-a y^2/2) 2 cosh(b y),   a = 5 beta/2,     and put t := b^2/beta.

For every t >= 200:
(i) 4 beta^2 Lambda_AV <= (16/25)(1 + 10^(-2)) < 0.65. (So also every mean of 4 beta^2 R over the pin, with y_2 drawn from the free-end chains, is below 0.65.)
(ii) the stationary chain P has r_1 >= tanh(4t/25) >= 1 - 2 e^(-8t/25), where r_1 is the top of the spectrum of P on the mean-zero functions; so its gap 1 - r_1 is at most 2 e^(-64) at t = 200 and tends to 0 as t grows;
(iii) hence no implication of the form "4 beta^2 Lambda_AV <= eta < 1 implies r_1 <= rho(eta) < 1" holds in the class C, for any eta >= 0.65 and any function rho. In particular the form of Theorem BN' with Lambda_AV in both terms (rate cosh(omega) = (4 beta^2 Lambda_AV)^(-1/2), which would give r_1 <= 0.52 here) is false in C.
(iv) (ARGUED from the same estimates, not written out) Lambda_stat <= Lambda_AV up to the limit n -> infinity, so the same holds for the form in which both neighbours are typical. With M^E and independent copies on the links of any torus the matrices are diagonal and all statements hold with the operator norm, uniformly in the torus.

Reading. The model has two wells (y near + or - 2b/beta) and a slow Ising mode: a slice changes well at a rate of order e^(-ct). A pair of neighbours in opposite wells gives theta near 0, a symmetric double-well law m_theta, and a response of order e^(t/5). Such pairs have probability of order e^(-ct) with c > 1/5 under the chain, for every pin; so the mean of the response does not see them, and the chain has no uniform gap. The test function that defeats the averaged recursion is the well indicator: by (2.2) it puts its energy where the second neighbour is bad. Theorem TN is consistent with this: in abar the slice y can be put in the well opposite to the pin x, then y_2 is in that well with probability near 1 and (TN-a) fails.

### 4.1 Proof

Constants: a = 5 beta/2, D := a^2 - 4 beta^2 = (3 beta/2)^2, q := (a + D^(1/2))/2 = 2 beta, r := beta/q = 1/2, T := b a^(-1/2), so T^2 = 2t/5. g_inf(d) := r^d D^(-1/2) = 2^(-d) (2/(3 beta)) is the kernel of the inverse of the operator a - beta(S + S^*) on Z.

**Step 1 (hidden spins; PROVED).** On a finite index set J (a path with free ends, or a cycle) with matrix A = a - beta N (N the adjacency matrix), and with an optional field beta x on the first site,

    prod_j e^(-a y_j^2/2) 2 cosh(b y_j) e^(beta sum y_j y_(j+1)) e^(beta x y_1) = sum over sigma in {+1, -1}^J of exp( -(1/2)<y, A y> + <y, b sigma + beta x e_1> ).

A is positive definite (a > 2 beta). So the chain is the y-marginal of a law of (sigma, y) with: given sigma, y is Gaussian with covariance G := A^(-1) and mean G(b sigma + beta x e_1); the law of sigma is proportional to exp( (b^2/2)<sigma, G sigma> + b beta x sum_j G_(1j) sigma_j ), an Ising law with couplings J_(ij) = b^2 G_(ij) > 0 and, for x >= 0, fields >= 0; given y, the spins are independent with E[sigma_j | y] = tanh(b y_j). G = a^(-1) sum_k (beta/a)^k N^k, so G_(ij) is a sum over walks: it increases when sites are added, G_(ii) >= 1/a, G_(i,i+1) >= beta/a^2, and on a path G_(ij) <= g_inf(abs(i - j)).

**Step 2 (Griffiths' second inequality; CITED: Griffiths 1967, Kelly and Sherman 1968; proof after Ginibre 1970, written out because the lane rebuilds what it uses).** For an Ising law with weight exp(sum_A J_A sigma_A), all J_A >= 0 (sigma_A the product over the set A): <sigma_A sigma_B> - <sigma_A><sigma_B> >= 0, hence <sigma_A> does not decrease when any J_B increases. Proof: take two copies sigma, sigma' and put q_i = sigma_i + sigma'_i, s_i = sigma_i - sigma'_i. By induction on the size of A, sigma_A + sigma'_A and sigma_A - sigma'_A are polynomials in the q_i, s_i with coefficients >= 0 (use u v + u' v' = ((u + u')(v + v') + (u - u')(v - v'))/2 and the same with signs). So the doubled weight exp(sum J_A (sigma_A + sigma'_A)) and (sigma_A - sigma'_A)(sigma_B - sigma'_B) are such polynomials. The sum over the four states of one site of q^m s^k is 0 unless m = 0 or k = 0, and is >= 0 then. So the doubled sum of the product is >= 0, and it equals 2 Z^2 (<sigma_A sigma_B> - <sigma_A><sigma_B>). QED
Consequence used: lowering all couplings except J_(i,i+1) to 0 and all fields to 0 gives <sigma_i sigma_(i+1)> >= tanh(J_(i,i+1)), so P(sigma_i != sigma_(i+1)) <= (1 - tanh J_(i,i+1))/2 <= e^(-2 J_(i,i+1)) <= e^(-2 b^2 beta/a^2) = e^(-8t/25). Keeping the bonds of a path from 0 to s at the value b^2 beta/a^2 gives <sigma_0 sigma_s> >= tanh(4t/25)^s.

**Step 3 (the gap; PROVED given the limit below).** On the cycle of length n > s let F(y) = tanh(b y). By Step 1, E[F(y_0) F(y_s)] = E[sigma_0 sigma_s] >= tanh(4t/25)^s. The transfer operator T with kernel exp(-V(x)/2 + beta x y - V(y)/2) is Hilbert-Schmidt (a > 2 beta), positive and positivity improving; cycle expectations of bounded continuous functions of two slices at distance s are Tr(T^(n-s) M_F T^s M_F)/Tr(T^n) and converge to <F, P^s F>_nu as n grows (T^k/lambda_0^k tends to the top projection in Hilbert-Schmidt norm). F is odd and nu is even, so F has mean zero, and norm(F)_2 <= 1. With s = 1: r_1 >= <F, P F>/<F, F> >= tanh(4t/25). This is (ii).

**Step 4 (the response of the two-well law; PROVED).** Here theta is a real number and m_theta = q_+ gamma_+ + q_- gamma_-, with gamma_(+-) the Gaussian laws with means mu_(+-) = (theta +- b)/a and variance 1/a, and q_(+-) = e^(+-theta b/a)/(2 cosh(theta b/a)). Put d = mu_+ - mu_- = 2b/a and k(w) := integral over mu in [mu_-, mu_+] of the density of N(mu, 1/a) at w; 0 < k < 1 and the integral of k is d. For smooth g with bounded derivative:

    Cov_(m_theta)(g, w) = sum_sigma q_sigma Cov_(gamma_sigma)(g, w) + q_+ q_- (gamma_+ g - gamma_- g) d = integral of g'(w) [ m_theta(w)/a + q_+ q_- d k(w) ] dw

(Gaussian integration by parts in each component; gamma_+ g - gamma_- g is the integral over mu of the derivative of the Gaussian mean, which is the Gaussian mean of g'). So Cov^2 <= E abs(g')^2 E chi^2 with chi = 1/a + q_+ q_- d k/m_theta, and

    R_theta <= E chi^2 = 1/a^2 + 2 q_+ q_- d^2/a + (q_+ q_- d)^2 I,     I := integral of k^2/m_theta dw.

Bound for I: on the side w >= (mu_+ + mu_-)/2 use m_theta >= q_+ (density of gamma_+) and k(w) <= P(N(0, 1) >= a^(1/2)(w - mu_+)); with s = a^(1/2)(w - mu_+) the integral is at most (q_+ a)^(-1) times the integral over s >= -T of Phibar(s)^2/phi(s). For s >= 0, Phibar(s) <= e^(-s^2/2)/2 gives at most pi/4; for -T <= s <= 0, Phibar <= 1 gives at most (2 pi)^(1/2) T e^(T^2/2). The other side is the same with q_-. Since 1/q_+ + 1/q_- = 1/(q_+ q_-), d^2/a = 4 T^2/a^2 and q_+ q_- <= e^(-2 abs(theta) b/a):

    R_theta <= a^(-2) [ 1 + C_T e^(-2 b abs(theta)/a) ],     C_T := 4 T^2 ( 2 + pi/4 + (2 pi)^(1/2) T e^(T^2/2) ).            (4.1)

**Step 5 (the bad pairs are rare for every pin; PROVED).** Fix n >= 2, the path {1, ..., n} with a free end, and a pin x >= 0 (the case x <= 0 is the mirror image). Z := x + y_2, c := 2 b beta/a = 4b/5, so that 2 b abs(theta)/a = c abs(Z). Given sigma, Z is Gaussian with variance v = G_22 <= g_inf(0) = 2/(3 beta) and mean lambda x + b (G sigma)_2, lambda := 1 + beta G_21 <= 1 + beta g_inf(1) = 4/3. Let w := min(n, 6) and let the window be the sites 1, ..., w. Put

    gamma_i := sum over j <= w of G_(ij) - sum over j > w of G_(ij)   (i = 1, 2).

Lower bounds: the window sums are at least their values for n = 2, where G = (a^2 - beta^2)^(-1) [[a, beta], [beta, a]] and both row sums are 1/(a - beta) = 2/(3 beta). The tails are at most sum over j > 6 of g_inf(j - i): at most (1/48)/beta for i = 1 and (1/24)/beta for i = 2. So gamma_1 >= (31/48)/beta, gamma_2 >= (5/8)/beta, and a gamma_1 >= 155/96 > 4/3 >= lambda.

Three events for the spins of the window:
- not all equal: probability at most 5 e^(-8t/25) (Step 2, five bonds).
- all +: the mean of Z is at least b gamma_2, and e^(-c abs(Z)) <= e^(-cZ), so E[e^(-c abs(Z)) | sigma] <= exp(-c b gamma_2 + c^2 v/2) <= e^(-kappa t), kappa := (4/5)(5/8) - (16/25)(1/3) = 1/2 - 16/75 = 43/150.
- all -: the global flip sigma -> -sigma changes the weight by exp(-2 b beta x sum_j G_(1j) sigma_j) <= exp(-2 b beta x gamma_1), so P(sigma) <= exp(-2 b beta x gamma_1) P(-sigma). The mean of Z is at most lambda x - b gamma_2, and e^(-c abs(Z)) <= min(1, e^(cZ)), so E[e^(-c abs(Z)) | sigma] <= min(1, exp(c(lambda x - b gamma_2) + c^2 v/2)). The product of the two bounds is exp(-(A + max(0, B))) with A = 2 b beta gamma_1 x and B = c b gamma_2 - c^2 v/2 - c lambda x. A + B has slope 2 b beta gamma_1 - c lambda = (2 b beta/a)(a gamma_1 - lambda) >= 0 in x, so A + B >= B(0) >= kappa t; where B < 0, A is at least its value at the zero of B, which is at least kappa t. So this event contributes at most e^(-kappa t).

Together, for every n >= 2 and every pin x:   E[ e^(-c abs(x + y_2)) | y_0 = x ] <= 5 e^(-8t/25) + 2 e^(-43t/150).                (4.2)

**Step 6 (conclusion).** By (4.1) and (4.2), a^2 Lambda_AV <= 1 + C_T (5 e^(-8t/25) + 2 e^(-43t/150)). With T^2 = 2t/5: C_T e^(-43t/150) <= (8t/5)( 3 e^(-43t/150) + (2 pi)^(1/2) (2t/5)^(1/2) e^(-13t/150) ), and 13/150 > 0, 8/25 > 43/150, so the bracket tends to 0; the function is decreasing for t >= 200 (its logarithmic derivative is at most 3/(2t) - 13/150 < 0). At t = 200: e^(-13 t/150) = e^(-52/3) < e^(-17) < 2^(-24), (2 pi)^(1/2) (80)^(1/2) < 23, so C_T (5 e^(-8t/25) + 2 e^(-43t/150)) <= 7 C_T e^(-43t/150) < 7 * 320 * (3 * 2^(-80) + 23 * 2^(-24)) < 7 * 320 * 24 * 2^(-24) < 4 * 10^(-3) (using 5 e^(-8t/25) <= 5 e^(-43t/150)). So 4 beta^2 Lambda_AV <= (4 beta^2/a^2)(1 + 4 * 10^(-3)) = (16/25)(1.004). This is (i). The arithmetic (e^17 > 2^24 from e > 2718/1000; the products) is in `ym4d-bntyp/obs_constants.py` with exact fractions. (iii) follows from (i) and (ii): for eta = 0.65 the hypothesis holds for all t >= 200 and r_1 tends to 1. The value 0.52: cosh(omega) = 0.65^(-1/2) gives e^(-omega) = (1 - 0.35^(1/2))/0.65^(1/2) < 0.52 (checked with rational bounds in the script). QED

Remarks. (1) The fibre R is not compact; the proofs of BN' and TN apply to Gaussian-dominated weights (check 1993, Section 5, treats the Gaussian case), and the obstruction concerns the implication, not the regularity of the class. (2) Moments. The same estimates bound the mean of R^p only for p < (8/25)/(1/5) = 8/5. For the general ratio a/beta = r + 1/r the exponents are 2 J_1 = 2 b^2 r (a^2 - 4 beta^2)^(-1/2) for a kink of the infinite chain and b^2/(2a) for the barrier, with ratio 4 r (1 + r^2)/(1 - r^2), which is unbounded as r -> 1, while the typical value 4 beta^2/a^2 = 4/(r + 1/r)^2 stays below 1. So (ARGUED) for every finite p there are parameters for which the L^p mean of the response is small and the gap tends to 0: no finite moment of the response under the chain is a sufficient hypothesis in C. This bears on the averaged influence matrices of Chazottes, Collet and Redig (L^p averages; row 1996): in C their analogue needs p = infinity in the middle slice. (3) What is specific to the Wilson chain is not used and not excluded: the obstruction is for arguments valid in all of C. (4) The value eta = 0.65 is not special. GUIDE (Section 6, last paragraph): with a = 3.6333 beta the same model has an averaged constant near 0.31 for every pin and a gap below 10^(-5). The grid run also shows the true kink exponent 8t/3 at a = 5 beta/2 (the proof uses the bound 8t/25), so there the mean of R^p is small for p up to about 13.

Status: step 5 written. Next: script for the constants and a GUIDE check of the model on a grid (step 6).

### 4.2 Checks of Section 4 (step 6, written 09:06Z)

**Exact constants.** `ym4d-bntyp/obs_constants.py` (Python fractions, no floating point in the assertions) checks every rational number of Steps 5 and 6: q = 2 beta, r = 1/2, the row sums 2/(3 beta), the tails 1/48 and 1/24, gamma_1 >= 31/48, gamma_2 >= 5/8, a gamma_1 = 155/96 > 4/3, kappa = 43/150, 8/25 > 43/150, the barrier exponent 1/5, e^17 > 2^24 and e^57 > 2^80 from e > 2718/1000, 2 pi 80 < 23^2, the total 3.08 * 10^(-3) < 4 * 10^(-3), and e^(-omega) < 0.52. Output: "all checks pass". A Lean replay of the closed integer inequalities is in `ym4d-bntyp/ObsConstants.lean` (Lean 4.36.0, Init only, eleven theorems by `decide`, compiled here in 0.4 s; `#print axioms` on the two largest shows no axioms).

**GUIDE (no proof weight): the model on a grid.** `ym4d-bntyp/obs_guide.py`, criteria G1 to G3 in its header, written before the first run; beta = 1, a = 5/2, grid step 0.02, under one second, no lock needed. Output `ym4d-bntyp/obs_guide.out` (third run; the first two outputs are kept as `obs_guide_run1.out`, `obs_guide_run2.out`: run 1 had a cancellation in the tail integral, an underflow in Omega and a wrong printed prediction for the gap; run 2 had a rectangle-rule bias of 1.7 percent in R; both faults are in the quadrature, not in the model). The response is computed from the general one-dimensional formula, not from the mixture algebra of Step 4.

| t = b^2/beta | 1 - r_1 (grid) | 2 e^(-8t/3) | sup over pins x of 4 beta^2 E[R given y_0 = x] | stationary mean | supremum form 4 beta^2 sup R | max of R/(bound (4.1)) |
|---|---|---|---|---|---|---|
| 2 | 1.05e-2 | 9.7e-3 | 1.189 | 0.677 | 2.10 | 1.000 |
| 3 | 6.86e-4 | 6.71e-4 | 0.997 | 0.643 | 3.21 | 1.000 |
| 5 | 3.2436e-6 | 3.2392e-6 | 0.730 | 0.6400 | 6.48 | 1.000 |
| 8 | 1.0867e-9 | 1.0866e-9 | 0.647 | 0.6400 | 15.3 | 1.000 |
| 10 | 5.246e-12 | 5.246e-12 | 0.641 | 0.6400 | 25.4 | 1.000 |

Readings. G1: the averaged constant is below 1 for every pin from t = 5 on (worst pin x = 0, the top of the barrier) and tends to 16/25. G2: the gap is 2 e^(-8t/3) to four digits (8t/3 is the kink cost of the infinite chain, 2 b^2 r (1 - r)^(-2) D^(-1/2); the proved bound of Step 3, tanh(4t/25), is much weaker and enough). G3: the bound (4.1) is not violated (the ratio reaches 1 only where both sides equal 1/a^2). So already at t = 5 the model has averaged constant 0.73 for the worst pin, 0.64 in the stationary mean, and gap 3.2 * 10^(-6), where a BN'-type theorem with the averaged constant would give a gap above 0.4. The proof needs t >= 200 only because its bounds are crude. The run cannot establish the theorem; it found no fault in it.

Status: step 6 done.

## 5. Floors, caps and twins of the hypothesis (TN) (step 7, written 09:09Z)

### 5.1 Relation to the supremum forms (PROVED)

- (TN-a) and (TN-b) for Qfam_all follow from the matrix supremum form norm(bbar') < 1/2, bbar'(e, e') = beta sup over fields of strength at most 2 beta of rho_theta(e, e') (Remark 2 of 3.2). The scalar form of 3.4 follows from (BN') (a_1 <= a_2 <= a_sup < 1/2).
- No converse: in the chain of Theorem OBS the supremum constant is of order e^(t/5) and Lambda_AV is bounded. Theorem OBS is no example for (TN) itself (there (TN-a) fails, as it must).
- (TN) does not follow from (BN') by a proved line: norm(beta rho_theta) >= beta Lambda(theta)^(1/2), with equality only when the response has no sign changes between links (Remark 3 of 3.2).

### 5.2 A one-link floor, and why the zero-field floor of row 1992 does not transfer (PROVED)

**Lemma F1.** For every theta, link e and unit c: rho_theta(e, e) >= Var_theta(<c, w_e>) / (1 - E_theta <c, w_e>^2)^(1/2).
Proof. u = <c, w_e> depends on the link e only, so Var(u) = E<grad_e u, grad_e psi_(e,c)> <= (E abs(grad_e u)^2)^(1/2) rho_theta(e, e), and abs(grad_e u)^2 = 1 - <c, w_e>^2 on S^3. QED

So alpha >= abar(e, e) >= beta sup over (x, y, Q) of the mean over y_2 of Var_theta(u)/(1 - E_theta u^2)^(1/2) (Jensen), and b_0 >= the same without the mean at the base fields. At theta = 0 the ratio is (1/4)/(3/4)^(1/2), which is row 1992's floor eps' >= beta^2/3. But theta = beta(x + y_2) = 0 needs y_2 = -x on every link, and y_2 is drawn from a law with a density. **So the zero-field floors of row 1992 (SU(2): beta >= 3^(1/2); U(1): beta >= 2^(-1/2)) are not floors of (TN) as proved lines.** They return in a weaker form, because x and y are independent suprema: the choice x = -y gives theta = beta(y_2 - y), a field that is small where y_2 stays close to y.

Example, the model with the spatial plaquettes switched off (check 1993's separation model; one link, fibre S^3, m_theta the law exp(abs(theta) cos) on S^3, and Q_n(y, .) = the same law with parameter beta y for every n, because the top eigenvector is constant). PROVED given rows 814/824 as used in check 1993, L129: Lambda(theta) <= 1/12 for every theta, with equality at theta = 0, so 4 alpha^2 <= beta^2/3. GUIDE (`ym4d-bntyp/product_guide.py`, output `product_guide.out`; control at zero field 1/12 to 8 digits; one second): the response decreases with abs(theta) (transverse part 0.0764, 0.0609, 0.0452 at abs(theta) = 1, 2, 3), the worst pin is x = -y at every beta, and

| beta | 1.02 | 1.5 | 3^(1/2) | 2.0 | 2.5 | 3.0 |
|---|---|---|---|---|---|---|
| 4 alpha^2 of (TN-a) | 0.305 | 0.601 | 0.768 | 0.977 | 1.41 | 1.90 |
| supremum form beta^2/3 | 0.347 | 0.750 | 1.000 | 1.333 | 2.08 | 3.00 |
| base b_0 (needed below kappa_+) | 0.281 (3.32) | 0.394 (2.10) | 0.443 (1.69) | 0.494 (1.17) | | |

So in this model (TN) holds a little beyond the floor of (BN') (to beta near 2.03 against 1.732) and then fails, although the model has cylinder decay at least up to beta = 12^(1/2) by Proposition W (check 1993, L132). Reading: the lead's expectation that the typical form "must still fail where row 1992's floors bind" holds approximately, through the pair x = -y; the supremum over the middle slice y, which Theorem OBS shows cannot be removed in the class C, is what the criterion pays here (an antipodal middle slice has probability of order e^(-2 beta) per link under Q(x, .)).

### 5.3 A floor from the conclusion: the rate is at most the static pair energy (PROVED)

**Proposition F2.** Let e_t(beta) := E<y_(0,e), y_(1,e)> for the stationary chain (the mean of a time-like plaquette of the cylinder state, in temporal gauge). Every statement that gives the spectral bound r_1 <= e^(-omega) for the chain P on all of L^2(nu) (Theorems BN, BN' of row 1992, Theorem TN) has

    e^(-omega) >= e_t(beta),   so   omega <= -log e_t(beta)   and, for Theorem TN,   2 alpha >= 2 e_t/(1 + e_t^2).

Proof. Take u(w) = <c, w_e>, a function on M that is not gauge invariant. The law of (y_0, y_1) is invariant under gauge transformations applied to both slices; at the two ends of e they act on (y_(0,e), y_(1,e)) by one common element of SO(4), and every element occurs. So E[y_(0,e) (x) y_(1,e)] commutes with SO(4) and equals (e_t/4) Id; E u = 0 and E u^2 = 1/4 (row 941 (A5)). Hence <u, P u>/<u, u> = e_t, and r_1 >= e_t because P >= 0 and u is orthogonal to the constants. For Theorem TN, e^(-omega) = kappa_- and alpha = kappa_-/(1 + kappa_-^2) is increasing in kappa_-. QED

Consequences. (1) e_t > 0 for beta > 0, and e_t >= 1 - 2/beta (CITED: (GD2) of row 1949, `gap-wpar-fable.md` L240; checked there by `gap-wpar-fable-check-astra62.md`; used here for a time-like plaquette of an even torus and its cylinder limit). So for beta > 2: omega <= -log(1 - 2/beta) and 1 - 2 alpha <= (2/beta)^2. **The margin of (TN-a) closes at least like 4/beta^2, and its rate is at most about 2/beta.** (2) The reason is that these theorems contract the gradient of every function on M, and M carries the frames of temporal gauge. The function u is a pair of opposite static charges on the ends of e; its decay rate is their energy, not the mass gap. A sharp rate for gauge-invariant functions would need the recursion on the orbit space; no row has that. (3) For the fibre S^1 the same proof gives r_1 >= e_t for compact U(1).

### 5.4 Twins

- **Free photon (PROVED).** Gaussian slice law with precision A = beta(2 + d^* d) on the 1-forms of the torus (the quadratic form of two aligned flat neighbours). Then rho(e, e') = abs(A^(-1)(e, e')), abar = bbar = beta abs(A^(-1)) entrywise, and for a symmetric matrix norm(abs(B)) >= norm(B). On exact forms A = 2 beta, so 2 alpha >= 2 beta/(2 beta) = 1: **(TN-a) fails for the free photon on every torus**, as (BN') does (eps = 1 on the longitudinal modes; row 1992, 3.4, has the transverse modes).
- **Compact U(1) in the Coulomb phase.** By Theorem TN-M1r (2), the U(1) form of (TN) implies exponential clustering along the time axis in every Gibbs limit, uniformly. Where the U(1) theory has a massless photon this is false (RECALLED, not checked here: Frohlich and Spencer 1982 for the Villain form at large beta; Guth 1980). So the U(1) form of (TN) fails there. Unlike row 1992, this file has no proved line of the hypothesis that fails at a named beta: the zero-field line is gone (5.2). ARGUED location: for typical (nearly aligned) neighbours the slice law is close to the free photon above, where 2 alpha >= 1; the compact fibre gives no room on the longitudinal modes at large beta (Proposition F2: 1 - 2 alpha <= (1 - e_t)^2).
- **SU(2) at large beta.** Proposition F2 with (GD2): the hypothesis can hold at large beta only with a margin below 4/beta^2. It is not excluded at any beta by a proved line of this file. Whether it holds at any beta above 1/3 (where pointwise curvature stops; row 1992, Attack 1) is open.
- **Kill tests of row 1967.** (k1) flat exterior: the pin x, the slice y and, in Qfam_all, the far pin z are worst case; the pair (h, h^g) of row 1992 now enters as (x, y), and the field is beta(h + y_2) with y_2 drawn one step from h^g, not beta(h + h^g). Section 6 measures this. (k3) U(1): above. (k6) Griffiths regions: a rare local pattern of y_2 enters abar(e, e')^2 with its probability; a rare pattern of x or y enters at full weight, and Theorem OBS shows that this cannot be averaged in the class C.

### 5.5 At which couplings (summary of 5.1 to 5.4)

| Coupling | (BN') of row 1992 | (TN) |
|---|---|---|
| beta < 1/10 | holds (pointwise curvature; row 1992 Attack 1) | scalar form holds; matrix form not derived here |
| 51/50 | open; holds for zero field, matchings, small forests (rows 1994, 1999); GUIDE margin 1.7 | open; implied by the matrix supremum form; GUIDE lower bound 0.37 for (2 alpha)^2 (Section 6) |
| 1.19 to 1.35 | refuted at GUIDE level (pattern a) | not refuted (GUIDE lower bound 0.84 at 1.30) |
| 1.35 or 1.5 to 3^(1/2) | refuted at GUIDE level | refuted at GUIDE level at 1.60 (2.31 for the explicit form (7.1), 1.22 for the free family) |
| >= 3^(1/2) | false (zero-field floor) | no proved floor at a named beta (5.2); in the product model it fails from about 2.03 (GUIDE); margin at most 4/beta^2 for beta > 2 (5.3, PROVED given (GD2)) |
| U(1), beta >= 2^(-1/2) | false (zero-field floor) | false in the Coulomb phase by its conclusion (RECALLED physics); false for the free photon (PROVED) |

Status: step 7 done.

## 6. GUIDE runs for the Wilson chain: the second neighbour drawn from a kernel (step 8, written 09:19Z; no proof weight)

**Lemma F3 (PROVED; what a linear mode measures for the matrix hypothesis).** For every unit z in (R^4)^E (or a normalised complex Fourier mode), every x, y and every kernel Q of the family:

    norm(abar)^2 >= beta^2 integral of Q(y, dy_2) Lambda_z(beta(x + y_2)),     Lambda_z(theta) := <u_z, (-L_theta)^(-1) u_z> >= Var_theta(<z, w>)^2 / E_theta abs(grad <z, w>)^2.

Proof. psi_z = sum_e psi_(e, z_e), so (E abs(grad_(e') psi_z)^2)^(1/2) <= sum_e abs(z_e) rho_theta(e, e'). Square, sum over e', integrate over y_2 and use Minkowski's inequality in L^2(Q(y, .)) for each e': the result is at most sum_(e') ( sum_e abs(z_e) abar(e, e')/beta )^2 <= norm(abar)^2/beta^2. QED
So a mode z fixed in advance gives a lower bound for (2 alpha)^2 = 4 norm(abar)^2 through the mean over y_2 of 4 beta^2 V_z^2/D_z. In the runs the mode is a Fourier mode chosen on the first half of one run for one draw of y_2; the bound for the mean over y_2 then assumes that V_z and D_z of a Fourier mode self-average over the torus (GUIDE assumption).

**Runs.** Script `ym4d-bntyp/bntyp_guide.py` (criteria T0 to T2 in its header, written before the first run; it imports the heat bath of row 1992's `ym4d-ec/bn_guide.py` and subtracts the mode mean at every momentum). Batch `ym4d-bntyp/run_guide.sh` under the numeric lock (acquired 09:08Z, released 09:18Z, both by `date -u`), memory free 64 percent at the start, one thread, 6^3 torus, 20000 sweeps after 1000, one draw of y_2 per case. Data `ym4d-bntyp/bntyp_L6.jsonl`; smoke test `bntyp_guide_smoke.out`.

Frame: pin x = h (flat). Cases: a = control, y_2 = h^g exactly (row 1992's pattern a); A0: y = h, y_2 drawn from m_(beta y); A1: y = h^g, y_2 drawn from m_(beta y) (free end, n = 1; family Qfam_free); A2: y = y' = h^g, y_2 drawn from m_(beta(y + y')) (the candidate worst case of (7.1); family Qfam_all). eps_lb = 4 beta^2 V^2/D for the selected mode, measured on the second half (standard error over four segments); two selections (largest variance, largest ratio) agree within errors and the larger is shown (this choice biases the entry upward by a fraction of its error).

| beta | zero-field floor beta^2/3 | a (pattern a, supremum form) | A0 | A1 | A2 |
|---|---|---|---|---|---|
| 1.02 | 0.347 | 0.580(21) | 0.346(7) | 0.353(8) | 0.374(5) |
| 1.30 | 0.563 | 1.478(22) | 0.591(11) | 0.676(26) | 0.844(25) |
| 1.60 | 0.853 | 4.49(17) | 0.680(10) | 1.225(39) | 2.31(6) |

Mean link of the drawn y_2 along its frame: 0.20 to 0.32 (beta 1.02), 0.31 to 0.44 (1.30), 0.40 to 0.48 (1.60) for A0, A1; 0.45 to 0.56, 0.61 to 0.64, 0.70 to 0.71 for A2.

**Verdicts (GUIDE).**
- T0 passed: case a gives 0.580(21) at beta 1.02 (row 1992: 0.578(5)) and 1.478(22) at 1.30 (row 1992: 1.46 to 1.55).
- beta = 1.02: with the second neighbour drawn, the enhancement of pattern a is gone: 0.35 to 0.37 against 0.58, at the level of the zero-field floor 0.347. (TN) is not refuted; this proves nothing about it.
- beta = 1.30, where the supremum form is refuted (1.48): the drawn forms give 0.59 to 0.84, below 1. Not refuted.
- beta = 1.60: T1 is met for A1 (1.225(39)) and A2 (2.31(6)). By Lemma F3 this refutes (TN-a) at GUIDE level at beta 1.60 for both families (self-averaging assumed).
- So the lower bound for the hypothesis crosses 1 between 1.30 and 1.60 (for the explicit form (7.1), by linear interpolation of the logarithm, near 1.35; for the free family near 1.5), against 1.19 for the supremum form. **Theorem TN widens the window in which the criterion is not refuted from (1.011, 1.19) to about (1.011, 1.35); it does not carry the band far.** The mechanism of pattern a survives in weaker form: a second neighbour drawn one step from a twisted flat slice keeps a mean link of 0.5 to 0.7 in the twisted frame as beta grows.
- Margin at 51/50: the largest lower bound found for 4 norm(abar)^2 is 0.374(5), so the room is at most a factor 2.7 in (2 alpha)^2 (1.63 in alpha), against 1.7 in eps' for (BN'). The gain is modest and at GUIDE level.

Limits: linear Fourier modes only; one draw of y_2 per case; one torus size; three choices of (x, y, y'); the entrywise norm of abar can be larger than what a mode shows (Remark 3 of 3.2), so the true window can be shorter. A cleverer choice can only raise the bounds.

**The two-well chain at other stiffness (GUIDE; `obs_guide.py a=...`, output `obs_guide_stiff.out`).** With a = 3.6333 beta (r = 0.3, typical value 4 beta^2/a^2 = 0.303): t = 32 gives gap 4.9e-6, stationary mean 0.303, worst pin 0.339; t = 40 gives gap 1.9e-7, worst pin 0.311. With a = 3 beta (typical 0.444): t = 12 gives gap 4.4e-5, worst pin 0.548. So counterexamples of class C exist at GUIDE level with an averaged constant near 0.31 for every pin; this is below every lower bound measured for the Wilson chain at beta >= 1.02. For small t the worst pin (x = 0, the top of the barrier) has a constant above 1; it falls below 1 only when t is large (16 for a = 3.6333 beta).

Status: step 8 done.

## 7. Scope, classes and what is left (step 9, first written 09:13Z)

**Which form of the target.** Theorem TN-M1r gives the infinite-volume form along the time axis: (1) the cylinder state of every spatial torus from (TN-free); (2) every Gibbs limit of the tori from (TN) with the family Qfam_all, by check 1993, Section 10. Nothing is proved for a finite time period.

**What the row asked, item by item.**
- "A gradient contraction in which the constant is a response matrix averaged over the integrated neighbour slice in both terms": Theorem TN, with the average over the second neighbour y_2 in both terms, entry by entry. The middle slice y_1 and the pin stay worst case.
- "So that the hypothesis reads a typical neighbour pair and not the worst pair": not reached, and Theorem OBS shows that it cannot be reached by any argument valid in the class C: there the constant with one neighbour worst and the other typical (Lambda_AV), and the constant with both typical, are below the threshold while the gap is arbitrarily small. What Theorem TN does remove is the exact pair (h, h^g): the field is beta(h + y_2) with y_2 drawn one step from h^g (Section 6 measures the difference).
- "Prove that it implies (M-1r) in the infinite-volume form with the quantifiers of the item": Theorem TN-M1r (2).
- "Say at which couplings its floors allow it": Section 5.5. No proved window. The zero-field floors of row 1992 do not transfer as proved lines; Proposition F2 bounds the rate by the static pair energy and closes the margin like 4/beta^2.
- "Or prove an obstruction for an exactly quantified class of averaged recursions": Theorem OBS (class C; hypotheses that are bounds on Lambda_AV or on Lambda_stat; ARGUED for every finite moment).

**The classes that row 1992 had to avoid.** Theorem TN is of the same kind as Theorem BN': its input is an inequality for every test function of the explicit both-neighbours laws, now averaged over a kernel of the chain. The averaging kernels Q_n^z are not explicit (they contain the unknown one-sided marginals), except Q_1^z = m_(beta(y + z)) and Q_1^free = m_(beta y). So (TN-a) is not a statement about one explicit three-dimensional law; this is a cost against (BN'). A sufficient explicit form: replace the mean over Q_n^z(y, .) by the supremum over its conditional laws m_(beta(y + y_3)) (the law of y_2 given y_1 = y and y_3), which gives

    abar(e, e')^2 <= beta^2 sup over x in M and over the laws mu = m_(beta(y + y')) (y, y' in M) and mu = m_(beta y) (y in M) of the integral of mu(dy_2) rho_(beta(x + y_2))(e, e')^2,      (7.1)

a statement about pairs of explicit three-dimensional laws only: **the both-neighbours response, averaged over a second neighbour that is itself drawn from a both-neighbours law.** Proof of (7.1): for n >= 2 the first free slice of Q_n^z(y, .), given the slice after it, has the law m_(beta(y + y')) by (i) of 3.1; Q_1^z(y, .) = m_(beta(y + z)); Q_1^free(y, .) = m_(beta y); then the tower property. So the right side of (7.1) with norm < 1/2, and (TN-b), imply (TN) for Qfam_all. The candidate worst case is y = y' = h^g with x = h (case A2 of Section 6). It is the form to attack.

**Lean and computation.** Sections 3 and 5 are hand arguments with no computed step. Section 4 has one computed step (the closed inequalities of Steps 5 and 6): exact fractions in `ym4d-bntyp/obs_constants.py`, and `ym4d-bntyp/ObsConstants.lean` (Lean 4.36.0, Init only, every theorem by `decide`; compiled on this machine in 0.4 s; `#print axioms` for the two largest: no axioms). The analytic steps of Section 4 (hidden spins, Griffiths' inequality, the bound (4.1), the trace limit) are hand arguments. All Monte Carlo and grid runs are GUIDE and carry no proof weight.

**Open after this row.**
1. (TN) or (7.1) at one rational beta_1 > 1011/1000. No tool on file bounds the influence matrix rho_theta of a three-dimensional gauge law at beta near 1 (rows 1994, 1999 bound the scalar response for zero field, matchings and small forests; their integration-by-parts identities are link-local and may give entries of rho_theta: not tried here).
2. A form between Theorem TN and Theorem OBS: a weight on the middle slice (a Lyapunov function omega with E[ a(x, y_2)^2 omega(y_2) m_theta(omega) | y_1 ] <= c omega(y_1)) in place of the supremum over y_1. Theorem OBS shows that the weight must see the well of y_1 relative to the pin. Not built.
3. The recursion on gauge-invariant functions only (Proposition F2 shows what the present one pays: the static pair energy).
4. The matrix norm in (TN-a) loses against the scalar response for sign-changing responses (Remark 3 of 3.2); a signed (operator-valued) form with the same average is not built.

## 8. Summary

| Statement | Label |
|---|---|
| The second term of the BN' recursion puts the response constant and the energy of f under one expectation (2.2); only the second neighbour can be integrated there | PROVED (identity and bound) |
| Theorem TN: with influence coefficients rho_theta(e, e') of the both-neighbours law, the entrywise mean abar over the second neighbour (drawn from a kernel of the chain; pin and middle slice worst case) and the supremum matrix bbar: norm(abar) < 1/2 and norm(bbar) < kappa_+ give the pointwise gradient contraction with e^(-omega) = kappa_-, cosh(omega) = 1/(2 norm(abar)) | PROVED by hand, unchecked |
| The supremum form is needed only below kappa_+ = e^(omega) > 1 (weak base condition) | PROVED |
| Scalar forms: Corollary TN-S; Corollary MIX, 4 beta^2 (Lambda_AV Lambda_BN)^(1/2) < 1 and beta^2 Lambda_BN <= 1/2 give the contraction | PROVED |
| Theorem TN-M1r: (TN-free) gives the cylinder decay; (TN) for the family with pinned ends gives (M-1r) in the infinite-time form for every Gibbs limit of the tori, m = omega_0, C = sup abs(F) sup abs(G) | PROVED implication (uses check 1993 Section 10 and Section 1, CITED, with the changes stated) |
| Explicit sufficient form (7.1): the both-neighbours influence, averaged over a second neighbour drawn from a both-neighbours law | PROVED implication to (TN-a) |
| Theorem OBS: in the two-well chain (slice weight e^(-a y^2/2) 2 cosh(b y), a = 5 beta/2, t = b^2/beta >= 200) the averaged constant is at most 0.65 for every pin and every chain length, and r_1 >= tanh(4t/25); so no criterion that reads Lambda_AV (one neighbour worst, one typical) or the stationary mean implies a gap in the class C | PROVED by hand (Griffiths' inequality rebuilt); constants by exact script and Lean; (iv) and the moment remark ARGUED |
| Grid check of the two-well chain: gap 2 e^(-8t/3) to four digits, averaged constant 0.73 (t = 5) to 0.64 (t = 10) for the worst pin; averaged constant 0.31 at a = 3.6333 beta | GUIDE |
| Lemma F1 (one-link floor of rho), Lemma F3 (a fixed mode bounds norm(abar) from below) | PROVED |
| Proposition F2: every criterion that contracts all functions on M has e^(-omega) >= e_t (time-like plaquette mean); with (GD2) of row 1949 the margin of (TN-a) is at most 4/beta^2 and the rate at most -log(1 - 2/beta) | PROVED (GD2 CITED) |
| The zero-field floors of row 1992 are not proved floors of (TN); the free photon fails (TN-a); compact U(1) fails it in the Coulomb phase by the conclusion | PROVED / PROVED / RECALLED physics |
| Product model: (TN) holds to beta near 2.03 (BN' floor 1.732), fails above | GUIDE |
| Wilson chain, second neighbour drawn (6^3): lower bound for (2 alpha)^2 is 0.37 at beta 1.02 (pattern a: 0.58), 0.84 at 1.30 (pattern a: 1.48), 2.3 at 1.60 | GUIDE (criteria fixed before the runs) |
| (TN) or (7.1) at any beta_1 > 1011/1000 | **OPEN** |
| (M-1r), (BN'), (EC), (PUR-io), (W), (CUB-SEED) | OPEN, unchanged; no band endpoint moved |

**What the row gives.** The form that the row asked for exists only in part. The second neighbour can be integrated in both terms of the recursion, entry by entry in a link-by-link influence matrix (Theorem TN), and this gives (M-1r) in the infinite-time form from an averaged hypothesis. The middle slice and the pin cannot be averaged: Theorem OBS is a chain with the same structure in which every mean over the middle slice is small and the gap is as small as one likes. So a hypothesis that reads a typical neighbour pair is not a sufficient hypothesis for any argument that uses only the bilinear chain structure. At GUIDE level the gain of Theorem TN over (BN') is modest: the exact worst pair of row 1992 is removed (0.37 against 0.58 at beta 1.02), and the window in which the criterion is not refuted grows from about 1.19 to about 1.35 in beta.

**Next step, if the lead wants one (my recommendation).** (1) A cross-provider check of Sections 3 and 4 (the recursion claim of 3.3, the closing step, Step 5 of 4.1). (2) Not a proof row on (TN) in general; the explicit form (7.1) at 51/50 is the three-dimensional statement to attack, with the link-local integration-by-parts identities of rows 1994 and 1999 as the first tool to try for the entries of rho_theta. (3) The weighted form of item 2 in Section 7 is the only route I see to a hypothesis that reads typical middle slices; Theorem OBS fixes what the weight must see.

## 9. Log of steps (times from `date -u` when each step was written)

- 08:42Z start (pinned 90723a64c). 08:57Z steps 1 and 2 written (reading, matches, the obstacle).
- 08:59Z step 3 (Theorem TN). 09:00Z step 4 (Theorem TN-M1r). 09:03Z step 5 (Theorem OBS).
- 09:06Z step 6 (exact constants script; grid check, three runs, the first two with quadrature faults, kept). Lean file compiled after that.
- 09:08Z to 09:18Z GUIDE batch under the numeric lock (released). 09:09Z step 7 (floors; 5.2 revised after the product-model run). 09:13Z step 9 first written (Section 7). 09:19Z step 8 (Section 6). 09:20Z summary written.
- Own re-read of Sections 3.1 to 3.3 and 4.1 after writing: one wording corrected in 3.3 (the ratio of convergence), Corollary MIX restated, (7.1) restated with its proof; no change to a theorem.
- 09:20Z: the final state of `obs_guide.py` (after the stiffness option was added) re-run at t = 5 and 10 with a = 5 beta/2: same gap and constants as in the table of 4.2.
- No subagent. No file outside `library/gap-bntyp-fable.md` and `ym4d-bntyp/` was written in the repository.

RESULT: (M-1r) NOT PROVED; no band endpoint moved. PROVED by hand (author only, unchecked): Theorem TN - a link-by-link (influence matrix) form of row 1992's BN' recursion in which the second neighbour is integrated in BOTH terms: with rho_theta(e, e') the energy-norm response of link e' to a field at link e in the both-neighbours law, abar the entrywise L^2 mean of beta rho_(beta(x + y_2)) over y_2 drawn from a kernel of the chain (pin x and middle slice worst case) and bbar the supremum matrix, norm(abar) < 1/2 and norm(bbar) < e^(omega) give the pointwise gradient contraction e^(-2 omega), cosh(omega) = 1/(2 norm(abar)); for the family with pinned ends this gives (M-1r) in the infinite-time form for every Gibbs limit (Theorem TN-M1r, via check 1993 Section 10); explicit sufficient form (7.1) (a both-neighbours response averaged over a second neighbour drawn from a both-neighbours law); Corollary MIX (4 beta^2 (Lambda_AV Lambda_BN)^(1/2) < 1 suffices with beta^2 Lambda_BN <= 1/2). PROVED obstruction, Theorem OBS: for the class of chains with bilinear coupling, a hypothesis that averages over the middle slice too (one neighbour worst and one typical, or both typical) is NOT sufficient - the two-well chain with slice weight e^(-a y^2/2) 2 cosh(b y), a = 5 beta/2, has averaged constant <= 0.65 for every pin while r_1 >= tanh(4 b^2/(25 beta)) -> 1 (constants by exact script and Lean 4.36.0, no axioms; grid GUIDE agrees to four digits); so the form the row asked for ("reads a typical neighbour pair") is false as an implication in that class. Floors: the zero-field floors of row 1992 are not proved floors of (TN); Proposition F2 (PROVED) bounds every such rate by -log of the time-like plaquette mean, so the margin of (TN) is at most 4/beta^2 (with (GD2) of row 1949); the free photon fails (TN) (PROVED); compact U(1) in the Coulomb phase fails it by its conclusion. GUIDE (Monte Carlo 6^3, criteria fixed before the runs, no proof weight): with the second neighbour drawn, the lower bound for the hypothesis is 0.37 at beta 1.02 (pattern a: 0.58), 0.84 at 1.30 (pattern a: 1.48), 2.3 at 1.60 (refuted), so the window grows only from about 1.19 to about 1.35. OPEN: (TN) or (7.1) at any beta_1 > 1011/1000; a weighted form between TN and OBS; the recursion on gauge-invariant functions; (BN'), the finite time period, (EC), (PUR-io), (W), (CUB-SEED) unchanged.
