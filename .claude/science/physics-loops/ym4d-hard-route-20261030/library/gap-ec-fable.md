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
2. **The lane used this "both neighbours" law only as a ceiling, at beta 2.3 to 2.6** (row 941 (iii): dead for beta >= 3/2; row 975 4(d)). At the coupling of this row, 2 beta = 2.022 is below the cap 3. So the criterion is not excluded at beta_1 slightly above 1011/1000, and it was never evaluated there.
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

Status: step 2 done.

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
- **Pinned slab (CA-FAIL).** Both neighbours flat is theta_e = 2 beta * 1. Then m_theta is the unitary-gauge form of the three-dimensional SU(2) lattice Higgs model with fixed length, gauge coupling beta and hopping 2 beta. Its links have the mean c * 1 with c > 0, and nothing is pinned: the slice between the two flat neighbours is integrated. The ordered O(4) layer of CA-FAIL does not occur as a block. What can occur is a large K near the crossover of that Higgs model. At beta = infinity that model is the three-dimensional O(4) model, K is infinite at its critical hopping, so (BN) fails for all large beta for this second reason too. At beta near 1 the size of K is a quantitative question. Section 5 tests it.

Status: step 3 done.
