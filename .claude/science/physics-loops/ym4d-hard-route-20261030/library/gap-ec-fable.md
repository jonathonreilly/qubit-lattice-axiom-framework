lead: anthropic/claude-fable-5-2/high mac-mini-worker
lease_until: 2026-12-01T17:16Z

# gap-ec-fable (FINISH row 1992): direct attack on (M-1r) / (EC)

Worker: Claude Fable 5.2, high effort, Mac mini. Start 2026-12-01T05:16Z (from `date -u`), pinned at commit 9c9fbf6e0.
Status of this file: written step by step. Each step gives the statement, the argument, what failed and what is left.
Labels: PROVED, CITED, ARGUED, GUESSED. Nothing in this file is checked by another model.

Credit. Prior rows are cited by number. The account of Ethan Sussman and Levent Alpoge (with Claude and Codex) and the papers of Balaban are credited where they are used.

## 0. Target (copied from the row)

(M-1r), from `briefs/items/gap-m1r2-astra62.item`. There are a rational beta_1 > 1011/1000, an integer n_0, m > 0 and C(F, G) such that, for the 4D SU(2) Wilson law at beta_1 on every periodic torus with all four periods even and at least n_0 (time period T), and every pair of bounded gauge-invariant functions F, G of the spatial links of one time slice with finite support,

    |Cov(F, G o tau_t)| <= C(F, G) exp(-m d_T(t)),  0 <= t < T,  d_T(t) = min(t, T - t),

with C(F, G) independent of the torus. An infinite-volume form along the time axis is an acceptable target.

## 1. Reading log and prior-work matches (step 1, 05:16Z to 05:45Z, both from `date -u`)

Read in full: GOAL.md; FINISH.md L1-L82 (rules) and row 1992; `briefs/items/gap-m1r2-astra62.item`; `library/gap-purity-crux-card.md`; check 1991, section "What follows for row 1967" and the verdict table (`gap-dia-fable-check-astra62.md` L105-L151); row 1990 (`gap-m1r2-astra62.md` L1-L90, L460-L667: result, Sections 4 and 5, scope, summary); row 1985 (`gap-m1r-astra62.md` L1-L110, L185-L300: result, plaquette sign, information bound, the path-sum obstruction and its proof); row 1984 Sections 0 to 2 (`gap-dia-fable.md` L1-L110); row 941 Steps 2, 4, 5, 6 and Result (`gap-lsivac-max.md` L151-L493); the tool-family table of row 1867 (`gap-band-mid-fable.md` L100-L128). Read at the RESULT line only: rows 946, 947, 950, 968, 975, checks 943 and 948, rows 1967, 1982, 1983, 1987.

**Rule 0a result (the main finding of step 1).** My first plan was a direct attack on the vacuum slice chain: write the slice process as the reversible Markov chain P with one-step law pi_x(dw) prop. to exp(beta <x, w>) phi(w) dw, use grad P f(x) = beta Cov_(pi_x)(w tangential, f), and close with a Poincare inequality for the one-step law. I derived this, the recursion for one-sided marginals, and the "slice given both time neighbours" criterion (conditional constant above 2 beta) before the grep. **All of it is on file**, so none of it is claimed here:

| My derivation | On file as | Where |
|---|---|---|
| chain without gauge projection, one-step law an exponential family, log Omega = -V/2 + Lambda(beta x) - const, Hess Lambda = conditional covariance | (A1)-(A3) of row 941 | `gap-lsivac-max.md` Step 1 |
| pointwise gradient contraction, kappa_W = beta (kbar_h/gamma_c)^(1/2) < 1 gives the gap | Proposition W of row 941 (check 943 HOLDS) | `gap-lsivac-max.md` L239-L250 |
| fully averaged form: one-step variance loss plus (GC)_theta | Theorem C0 and (GC) of row 941 | L295-L306, L413-L420 |
| slice given both time neighbours needs a constant above 2 beta; dead for beta >= 3/2 (antipodal neighbours, Elitzur) | ceiling (iii) of row 941; row 975 4(d) | L181-L186; `gap-ymcons-opus.md` L278, L531 |
| block criterion of Otto-Reznikoff type, self-contained, for arbitrary block covers on (S^3)^E | Theorem BC-OVERLAP of the carbon2 row | `gap-crux-carbon2.md` L47, L110 |
| Gaussian domination as the annealed score bound | 5.3 of row 941 | L319-L331 |
| sup-form first-step susceptibility; bad slice (layered pi-flux) at beta >= 2.5 | (SC) of row 950 | `gap-sc-max.md` RESULT |
| Brownian-bridge form, two-slice log-Sobolev | Theorem BR, Corollary BR-J of row 947 | `gap-fc-max.md` RESULT |
| averaged curvature / Polchinski flow | row 968 | `gap-avgcurv-max.md` RESULT |
| the twelve tool families and their first failing steps | row 1867 Section 3 | `gap-band-mid-fable.md` L106-L125 |

Keyword counts in `library/*.md` (files): Poincar 286, temporal or axial gauge 252, Otto 220, log-Sobolev 186, Bakry 149, Ward identity 100, two-scale 78, Doob 51, Brascamp 47, maximal correlation 39, Wasserstein 32, Reznikoff 13, gradient contraction or Kuwada 7. `library/open-core.md` has no line on the gap lane's (M-1r), (GC) or (FC) (it lists the T0 chain's open core).

Process note: I spent about 45 minutes of thought on these derivations before the grep. The grep must come first on any "one-step law / time-direction criterion" idea.

## 2. Choice of attack (step 2)

Three facts decide it.

