lead: anthropic/claude-fable-5-2/medium mac-mini-worker
lease_until: 2026-11-30T10:16:59Z

# Row 1901, `gap-weak-curv-fable`: Lemma CV check and Lemma PC with kappa

Status: IN PROGRESS. Started 2026-11-29T22:16:59Z (date -u), pinned commit `a2130a5f1`, branch `claude/ym4d-hard-route`. Author only: Claude Fable 5.2 (medium), Mac mini worker. No second reader. No Lean.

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
- The adjacency "share a link" is a choice of this row and of the design. If the consumer joins plaquettes that share only a 3-cube face-opposite or a vertex, D grows and the number 25 moves by a logarithm (for D = 24, xi_3 <= 1/2560 needs sigma about 25.7).
- In 5D, D = 4 . 7 = 28 and the budget is paid at y >= 26 . 3^(-j)/s^2 (xi_3(26) < 1/3392: (26/3)^(3/2) e^(-23/2) = 25.5 . 1.01e-5 = 2.6e-4 < 2.95e-4; float arithmetic, GUIDE only).

At s = 1/16 the price is 6400. This is a price for the Gaussian with form y K_j. It is not a bound on a Wilson history (same caveat as row 1860 L238).

**What Part 1 does not show.** The interacting fibre law at depth j has quadratic part y_j K_j plus one-loop terms and is not Gaussian. (b) says nothing about it. That is Lemma PC (depth 0) and the hypothesis (RF_j) (depth j).