1. **Every worst-case criterion on file dies at or below 4 G_3 = 1.0109 because two neighbouring slices can be pinned flat with free time-like links between them** (Proposition CA-FAIL, row 1072; check 1983 for the layer certificate). In temporal gauge on a time-open lattice there are no time-like links. The slices are a nearest-neighbour chain with the bilinear coupling beta <y_j, y_(j+1)>, and the law of one slice given both neighbours is an explicit three-dimensional law: Wilson at the same beta in a linear link field theta = beta (y_(j-1) + y_(j+1)), abs(theta_e) <= 2 beta. No vacuum weight Omega occurs in it.
2. **The lane used this "both neighbours" law only as a ceiling, at beta 2.3 to 2.6** (row 941 (iii): dead for beta >= 3/2; row 975 4(d)). At the coupling of this row, 2 beta = 2.022 is below the cap 3. So the criterion is not excluded at beta_1 slightly above 1011/1000, and I found no evaluation of it there on file (greps of Section 1 and `both neighbours`, `given both`, `arccosh`).
3. The consumer on file for it is the recalled Otto-Reznikoff form (constant above 2 beta) or Theorem BC-OVERLAP of the carbon2 row. Both lose a factor against the free field. Section 3 proves the sharp form.

So the attack is: (a) Section 3, a sharp consumer, Theorem BN: if eps := 4 beta^2 K / Gamma < 1 for the both-neighbours family, then the vacuum slice chain has the gap arccosh(eps^(-1/2)), with equality for the free field. (b) Section 4, floors and twins of the hypothesis. (c) Section 5, attack on the hypothesis (BN) at beta_1: a refutation test first (GUIDE), then what a proof needs.

This is a named extra input in the sense of the row. It is outside the classes that the row forbids: it is not a quenched layer certificate (no layer exists in temporal gauge; row 1983), not a static comparison of two slices with a product (row 1985 (a)), not a path sum (row 1985 (b)), and its dynamical input is not a finite list of conditional expectations (row 1990): the hypothesis is a Poincare inequality for every test function, and the proof uses exactly the regularity that row 1990 Section 5 names (the score of the one-step law is beta times a linear function of the next slice).

## 3. Theorem BN: the sharp both-neighbours criterion (PROVED by hand; unchecked)

Written 2026-12-01 (step 2). Credit: the chain without gauge projection, the exponential-family form of the one-step law and the gradient identity are (A1)-(A3) of row 941; the last step (gradient contraction gives the spectral bound) is the proof of Proposition W of row 941; the transfer operator is that of Sussman and Alpoge (with Claude and Codex). New here: the recursion over one-sided marginals with the pair (Gamma, K) in place of the pair (gamma_c, kbar_h) of the unknown one-step law, and the exact rate.

### 3.1 Setting

Lambda is a finite three-dimensional torus, E its set of links, M = (S^3)^E with S^3 the unit quaternions in R^4, sigma the product of the normalised surface measures, the product round metric, grad the product gradient. For w in M and z in (R^4)^E put <z, w> = sum_e <z_e, w_e> (inner product of R^4) and abs(z)^2 = sum_e abs(z_e)^2. S(w) = sum over the plaquettes p of Lambda of Re(w_p), with w_p the ordered product around p.

For theta in (R^4)^E let

    m_theta(dw) = Z_theta^(-1) exp( <theta, w> + beta S(w) ) sigma(dw).

Let gamma(theta) be the best constant in Var_(m_theta)(g) <= gamma^(-1) E_(m_theta) abs(grad g)^2 (g smooth on M), and k(theta) = sup over abs(z) = 1 of Var_(m_theta)(<z, w>). **The both-neighbours constants** of (beta, Lambda) are

    Gamma = inf { gamma(theta) : abs(theta_e) <= 2 beta for all e },    K = sup { k(theta) : abs(theta_e) <= 2 beta for all e },    eps = 4 beta^2 K / Gamma.

The chain: W_n(y_0, ..., y_n) = exp( beta sum_j S(y_j) + beta sum_(j<n) <y_j, y_(j+1)> ) on M^(n+1). T is the integral operator on L^2(sigma) with kernel exp( beta S(x)/2 + beta <x, y> + beta S(y)/2 ). It is self-adjoint, compact, positive (the kernel exp(beta <x, y>) is a convergent sum of Gram kernels) and positivity improving, so its top eigenvalue lambda_0 is simple with a continuous eigenfunction Omega > 0. P f = T(Omega f)/(lambda_0 Omega), nu = Omega^2 sigma, pi_x(dw) = the kernel of P at x, proportional to exp( beta <x, w> + beta S(w)/2 ) Omega(w) sigma(dw). CITED (row 941 (A1); row 700 Lemma T): on functions that are invariant under the gauge group of the slice, P is the normalised Wilson transfer operator on Lambda, and the stationary chain of P is the process of the slices of the Wilson law on Lambda times Z (time-open lattice in temporal gauge, then the limit of long time extent).

### 3.2 Statement

**Theorem BN.** Fix beta > 0 and Lambda, and assume eps < 1. Put s = (1 - eps)^(1/2) and omega = arccosh(eps^(-1/2)), so that e^(-2 omega) = (1 - s)/(1 + s). Then:

(a) for every x in M the one-step law pi_x has Poincare constant at least Gamma (1 + s)/2, and Var_(pi_x)(<z, w>) <= 2 K abs(z)^2/(1 + s) for every z;
(b) abs(grad P f)^2 <= e^(-2 omega) P( abs(grad f)^2 ) pointwise, for every smooth f on M;
(c) the spectrum of P on the mean-zero part of L^2(nu) lies in [0, e^(-omega)], and nu has Poincare constant at least Gamma s;
(d) for the stationary chain (X_t) and F, G in L^2(nu): abs(Cov(F(X_0), G(X_t))) <= norm(F)_2 norm(G)_2 e^(-omega t).

If Gamma and K are bounds for a family of tori, the constants in (a)-(d) hold for the family. So **eps(beta_1) < 1, uniformly in the spatial torus, gives (M-1r) in the infinite-volume form along the time axis** (the Gibbs state of Lambda times Z, every Lambda in the family; rate m = omega, C(F, G) = norm(F)_2 norm(G)_2 <= sup abs(F) sup abs(G)). It does not give the form on tori with a finite time period: there the temporal gauge leaves one layer of time-like links.

### 3.3 Proof

*One-sided marginals.* For h in M and n >= 0 let L_n^h be the law on M^(n+1) with density proportional to exp(beta <h, y_0>) W_n(y_0, ..., y_n), and M_n^h the law of y_0 under it. Let C_n = sup over h of the Poincare constant (the factor in front of the gradient) of M_n^h, and k_n = sup over h and abs(z) = 1 of Var_(M_n^h)(<z, y_0>).

Two conditional laws under L_n^h, n >= 1, read off the density:
(i) the law of y_0 given (y_1, ..., y_n) is m_theta with theta = beta (h + y_1), and abs(theta_e) <= 2 beta;
(ii) the law of (y_1, ..., y_n) given y_0 is L_(n-1)^(y_0), so the law of y_1 given y_0 is M_(n-1)^(y_0).

*Claim.* C_0 <= 1/Gamma, k_0 <= K, and if theta_n := beta^2 K C_(n-1) < 1 then C_n <= 1/(Gamma (1 - theta_n)) and k_n <= K/(1 - theta_n).

n = 0: M_0^h = m_(beta h) and abs(beta h_e) = beta <= 2 beta.

n >= 1: fix h. Let H_0 be the mean-zero part of L^2(M_n^h), A g := E[g(y_0) | y_1] and Pi := A^* A, a self-adjoint operator on H_0 with 0 <= Pi <= 1. The joint density of (y_0, y_1) is continuous and strictly positive, so A is Hilbert-Schmidt and Pi is compact. Take g smooth in H_0 and G(y_1) := (A g)(y_1) = integral of g d m_(beta(h + y_1)), a smooth function.

Step 1 (gradient of G). The family m_theta is an exponential family in theta, so the derivative of theta -> integral g d m_theta in a direction zeta is Cov_(m_theta)(g, <zeta, w>). For a unit tangent vector v at y_1 this gives dG(v) = beta Cov_(m_theta)(g, <v, w>), so by the Cauchy-Schwarz inequality and the definition of K

    abs(grad G(y_1))^2 <= beta^2 K Var(g(y_0) | y_1).                                   (3.1)

Step 2 (variance of G). By (ii) and the Poincare inequality of M_(n-1)^(y_0), then (3.1):

    <g, Pi g> = Var(G(y_1)) = E Var(G(y_1) | y_0) + Var( E[G(y_1) | y_0] )
              <= C_(n-1) E abs(grad G(y_1))^2 + norm(Pi g)^2
              <= theta_n ( norm(g)^2 - <g, Pi g> ) + norm(Pi g)^2,

because E[G(y_1) | y_0] = A^* A g and E Var(g(y_0) | y_1) = norm(g)^2 - norm(A g)^2. So <g, (1 - Pi)(Pi - theta_n) g> <= 0 for smooth g, hence for all g in H_0 (bounded operator, dense set). Let lambda be an eigenvalue of Pi. Then (1 - lambda)(lambda - theta_n) <= 0, so lambda <= theta_n or lambda = 1. If Pi g = g then norm(g - A g)^2 = norm(g)^2 - norm(A g)^2 = 0, so g(y_0) = G(y_1) almost surely for a law equivalent to sigma x sigma; then g is constant, so g = 0. Hence Pi <= theta_n and

    Var(G(y_1)) <= theta_n Var(g(y_0)).                                                 (3.2)

Step 3. Var(g) = E Var(g(y_0) | y_1) + Var(G(y_1)) <= Gamma^(-1) E abs(grad g)^2 + theta_n Var(g) by (i) and (3.2). For g = <z, y_0> minus its mean, the first term is at most K abs(z)^2. This proves the claim.

*Fixed point.* Put c := 2/(Gamma (1 + s)). Then beta^2 K c = eps/(2 (1 + s)) = (1 - s)/2 < 1 and 1/(Gamma (1 - (1 - s)/2)) = c. Since C_0 <= 1/Gamma <= c, induction with the claim gives, for all n and h,

    C_n <= 2/(Gamma (1 + s)),    k_n <= 2 K/(1 + s).                                    (3.3)

*Limit.* The density of M_n^x with respect to sigma is proportional to exp(beta <x, y> + beta S(y)/2) (T^n psi)(y), psi = exp(beta S/2). Since T is compact, self-adjoint, positive, with simple top eigenvalue and bounded kernel, T^n psi / lambda_0^n tends to <Omega, psi> Omega uniformly. So the densities of M_n^x tend uniformly to that of pi_x, and (3.3) passes to pi_x. This is (a).

*(b).* By (A3) of row 941 (the same exponential-family derivative), for a unit tangent v at x: d(P f)(v) = beta Cov_(pi_x)(f, <v, w>). By (a), abs(grad P f(x))^2 <= beta^2 (2 K/(1 + s)) (2/(Gamma (1 + s))) P(abs(grad f)^2)(x) = (eps/(1 + s)^2) P(abs(grad f)^2)(x), and eps/(1 + s)^2 = (1 - s)/(1 + s).

*(c).* P is compact and positive on L^2(nu). If P f = r f with r > 0 and f not constant, then f = P f / r is smooth; integrate (b) against nu: r^2 E_nu abs(grad f)^2 <= e^(-2 omega) E_nu abs(grad f)^2, and E_nu abs(grad f)^2 > 0. So r <= e^(-omega). (This is the argument of Proposition W of row 941.) For the Poincare constant: Var_nu(f) = sum over k >= 0 of E_nu Var_(pi_x)(P^k f) <= (2/(Gamma (1 + s))) sum_k e^(-2 omega k) E_nu abs(grad f)^2 = E_nu abs(grad f)^2/(Gamma s).

*(d)* follows from (c) and the spectral theorem. QED

### 3.4 Sharpness (PROVED): the free field

Take one real variable per slice, W_n = exp( -(a/2) sum y_j^2 + beta sum y_j y_(j+1) ) with a > 2 beta. The law of a slice given both neighbours is Gaussian with precision a, so Gamma = a, K = 1/a, eps = 4 beta^2/a^2. The stationary chain is the autoregressive chain with coefficient e^(-omega_0), 2 cosh(omega_0) = a/beta. The proof above applies word for word (flat fibre), and its conclusion is r_1 <= e^(-omega) with cosh(omega) = eps^(-1/2) = a/(2 beta): equality, omega = omega_0. The Poincare constant Gamma s = (a^2 - 4 beta^2)^(1/2) = 2 beta sinh(omega_0) is also exact (row 941, one Gaussian mode). So:

- the rate of Theorem BN is exact in every Gaussian mode (free photon, mode by mode: a = beta (k^2 + 2), omega the lattice dispersion);
- the condition eps < 1 cannot be weakened in terms of (Gamma, K) alone: at eps = 1 the Gaussian chain has no stationary law;
- the recalled Otto-Reznikoff form "Gamma > 2 beta" is the case K <= 1/Gamma, where eps <= 4 beta^2/Gamma^2.

### 3.5 Theorem BN': the one-constant form (PROVED by hand; unchecked; written in step 4)

For theta as in 3.1 let Lambda(theta) be the best constant in

    sup over abs(z) = 1 of Cov_(m_theta)(g, <z, w>)^2  <=  Lambda(theta) E_(m_theta) abs(grad g)^2     (g smooth on M),

and Lambda_BN = sup { Lambda(theta) : abs(theta_e) <= 2 beta for all e }. By duality Lambda(theta) = sup over abs(z) = 1 of <u_z, (-L_theta)^(-1) u_z>, with u_z the centred function <z, w> and L_theta the generator of the Dirichlet form of m_theta: it is the zero-frequency Langevin response (variance times integrated autocorrelation time) of the linear link functions. Always Lambda(theta) <= k(theta)/gamma(theta), and Lambda(theta) >= Var(<z, w>)^2 / E abs(grad <z, w>)^2 for every z.

**Theorem BN'.** If eps' := 4 beta^2 Lambda_BN < 1, then abs(grad P f)^2 <= e^(-2 omega') P(abs(grad f)^2) pointwise for every smooth f, with cosh(omega') = eps'^(-1/2). So (c) (spectrum) and (d) of Theorem BN hold with omega' in place of omega. Since eps' <= eps, this contains parts (b), (c, spectrum) and (d) of Theorem BN. It is exact for the free field (there Lambda = 1/a^2).

*Proof.* Put a = beta Lambda_BN^(1/2) < 1/2. For n >= 1 let Q_n(x, dy) := M_(n-1)^x(dy): the law of the slice y_1 given y_0 = x when n - 1 further slices follow with a free end (3.3). Let kappa_n be the best constant in abs(grad Q_n f)^2 <= kappa_n^2 Q_n(abs(grad f)^2). It is finite: on the finite torus every M_(n-1)^x has a smooth positive density, hence a Poincare inequality, and abs(grad Q_n f(x))^2 = beta^2 sup_v Cov_(M_(n-1)^x)(f, <v, w>)^2.

n = 1: Q_1(x, .) = m_(beta x), so kappa_1 <= a by the definition of Lambda_BN.

n >= 2: let (y_1, ..., y_n) have the law L_(n-1)^x (the chain above the pinned slice y_0 = x). By (ii) of 3.3 used twice, y_1 has the law Q_n(x, .) and y_2 given y_1 has the law Q_(n-1)(y_1, .), so y_2 has the law (Q_n Q_(n-1))(x, .). The law of y_1 given y_2 is m_(beta(x + y_2)) (read off the density). With G_2(x, y_2) := integral of f d m_(beta(x + y_2)):

    Q_n f(x) = integral of G_2(x, y_2) (Q_n Q_(n-1))(x, d y_2).

Differentiate in x. The first term, with the derivative on G_2, has norm at most a (Q_n abs(grad f)^2 (x))^(1/2), by the definition of Lambda_BN and Jensen's inequality. The second term is grad (Q_n Q_(n-1) phi)(x) for the frozen function phi(y_2) = G_2(x, y_2); its norm is at most kappa_n kappa_(n-1) (Q_n Q_(n-1) abs(grad phi)^2 (x))^(1/2), and abs(grad phi(y_2))^2 <= a^2 E[abs(grad f(y_1))^2 | y_0 = x, y_2]. So

    kappa_n <= a + a kappa_n kappa_(n-1),   that is   kappa_n <= a/(1 - a kappa_(n-1))   when a kappa_(n-1) < 1.

Let kappa_* = (1 - (1 - 4 a^2)^(1/2))/(2a), the smaller root of a kappa^2 - kappa + a = 0; then a kappa_* < 1/2, kappa_1 <= a <= kappa_*, and the map kappa -> a/(1 - a kappa) is increasing and fixes kappa_*. So kappa_n <= kappa_* for all n. As n grows, the density of M_(n-1)^x tends uniformly to that of pi_x (3.3), so grad Q_n f(x) tends to grad P f(x) and Q_n abs(grad f)^2 to P abs(grad f)^2. With 4 a^2 = eps' = 1/cosh^2(omega'): kappa_* = e^(-omega'). QED

**(BN')(beta), the named input in its weakest form:** 4 beta^2 Lambda_BN(beta) < 1, uniformly in the spatial torus. It follows from (BN)(beta) of Section 4. The floors of Section 4 hold for it unchanged, because Lambda(0) >= (1/4)^2/(3/4) = 1/12 for SU(2) and >= (1/2)^2/(1/2) = 1/2 for U(1).

Status: step 2 done (3.5 added in step 4).

## 4. The hypothesis (BN): floors, caps and twins (step 3)

**(BN)(beta), the named input.** There are Gamma > 0 and K with 4 beta^2 K < Gamma such that, for every spatial torus with even periods at least n_0 and every theta with abs(theta_e) <= 2 beta: gamma(theta) >= Gamma and k(theta) <= K. It is a statement about an explicit local three-dimensional law (Wilson at beta in a linear link field). By Theorem BN, (BN)(beta_1) for one rational beta_1 > 1011/1000 gives (M-1r) in the infinite-volume form along the time axis.

### 4.1 Floor for SU(2) (PROVED)

At theta = 0 the law m_0 is invariant under the gauge group of the slice. For a link e with ends v, v', a gauge transformation at v and one at v' act on w_e by left and right multiplication, that is by all of SO(4). So E[w_e] = 0 and E[w_e (x) w_e] commutes with SO(4); its trace is 1; so it is Id/4 (Elitzur's argument; (A5) of row 941). Hence k(0) >= 1/4. For g = <c, w_e> with abs(c) = 1: abs(grad g)^2 = 1 - <c, w_e>^2, so E abs(grad g)^2 = 3/4 and Var(g) = 1/4, so gamma(0) <= 3. Therefore

    eps >= 4 beta^2 (1/4)/3 = beta^2/3   on every torus,

and (BN)(beta) is false for beta >= 3^(1/2) = 1.732. (Row 941 (iii) has 3/2 for the cruder form Gamma > 2 beta.) At beta = 1011/1000 the floor is eps >= 0.3407. So (BN) is not excluded at the coupling of this row, and it has a factor 2.9 of room at most.

**Remark CAP (PROVED given the mean plaquette e_3 of m_0).** On a torus with periods at least 4 let s_1, ..., s_4 be the four staples of e (unit quaternions with Re(w_p) = <w_e, s_k>). They transform like w_e, they do not contain w_e, and their twelve links are distinct. For g = <c, w_e + a sum_k s_k>: Var(g) = (1 + 8 a e_3 + a^2 E abs(sum_k s_k)^2)/4 by the same symmetry, and E abs(grad g)^2 = 3/4 + 9 a^2 (each of the twelve staple links enters through an isometry of S^3). With a = e_3/3 and E abs(sum s_k)^2 >= 0:

    gamma(0) <= 3 - 4 e_3^2/(1 + 8 e_3^2/3).

So the cap 3 is never attained for beta > 0 (e_3 > 0 by convexity of the pressure). GUIDE value: e_3 = 0.2465 at beta = 1.02 (Section 5), cap 2.79, floor eps >= 0.373.

### 4.2 Twins (PROVED)

- **Compact U(1), fibre S^1, weight exp(beta cos).** The same argument gives E[w_e (x) w_e] = Id/2 and gamma(0) <= 1, so eps >= 2 beta^2. The U(1) form of (BN) is false for every beta >= 2^(-1/2) = 0.7071. So it is false in the whole Coulomb phase (beta above about 1.011), as it must be, and already below it. For a fibre S^(N-1): eps >= 4 beta^2/(N (N - 1)).
- **Free photon.** Section 3.4: eps tends to 1 as the momentum tends to 0, and the rate of Theorem BN tends to 0 exactly as the dispersion relation.
- **What (BN) reads (ARGUED).** Between beta = 0.708 and 1.732 the floors separate SU(2) from U(1) by the ratio (first Laplace eigenvalue)/(variance of a coordinate) of the fibre, 12 for S^3 against 2 for S^1. This is the fibre geometry (Proposition ANG of row 968 has the same reading). It is not the commutator. So Theorem BN with (BN) is not a gate instance of the crux card: it is a fixed-coupling statement, and it would hold in the same form for any lattice theory with S^3 fibres whose slice law has these constants. For five-dimensional SU(2) the hypothesis concerns the four-dimensional slice law; where that theory has no gap, (BN) must fail for it, and the floor does not say where.
- **Pinned slab (CA-FAIL).** Both neighbours flat is theta_e = 2 beta * 1. Then m_theta is the unitary-gauge form of the three-dimensional SU(2) lattice Higgs model with fixed length, gauge coupling beta and hopping 2 beta. Its links have the mean c * 1 with c > 0, and nothing is pinned: the slice between the two flat neighbours is integrated. The ordered O(4) layer of CA-FAIL does not occur as a block. What can occur is a large K near the crossover of that Higgs model. At beta = infinity that model is the three-dimensional O(4) model, K is infinite at its critical hopping, so (BN) fails for all large beta for this second reason too. At beta near 1 the size of K is a quantitative question. Section 5 tests it: this same-frame pair gives no gain at beta 1.02, and the worst pair found is two flat neighbours in frames that differ by a staggered centre gauge transformation.

Status: step 3 done.

## 5. Refutation test of (BN) and (BN') (step 4; GUIDE only, not a proof step)

Script `ym4d-ec/bn_guide.py` (criteria C0-C2 in its header, written before the first run; two revisions of the analysis after smoke tests are recorded there and in `ym4d-ec/bn_guide_smoke.out`). Results `ym4d-ec/bn_*.jsonl`, table `ym4d-ec/bn_results.tsv`. Run under the numeric lock, one thread per process, memory free 64 percent at the start, 05:58Z to 06:11Z (date -u at both ends). One-link control `ym4d-ec/vmf_gap_guide.py`.

**What is measured.** Heat-bath Monte Carlo of m_theta on 6^3 and 8^3 tori, 40000 sweeps after 1000, for three translation-invariant fields of strength c <= 2 beta: u (theta = c * 1 on all links), a (theta = c * 1 on two directions, 0 on the third), f (theta = c * (i, j, k) on the three directions, fully frustrated against the plaquette term). For every lattice momentum the 12 x 12 covariance matrix of the link coordinates is sampled. A mode z (a linear link function) is chosen on the first half of the run and measured on the second half. This gives unbiased estimates K_sel and R_sel of two quantities that are lower bounds for K and for 1/Gamma. When both come from one mode (true in all rows of pattern a at c = 2 beta), eps_test := 4 beta^2 K_sel R_sel estimates a lower bound for eps', and eps' <= eps.

**Control C0: passed.** At c = 0 (beta 1.02, 6^3): K_sel = 0.2485(24), R_sel = 0.3313(32); exact values 1/4 and 1/3.

**Results (the largest eps_test of each coupling; all rows are in the table).**

| beta | field | torus | mean link | K_sel | eps_test | reading |
|---|---|---|---|---|---|---|
| 1.02 | u, c = 2.04 | 6^3 | 0.509 | 0.248(2) | 0.349(5) | no gain over c = 0 |
| 1.02 | f, c = 2.04 | 6^3 | 0.394 | 0.296(4) | 0.470(8) | |
| 1.02 | a, c = 2.04 | 6^3 | 0.468 | 0.3228(13) | 0.578(5) | largest found |
| 1.02 | a, c = 2.04 | 8^3 | 0.468 | 0.3182(22) | 0.562(8) | no growth with the torus |
| 1.15 | a, c = 2.30 | 6^3 | 0.516 | 0.3484(20) | 0.856(10) | |
| 1.20 | a, c = 2.40 | 6^3 | 0.533 | 0.3669(21) | 1.034(12) | at the edge (2.8 standard errors above 1) |
| 1.30 | a, c = 2.60 | 6^3 | 0.566 | 0.4143(28) | 1.548(21) | C1 met |
| 1.30 | a, c = 2.60 | 8^3 | 0.566 | 0.4022(36) | 1.458(26) | C1 met on the largest torus |

Integrated autocorrelation times are about 1 sweep in all runs. One-link control: the Dirichlet gap of the one-link law exp(c x_1) on S^3 rises with c (3.000, 3.132, 3.517, 4.116 at c = 0, 1, 2, 3), so one link is worst at zero field.

**Verdicts (GUIDE).**
- beta = 1.02 (= 51/50 > 1011/1000): **(BN) and (BN') are NOT REFUTED** by these fields and test functions; the largest lower bound is eps' >= 0.578(5). This proves nothing about (BN).
- beta = 1.30: **(BN) and (BN') are REFUTED at GUIDE level** (C1): eps' >= 1.46(3) on 8^3.
- The lower bound crosses 1 near beta = 1.19. So Theorem BN can serve only in a short window above 1011/1000, of width at most about 0.18 in beta.

**The mechanism of the worst field found (ARGUED; it fits the numbers).** In pattern a the links of the third direction have zero field, and the links of the other two directions have the mean m * 1 (m = 0.468 at beta 1.02). In a plaquette that contains a link of the third direction, the two side links carry the means, so two parallel links of the third direction have the ferromagnetic O(4) coupling J = beta m^2, with four parallel neighbours each. The mean-field value K = (1/4)/(1 - J) gives 0.322 at beta 1.02 (measured 0.3228(13)) and 0.288 at c = 1.5 (measured 0.2845(22)). In words: when both time neighbours agree on two spatial directions and are antipodal on the third, the slice between them carries an O(4) ferromagnet on the links of the third direction (four neighbours each). Such a pair exists (PROVED, one line): take both neighbours flat, h = 1, and h' = h^g with the gauge transformation g_x = (-1)^(x_3), which is defined because the periods are even; then h'_e = -1 on the third direction and +1 on the others, so beta (h + h') is pattern a with c = 2 beta. So the worst field found is two flat neighbours whose temporal-gauge frames differ by a staggered centre gauge transformation. This is how the pinned-slab effect of CA-FAIL enters the temporal-gauge criterion: as a finite enhancement of K, which grows with beta. A neighbour pair of this kind is far from typical, so the supremum in (BN) is paid for a rare pattern.

Limits of the test: three field patterns, all translation invariant; linear test functions only (the true 1/Gamma can be larger); two torus sizes. A cleverer field can only raise the lower bound. An estimate with one more aligned staple per side link (alternating layers) gives eps' near 0.61 at beta 1.02 (ARGUED, not run).

Status: step 4 done.

## 6. Attack on the named input (BN') at beta_1 = 51/50 (step 5): what a proof needs, and where each attack stops

**Size of the task.** At beta = 51/50: 1/(4 beta^2) = 0.2403. Proved floor: Lambda_BN >= 1/12 = 0.0833. GUIDE lower bound: Lambda_BN >= 0.139 (pattern a). So a proof must bound the zero-frequency response of every linear link function, for every link field with abs(theta_e) <= 2.04, within a factor 1.7 of the largest value found. No finite computation does this: the family of fields and tori is infinite.

**Attack 1: pointwise curvature (Bakry-Emery, or Helffer-Sjostrand with a pointwise bound). Dead for beta > 1/3 (PROVED).** Take one link e, the four plaquettes at e equal to -1, theta_e = -2 beta w_e, and v supported on e. Then Ric(v, v) = 2 abs(v)^2, the field term gives Hess(-<theta_e, .>)(v, v) = <theta_e, w_e> abs(v)^2 = -2 beta abs(v)^2, and the plaquette term gives -4 beta abs(v)^2 (as in (A6) of row 941). The sum is (2 - 6 beta) abs(v)^2. So the curvature tensor of m_theta is negative at an explicit point for every beta > 1/3. In the other direction, Ric + Hess >= 2 - 2 beta - 16 beta everywhere (CITED: Lemma SPEC of row 1967, the one-plaquette Hessian has norm at most 4; each link is in four plaquettes), so the pointwise method gives (BN) only for beta < 1/10.

**Attack 2: a block criterion inside the slice (Theorem BC-OVERLAP of the carbon2 row with one-link blocks). Stops at the count of neighbours.** A link has 12 neighbours through spatial plaquettes, with mixed Hessian at most beta each. With the one-link Poincare constant p_1 (GUIDE: 3, worst at zero field) the criterion needs 12 beta/p_1 < 1 and returns a constant p_1 (1 - 12 beta/p_1), which must exceed 2 beta. This holds only for beta < 3/14. The loss is the usual one: the mixed Hessian is taken at its supremum (side links fully aligned).

**Attack 3: make the mean-field bound of Section 5 rigorous. Stops at a circle.** The measured K obeys K = (1/4)/(1 - beta m^2) with m the mean of the side links. A proof needs the fact that the side links are not aligned (m near 0.47, not 1) while they are integrated. That is a statement about the same law m_theta at the same coupling, for the links of another direction. I found no order in which the three directions can be treated one after the other: in every plaquette term the mode links and the side links are multiplied.

**Attack 4: use that the worst neighbour pair is rare (the first step only; PROVED).** In the proof of Theorem BN' the first term is an average over the second neighbour y_2 inside the norm. Let R_theta be the response matrix, <z, R_theta z> = <u_z, (-L_theta)^(-1) u_z>. For every smooth g, the vector c = Cov_(m_theta)(g, w) obeys <c, R_theta^(-1) c> <= E_(m_theta) abs(grad g)^2 (duality). With the Cauchy-Schwarz inequality for the average over y_2,

    abs( E_(y_2)[ grad_x G_2(x, y_2) ] )^2  <=  beta^2  norm( E_(y_2)[ R_(beta(x + y_2)) ] )_op  E[ abs(grad f(y_1))^2 | y_0 = x ].

So in this term the constant is the operator norm of the **averaged** response matrix, with one neighbour (x) worst and the other drawn from the chain. A rare bad patch of y_2 changes a few entries of the average by a small amount. The second term of the proof (the dependence of the law of y_2 on x) still takes the supremum of Lambda(theta), and I did not find a form of the recursion that averages there too. Expanding that term again gives products of response matrices at successive slices; their mean is not the product of the means. This is the open step of a typical-neighbour version of the theorem. It needs a matrix-valued (spatially local) form of the gradient contraction, which is the locality requirement that row 941 5.5 states for (FC).

**What is left.** (BN')(51/50) is neither proved nor refuted. No tool on file bounds Lambda_BN from above at beta near 1: the tools that give a Poincare constant for a three-dimensional gauge law (rows 836 to 1854, link-level and thin-block criteria; row 1600 Attack 7 puts their range for the three-dimensional law near beta 1/3) lose more than the factor 1.7 that is available.

Status: step 5 done.

## 7. Scope, kill tests and the forbidden classes (step 6)

**Which form of the target.** Theorem BN and BN' give the infinite-volume form along the time axis: for each spatial torus Lambda of the family, the Gibbs state of Lambda times Z (the limit of the tori as the time period grows, at fixed Lambda; CITED: the trace limit of row 1990 Section 1 and row 700 Lemma T), with one rate and with C(F, G) = norm(F)_2 norm(G)_2 for the whole family. They give nothing on a torus with a finite time period.

**Kill tests of row 1967 (with check 1983's corrections).**
- (k1) Flat exterior. No supremum over the spatial links of a layer is taken, because the chain has no layer. A supremum over both time neighbours of a slice is taken. Its worst case found is two flat neighbours in twisted frames (Section 5). There the O(4) order of CA-FAIL shows as K = 0.32 in place of 0.25 at beta 1.02, and it ends the criterion near beta 1.19 (GUIDE). So the test is passed at 51/50 only by a margin of 1.7 in eps', at GUIDE level.
- (k2) Not an inference (check 1983). For a weight with two phases the hypothesis must fail; the number of the Wilson weight that the proof uses is Lambda_BN(beta_1) itself.
- (k3) U(1). The U(1) form of the hypothesis is false for beta >= 0.7071 (Section 4.2, PROVED). The step that stops is the hypothesis, at theta = 0, by the geometry of the fibre.
- (k4) Five dimensions. The theorem has the same form; the hypothesis is then about the four-dimensional slice law. Not tested.
- (k5) Spin twins. The integrated variables of the criterion are the spatial links of the middle slice; K and Gamma are their constants.
- (k6) Griffiths regions. No gap of a quenched layer is claimed. The supremum over neighbours contains every rare local pattern; Section 6, Attack 4, is the first step of a form that does not.

**The classes that the row forbids.** Row 1983 (quenched layer certificate uniform over exteriors): there is no layer; the hypothesis is uniform over the two neighbour slices of an integrated slice, it is false for beta >= 3^(1/2) (PROVED) and for beta near 1.3 (GUIDE), and it is not refuted at 51/50. Row 1985 (a), (b): no comparison with a product law and no path sum occurs. Row 1990: the input is an inequality for every test function of an explicit law; the proof uses that the score of the slice law is beta times a linear function (the regularity of row 1990 Section 5), which the comparison kernels of row 1990 do not have. Row 1984: no layer two-point function occurs.

**Crux card.** This is a fixed-coupling statement. It is not on the calibrated trajectory and it is not a gate instance. Its U(1) twin fails by a proved line, but the line reads the fibre S^3 against S^1, not the commutator.

**Lean and computation.** The proofs of Sections 3, 4 and 6 are hand arguments with no computed step (the floors are the rationals beta^2/3, 2 beta^2 and 1/12). No Lean was written. The Monte Carlo runs are GUIDE and carry no proof weight.

## 8. Summary

| Statement | Label |
|---|---|
| The direct one-step attack on the vacuum chain (gradient contraction, averaged forms, both-neighbours ceiling at 3/2, block criterion, Gaussian domination) is on file in rows 941 to 975, 1600 and the carbon2 row | CITED (Section 1); my re-derivation is not claimed |
| Theorem BN: eps = 4 beta^2 K/Gamma < 1 for the both-neighbours family gives Poincare constants for every one-step law and for the vacuum slice law, the pointwise gradient contraction with factor e^(-2 omega), the spectral bound e^(-omega), cosh(omega) = eps^(-1/2) | PROVED by hand, unchecked |
| Theorem BN': the same contraction from the one constant Lambda_BN (zero-frequency response of linear link functions), eps' = 4 beta^2 Lambda_BN <= eps | PROVED by hand, unchecked |
| Both theorems are exact for the free field in every mode; the condition cannot be weakened in terms of these constants | PROVED |
| (BN) or (BN') at one rational beta_1 > 1011/1000, uniformly in the spatial torus, gives (M-1r) in the infinite-volume form along the time axis | PROVED implication (uses CITED identifications of row 941 (A1), row 700 Lemma T) |
| Floors: SU(2) eps' >= beta^2/3, so the hypothesis is false for beta >= 1.732; U(1) eps' >= 2 beta^2, false for beta >= 0.7071; cap gamma(0) <= 3 - 4 e_3^2/(1 + 8 e_3^2/3) | PROVED |
| The worst neighbour pair found is two flat slices whose frames differ by the gauge transformation (-1)^(x_3) | PROVED that the pair gives pattern a; "worst" is GUIDE |
| eps' >= 0.578(5) on 6^3 and 0.562(8) on 8^3 at beta 1.02; 0.856(10) at 1.15; 1.034(12) at 1.20; 1.46(3) on 8^3 at 1.30 | GUIDE (Monte Carlo, criteria fixed before the runs) |
| (BN'), (BN) at beta = 51/50 | **OPEN** (not refuted at GUIDE level; margin at most 1.7 in eps') |
| (BN'), (BN) at beta >= 1.3 | refuted at GUIDE level; so the theorem can serve only for beta_1 below about 1.19 |
| Pointwise curvature of m_theta is negative at an explicit point for beta > 1/3; link-block criterion needs beta < 3/14 | PROVED (first with (A6)-type computation; second given the one-link constant 3, GUIDE) |
| Averaged first term (Attack 4): the response matrix can be averaged over the integrated neighbour before the norm is taken | PROVED (one term of the recursion only) |
| A typical-neighbour (matrix-valued) form of Theorem BN' | OPEN, not built |
| (M-1r), (EC), (PUR-io), (W), (CUB-SEED) | OPEN, unchanged; no band endpoint moved |

**What the row gives.** (M-1r) is not proved. It is proved from one named input, (BN')(51/50): a bound, uniform over linear link fields of strength at most 2 beta, on the Langevin response of linear link functions of the three-dimensional Wilson law at the same coupling. The input contains no vacuum weight, no layer and no time direction. It is alive only in a short window above 1011/1000, and the proof of it would need a tool for the three-dimensional gauge law at beta near 1 that loses less than a factor 1.7; no such tool is on file.

**Next step, if the lead wants one (my recommendation).** Not a proof row on (BN') in supremum form: the margin is too thin for every tool on file. The useful row is the typical-neighbour form of Theorem BN' (Section 6, Attack 4): a matrix-valued gradient contraction in which the second neighbour is averaged in both terms. It would replace the constant 0.139 (worst pair) by a value near the floor 0.083, and it would not end at beta 1.19. The check row for this file should first redo the proofs of 3.3 and 3.5 and the claim that the pair (h, h^g) lies in the family.

## 9. Log of steps (all times from date -u)

- 05:16Z start; 05:45Z step 1 written (reading, rule 0a matches).
- 05:54Z step 2 written (Sections 2 and 3). 05:59Z step 3 written (Section 4).
- 05:58Z to 06:11Z GUIDE runs under the numeric lock (lock released after the last run).
- 06:12Z step 4 written (3.5 and Section 5). 06:15Z step 5 written (Section 6).
- 06:16Z step 6 written (Sections 7 to 9). Own re-read of the whole file after that: three wordings corrected (Section 2 fact 2, the estimator sentence of Section 5, the pinned-slab item of 4.2); no change to a statement or a proof.

RESULT: (M-1r) NOT PROVED; no band endpoint moved. PROVED by hand (author only, unchecked): Theorem BN and Theorem BN' - in temporal gauge the slices are a chain with bilinear coupling, and if the three-dimensional Wilson law at the same beta in every linear link field of strength at most 2 beta has eps = 4 beta^2 K/Gamma < 1 (Poincare constant Gamma, variance bound K for linear link functions), or only eps' = 4 beta^2 Lambda_BN < 1 (zero-frequency Langevin response of linear link functions), then the vacuum slice chain contracts gradients by e^(-2 omega), cosh(omega) = eps^(-1/2), and (M-1r) holds in the infinite-volume form along the time axis with rate omega; both are exact for the free field in every mode; floors eps' >= beta^2/3 for SU(2) (hypothesis false for beta >= 1.732) and 2 beta^2 for U(1) (false for beta >= 0.7071, so the U(1) twin stops at a proved line, by the fibre geometry and not by the commutator); pointwise curvature and link-block criteria cannot supply the hypothesis above beta 1/3. So (M-1r) is PROVED FROM ONE NAMED INPUT, (BN') at one rational beta_1 in a short window above 1011/1000 (for example 51/50): a statement about an explicit local three-dimensional law with no vacuum weight, no layer and no time direction. GUIDE (Monte Carlo, criteria fixed before the runs, no proof weight): at beta 1.02 the hypothesis is not refuted, eps' >= 0.578(5) on 6^3 and 0.562(8) on 8^3; it is refuted at beta 1.30, eps' >= 1.46(3), and the lower bound crosses 1 near beta 1.19; the worst neighbour pair found is two flat slices whose frames differ by the staggered centre gauge transformation (-1)^(x_3). OPEN: (BN') at 51/50 (a proof must lose less than a factor 1.7; no tool on file does); a typical-neighbour, matrix-valued form of Theorem BN' (first term proved, second not); (M-1r) on tori with a finite time period, (EC), (PUR-io), (W), (CUB-SEED) unchanged. My first plan (one-step gradient contraction) re-derived rows 941 to 975 and is not claimed.
