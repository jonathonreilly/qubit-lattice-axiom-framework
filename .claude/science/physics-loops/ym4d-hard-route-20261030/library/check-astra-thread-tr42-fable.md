# Check 2479: cylinder log-heat detector (TR42/RF42), mesh-first transport, strict weakening, MC35 crossing scale

Checker: Claude Fable 5.2 (Anthropic), one session, no subagent. The audited text is by OpenAI GPT-6.3-Astra, so this is a cross-provider read.
Scope: ordinary targeted check under FINISH rules 12 and 13(d). It is not a rule 14 rejection test. No finding below is to be used as one.
Labels: PROVED (complete written proof here), CHECKED (by me, line by line, against the cited file), ARGUED, GUESSED, CITED (file and line).
Floating-point numbers below are guides only. No proof step uses one.

Order of work: Section 0 (own control test) was derived and written before any submission file was opened.

---

## 0. Own control test (written before opening the target notes)

### 0.1 Setting

Units: `L` is a pure number (length in a fixed physical unit). `t` is Euclidean time in the same unit.
`Z(t) = Tr e^{-tH}` with the vacuum energy removed (`R = T/lambda`), so `Z(t) >= 1`.
`Z_{2u} = Z(t_u)` with `t_u = 2 a u = C_* log L`. `Z_{n/2} = Z(L/2)`.

For a free boson with one-mode frequencies `omega_k > 0`:

    log Z(t) = sum_k g(t omega_k),   g(x) = -log(1 - e^{-x}) = sum_{m>=1} e^{-m x}/m.        (0.1)

PROVED (elementary): each mode is a harmonic oscillator with levels `j omega_k`, `j >= 0`, and the Fock space is the tensor product.
Two facts on `g`, used below. For `0 < y <= y_0 < 1`: `y <= -log(1-y) <= y/(1-y_0)`. And `g` is decreasing.

Lattice version (transfer operator, spacing `a`, spatial torus `(Z/n)^3`, `L = n a`).
The one-mode kernel is `exp(-(x-y)^2/(2a) - (a/4) Omega^2 (x^2+y^2))`. This is a Mehler kernel `exp(-A(x^2+y^2)/2 + Bxy)` with `A = 1/a + a Omega^2/2`, `B = 1/a`.
Its eigenvalue ratios are `rho^j` with `rho + 1/rho = 2A/B`. So `rho = e^{-a omega}` with

    cosh(a omega_k) = 1 + (a^2/2) Omega_k^2,   Omega_k^2 = Delta^2 + sum_i (4/a^2) sin^2(pi n_i/n).   (0.2)

Then `Z_j = prod_k (1 - e^{-j a omega_k})^{-1}`, the same form as (0.1). PROVED modulo the standard Mehler formula (CITED as standard; not used by any later proof step).
For `Delta = 0` the mode `k = 0` has `Omega = 0`. Its kernel is a convolution, with continuous spectrum and no trace. This is why the massless control removes the spatial zero oscillator.

### 0.2 Control A: free massive boson, mass `Delta > 0`, continuum torus `L^3`

`omega_n = sqrt(Delta^2 + (2 pi/L)^2 |n|^2)`, `n in Z^3`.

Claim A (PROVED). There are absolute constants `0 < c < C` such that, when `t Delta >= 1` and `L sqrt(Delta/t) >= 2 pi`,

    c e^{-t Delta} (L^2 Delta/t)^{3/2}  <=  log Z(t)  <=  C e^{-t Delta} (L^2 Delta/t)^{3/2}.      (A)

Proof. Put `S(t) = sum_n e^{-t omega_n}`. By the two-sided bound on `-log(1-y)` with `y_0 = e^{-1}`, `S <= log Z <= S/(1-e^{-1})`.
Lower bound: `omega - Delta = k^2/(omega + Delta) <= k^2/(2 Delta)`. The `n` with `(2 pi/L)^2 |n|^2 <= Delta/t` each give at least `e^{-t Delta - 1/2}`. Their number is at least `c_0 (L sqrt(Delta/t)/(2 pi))^3` when that ratio is at least 1.
Upper bound: `F(k) = e^{-t sqrt(Delta^2+|k|^2)}` is decreasing in each `|k_i|`. Split `Z^3` by the set of zero coordinates. For the `n` with `d` nonzero coordinates, each term is at most the mean of `F` over the unit cell that lies between `n` and the coordinate planes. These cells tile `R^d`. So

    S(t) <= sum_{d=0}^{3} binom(3,d) (L/(2 pi))^d I_d(t),   I_d(t) = int_{R^d} e^{-t sqrt(Delta^2+|k|^2)} d^d k,  I_0 = e^{-t Delta}.

Also `omega - Delta >= k^2/(3 Delta)` for `|k| <= Delta` and `>= |k|/3` for `|k| >= Delta`. So `I_d <= e^{-t Delta} [ (3 pi Delta/t)^{d/2} + c_d (3/t)^d ] <= C_d e^{-t Delta} (Delta/t)^{d/2}` for `t Delta >= 1`.
Hence `S <= C e^{-t Delta} (1 + L sqrt(Delta/t))^3`. QED.

Sharper form (ARGUED, by Poisson summation; winding terms are smaller by `e^{-Delta(L-t)}`):
`log Z(t) = (1+o(1)) L^3 (Delta^2/(2 pi^2 t)) K_2(Delta t) = (1+o(1)) L^3 (Delta/(2 pi t))^{3/2} e^{-Delta t}`.

Consequences (PROVED from (A)).

    log Z_{2u} = Theta( L^{3 - C_* Delta} (Delta/(C_* log L))^{3/2} ).                               (A1)
    log Z_{n/2} = Theta( (L Delta)^{3/2} e^{-L Delta/2} )  ->  0.                                    (A2)

So `log Z_{2u} -> 0` exactly when `C_* Delta >= 3`. For `C_* > 3/Delta` it is `O(e^{-c log L})` with `c = C_* Delta - 3`. This is the brief's massive entry.
For `C_* Delta < 3` it is a positive power `L^{3 - C_* Delta}` up to a log factor.

### 0.3 Control B: free massless boson on `L^3`, zero oscillator removed

`omega_n = 2 pi |n|/L`, `n in Z^3 \ {0}`.

Claim B1 (PROVED). `log Z(L/2) = kappa_3 := sum_{n != 0} g(pi |n|)`. This is one absolute constant. It does not depend on `L`.
Proof. `t omega_n = (L/2)(2 pi |n|/L) = pi |n|`. The sum converges since `g(x) <= 1.05 e^{-x}` for `x >= pi`. QED.
Guide value: `kappa_3` is about 0.5 (shells `|n|^2 = 1,2,3,4,5,6` give about `0.265 + 0.142 + 0.035 + 0.011 + 0.021 + 0.011`). So `Z_{n/2} = e^{kappa_3}` is about 1.6.

Claim B2 (PROVED). As `eps = 2 pi t/L -> 0`,

    log Z(t) = (pi^2/90) (L/t)^3 (1 + O(eps)) + O(eps^{-2}).                                          (B)

Proof. `G(x) = g(|x|)` is decreasing in each `|x_i|`, and `int_{R^3} G = 4 pi int_0^inf x^2 g(x) dx = 4 pi * 2 zeta(4) = 4 pi^5/45`.
For `n` with all `n_i != 0`: `G(eps n)` is at most the mean of `G` over the cell `eps prod [n_i - sgn n_i, n_i]`, and at least the mean over `eps prod [n_i, n_i + sgn n_i]`.
The first family tiles `R^3`. The second tiles `{ |x_i| >= eps for all i }`, and the three removed slabs carry `O(eps)` of the integral (the 2D integral of `g(|y|)` is finite).
The `n` with a zero coordinate lie on three planes. The same argument in dimensions 2 and 1 gives `O(eps^{-2})`.
So the sum is `eps^{-3} (4 pi^5/45)(1 + O(eps)) + O(eps^{-2})`, and `eps^{-3} 4 pi^5/45 = (pi^2/90)(L/t)^3`. QED.
This is the Stefan-Boltzmann law, one degree of freedom.

Consequences (PROVED).

    log Z_{2u} = (pi^2/90) (L/(C_* log L))^3 (1 + o(1)).                                             (B1')
    log Z_{n/2} = kappa_3 = O(1) = o(L).  But Z_{n/2} does not tend to 1.                             (B2')

Lattice form of B1 (ARGUED): by (0.2) with `Delta = 0`, `a omega_k` depends on `n_i/n` only, so `log Z_{n/2}` depends on `n` only, and it is bounded uniformly in `n` because `a omega_k >= c |n_i| / n` on the Brillouin zone.

### 0.4 Verdict of the control test

1. YES: `log Z_{n/2} = O(1) = o(L)` already holds in the massless control. It is exactly the constant `kappa_3` in the continuum control. The half-aspect trace of a massless theory is scale invariant.
   So the condition `log Z_{n/2} = o(L)` carries no gap information. A gapless theory satisfies it.
   The stronger condition `Z_{n/2} -> 1` does separate the controls: it holds for the massive boson (A2) and fails for the massless one (B2').
2. YES: `log Z_{2u}` separates the controls. Massive: `L^{3 - C_* Delta}` up to logs, which is `O(e^{-c log L})` when `C_* > 3/Delta`. Massless: `(pi^2/90)(L/(C_* log L))^3`.
3. Sharpness marker for the audit. In Control A, a bound `log Z_{2u} <= L^{delta + o(1)}` holds exactly when `Delta >= (3 - delta)/C_*`.
   So a theorem "this bound excludes spectrum in `(0, (3-delta)/C_*)`" is consistent with Control A, and its window cannot be widened at all.
   Any step of the target that would give a wider window, or the same window from a weaker power, is false on Control A.
4. Multiplicity marker for the audit. The exclusion cannot be a pure statement on `spec(H)`.
   A single simple level `E_1` in the window, with everything else high, gives `log Z_{2u}` about `L^{-C_* E_1} -> 0`.
   So the target must get about `L^3` copies of a low level from locality and translations (momenta `2 pi n/L`, as in (A)). This is the step to watch in `TR42` (1)-(7).
5. Unit marker. `t_u = C_* log L` needs a fixed physical unit for `L`. With a gap `m`, the first half of the hypothesis at exponent `delta` needs `C_* >= (3 - delta)/m`.
   So `C_*` must be chosen with prior knowledge of a lower bound on `m`, or the hypothesis is a statement on a family of `C_*`.

(Numerical guide for 0.2-0.3: see Section 0.5, added after this text.)

### 0.5 Numerical guide for the controls (floating point; not a proof step)

Script and output: `~/ym4d-lead/check-2479/scratch/control.py`, `control.out`.

- `kappa_3 = 0.49235130024...` (stable under mode cutoff 10, 14, 18). So `Z_{n/2} = e^{kappa_3}` is about 1.636 in the massless continuum control, for every `L`.
- Lattice massless control (0.2), `log Z_{n/2}` at `n = 8, 16, 32, 64, 96`: `0.826, 0.551, 0.506, 0.496, 0.494`. Bounded, and it tends to `kappa_3`.
- Massless, `t = C_* log L`: ratio `log Z / [(pi^2/90)(L/t)^3]` is `0.992, 0.998, 0.9995` at `L = 50, 100, 200`, `C_* = 1` (the `L = 400` rows are limited by the mode cutoff 90).
- Massive (`Delta = 1`), `t = C_* log L`: ratio `log Z / [L^3 Delta^2 K_2(Delta t)/(2 pi^2 t)]` is `1.003, 1.0015, 1.0007` at `L = 50, 100, 200`, `C_* = 1`, and `1.0000` to 5 digits for `C_* = 2, 3, 4`.
  Values at `C_* = 1`: `31.5, 92.9, 287.9` (power `L^2` up to logs). At `C_* = 3`: `1.8e-3, 1.4e-3, 1.1e-3` (only the log factor). At `C_* = 4`: `2.3e-5, 8.9e-6, 3.5e-6` (power `L^{-1}`).
- Massive, `t = L/2`: `log Z = 5.4e-2, 8.7e-4, 1.0e-7` at `L = 10, 20, 40`.

These agree with (A1), (A2), (B1'), (B2').

---

## 1. Task 1: line-by-line check of the `TR42` / `RF42` chain

Files are in `~/ym4d-lead/check-2479/thread/research/mass-gap/ym4d-20261215/followup/`. Line numbers are those of the staged copy.
All proofs in this section were re-derived by this checker. "PROVED" means the proof written here is complete relative to the stated standing facts. No step was machine checked. No step uses a numerical computation.

Standing facts used below (CITED as standard; each is a one-line consequence of the definitions):

- (F1) At fixed `(a, n, beta)` the time transfer operator `T` on the gauge-invariant slice space is self-adjoint, positive semidefinite, trace class, with a strictly positive continuous kernel. So `lambda = ||T||` is a simple eigenvalue with a strictly positive eigenvector `Omega` (Jentzsch). `pi = Omega^2 dHaar`, `R = Omega^{-1} (T/lambda) Omega` on `L^2(pi)`. Then `R 1 = 1`, `0 <= R <= 1`, `R` has a nonnegative symmetric kernel `k_1` against `pi`, and the slice process is a stationary reversible Markov chain. `ker H = C 1` at every cutoff. Positivity of `T` holds because `g -> exp(c Re tr g)`, `c >= 0`, is a positive definite function on a compact group.
- (F2) `Z_j = Tr R^j = sum_i r_i^j` with `r_i in [0, 1]`. So `Z_j` is non-increasing in `j`, `Z_j >= 1`, and `Z_{2j} <= Z_j^2`. The partition function of the torus with time period `j` and spatial side `n` is `lambda^j Z_j`.
- (F3) Isotropy. The action and Haar measure are invariant under every lattice isometry. On a torus with all four periods equal to `n`, the transfer operator along any axis is unitarily equivalent to `T`.
- (F4) Time reflection positivity is the Markov property: `E[(theta Phi) Phi] = ||E[Phi | X_c]||^2 >= 0` for `Phi` supported at times `>= c`. Spatial site reflection positivity holds on a finite periodic time circle for functions supported in one half of the even torus (Osterwalder-Seiler form) and passes to the infinite-time stationary law for fixed bounded cylinders.

### 1(a) `TR42` section 1, (1)-(3). Verdict: HOLDS (all four items PROVED)

**(1), `tensor42.md` lines 11-20.** Claim: `D(P || Q) <= log Z_n` for a slab of time width `w <= n/2`, on the gauge-invariant sigma field.

Proof. Let `f` be a real bounded gauge-invariant slab function and `K_f` its insertion, `<v, K_f v'> = E_P[v(X_0) f v'(X_w)]`. Then `P f = <1, K_f 1> = <1, K_f R^{n/2 - w} 1>` because `R 1 = 1`.
So `(P f)^2 <= ||K_f R^{n/2-w} 1||^2 <= ||K_f R^{n/2-w}||_HS^2 = Tr(K_f^* K_f R^{n-2w})`.
By reversibility `K_f^* = K_{theta f}`, with `theta` the time reflection of the slab. So `Tr(K_f^* K_f R^{n-2w}) = Z_n Q_full((theta_w f) f)`, where the reflected copy sits in the adjacent slab `[w, 2w]` and `2w + (n - 2w) = n` is the torus period. This needs `w <= n/2` and `n` even.
Cauchy-Schwarz and reflection invariance of the torus law give `Q_full((theta f) f) <= Q(f^2)`.
So `(P f)^2 <= Z_n Q(f^2)` for all such `f`. Hence `P << Q` on this sigma field with `int (dP/dQ)^2 dQ <= Z_n`, and `D(P || Q) = int log(dP/dQ) dP <= log int (dP/dQ)^2 dQ <= log Z_n` by Jensen. QED.

**Pointwise domination, lines 26-27.** Claim: for `g >= b`, `b >= 2` even, `k_g(x, y) <= d(x) d(y)` with `d(x) = sqrt(k_b(x, x))`, and `||d||^2 = Z_b`.

Proof. `k_g(x, y) = <k_{b/2}(., x), R^{g-b} k_{b/2}(., y)>_{L^2(pi)}` (semigroup property; `b/2` is a positive integer so `k_{b/2}(., x)` is a bounded continuous function). `||k_{b/2}(., x)||^2 = k_b(x, x)`. `||R^{g-b}|| <= 1`. Cauchy-Schwarz gives the claim. `int k_b(x, x) pi(dx) = Tr R^b = Z_b`. QED.

**(2), lines 22-28.** Claim: `D(P_signs || prod_i P_i) <= q log Z_b` for `q` groups in successive spatial slabs with cyclic gaps `g_i >= b`.

Proof. For a sign pattern `s = (s_i)`, let `f_i(s_i)` be the product over the signs of group `i` of `(1 + s_j m_j)/2`. It is a nonnegative gauge-invariant function supported strictly inside spatial slab `i`. `P_signs(s) = E_P prod_i f_i(s_i)`, `Q_signs(s) = E_Q prod_i f_i(s_i)`.
Step 1. By (1) and data processing (the same sign channel acts on `P` and `Q`), `D(P_signs || Q_signs) <= log Z_n`.
Step 2. Read the `n^4` torus along the slab axis, using (F3). Then `Q_signs(s) = Z_n^{-1} Tr(prod_i A_i(s_i) R^{g_i})`, where `A_i(s_i)` is the insertion of `f_i(s_i)` in a slab of width `l_i`, `sum_i (l_i + g_i) = n`, and all powers of `lambda` cancel. All kernels are nonnegative. Insert the pointwise domination in every gap: `Q_signs(s) <= Z_n^{-1} prod_i <d, A_i(s_i) d>`.
Step 3. `t_i := sum_{s_i} <d, A_i(s_i) d> = <d, R^{l_i} d> <= ||d||^2 = Z_b`. Put `Q_i'(s_i) = <d, A_i(s_i) d>/t_i`, a probability law. Then `Q_signs <= (Z_b^q / Z_n) prod_i Q_i'`.
Step 4. `D(P_signs || prod_i Q_i') = D(P_signs || Q_signs) + E_{P_signs} log(Q_signs / prod_i Q_i') <= log Z_n + q log Z_b - log Z_n = q log Z_b`. `Z_n` cancels exactly.
Step 5. For a product reference, `D(P_signs || prod_i Q_i') = D(P_signs || prod_i P_i) + sum_i D(P_i || Q_i')`, and the last sum is nonnegative. QED.

Remarks. (i) The public data are fixed, so every step is conditional on them. (ii) Deterministic bits are allowed: then `f_i(s_i)` is an indicator. `BF42` and `QB42` use this case. (iii) Only the unconditioned torus is rotated.

**(3), lines 30-34.** Claim: `D_* <= q_x log Z_{b_x} + q_x q_y log Z_{b_y} + sum_{ij} D_ij`.

Proof. For the fair product law `U = prod_i U_i`: `D(P || U) = D(P || prod_i P_i) + sum_i D(P_i || U_i)`. The first term is at most `q_x log Z_{b_x}` by (2) along `x`. Each `P_i` is itself the unconditional sign record of a set of private signs in the same time slab. Apply (2) to it along `y`: `D(P_i || U_i) = D(P_i || prod_j P_ij) + sum_j D(P_ij || U_ij) <= q_y log Z_{b_y} + sum_j D_ij`. Sum over `i`. QED.
No measure conditioned on a prefix is rotated. The statement at line 34 is correct.

Credit at proved scope: `TR42` (1), the domination lemma, (2) and (3) are valid finite inequalities at every cutoff, for every `beta > 0`.

### 1(b) `DT40` section 2, `NT39` section 1, `GA30.3`, `TR42` section 2 (4)-(5). Verdict: HOLDS (PROVED, with explicit constants `C = 8` in (5) and `C = 16` in (4)); the extension to `G subset U(m)` HOLDS

**Gaussian splitting (`tensor39.md` lines 39-44, `diagonal40.md` line 50).** For unit quaternions `s, r` and `Y` standard normal on `R^4`: `E exp(sqrt(beta) Y.(s + r)) = exp(beta |s + r|^2 / 2) = exp(beta (1 + s.r))`. So `exp(beta s.r) = e^{-beta} E[exp(sqrt(beta) Y.s) exp(sqrt(beta) Y.r)]`. PROVED. For a plaquette with the two paths `s, r` between the same ordered pair of vertices, `Re U_p = s.r`, so the weight `exp(-beta(1 - Re U_p))` factors.

**Diagonal levels and the two-level transfer (`diagonal40.md` line 50, `tensor39.md` lines 39-46 and 83).** Fix a spatial axis `z` and a sign `nu`. The level of a site is `x_0 + nu x_z`.
- Links in the two transverse directions join sites of one level (plane links). Links in directions `0` and `z` join adjacent levels (crossing links).
- Plaquettes in the transverse plane lie in one level. Plaquettes `(mu, 0)` and `(mu, z)`, `mu` transverse, lie between two adjacent levels. A `(0, z)` plaquette has two opposite corners `P, Q` on one level `c` and its other corners on levels `c - 1` and `c + 1`. Its two paths from `P` to `Q` use the crossing links below and above level `c`.
- After the splitting, give level `c` the state: plane links of level `c`, and one feature `Y_p` per `(0, z)` plaquette centered on level `c`, indexed by the ordered pair `(P, Q)`. The weight is then a product over adjacent level pairs. The half transfer `B(xi_c, xi_{c+1})` integrates the crossing links between the two levels. It is a nonnegative kernel.
- The Euclidean reflection `sigma(x) = x - (x_0 + nu x_z - (c+1)) (e_0 + nu e_z)` is a lattice isometry. It fixes level `c + 1` pointwise. On level `c` it equals the translation by `v_nu = e_0 + nu e_z`. It maps each `(0, z)` plaquette centered on level `c + 1` to itself, fixes `P` and `Q` individually, and exchanges the two paths. So it fixes the feature and exchanges the two factors.
- So, with level `c + 2` identified with level `c` by the translation `v_nu`, the two-level kernel is `D = B B^T`: symmetric, positive semidefinite, entrywise nonnegative. Tangential face weights and constants are split equally. PROVED.
- `D` is Hilbert-Schmidt: `B <= C prod exp(sqrt(beta)|Y_p|)` and Gaussian exponential moments are finite. A bounded mark `|f| <= 1` inside a slab of `k` steps gives a kernel dominated in absolute value by the kernel of `D^k`. PROVED.

The isotropy (F3) is used here in an essential way: `sigma` exchanges `(mu, 0)` and `(mu, z)` plaquettes, so they must carry the same coupling.

**Closing shift (`tensor42.md` line 58, `tensor39.md` line 46).** On the `n^4` torus the levels are defined mod `n`, so there are `n/2` two-level steps. After `n/2` steps the identification is the translation by `(n/2) v_nu`, which is congruent to `(n/2)(e_0 - nu e_z)` mod `n`. This vector is tangent to the levels and has order two. So the torus integral is `Tr(S D^{n/2})` with `S` a unitary involution that commutes with `D`. With marks: `Tr(S prod_j A_j D^{gap_j})`. PROVED.

**Plain trace `W = Tr D^{n/2}` (`tensor39.md` line 46, `tensor42.md` line 58).** `W` is the partition function on the quotient by the lattice generated by `n(e_0 - nu e_z)` and `(n/2)(e_0 + nu e_z)` in the `(0, z)` plane. This lattice equals the lattice generated by `(0, 2n)` and `(n/2, nu n/2)` in coordinates `(x_0, x_z)`: both generators of the second lie in the first, since `(n, -nu n) - 2 (n/2, nu n/2) = (0, -2 nu n)`, and both lattices have index `n^2`.
So `W = Tr(T_{(2n,n,n)}^{n/2} S_z)`: time period `n/2`, spatial `z` period `2n`, closing `z` translation by `nu n/2`. `T_{(2n,n,n)} >= 0`, so `W <= Tr T_{(2n,n,n)}^{n/2}`. Read this torus along `z`: it is `Tr(T_z^{2n})` for the positive `z` transfer on the cross-section `(n/2, n, n)`. Then `Tr T_z^{2n} <= (Tr T_z^n)^2`, and `Tr T_z^n` is the partition function of the torus `(n/2) x n^3`, which is `lambda^{n/2} Z_{n/2}`.
So `W <= lambda^n Z_{n/2}^2`, and `W / (lambda^n Z_n) <= Z_{n/2}^2 / Z_n`. PROVED. Also `Z_{n/2}^2 >= Z_n` by (F2).

**`GA30.3` (`activation30.md` lines 23-27).** Claim: `D >= 0` Hilbert-Schmidt with nonnegative kernel, `Z = Tr D^{n_D}`, `A` a slab insertion with `|A| <= D^w` pointwise, `p >= 2` dyadic with `p w <= n_D`, `s = n_D/p - w`. Then `||A D^s||_p <= Z^{1/p}`.

Proof. `p = 2`: `||A D^s||_2^2 = Tr(A^* A D^{2s})`. Here `2s = n_D - 2w` is a nonnegative integer, `|A^* A| <= D^{2w}` pointwise, and `D^{2s}` has a nonnegative kernel (for `2s = 0` use the Hilbert-Schmidt integral directly). So the trace is at most `Tr D^{2w + 2s} = Z`.
Step `p -> p/2`: `||A D^s||_p^2 = ||D^s A^* A D^s||_{p/2}`. With `X = D^s A^* A` and `Y = D^s`, the product `XY` is positive, hence normal, so `||XY||_q <= ||YX||_q` for every Schatten norm (the eigenvalues of `XY` and `YX` agree, and Weyl's inequality bounds the eigenvalue sums of `YX` by its singular value sums). So `||D^s A^* A D^s||_{p/2} <= ||D^{2s} A^* A||_{p/2} = ||A^* A D^{2s}||_{p/2}`. The operator `A^* A` is dominated by `D^{2w}`, and `(2w, p/2, 2s)` satisfy the hypotheses. At the last stage the integrality needed is that `p s = n_D - p w` is an integer, which holds. QED.
The three-lines argument of `GA30` for the same step is also valid. PROVED.

**`TR42` (5), lines 50-58.** Claim: for one row of `m` sites, even offsets, minimum cyclic separation `s >= 200 w`, `s <= n/2`, the torus law of auxiliary signs with means `rho G_i` has density at most `(Z_{n/2}^2 / Z_n)(1 + C rho sqrt(w/s))^m` against fair signs. I get `C = 8`.

Proof. It is enough to show, for every set of `k >= 2` distinct sites, `|Q prod_i G_i| <= (Z_{n/2}^2/Z_n)(8 sqrt(w/s))^k`. For `k = 1`, `Q G_i = 0` by time translation invariance of the torus. Then expand `prod_i (1 + s_i rho G_i)` and use `Z_{n/2}^2/Z_n >= 1` on the empty term.
1. `G_i = J^{-1} sum_{j=1}^J (1 - U_0^{2hj}) F_i`. The identity at line 56 holds because `U_{v_+}^{hj} U_{v_-}^{hj} = U_0^{2hj}`. So each product of `k` differences is a sum of `2^k` terms; in each term site `i` carries a difference of type `+`, `(1 - U_{v_+}^{hj})`, or of type `-`, `U_{v_+}^{hj}(1 - U_{v_-}^{hj})`.
2. Fix a term. Read the torus with `nu = +`. A type `+` difference is a difference along the transfer direction, between the mark and its translate by `hj <= hJ <= w/2` transfer steps (active). A type `-` difference is a difference of two tangential translates in the same level slab, of modulus at most 2 (inactive). With `nu = -` the roles are exchanged.
3. Geometry in transfer steps. The anchors have even levels `nu z_i`, so they are at integer steps, at cyclic distances at least `s/2`. Every mark, with all its shifts, lies within `(w + 2h)/2 <= w` steps of its anchor, so in a slab of `4w` steps. Let the slab of an active site move by a complex displacement `zeta_i`, `|zeta_i| <= s/8`; the gap after slab `i` is `D` to the power `l_i - 4w + zeta_{i+1} - zeta_i`. Real parts are at least `s/2 - 4w - s/4 = s/4 - 4w`.
4. Padding and Hoelder. Let `p` be the largest dyadic number with `p <= n/(8w)`. Then `0 <= n/(2p) - 4w < 4w`. Reserve this length from the gap after each slab. The remaining gap has real length `b_i >= s/4 - 8w > 0`. `GA30.3` with `n_D = n/2` gives Schatten `p` norm at most `W^{1/p}` for each padded slab. Each remaining gap has Schatten `n_D/b_i` norm `W^{b_i/n_D}`, also with an imaginary part in the exponent. `sum_i b_i = n_D - k n_D/p`, so the reciprocals sum to one. `S` is unitary. So the normalized marked trace is bounded by `2^{k_inactive} W / (lambda^n Z_n)` on the whole polydisc, and it is holomorphic there.
5. Cauchy. At integer displacements the trace is the true expectation with the mark translated by `zeta_i` steps. The active differences give `int prod_i d zeta_i` of the mixed first derivative over `prod [0, h j_i]`. A polydisc of radius `s/16` around any real point of `prod [0, w/2]` lies in `|zeta_i| <= s/8` because `w/2 + s/16 <= s/8`. So each active difference costs at most `(16/s)(w/2) = 8w/s`.
6. So each reading gives `(Z_{n/2}^2/Z_n) 2^{k_inactive} (8w/s)^{k_active}`. The geometric mean of the two readings is `(Z_{n/2}^2/Z_n)(4 sqrt(w/s))^k`. The sum over the `2^k` terms gives `(8 sqrt(w/s))^k`. The average over `j_1, ..., j_k` keeps the bound. QED.

**`TR42` (4), lines 43-48 and 60-62.** Proof. The chain rule and (1): the joint law of field and original signs under `P` against field and auxiliary signs under `Q` has divergence at most `log Z_n + m E_P d(rho F || rho G)`. For binary laws with means `a, b`, `d(a || b)` is the Bregman divergence of `phi(t) = ((1+t)/2) log(1+t) + ((1-t)/2) log(1-t)`, `phi'' = 1/(1-t^2)`. Here `|a| <= rho`, `|b| <= 2 rho <= 1/2`, `a - b = rho AF`. So `d <= rho^2 (AF)^2 / (2(1 - 4 rho^2))`. Data processing and (5) give
`D_ij <= log Z_n + m rho^2 r/(2(1-4 rho^2)) + log(Z_{n/2}^2/Z_n) + 8 m rho sqrt(w/s) = 2 log Z_{n/2} + m rho^2 r/(2(1-4rho^2)) + 8 m rho sqrt(w/s)`.
Insert in (3) and divide by `N rho^2 / 2`. This is (4) with `C = 16`. PROVED.

**Cauchy radii in `DT40` section 2 (`diagonal40.md` lines 57-61).** Checked the same way. Grid pitch `100w` gives anchor distances `50 w D_ij` in steps. The base slab of `2w` steps is enough: with the reflections the marks have times in `[-w, w]` and spatial radius `h`, so their levels lie within `w + h` of the anchor level, an extent of `w + h <= 2w` steps. Displacements `|z_j| <= 50 w D_ij / 4` leave real gaps `>= l_j/2 - 2w >= 23w`; after the padding `B/p - 2w < 2w` at least `21w` remain. Cauchy discs of radius `50 w D_ij/8` around the real range `[-4h, 4h]` fit because `4h <= w/2`. An order-`m` difference of step `h`, `m <= 4`, costs `m! (4h/(50 w D_ij))^m <= C (1 + D_ij)^{-m}`. The bound at lines 62-64 follows. The pressure step `W <= Z(B,4B,2B,2B) <= Z(B,2B,2B,2B)^2 <= exp{(2B)^4 p_B}` uses the skew-lattice identity above (with `n = 2B`), sum of squares against squared sum, and monotonicity of `(Tr T^k)^{1/k}` in `k` for `T >= 0`. PROVED.
`GA30.4` (cyclic gap count, `activation30.md` lines 45-47), which `DT40` (3) uses: re-derived, the count `(C r/M)^r` per axis holds with `C = 64` (anchor, `(2r-1)!` cyclic orders, `2^{2r}` neighbour choices, `4^r` free sums, `binom(M + r - 1, r - 1)` remaining gaps, divided by `M^{2r}`). PROVED. `DT40` (3) is not on the `TR42` (1)-(7) chain; only `TR42` section 5 uses it through `ET41` (1)-(2).

**Extension to compact `G subset U(m)`, action `beta sum_p (1 - (1/m) Re tr U_p)`.** Verdict: `DT40` section 2 and `TR42` (1)-(6) extend with the same proofs. PROVED at the level of the proofs above.
- Splitting: `Re tr(s r^*) = <s, r>` for the real inner product on `M_m(C) = R^{2m^2}`, and `|s|^2 = m` on `U(m)`. For `Y` standard normal on `R^{2m^2}`: `exp((beta/m) Re tr(s r^*)) = e^{-beta} E[exp(sqrt(beta/m) <Y, s>) exp(sqrt(beta/m) <Y, r>)]`.
- The weight is a class function invariant under `U -> U^{-1}`, and Haar measure is invariant under inversion, so the reflection argument and (F3) hold. (F1) holds for every compact group with a unitary representation. `GA30.3`, the Hoelder step, the entropy steps and (6) use no group structure.
- Connectedness is not used. The proofs also cover finite groups and `U(1)`.
- Not extended: the remark at `tensor42.md` line 9 (`J9`, factor eight for the flat-neutral heat) is specific to the centre `Z_2` of `SU(2)`. It is not used in (1)-(6).
- Consequence used in Task 2: the implication "(H-TR42) excludes local spectral weight in `(0, (3-delta)/C_*)`" then holds for compact `U(1)` too. A Coulomb phase with a massless photon would therefore violate (H-TR42). This matches Control B.

Credit at proved scope: the diagonal two-level transfer with retained closing shift, the bound `W <= lambda^n Z_{n/2}^2`, `GA30.3`, and `TR42` (4)-(5) are valid finite inequalities at every cutoff for every compact `G subset U(m)`.

### 1(c) `ET41` section 2 (3), `TR42` sections 3-4, (6)-(7). Verdict: HOLDS (PROVED as a finite inequality and as a conditional limit statement)

**The one-string predictor and the innovation product (`tensor42.md` lines 66-85).** Two strings on one stationary path: reflected copies behind time 0, forward copies from time `u`, independent coins given the path. `p_i` is the conditional mean of the forward sign given its own-string predecessors. The same function is used on the reflected string, which has the same law by reflection.

Step 1 (true law). Given the path the two strings are independent. `E[sigma_i - p_i(sigma_{<i}) | path]` is a function of the path at times `<= 0`, and `E[tau_i - p_i(tau_{<i}) | path]` is a function of the path at times `>= u`. By the Markov property and reflection, `E_P[(sigma_i - p_i)(tau_i - p_i)] = <rho g_i - w_i, R^u (rho g_i - w_i)> >= e^{-a u E} ||P_E (rho g_i - w_i)||^2`, with `w_i(X) = E[p_i | X]`. PROVED.

Step 2 (product law, the `8 N t^2` bound; `et41.md` line 71). Under `Q = P^- x P^-` and the filtration generated by both prefixes, `E_Q[(sigma_i - p_i)(tau_i - p_i) | sigma_{<i}, tau_{<i}] = E[sigma_i - p_i | sigma_{<i}] E[tau_i - p_i | tau_{<i}] = 0`. Each product lies in `[-4, 4]`. Hoeffding's lemma gives a conditional log moment generating function at most `(8)^2 t^2 / 8 = 8 t^2`. So `log E_Q exp(t N S) <= 8 N t^2`. PROVED.
The predictor `p_i` conditions on one string only. No two-string conditional law enters. This is the point of the brief, and it is correct: the product law `Q` is exactly the law under which the own-string predictor is the right conditional mean of both factors.

Step 3 (Donsker-Varadhan). `t N E_P S <= D(P || Q) + log E_Q exp(t N S) <= I + 8 N t^2`. With `t = sqrt(I/(8N))`: `E_P S <= sqrt(32 I/N)`. So `N^{-1} sum_i ||P_E (g_i - w_i/rho)||^2 <= (e^{a u E}/rho^2) sqrt(32 I/N) = epsilon`. PROVED.

Step 4 (`I <= log Z_{2u}`). `(past) - X_0 - X_u - (future)` is a Markov chain and the coins are independent channels. So `I <= I(X_0; X_u) <= log int int k_u^2 d pi d pi = log Z_{2u}`. PROVED.

Step 5 (first term of (6)). `E|p_i/rho - (P_E g_i)(X)|^2 = E p_i^2/rho^2 - (2/rho) <P_E w_i, P_E g_i> + ||P_E g_i||^2`. With `delta_i = P_E(g_i - w_i/rho)`: this is `E p_i^2/rho^2 - nu_g([0,E]) + 2 <delta_i, P_E g_i>`. `N^{-1} sum_i 2 ||delta_i|| <= 2 sqrt(epsilon)`. The chain rule and `d(p || 0) >= p^2/2` give `sum_i E p_i^2 <= 2 D_*`. So the first term is at most `2 D_*/(N rho^2) - nu_g([0,E]) + 2 sqrt(epsilon)`. PROVED.

Step 6 (`r`, lines 87-95). `r = E(AF)^2 <= 1/J + (2/J^2) sum_{l=1}^{J-1} (J - l) E[F U_0^{2hl} F]`, and `E[F U_0^{2hl} F] = <g_-, R^{2hl - d_0} g>` with `2hl - d_0 >= hl`. `<g_- - g, v> = E[F (v(X_{d_0}) - v(X_0))] <= sqrt(2 <v, (1 - R^{d_0}) v>)`. With `v = R^{2hl - d_0} g`: `<v, (1 - R^{d_0}) v> <= sup_t a d_0 t e^{-2 a h l t} <= 1/(2 e l)`. So the replacement costs `(e l)^{-1/2}`, and the sum costs at most `4/sqrt(e J)`. Hence `r <= int W_J d nu_g + C J^{-1/2}`, with `0 <= W_J <= (J-1)/J` and `W_J(t) <= (2/J)/(e^{a h t} - 1) <= 2/(J a h t)`. PROVED.

Step 7 (assembly). By (4), `r/(1 - 4 rho^2) <= r + (16/3) rho^2`, and `int W_J d nu_g <= int_{[0,E]} W_J d nu_g + 2/(J a h E)`. Adding `int_{[0,E]} (1 - W_J) d nu_g` to Step 5 cancels `nu_g([0,E])`. This gives (6) (`tensor42.md` lines 72-79). PROVED.

**`ET41` (3) (`et41.md` lines 46-71), the tilted form.** Re-derived line by line.
- `0 <= y <= f`, `||y|| <= x`, and `||K_{P_i} R^v l||^2 <= x^2` by conditional Cauchy-Schwarz with the weight `l >= 0`. `<R^u f, y> = c E[P_i^2 | z] <= c E[p_i^2 | z]`. So `x^2 <= 2 c E[p_i^2 | z] + ||f - R^u f||^2`.
- `||P_E V_i||^2 >= ||P_E K_{G_i} R^v l||^2 / 8 - ||K_{P_i} R^v l||^2`, and `E_P S >= 0` always. So `E_P S >= mu`.
- `N mu^2/32 <= I` by Steps 2-3.
- The endpoint density `f(x) k_u(x,y) f(y)/c` against the product of `f^2 pi/s` has squared density integral `(s/c)^2 Z_{2u}`. Mutual information is at most the divergence from any product law. So `I <= log Z_{2u} + 2 log(s/c)`.
- The two tail statements at line 62 follow from `|S| <= 4` and from the Chernoff bound at `t = mu/32`.
Verdict: HOLDS. PROVED.

**Rates, (7) and line 106.** With `J = t`, `1/rho = 4t`, `s ~ 200 w t^4`, `m ~ n/s`: `1/(m rho^2) = O(t^7/L)` (here `a s ~ 400 (a h) t^5`), and `(C/rho) sqrt(w/s) = O(1/t)`. `log Z_{n/2} <= log Z_{b_y}` by (F2) once `b_y <= n/2`. So `B = o(1)` under (7). `N = L^{nu + o(1)}`. `epsilon <= 16 t^2 L^{(C_* E + delta - nu)/2 + o(1)} -> 0` exactly when `C_* E < nu - delta`. PROVED.
So for fixed `0 < e_0 < E < (nu - delta)/C_*`: `nu_g([e_0, E]) -> 0` (because `W_J <= 2/(J a h e_0) -> 0` there), and `N^{-1} sum_i E|p_i/rho - (P_E g_i)(X)|^2 -> 0`.

**The case `b_x = b_y = 2u` and hypothesis (H-TR42).** `sigma_x = sigma_y = 0`, `nu = 3`. (7) becomes `log Z_{2u} <= L^{delta + o(1)}` and `log Z_{2u} = o(L)`. So `delta < 1`, or `delta = 1` with `o(L)`. The window is `(0, (3 - delta)/C_*)`.
Remark on the brief's second condition. `log Z_{n/2} = o(L)` is implied by the first condition, because `Z_{n/2} <= Z_{2u}` for `n/2 >= 2u` (F2). It is not an extra hypothesis. Control B shows that it carries no gap information by itself.

**Limit statement (line 110).** Under positive-time Gram matching the Laplace transforms of the cutoff measures `nu_g` converge at every `t > 0`. Polynomials in `e^{-x}` with zero constant term are dense in `C_0([0, infinity))`, so the measures converge vaguely on `[0, infinity)`. The open interval `(0, (3-delta)/C_*)` then has limit mass zero. On a total matched span this gives `1_{(0, (3-delta)/C_*)}(H) = 0` in the limit. PROVED from the stated premises.
What the statement is: exclusion above the whole kernel of the limit `H`, for the span of matched bounded local words. What it is not (and `TR42` line 110 says so): it gives no vacuum uniqueness, no totality, no nontrivial matching, and no control of cutoff states whose overlap with the tested words tends to zero.

**Consistency with Section 0.** The window is exactly the sharp one of marker 3: in Control A, `log Z_{2u} <= L^{delta + o(1)}` holds if and only if `Delta >= (3 - delta)/C_*`. The proof gets its `L^{3 - o(1)}` copies from the `N = L^{3 + o(1)}` placements, as marker 4 requires. No step of (1)-(7) would give a wider window.

Credit at proved scope: `TR42` (6) is a valid finite inequality for every cutoff and every admissible parameter choice. Under (H-TR42) it excludes limiting spectral weight of matched bounded local words in `(0, (3-delta)/C_*)`, above the whole kernel. `ET41` (3) is valid.

### 1(d) `BF42` sections 1-3, `QB42`, `RF42` (1)-(5). Verdict: HOLDS (PROVED as conditional statements under the short-heat hypothesis; no correction needed)

Hypothesis of all three notes: `2au ~ C_* log L`, `A = 1 + log Z_{2u} = o(L)`, `A <= L^{delta + o(1)}`, `0 <= delta <= 1`. `T = L/A`. `E in (0, (3-delta)/C_*)`. `Y = (P_E g)(X_0)`.

These notes use `PL42` (`plane42.md`) and `AX42` (`critic42.md`), which the brief does not list. I read both in full and checked the parts that the chain needs: `AX42` (1), (2) and its appendix, and `PL42` (6). I did not need, and did not check, `PL42` (1)-(3), (5) second half, (7)-(10): see the note at the end of this subsection.

**D1. `AX42` (1), `critic42.md` lines 11-15: `4 E p_i^2 <= A_b(F)`.** PROVED.
Proof. Translates at spacing `s = h + 2b + 2` along axis 1. All earlier supports lie at axis-1 positions `<= i s - 2b - 2`, the target at `>= i s`, the reflection plane at `i s - b`. Let `P_i = E[p_i | path]`; `E P_i^2 <= E p_i^2`. The coins are independent given the path, so `E p_i^2 = E[sigma_i p_i] = E[(F_i/2) P_i]`. Spatial site reflection positivity (F4): `(E[F_i P_i])^2 <= E[F_i theta F_i] E[P_i theta P_i] <= A_b(F) E p_i^2`. QED. `N = floor(n/(4s))` keeps both sides in opposite halves of the torus.

**D2. `AX42` (2) and appendix, lines 19-29 and 89-106.** PROVED.
Proof of (2). `d_i = E[sigma_i | sigma_{<i}, tau] - p_i^-`. The chain rule and binary Pinsker give `sum_i E d_i^2 <= 2 I`. `E[(sigma_i - p_i^-)(tau_i - p_i^+)] = E[d_i (tau_i - p_i^+)] <= sqrt(E d_i^2)`. So the average is at most `sqrt(2I/N)`. The summand is `<v_i, R^u v_i>`, `v_i = V(F_i/2 - P_i)`, `||V(P_i)|| <= sqrt(A_b(F))/2` by D1. The reverse triangle inequality on `P_E` gives (2). QED.
Appendix. `D_1 = sum_i E d(p_i^full || p_i^line) >= (1/2) sum_i E(p_i^full - p_i^line)^2`, and `p_i^line` is a projection of `p_i^full`. So `N^{-1} sum_i E(p_i^full)^2 <= A_b(F)/4 + 2 D_1/N`, and (2) holds with `A_b(F) + 8 D_1/N` in place of `A_b(F)`. With transverse gaps `2u`, `TR42` (2)-(3) give `D_1 <= (q_x + q_x q_y) log Z_{2u}`. The identity `D_2 = 2 D_1 + I - sum I_line` is the entropy expansion. All verified.

**D3. `PL42` (6) and its quantitative form (`plane42.md` lines 61-75; `quant42.md` line 35).** PROVED.
Proof. `Gamma = (1 - U_x) F/2`. `4 A_b(Gamma) = C(0) - 2 C(x) + C(2x)`, with `C(m)` the reflected correlation of `F` at gap `2b + m` (the four pairs have gaps `2b, 2b + x, 2b + x, 2b + 2x`). On a finite time circle, in the eigenbasis of the positive axial transfer, `C(m) = sum_{ij} w_ij e^{m r_ij}` with `w_ij >= 0`. So `4 A_b(Gamma) = sum w_ij (1 - e^{x r_ij})^2`. For `0 <= x <= b/4`: `(1 - e^{xr})^2 <= (x/b)^2 (b r)^2 e^{b|r|/2} <= (16/e^2)(x/b)^2 (e^{br} + e^{-br})`. `C(b), C(-b) <= 1`. So `A_b(Gamma) <= C (x/b)^2`.
Then D2 (appendix form) with the longitudinal count `~ L/B`, transverse counts `~ L/log L`: `||P_e V(Gamma)||^2 <= C[(|x|/b)^2 + B A/L + e^{aue} sqrt(A B log^2 L / L^3)]` for `e < 2/C_*`. The band `(e, E]` is removed by `TR42` (6). QED.
Quantitative form: `|x| <= 2 sqrt(T)`, `B ~ T^{3/4}`, `e < min(E, 1/C_*)`: the three errors are `O(T^{-1/2})`, `O(T^{-1/4})`, `L^{(C_* e - 2)/2 + o(1)} T^{-1/8}`. Verified.

**D4. `BF42` (3), `freeze42.md` lines 29-41.** PROVED, for genuine bits at a fixed threshold and in the threshold-integrated form.
Proof. Row bits `R_0, ..., R_{2m}` with alternating orientation, `p_i = Pr(R_i != R_{i-1} | R_{<i})`. Averaged over the `N - 1` transitions and prefixes: `E p = q(s)` and `E h_2(p) = (H(row) - H(R_0))/(N-1) <= h_s`.
(i) Let `e_i = E[R_i | R_{<i}]`. `E e_i^2 = 1 - 4 E[p_i(1-p_i)]`. Reflect through the plane `r` steps after the predecessor's centre: all predecessors are on one side, the target on the other (this needs `s > 2r - 1`), and the reflected target is the opposite orientation at distance `2s - 2r`. (F4): `(E e_i^2)^2 = (E[e_i R_i])^2 <= E e_i^2 E[R_i theta R_i]`, and `E[R_i theta R_i] = 1 - 2 Pr(R_i != theta R_i)`. Both orientations are targets equally often. So `(1/2) q(2s - 2r) <= E[p(1-p)]`.
(ii) `h_2(p) >= -p log p`. Jensen for `-log` under the weight `p/q`: `h_s >= -q log(E p^2/q)`, so `E p^2 >= q e^{-h_s/q}` and `E[p(1-p)] <= q(1 - e^{-h_s/q})`.
(iii) `h_2(p) >= 2p(1-p)` gives `q(2s - 2r) <= h_s`. QED.
Integrated form (`quant42.md` line 55): (i) is linear in the threshold. In (ii) put the threshold in the probability space before the Jensen step. Then (i)-(iii) hold for the integrated `q` and `h_s`. Verified.

**D5. `BF42` section 2 recursion and section 3, (5)-(7), (1)-(2); lines 43-90.** PROVED.
- Recursion (lines 43-52): from (3) at `s_j` and `s_{j+1}`, `rho_j <= K/2` and `rho_{j-1} <= rho_j (1 - e^{-K/rho_j})`. The map `x -> x(1 - e^{-K/x})` is increasing, so limits pass. If `rho_0 > 0` then `rho_j >= rho_0` and `rho_0 <= (1 - e^{-K/rho_0})^j K/2 -> 0`. Contradiction. So `q(s) -> 0`.
- (5): `TR42` (2) with `M` groups along `x` gives `sum_rows H(row) - H(sigma) <= M log Z_{2u}`. `TR42` (2) with two groups along `y` gives `I(sigma; tau) <= 2 log Z_{2u}`. Both are on unconditioned records; the bits are degenerate channels (remark (ii) in 1(a)).
- (6): `W_i = sigma_i - E[sigma_i | sigma_{<i}]` is a function of the field with `y` radius `h`. `E[W_i theta W_i] = E[d_i (tau_i - p_i^+)]`, and `sum_i E d_i^2 <= 2 I(sigma; tau)`. So `0 <= P^{-1} sum_i C_{W_i} <= sqrt(2 I/P)`. Nonnegativity is (F4).
- Log convexity: `C_W(d) = E[(theta U_{j-1} W)(U_{j+1} W)] <= sqrt(C_W(d-2) C_W(d+2))`, `j = h + 1 + d/2`. Sums of log convex sequences are log convex. So (7) holds, with `C_W(0) <= 4`.
- Midpoint pairing: `E W_i^2 = E[W_i sigma_i]`. Replace `sigma_i` by its translate `sigma_i'` by `-(2h + 2 + b)` in `y`; the cost is `4 Pr(sigma_i != sigma_i')`. (F4): `|E[W_i sigma_i']| <= sqrt(C_{W_i}(b))`. So `P^{-1} sum E W_i^2 <= sqrt(C-bar(b)) + o(1)`, then `B_0 -> infinity`.
- Then `H(sigma) = o(P)`, `h_s <= [H(sigma)/M + A]/(N - 1)`, and `A/(N-1) -> 8 eta`. This is (4) with `K = 8`. Section 2 gives `q(s) -> 0`, hence (2), hence (1) from `||Y - U_l Y||^2 = 2 int_{[0,E]} (1 - e^{-a l t}) d nu_g`.
Simplification found. `BF42` line 56 cites `PL42` (6) and (9) for stability "under every physical displacement `o(T)`". The proof only uses stability under bounded shifts. For a spatial axis this is D3. For time it is immediate: `||Y(X_1) - Y(X_0)||^2 <= 2 a E`. So `BF42` (1)-(2) do not depend on `PL42` (1), (7), (9), (10).

**D6. `QB42` (4), (5), section 4, (1)-(3); `quant42.md`.** PROVED.
- (4): the finite `TR42` (6) with averaging number `t = J^2`, `J = floor(T^alpha)`, `1/rho = 4t`, `s ~ 200 w t^4`. `B = O(t^7/T + 1/t)`, `epsilon <= L^{-(3 - delta - C_* E)/2 + o(1)} t^{9/2}`, both `O(T^{-c})` for `20 alpha < min(1, 3 - delta - C_* E)` (using `T <= L`). So `nu_g([J^{-3/2}, E]) = O(T^{-c})`. `||Y||^2 - E[G Y] <= 2 a h J^{-1/2} + O(T^{-c})`. `||G||^2 <= nu_g([0,E]) + 2/(J a h E) + C J^{-1/2}`. So `||G - Y||_2 <= C T^{-c}`.
- Shared threshold (line 37): for `z` uniform on `[-1, 1]` and `|G|, |G'| <= 1`, `Pr_z(1{G > z} != 1{G' > z}) = |G - G'|/2`. This needs the same `z` in both readings.
- (5): as in D5 with `d = max(b, 2u)`, `a b ~ sqrt(T)`. `C-bar(d) <= sqrt(4A/(MN)) <= C sqrt(log L/L)` because `N >= c A`. Interpolation gives `C-bar(b) <= exp(-c min(log L, sqrt T))`. The shift `2h + 2 + b` has physical size `~ sqrt T`, inside the range of D3. `h_2(p) <= C sqrt(p(1-p))` and Jensen give `H(sigma)/(MN) = O(T^{-kappa})`, and `A/(N - 1) ~ 8 a s/T`. So `h_s <= C(as/T + T^{-kappa})`.
- Section 4: `2 s_j - 2r = s_{j+1}` exactly. D4 gives `c_{j+1} <= C` and `c_{j+1} <= c_j (1 - e^{-C/c_j})`. So `c_K <= C exp(-(K-1) e^{-C/c_K})`, which forces `c_K < 2C/log K`. `K ~ log T`. So `q(s_K) <= C/log log T`, and `E|G - U_{2 s_K} G| <= 4 q(s_K)`. This gives (1).
- (2): if the band of a centred word has mass `>= b`, (1) and Markov leave mass `>= b/2` below `x_0 = C_b/(T log log T)`. `g` is orthogonal to `1` and `ker H = C 1` (F1), so `H` has an eigenvalue in `(0, x_0)`, and `Z_{n/2} >= 1 + e^{-L x_0/2}` with `L/T = A`. (3) follows.

**D7. `RF42` (2)-(4), `rare42.md` lines 21-65.** PROVED.
- Blocks of `4k` bits; offsets `j in J = {2k, ..., 2k + l - 1}`, `l = floor(k/2)`. The events `A_j^flip` use the indices `j - k, ..., j`, inside the block. They are disjoint: for `j < j'` in `J`, `j' - j <= k - 1`, so `j - 1` and `j` both lie in the constant run of `A_{j'}`.
- Reflection at `-s/2` maps bit `i` to bit `-1 - i` (the reading is symmetric about its centre; `s` is even). The prefix is on one side and the block on the other. (F4): `(E u_j^2)^2 = (E[u_j f_j])^2 <= E[u_j theta u_j] E[f_j theta f_j] <= E u_j^2 E[f_j theta f_j]`.
- `theta f_j` is the indicator of `{B_{-j-1} != B_{-j} = ... = B_{-j+k-1}}`. After translation by `-j`: `E[f_j theta f_j] = Pr(A_0^flip and E_j)`, `E_j = {B_{-2j-1} != B_{-2j} = ... = B_{-2j+k-1}}`. This is the event at lines 42-44.
- The `E_j` are pairwise disjoint: for `j < j'` in `J`, `1 <= 2(j' - j) <= 2(l - 1) <= k - 2`, so the indices `-2j - 1` and `-2j` both lie in the constant run `[-2j', -2j' + k - 1]` of `E_{j'}`, which contradicts the change required by `E_j`. So `sum_j E[f_j theta f_j] <= p_*`. This proves (3).
- Entropy: the block determines the index of the occurring event or a null symbol. `H(block | prefix) >= sum_j E[u_j log(1/u_j)] >= l p_* log(l p_* / sum_j E u_j^2) >= l p_* log l` by Jensen. The chain rule over blocks gives (2).
- (4): if `B_0 != B_m`, either a change occurs in the first `k` steps (probability `<= k p`) or the first change is at some `i > k` and then `A_i^flip` occurs (probability `<= m p_*`).
Guide (exact enumeration, not a proof step): `~/ym4d-lead/check-2479/scratch/rf42_disjoint.py` and `.out` confirm both disjointness claims and the index map for `k = 4, ..., 9`, and show that for even `k` one more offset breaks the disjointness of the partner events. So `l = floor(k/2)` is the right range.

**D8. Threshold integration (`quant42.md` line 37, `rare42.md` lines 59 and 69).** Verdict: HOLDS.
For each fixed `z` the bits are deterministic functions of the field, and every inequality above holds. `TR42` (2) is conditional on public data, so the threshold costs no entropy. The inequalities are then integrated in one of three valid ways: linear ones directly ((5), (6), `RF42` (2)-(4), D4 (i)); D4 (ii) with `z` inside the Jensen average; concave steps (`sqrt`, `h_2 <= C sqrt(p(1-p))`) by Jensen. A separate threshold per position would break D4 and D7, as `RF42` line 59 says, because the bits would no longer be functions of the field.

**D9. `RF42` (1), section 3, lines 69-84.** PROVED.
`G~ = (G + theta_0 G)/2` is symmetric about time zero, `|G~| <= 1`, and `||G~ - Y|| <= C T^{-c}` because `theta_0 Y = Y`. With `a s ~ T^{1-gamma}`, `m = floor(T/(as)) ~ T^gamma`, `k = floor(sqrt m)`: D6 (5) gives integrated `h_s <= C/m` at spacings `s` and `s/2 + r` (since `gamma < kappa`). D4 (iii) at spacing `s/2 + r` gives `p-bar <= C/m` at spacing `s` (the two orientations coincide). D7 (2) gives `p_*-bar <= 24 h_s/log l <= C/(m log m)`. D7 (4): integrated `Pr(B_0 != B_m) <= k p-bar + m p_*-bar <= C/sqrt(m) + C/log m`. So `E|G~ - U_{ms} G~|^2 <= C/log T`, then `||Y - U_{ms} Y||^2 <= C/log T` with `a m s ~ T`, and `1 - e^{-Tx(1 + o(1))} >= c min(Tx, 1)`. This is (1).

**D10. `RF42` (5) and the conditional vacuum-simplicity statement, lines 88-98.** PROVED as a conditional statement.
- If a centred tested word has `nu_g([0,E]) >= b` on a subsequence, (1) and Markov put mass `>= b/2` on `[0, x_0)`, `x_0 = C_b/(T log T)`. `nu_g({0}) = 0` by (F1). So `Z_{n/2} - 1 >= e^{-L x_0/2} = e^{-C_b A/(2 log T)}` and `<g, R^{n/2} g> >= (b/2) e^{-C_b A/(2 log T)}`.
- Polynomial short heat `Z_{2u} <= L^K` means `A <= 1 + K log L`, `delta = 0`, `log T ~ log L`, so `A/log T` stays bounded. Then `Z_{n/2} -> 1` contradicts the first bound for every `b > 0`, and `<g, R^{n/2} g> -> 0` contradicts the second. So `nu_g([0, E]) -> 0` for every centred tested word and every `E < 3/C_*`.
- With total matched centred words and positive-time Gram matching, the limit has no spectral weight in `[0, 3/C_*)` on the centred span. This is vacuum uniqueness plus the edge `3/C_*`.
Retained premises of this conclusion: (i) `Z_{2u} <= L^K` at `2au ~ C_* log L`; (ii) `Z_{n/2} -> 1`, or the vanishing returns; (iii) totality of the matched centred family; (iv) positive-time Gram matching; (v) a nontrivial limit. None is supplied by the notes, and `RF42` line 98 says so.
Consistency with Section 0. Control A: (i) holds exactly when `C_* Delta >= 3`, and then (ii) holds and the true gap is `Delta >= 3/C_*`. The edge is sharp. Control B: (i) and (ii) both fail. Two-level toy: one extra level at `c/L` has `Z_{n/2} -> 1 + e^{-c/2}`, so (ii) fails; one extra level at `epsilon_L` with `L epsilon_L -> infinity` passes (ii) and is removed by (1), which is a statement on local words and not on the spectrum alone.

**Not needed and not checked.** `PL42` (1)-(3) (raw time difference against a distant test), (5) second half, (7)-(10) and the "feeding later heat" paragraph; `BF42` section 4, (8)-(10). The verdict above does not cover them.

Credit at proved scope: `AX42` (1)-(2) and appendix, `PL42` (6), `BF42` (1)-(3), `QB42` (1)-(5), `RF42` (1)-(5) are valid conditional statements for 4D Wilson `SU(2)` at every cutoff sequence that satisfies the short-heat hypothesis. By 1(b) the same proofs hold for every compact `G subset U(m)`.

---

## 2. Task 2: mesh-first continuum transport and the strict-weakening test

Sources. LANE = `~/ym4d-lead/clone/.claude/science/physics-loops/ym4d-hard-route-20261030`, read at `644b3a8ae` (`a6bae8042` is an ancestor). `build.md` = `LANE/ym4d-fresh-attack-astra63/build.md` (56,197 lines; author OpenAI gpt-6.3-astra, FINISH row 2453). Contract = `LANE/library/cmtev-contract-r8.md`. Skeleton = `LANE/library/cmtev-skeleton-r1.md`. I read no committee folder and no check output later than FINISH row 2476.

What is mine and what is cited in this section.
- PROVED here (by this checker, by hand): Remark D, steps T2-T4 of Proposition T, Lemma S, Lemma X, the forward implications of 2.5 relative to their cited inputs, the structural statements K1-K3 of 2.6, and the parts of the `Z_2` example marked PROVED.
- CITED, not re-derived by me: every `build.md` theorem named below, the packages H1-H5, and the statements of rows 2245, 2473, 2476. For each I give file, line and who checked it. A cited statement is not evidence from me.

### 2.0 Objects and contract terms

**(H-TR42)(`C_*`, `delta`)** (as checked in 1(c)). A sequence of cutoffs `(a, n, beta)`, `n` even, `L = n a -> infinity`, `2 a u ~ C_* log L`, with `log Z_{2u} <= L^{delta + o(1)}`, `0 <= delta < 1` (or `delta = 1` with `log Z_{2u} = o(L)`). Its proved consequence: no limiting spectral weight of matched bounded local words in `(0, (3 - delta)/C_*)`, above the whole kernel.

**Mesh-first form.** On a family with a limiting heat function `M(t; L^3)` at each fixed physical cube: `log M(C_* log L; L^3) <= L^{delta + o(1)}` along sides `L = L_k -> infinity`.

**Remark D (diagonal; PROVED).** `TR42` (6) is an inequality at one cutoff `(a, n, beta)`. So it holds on every sequence of cutoffs. Suppose that at each fixed `L_k` the cutoff values `log Z_{2u}` have upper limit at most `log M(C_* log L_k; L_k^3)` along the mesh limit. For each `k` pick one cutoff with `log Z_{2u} <= log M(C_* log L_k; L_k^3) + 1`. On this diagonal sequence (H-TR42) holds with the same `delta`, and 1(c) applies to it. No uniformity in the mesh is needed. This is the whole content of "mesh first": the order of limits costs nothing on the `TR42` side. It can cost on the consumer side, which must accept a diagonal sequence.

**Contract terms** (CITED, Contract lines 48-50, read in full).
- Consumer of X: "A proved implication that uses X essentially and concludes a clause of Done, a milestone, or an open input of a skeleton line." The gloss "is an inventory test: it asks whether the deduction is new on the record." Also: "A consumer is not a condition of credit".
- Reduction: "A proved implication B ∧ N ⇒ C, where C is a conclusion that a line already obtains as B ∧ O ⇒ C ... every unproved assumption that the reduction newly introduces is part of N."
- Strictly weaker: "On a stated class and under stated background assumptions, N is strictly weaker than O when O implies N there and the converse fails there. The failure of the converse needs evidence ... A missing proof of the converse leaves the comparison open, and N is then not shown strictly weaker ... A new name, a better-looking constant, or a comparison on another family shows no strict weakening".
- MS2 (Contract lines 130-139): one phase with (E), (F), (G) and the Yang-Mills identification. Route S1f: "PROVED for the spectral conversion ... The Yang-Mills estimate itself is open." A full-space gap needs control of all subgap spectrum; "vanishing of the spectral projection of H for (0, Δ) on a total set of vectors" is sufficient.
- Skeleton S1f (Skeleton line 95): "Any other sufficient estimate counts with its consumer proved and its family, phase, field domain and multiplicities stated."

### 2.1 (i) November matched family: Proposition T

**Setting (CITED).** `build.md` Theorem 1147 (line 37863) and Theorem 1153 (line 38100) with the trivial twist `z = 1`: ordinary SU(2), unmodified Wilson action with one coupling, meshes `a_N = 1/d_N` with `d_N` odd, tuning periods `p`, couplings `beta_{N,p} > 0`. Time is infinite first on a finite spatial section at fixed `(N, p)`. Then the matching limits (mesh and tuning period) are taken at the fixed physical section. Then the sections expand. Lemma 1139 (lines 37664-37669) allows "any refining and expanding limiting choice" with `min(A,B,Y) -> infinity` and `delta_a -> 0`, and says "This includes iterated choices and all the following conclusions can use an ultralimit on them". For `z = 1`, `delta_a = 0` identically by (2416) (line 37633; row 2468 note, `LANE/library/check-cube-test-reduction-carbon.md` line 58). The heat function: section 708 (lines 39676-39700) fixes "a single common ordinary matched limit" `M(x; L)` for real sides above `Q`. The cube test (2567) is stated on it (Theorem 1204, lines 39816-39838).

**(H-TR42)_Nov.** There are `C_* > 0`, `0 <= delta < 1` and even integers `s_k -> infinity` with `log M(C_* log s_k; s_k^3) <= s_k^{delta + o(1)}` on that common ordinary matched limit. (Even integer sides make `n = s_k d_N` even with no rounding. For other sides one needs continuity of `M` in the sides, `build.md` line 39694; ARGUED, not needed here.)

**Proposition T (PROVED from CITED).** Assume the matched construction hypotheses of Theorem 1153 (H1-H5, see 2.2) and (H-TR42)_Nov. Then a theory with the conclusions of Theorem 1147 exists with full gap at least `m_T = (3 - delta)/C_*`. In detail: for almost every character `chi` in (1996), `S_chi` is a single-vacuum Wightman theory, its Hamiltonian has no spectrum in `(0, m_T)`, and it has a nonzero excitation.

Proof.
- T1 (cutoff diagonal; CITED convergence, then Remark D). At cutoff `(N, p)` use the cube of `n = s_k d_N` sites. At each fixed section the ordered heat weights converge along the matching, with uniform summable tails from an earlier time by (542)-(543) (`build.md` lines 9025-9047, 39693-39696). The proof of Theorem 1204 uses the same step ("with arbitrarily accurate convergence of these finitely many positions at each cube ... Equation (2443) holds on a corresponding cutoff diagonal", line 39838). So Remark D gives a refining and expanding choice, admissible for (2418), on which (H-TR42) holds at the cutoffs.
- T2 (marks; PROVED from 1(c)). Take a positive-time word sum with strictly ordered times, with the bounded approximations of (599) in place of the fields (`build.md` lines 9852-9862: each approximant is "real, with one finite uniform supremum bound", "interior", that is gauge invariant and a function of the links with both endpoints in a fixed physical chamber, "allowed to depend on period and mesh"). The sum is one complex gauge-invariant function `F` of the links in a fixed physical box at positive times, with `sup |F| <= S_F` independent of the cutoff. Its cutoff vector is `zeta = K_F 1`. Apply 1(c) to `Re F/S_F` and `Im F/S_F`. The right side of `TR42` (6) depends on the mark only through its box and the bound 1, so a cutoff-dependent mark is allowed. Result: for fixed `0 < e_0 < E < m_T`, `nu_zeta([e_0, E]) -> 0` on the diagonal.
- T3 (the replaced estimate; PROVED). For fixed `t, u > 0`, with `K_t` the normalized heat power: `||K_t (1 - K_u) zeta||^2 = int e^{-2tx} (1 - e^{-ux})^2 d nu_zeta(x) <= [(1 - e^{-u e_0})^2 + e^{-2tE}] ||zeta||^2 + nu_zeta([e_0, E])`. (Split the line into `[0, e_0)`, `[e_0, E]`, `(E, infinity)`.) This stands in for the display at `build.md` lines 38121-38124. That display is the only place where the band hypothesis (2443) enters the proof of Theorem 1153.
- T4 (limit; PROVED given T1 and the cited Theorem 1141). Both sides are finite combinations of reflected readings of the same approximating words, at time shifts `2t, 2t + u, 2t + 2u` and `0`. Pass to the limiting readings on the diagonal (an ultralimit is allowed). Let `e_0 -> 0`, then `E -> m_T`. Remove the approximation errors by Theorem 1141 (line 37710), as `build.md` line 38125 does. Then `||e^{-tH} (1 - e^{-uH}) v|| <= e^{-m_T t} ||v||` for every `v` in the dense linear span of word vectors and all `t, u > 0`. For `c < m_T` this gives `int e^{2t(c - x)} (1 - e^{-ux})^2 d mu_v(x) <= e^{-2t(m_T - c)} ||v||^2 -> 0`, and the integrand increases to infinity on `(0, c)`. So `mu_v((0, c)) = 0`, and `1_{(0, m_T)}(H) = 0` on the reconstruction of the cylinder table, whatever the dimension of the zero-energy space.
- T5 (selection; CITED). From here the second paragraph of the proof of Theorem 1153 applies as written (lines 38127-38131): (1990), Lemma 1146 (line 37836), the character decomposition (1996) of Theorem 943 (line 31185), and Fatou on the countable dense word list keep the full `m_T` in almost every `S_chi`. A nonzero excitation in every `S_chi` comes from (1965) (row 2468 note, line 90; FINISH row 2468). Author Astra; CHECKED at summary level by Carbon (row 2468); not re-derived by me.

So Proposition T is Theorem 1204 with (2567) replaced by (H-TR42)_Nov and with the rate (2566) replaced by `(3 - delta)/C_*`. QED.

**Answer on the order of limits.** The order "infinite time at each cutoff; then the mesh at the fixed even cube; then `L -> infinity`" is valid for this transport. Two remarks. (a) The November matching has one more limit than the brief lists: the tuning period `p`, taken with the mesh at fixed `L`. By Remark D it does not matter to `TR42`. (b) The limit `Z_{n/2} -> M(L/2; L^3)` is not needed: by 1(c) the `Z_{n/2}` condition follows from the `Z_{2u}` condition.

**S1f data, as Skeleton line 95 asks.** Family: November matched family, `z = 1`, even cubes, the common ordinary matched limit. Phase: almost every character `S_chi` of the cylinder table `S_1°`; it exists by an almost-everywhere argument, which the contract allows (Contract line 42). Field domain: positive-time words of the calibrated local tokens, dense by construction. Multiplicities: none needed; the estimate is above the whole kernel, and vacuum uniqueness per character is Theorem 943. The S1f bound holds with `q = e^{-tau m_T}`.

### 2.2 Retained premises of Proposition T (the part B of the reduction)

Reduction terms. O = the band criterion (2443), or its sufficient form (2567). N = (H-TR42)_Nov. C = the conclusion of Theorem 1153 with a positive rate. B = everything below. B is unchanged from Theorem 1204 and on the same objects.

| Premise | Content | State on the record |
|---|---|---|
| H1 | base matched lattice family and RG schedule | CITED from `OpenAI-YM-20261104` at `c1bb5a5566b2`, Lean not replayed (row 2468 note line 86) |
| H2 | witness re-selection, giving (524)-(525), (530), (533), (542) | row 2468: GAP in formal verification (prose edits to cited Lean proofs). Row 2469 (Carbon): the edits are correct, "only a missing Lean replay"; compiled by no one |
| H3 | calibrated tokens, root bounds (1944), bounded approximants (599) | CITED + transfer PROVED in `build.md`; CHECKED at summary level by Carbon (row 2468) |
| H4 | stress tensor Ward shells, OPE root pricing | CITED (with a mid-proof stop in one cited Lean file) + PROVED transfer |
| H5 | perturbative frame, nonzero trace anomaly (1965) | CITED; FINISH row 2472 (Carbon): "graph evaluator UNDETERMINED, first at O(g^2) composite-operator renormalization", "no discrepancy found anywhere tested"; the (1965) constant was re-derived by hand there |
| `build.md` Theorems 212, 913-943, 1139-1147, and the second half of the proof of 1153 | cylinder table, removal of approximations, symmetry restoration, characters | PROVED per author (Astra); 1147 and 1153 CHECKED by Carbon "conditional on the matched construction hypotheses", upstream "at summary level" (row 2468). Not re-derived by me |
| `TR42` (1)-(7) | the detector | CHECKED by me (Section 1): HOLDS |

Consequence for MS2. Proposition T delivers the MS2-shaped conclusion at exactly the scope of Theorem 1153, conditionally. It does not deliver MS2. MS2 still needs H1-H5 discharged at the contract's standard (H2 replayed; H1, H3-H5 replayed or checked), and the identification of the field algebra and time evolution as SU(2) Yang-Mills, for which the all-orders comparison is open (row 2472). FINISH row 2468 also records: "not proved: uniqueness of the continuum limit, identification with the equal-aspect cube limit, r = 1".

### 2.3 Finding: the November record already has a consumer of a weaker short-heat input

`build.md` sections 91-96 (lines 9634-9918; author Astra, same lineage as the audited notes) contain the same kind of detector on the periodic matched family, and its consumer.
- Lemma 233 (line 9636, (581)) and Lemma 236 (line 9699, (586)): the mutual information of two time slabs with free gaps `b, d` is at most `log[M(b)M(d)/M(L)] <= 2 log M(min(b,d))`, and at most `3 log M(2b)` for `d >= 2b`. This is the analogue of `TR42` (1)-(2). The proof of Lemma 233 (lines 9643-9651) uses the same two steps as `TR42` section 1: the pointwise kernel domination `|K_j(x,y)| <= sqrt(K_j(x,x) K_j(y,y))`, and the relative entropy against a product law. `TR42` states them for the cylinder ground law and for `q` strings, and adds the two-axis iteration (3).
- Lemma 234 (line 9654): innovations of binary spins against a second variable cost `sqrt(2I/n)`. This is the analogue of 1(c) Steps 2-3.
- Theorem 235 (line 9671): `n >= c (P/R)^3` translates on a grid; a differenced two-point reading is at most `C (R/P)^{3/2} sqrt(log M) + q! (C h/R)^q`.
- Theorem 239 and its consequence (lines 9786-9808): with heat time `2 C_0 log P`, "A bound `log M(2(s-m); L^3) <= C P^{3-alpha}` with `alpha > 0` at this one time scale rules out such a window for `v < alpha/(2 C_0)`". With `C = 2 C_0` and `alpha = 3 - delta` the excluded window is `(0, (3 - delta)/C)`. This is the window of `TR42` (7).
- Theorem 243 (lines 9900-9916), with `D_C(P) = liminf_{a -> 0} log M(j_C; L^3)`, `j_C = floor(C (log P)/a)` (601): "any power saving `D_C(P) <= K P^{3-alpha}`, `alpha > 0` (603) even on a cofinal subsequence, gives a full gap `m >= alpha/(2C)` in every nontrivial phase." And line 9918: "The present estimate (542) is just `D_C(P) <= K P^3`."

What this means (ARGUED; I read these lines, I did not verify sections 82-96).
1. (H-TR42) read on the period-matched cubes of (601) implies (603) with `alpha = 3 - delta >= 2`. So on the November family the conclusion "positive full gap" already follows, by a proof on the record, from a weaker exponent condition: any `alpha > 0`, against `delta <= 1`. Under the contract's inventory gloss the deduction "short-heat power saving implies a full gap" is therefore not new on this record.
2. The two statements are not identical. Theorem 243 is on the phases of the periodic table, with the period-matched heat `D_C(P)`, and gives `alpha/(2C)` (the factor 2 comes from `mu_X <= 2m`, Lemma 216, line 9109). Proposition T is on almost every character of the cylinder table, with the common ordinary matched limit, and gives the full `(3 - delta)/C_*`. I did not check that the two limiting heat numbers agree; FINISH row 2468 records that identification with the equal-aspect cube limit is not proved.
3. State of the prior proof, as the contract requires before any use: Theorems 235-243 are "PROVED" by their author. No cross-provider check of sections 82-99 is on record in FINISH rows up to 2476 (rows 2457, 2458, 2468, 2469, 2472 cover sections 13, 19-21, 23-31, 68-72, 74, 182, 510, 665-676, 704-712). The proof of Theorem 235 uses the matched-family holomorphy bound (579)-(580) of section 90 and (542). I do not vouch for it.
4. What `TR42` adds, credited at scope: (6) is a finite inequality at every cutoff `(a, n, beta)` and for every compact `G` in `U(m)`. It uses no matched-family input: not (542), not the holomorphy of section 90, not (599). It controls the cylinder ground law. It is now checked by another provider (Section 1). Theorems 235-243 are not.
5. The staged thread does not list (603) among its comparisons. Its README line 544 names "(1008), (1017), Theorem 524, (1667), (1675), Proposition 791, (1688), (2228)-(2229), (2443), (2567), and the separate slab argument (822)". A search of all 1,216 staged files for "Theorem 235", "Theorem 237", "Theorem 239", "Theorem 243", "(584)", "(590)", "(594)", "(603)" returned nothing. `TR42` line 139 reports "no matching derivation in the material found".
6. Consequence for the weakest-input question on November: the comparison for rule 13 (d) has three inputs, not two: (2567), (H-TR42) and (603). On one heat function, (2567) implies the power saving of (603) for every `C > 0` (by 2.5, F2), and (H-TR42) implies it for `C = C_*`. Both statements are subject to the identification in item 2, which I did not check. Neither converse is on record.

This finding is a record of what is on file. It is not a rejection test and it denies no credit.

### 2.4 (ii) October family: the transport has gaps. Verdict: GAP

The October consumer (Skeleton S10, row 2245) works on the periodic 4-torus of side `X_{N,P} = P d_N` with coupling `beta_{N,P}`, mesh limit first, then periods. It reads unbounded registered-field words. Row 2245 note (`LANE/library/cmteh-thermalport-astra62.md`): the expectation is "the **periodic** expectation" (section 2, "centering"); "No uniform sup norm of a family of insertions is used" (section 2, "PROVED" paragraph on `B_W`); estimate (1) uses the cutoff operator gap `rho <= e^{-ma}`, the wrap fraction `theta`, `S_X = Z_n - 1` and four-copy readings (section 3); the convergence that it needs is for tests "supported in the open separated configuration space" (section 4).

To make (H-TR42) a consumer on this family, four things are missing. None is supplied by the audited notes, by S6, or by row 2304.

- **(O1) Bounded marks for the October fields.** `TR42` (6) needs marks with `|F| <= 1` in a fixed box. The October tokens are `a^{-4}` times link polynomials. `GA30` line 61 clips a raw family only if `E[|F|^2 1_{|F|>b}] -> 0` uniformly, under the stationary cylinder law. This is an unreflected, coincident second moment. Row 2304 C5 (`LANE/library/cmtek-checkmixedgrowth.md` lines 153-179) is a growth bound for the continuum tables on diagonal-flat (zero-diagonal Schwartz) tests, per phase. It says nothing on coincident moments. The contact version is OPEN and unchecked (FINISH row 2316; row 2274: overlapping-support Wilson limits "remain open"). ARGUED: the clipping hypothesis is expected to fail, not only to be unproved. For a smeared degree-4 token `O(f) = a^4 sum_x f(x) O(x)`, the two-point function behaves like `r^{-8}` up to logarithms (compare (1965) on the November table), so `E O(f)^2` grows like `a^{-4}` up to logarithms. The November route avoids this with (599), where the error is measured across a positive separation and not in `L^2` of the law (`build.md` line 9885: "The distinction is that (600) measures the error across a *positive separation*"). No October analogue of (599) is on the lane record. I did not search the October repository itself.
- **(O2) Cylinder against torus.** `TR42` controls the cylinder ground law. The October tables are limits of periodic expectations. `TR42` (1) gives `D(P || Q) <= log Z_n`, which is small only if `Z_n -> 1`. (H-TR42) does not give `Z_n -> 1` (the `Z_2` example of 2.6 has `Z_n = 8`). `RF42` (5) lists `Z_{n/2} -> 1` as a separate premise, and S1a is what supplies it (row 2245, `S_X <= C e^{-cX/D}`). The November route needed its own construction of the cylinder table for this step (`build.md` Theorems 1139-1141, the sixteen-copy comparison). No October analogue is on record.
- **(O3) Parity.** `TR42` needs an even spatial side. `X_{N,P} = P d_N` must be even, or the cube must be changed, which changes the family that S6 certifies.
- **(O4) P2 and P3.** The October declarations cited by S10 (P2) are CITED, lane replay OPEN (Skeleton S6). P3 (positive rectangular transfer, dyadic contraction) is KERNEL for SU(2) (S12).

So on the October family the statement "(H-TR42), mesh first at fixed `P`, then `P -> infinity`, delivers MS2" is not proved. The first unproved step is (O1). Retained premises if (O1)-(O3) were supplied: P2, P3, and the totality and (F)-identification checks that S10 already carries (Contract line 132).
There is also no gain to expect on this family from the forward direction: by 2.5 (F1) the `TR42` window never exceeds the rate `m` that S10 already gives from S1a.

### 2.5 Strictly weaker, forward direction: do S1a and (2567) imply (H-TR42)?

Notation. `p(x_1,...,x_4) = log Z_beta(x_1 x_2 x_3 x_4)/(x_1 x_2 x_3 x_4)` on the periodic 4-torus with integer sides. `p_y = p(y,y,y,y)`. `Phi_2(y) = 16 log Z_beta(y^4) - log Z_beta((2y)^4) = 16 y^4 (p_y - p_{2y})`.

**Lemma S (PROVED by this checker, from S12 and positive rectangular transfer).** Let `beta > 0`, `D >= 3` and `Phi_2(D; beta) <= 1/100`. Then for all integers `D <= t <= X`, at the same `beta`,

`log Z_t(X^3) <= t X^3 (p_t - p_infinity) <= C_1 (X/t)^3 (7/10)^{t/(2D)}`, with `C_1 = 256/15750`.

Proof.
1. (Monotone pressure.) In each direction the transfer operator on a section with sides at least 3 is positive (input (I1) of the S12 proof, `LANE/library/cmte-contraction-opus.md`; P3 in the Skeleton). So `Z = sum_i lambda_i^x` with `lambda_i >= 0`, and `(1/x) log Z = log ||lambda||_x` does not increase in the period `x`. Hence `p` does not increase in any period. `p >= -12 beta`, so `p_infinity = inf p = lim p_y` exists.
2. (Heat as a pressure difference.) `Z_t(X^3) = Tr T^t / lambda_1^t` and `log lambda_1 = X^3 p(infinity, X, X, X)`. So `log Z_t(X^3) = t X^3 [p(t,X,X,X) - p(infinity,X,X,X)]`. By step 1, `p(t,X,X,X) <= p_t` (because `X >= t`) and `p(infinity,X,X,X) >= p_infinity`. This is the first inequality.
3. (Dyadic chain.) Put `s_k = Phi_2(2^k D)`. S12 (KERNEL, FINISH row 2344, checked row 2348) gives `0 <= s_{k+1} <= 70 s_k^2` whenever `s_k <= 1/100`. Since `70/100^2 <= 1/100`, induction gives `s_k <= 1/100` for all `k`, `s_{k+1} <= s_k`, and `70 s_k <= (70 s_0)^{2^k} <= (7/10)^{2^k}`.
4. (Cube at a dyadic side.) For `N = 2^k D`: `p_N - p_infinity = sum_{i>=0} s_{k+i}/(16 * 16^i N^4) <= s_k/(15 N^4)`.
5. (All sides.) For `N <= y < 2N`: `Phi_2(y) = 16 y^4 (p_y - p_{2y}) <= 16 y^4 (p_N - p_infinity) < (256/15) s_k`.
6. (Sum.) Let `2^k D <= t < 2^{k+1} D`. Then `p_t - p_infinity = sum_{j>=0} Phi_2(2^j t)/(16 * 16^j t^4) <= (256/15) s_k (1/(16 t^4)) (16/15) = 256 s_k/(225 t^4) <= 256 (7/10)^{2^k}/(15750 t^4)`. And `2^k > t/(2D)`. QED.

Rows 2245, 2260, 2274 hold the same chain for the cube `X = t` (`S_X <= C e^{-cX/D}`). Lemma S adds the spatial side `X > t`, which (H-TR42) needs.

**(F1) S1a implies (H-TR42), with a condition on `C_*` (PROVED).** Under S1a there is `r > 0`, and at each of its cutoffs a `D` with `3 <= D <= r d_N` and `Phi_2(D; beta_{N,P}) <= 1/100`. Take any even `X >= 2u >= D` at the same coupling, `a = 1/d_N`, `L = X a`, `tau = 2ua`. Lemma S with `t = 2u` and `t/(2D) >= tau/(2r)` gives, with `m = log(10/7)/(2r)` (the rate of S10),

`log Z_{2u} <= C_1 (L/tau)^3 e^{-m tau}`.

With `tau ~ C_* log L` this is `L^{3 - C_* m + o(1)}`. So:
- (H-TR42)(`C_*`, `delta`) holds at every S1a cutoff if `C_* >= (3 - delta)/m`. So this bound gives some `delta < 1` when `C_* > 2/m = 4r/log(10/7)`. If `C_* m >= 3` then `log Z_{2u} -> 0`.
- The condition is sharp for this kind of bound: Control A of Section 0 (one free mass `m`) has `log Z_{2u} = L^{3 - C_* m + o(1)}` exactly.
- The resulting `TR42` window is `(3 - delta)/C_* <= m`. It never exceeds the rate that S10 already gives. The implication costs nothing and gains nothing.
- It holds mesh by mesh, so it also holds mesh-first and on every diagonal.

**Lemma X (crossing bound; PROVED by this checker).** Let `p_4 >= 0` be symmetric in its four sides, let `log F(a; b,c,d) = abcd p_4(a,b,c,d)` with `F(x; L) = sum_i e^{x alpha_i(L)}`, `alpha_1(L) = max_i alpha_i(L) = L_1 L_2 L_3 p_3(L)`, `p_3 >= 0` not increasing in each side, and `M(x; L) = e^{-x alpha_1(L)} F(x; L)`. Then for `L = q u~` with an integer `q >= 1`,

`log M(u~; L^3) <= log M(u~; u~^3) - q^3 u~^4 p_3(L^3) + (q^3 - q^2) u~^4 p_3(u~,L,L) + (q^2 - q) u~^4 p_3(u~,u~,L) + q u~^4 p_3(u~^3) <= log M(u~; u~^3) + q^3 A_3(u~)`, `A_3(s) = s^4 p_3(s,s,s)`.

Proof. For any section, `F(q u~; .) = sum_i e^{q u~ alpha_i} <= e^{(q-1) u~ alpha_1} F(u~; .)`. Use the symmetry of `p_4` to make one long side the time, three times: sections `(u~,L,L)`, `(u~,u~,L)`, `(u~,u~,u~)`. The three steps add `(q-1) u~ alpha_1` of those sections, which are the three middle terms (the last with `q - 1`). Then `log F(u~; u~^3) = log M(u~; u~^3) + u~^4 p_3(u~^3)` and `log M(u~; L^3) = log F(u~; L^3) - q^3 u~^4 p_3(L^3)`. The coefficients of the `p_3` terms add to zero, as they must. The last inequality uses `p_3(L^3) >= 0` and the monotonicity of `p_3`. QED.

The lemma holds at every cutoff (integer sides, isotropic weight, positive transfer) and on the continuum representative. It is the rightmost bound of (5.16) in the row 2476 note (`LANE/library/link-cov-65-carbon.md` line 455, Theorem 5.3 (2)), and my derivation agrees with the proof given there. One defect of presentation in (5.16): the display chains "middle bound <= rightmost bound". That step is false in general (take `A_1 = A_2 = A_3 > 0`). Both are valid upper bounds for `log M`, and the proof in the note derives them separately, so nothing downstream is affected. Verdict on (5.16): HOLDS AFTER CORRECTION (read the last `<=` as "and also").

**(F2) (2567) implies (H-TR42)_Nov, with a condition on `C_*` (PROVED from CITED).** (2567) is `D(s/8, s^3) <= epsilon` for `s >= s_0`, with `D(t, L) = M(t)^2/M(2t) - M(t)M(2t)/M(3t)` (`build.md` lines 39823-39830). CITED from the proof of Theorem 2 (2) of the row 2473 note (`LANE/library/cube-attack-2567-carbon.md` lines 152-162; author Carbon; this step uses `build.md` Lemmas 502, 1206 and the proofs of Theorems 1204, 1207; not re-derived by me): under (2567) there are an integer `r >= 1`, an onset `p_0`, and `m_c = (1/(2 p_0)) log(1/(C_4 epsilon)) > 0` with, for `u >= p_0`: `|u alpha_i(u^3)| <= sqrt(C') e^{-m_c u/2}` for `i <= r`, and `D_4(u) = log F(u, u^3) -> log r`. Hence `A_3(u) = u alpha_1(u^3) <= sqrt(C') e^{-m_c u/2}` and `log M(u; u^3) <= D_4(u) <= log r + 1` for `u >= u_1`.
Take `q = ceil(s/(C_* log s))` and `u~ = s/q`. Then `u~ <= C_* log s`, `u~ = C_* log s (1 - o(1))`, and `M` does not increase in time. Lemma X gives

`log M(C_* log s; s^3) <= log M(u~; s^3) <= log r + 1 + sqrt(C') (1 + o(1)) (s/(C_* log s))^3 s^{-C_* m_c/2}`.

So (H-TR42)_Nov(`C_*`, `delta`) holds for all large `s` if `C_* >= 2(3 - delta)/m_c`. Some `delta < 1` needs `C_* > 4/m_c`. The factor 2 comes from the certified rate `e^{-m_c u/2}` of `A_3`. GUESSED: the true requirement is `C_* >= (3 - delta)/m` with `m` the gap, as in (F1). The `TR42` window then is at most `m_c/2`.

**(F3) (65).** The row 2476 note (lines 37-40) states that on the matched data an ordered ordinary representative passes (2567) if and only if (65*) holds. This is CITED there from FINISH rows 2466 and 2475; I did not re-derive it. With it, (65*) implies (H-TR42)_Nov under the same condition as (F2).

**Answer to "check the choice of `C_*` against `m`".** Both implications hold only for `C_*` large against the inverse rate: `C_* >= (3 - delta)/m` from S1a, `C_* >= 2(3 - delta)/m_c` from (2567). (H-TR42) with a fixed `C_*` chosen without knowledge of `m` is not implied. The hypothesis to compare is therefore "there is a `C_*` with (H-TR42)(`C_*`, `delta`)". This is harmless for the consumer, because any `C_*` gives a positive window. It also shows that the window carries no new rate information: `(3 - delta)/C_* <= m`.

### 2.6 Strictly weaker, converse: is there a member with (H-TR42) true and S1a, (2567), (65) false?

**Result: I have no such member. I found one member that separates (H-TR42) from S1a only, at the level ARGUED. The comparison with (2567) and (65) stays open.**

**K1 (what a counterexample must look like; PROVED, elementary).** Write `x_i = e^{-(s/8) E_i(s^3)}` (`x_1 = 1`) and `m_j = sum_i x_i^j = M(js/8; s^3)`. Then `D(s/8, s^3) = (m_1/m_2)(m_1 - m_2^2/m_3) = (m_1/m_2) min_c sum_i x_i (1 - c x_i)^2`. With `c = 1`, `m_2 >= 1`, and any `r >= 1`:

`0 <= D(s/8, s^3) <= m_1 [ sum_{i<=r} (1 - x_i)^2 + sum_{i>r} x_i ]`, `m_1 <= r + sum_{i>r} x_i`.

Suppose (H-TR42) holds on all large sides. Then `log M(s/16; s^3) <= log M(C_* log s; s^3) = o(s)`. If also, for some fixed `r` and `m > 0`, `s E_r(s^3) -> 0` and `liminf E_{r+1}(s^3) >= m`, then `sum_{i>r} x_i <= e^{-(s/16)(3m/4)} M(s/16; s^3) -> 0` and `sum_{i<=r} (1 - x_i)^2 <= r (s E_r/8)^2 -> 0`. So `D(s/8, s^3) -> 0` and (2567) holds at every tolerance. (This is the implication (C3) to (C1) of the row 2473 note, lines 165-169, and its variational identity, line 17, both re-derived; it uses no matched-family input.) The same bound with `r = r(s)` growing shows that a growing number of nearly degenerate levels does not break (2567) either, as long as `log r(s) = o(s)` and the splittings are `o(1/(s r(s)))`.
Consequence: a member with (H-TR42) true and (2567) false needs cube levels at energies of order `1/s` (neither `o(1/s)` nor bounded below), on arbitrarily large cubes. `TR42` (7) does not forbid them: it bounds local spectral weight on `[e_0, E]` for fixed `e_0 > 0` only. Such levels belong to global modes with no gap in units of the side. I know them only together with massless fields (Control B; photons and flux sectors of U(1) in the Coulomb phase), and there (H-TR42) fails.

**The examined member: `G = Z_2` at large `beta` (deconfined phase).** `G = {+1, -1}` in `U(1)`, weight `prod_p exp(-beta(1 - U_p))`, normalized counting measure, `a = 1`, sides `s -> infinity`, `beta` fixed and large. It is in the class of `TR42` by 1(b) (connectedness is not used).
- (E1) PROVED. `Z_beta(D^4) = 2^{-3V+3} Xi(D)`, `V = D^4`, `Xi(D) = sum over exact plaquette configurations omega of e^{-2 beta |omega|} >= 1`. Proof: `U -> dU` is a homomorphism of `Z_2^{4V}`; its kernel is the set of flat configurations, of size `2^{V-1} * 2^4` (gauge orbit times `H^1(T^4; Z_2)`); a frustrated plaquette costs `e^{-2 beta}`.
- (E2) PROVED. `Phi_2(D) = 45 log 2 + 16 log Xi(D) - log Xi(2D)`. (`16(-3V + 3) - (-48V + 3) = 45`.)
- (E3) ARGUED. For large `beta`, `|16 log Xi(D) - log Xi(2D)| <= 1` for all `D >= 3`: the low-temperature polymer expansion converges (polymers are connected sets of frustrated plaquettes with activity `e^{-2 beta |gamma|}`), the bulk terms cancel in this combination, and the rest comes from clusters of size at least `D`. I did not write the convergence proof. With it, `Phi_2(D) >= 45 log 2 - 1 > 30` for every `D >= 3`, so S1a fails for every `r`.
- (E4) ARGUED. The transfer operator on `s^3` has eight lowest levels (three `Z_2` flux labels) split by `O(e^{-c beta s^2})`, and then a gap `m_g` of order `8 beta`. So `log Z_t(s^3) = log 8 + O(s^3 e^{-m_g t})`. (H-TR42) holds with `delta = 0` for `C_* >= 3/m_g`, and the local fields are gapped. The multiplicity is 8: the detector works above the whole kernel, as `TR42` line 110 says.
- (E5) By K1 with `r = 8`, `D(s/8, s^3) -> 0`: (2567) HOLDS in this member. This agrees with FINISH row 2468: "TQFT satisfies it and shows H5 is needed for nontriviality". (65) is written for SU(2) quaternion channels; through the sandwich (66) the analogous number tends to `log 8`, so `log p - B -> infinity` and the (65*) form holds as well.

So this member has (H-TR42) true, S1a false, (2567) true, (65*) true. It is not the counterexample that the task asks for, and it is not verified: (E3) and (E4) are ARGUED.

**Other candidates, all negative.** Strong coupling at any compact `G`: all four conditions hold. U(1) at large `beta`, free massless fields, CFT-like members: (H-TR42) fails (`log M(C_* log s; s^3)` is of order `s^3/log^3 s`). Finite groups with more sectors, first-order coexistence, or a sub-exponentially growing ground degeneracy: (2567) holds by K1. Fracton-like ground degeneracy `e^{cs}`: (H-TR42) fails at `delta = 1` (not `o(s)`).

**Quantifiers (remark).** (H-TR42) is needed only along one sequence of sides. (2567) asks for all `s >= s_0`. S1a is cofinal in the period. A member whose heat function oscillates in the side could separate them, but I know no such member, and on the matched family the row 2473 note (Theorem 2 (1), CITED) excludes `limsup D` in `(0, epsilon_dich]`.

**Verdict on strict weakening (contract section 0.0).**
- Forward ("O implies N"): HOLDS. S1a implies (H-TR42) (PROVED, (F1)); (2567) implies (H-TR42)_Nov (PROVED from CITED, (F2)); (65*) through the cited equivalence (F3). In each case `C_*` must be chosen against the rate.
- Converse fails for O = S1a: ARGUED only, on a `Z_2` member, not on an SU(2) matched trajectory. The contract says "a comparison on another family shows no strict weakening"; and on the October family (H-TR42) has no proved consumer yet (2.4). So no strict weakening against S1a is established on the family where S1a lives.
- Converse fails for O = (2567) or (65): NOT SHOWN. No counterexample exists on the record or in this check, and K1 shows that the obvious candidates cannot work. By the contract, "A missing proof of the converse leaves the comparison open, and N is then not shown strictly weaker".
- A member where S1a, (2567) and (65) all fail while (H-TR42) holds with gapped local fields: NOT PRODUCED.
- What is established: on the November family (H-TR42)_Nov is a valid alternative input of the same reduction (Proposition T), implied by (2567), with a smaller certified rate. It is not shown to be weaker, and by 2.3 it is not the weakest heat input on that record.

### 2.7 Task 2 verdicts

| Item | Verdict |
|---|---|
| Mesh-first order (`a_N -> 0` at fixed even cube, then `L -> infinity`) for `TR42` | HOLDS (Remark D); `Z_{n/2}` limit not needed |
| S1f consumer on the November family | HOLDS, conditional: Proposition T at the scope of `build.md` Theorem 1153; retained premises H1-H5 and the cylinder machinery (2.2) |
| MS2 delivered | NO. Conditional on H1-H5 (H2 unreplayed, H5 all-orders identification open) and on unverified upstream `build.md` theorems |
| Newness of the consumer on the record | NOT NEW in kind: `build.md` Theorem 243 / (603) is a prior consumer of a weaker power saving (same provider as the audited notes, no cross-provider check, not verified here). `TR42` is new as an unconditional finite-cutoff inequality and gives the full edge |
| S1f consumer on the October family | GAP. First unproved step (O1): bounded marks for the unbounded registered tokens; then (O2) cylinder against periodic tables, (O3) parity |
| Forward implications | HOLD: `C_* >= (3 - delta)/m` (S1a), `C_* >= 2(3 - delta)/m_c` ((2567), (65*)) |
| Converse fails (strictness) | NOT ESTABLISHED. S1a: ARGUED on a `Z_2` member only. (2567), (65): open. No verified counterexample |

---

## 3. Task 3: `RH41` (1)-(2) and the physical scale of the `MC35` first crossing

Sources read in full for this section (staged thread, `followup/`): `rh41.md` (52 lines), `arms39.md` (48 lines), `matching35.md` section 4, `independent27.md` `BL27.1`-`BL27.3`, `frames15.md` lines 3-30 (tree and path definitions), and the scripts `arms39.py`, `rh41.py` with their logs. Scope: `RH41` (1)-(2) and the proof paragraph "Longer rays and the degree-two coefficient" (`rh41.md` lines 5-31). Not in scope and not checked: `RH41` (3) ("Sharp conditional scale"), the upper end of `MC35` (11) and of `AR39` (1), and the existence of the first crossing, which depends on that upper end.

### 3.0 The object

`MC35` section 4 (`matching35.md`): dyadic `m`, even spatial side `n`, `n/m^2 -> infinity`, bridges `b_m -> infinity`, `b_m = o(m)`. Two four-dimensional dyadic tree cells of side `m` face each other across a straight bridge of `b_m` links in direction 1; the roots are the two ends of the bridge. `X`, `Y` are the packet sums in the two root frames: `X = sum_v f_v Ad(path(root -> v)) [sqrt(beta) Im U_p(v)]`. `v(x) = int_{S^2} p sin(eta p.x) dp`, `F = v(X) . Ad(U_bridge) v(Y)`, `|F| <= 1`. `W` is an average of translates of `F`. `Delta = prod_{i=1}^3 (1 - U_i^m)^2/4`, `D = (1 - U_0^m) Delta W`, and `q_m(beta) = P[(J_0 D) D] >= 0` is the reflected norm squared under the Perron cylinder law.

### 3.1 Conditional independence of the selected links. Verdict: HOLDS (PROVED)

Selected set `I` in one term of the expansion (`rh41.md` line 25): at each of the four packet roots (two cells in each of the two copies of `F`, one copy reflected), the links of all four inward rays with lesser endpoint depths `2, ..., floor(rho m/2) - 1`, that is `k_m = floor(rho m/2) - 2` links per ray; and all `b_m` links of both straight bridges.

`BL27.1` (`independent27.md` lines 9-13) needs: no plaquette contains two members of `I`. Then, given all other links, the members of `I` are independent with densities `exp(R_e Re(A_e^{-1} U))/Z(R_e)`, `0 <= R_e <= 6 beta`. I re-derived this: if each plaquette holds at most one selected link, the action is a sum of terms each linear in one selected link with a coefficient made of exterior links; the coefficient is `beta` times a sum of six unit quaternions. PROVED.

The geometric facts, each checked by hand:
- R1 (collinear links). Two links on one straight line share no plaquette: a plaquette has two links in each of two directions, and its two parallel links lie on different lines. This covers each ray and each bridge.
- R2 (two rays at one root). Two perpendicular links of one plaquette share a vertex. Ray links on different axes at depth at least 1 share no vertex, because the axes meet only at the root. So no plaquette holds links of two rays. The note deletes depths 0 and 1; deleting depth 0 alone is enough.
- R3 (ray against the bridge at its own root). A perpendicular ray: same argument as R2, the bridge being a fifth axis through the root; the ray starts at depth 2. The collinear ray points away from the bridge and lies on the same line: R1.
- R4 (different packets). The two cells of one copy are separated by the bridge, `b_m -> infinity`. The two copies are in disjoint time slabs: the cells are in times `[2m, 3m]` up to shifts in `[0, epsilon m]` and one time shift by `m`, and the reflected copy is at negative times. The distance is of order `m` (at least `2m - 1` in either reading of the direction of the time shift).
- R5 (one full marked segment per active path). The root is a corner of the cell. Every active basepoint `x` has all root coordinates in `[rho m, m - rho m]`. The axis-ordered dyadic path takes bit levels from the top down, and at each level the axes in order (`arms39.py`, `ray_counts`). Its first run is along one axis and has length `2^{k_0}`, the top bit of the largest coordinate, so `2^{k_0} > rho m/2`, that is `2^{k_0} >= floor(rho m/2) + 1`. The run covers depths `0, ..., 2^{k_0} - 1`, which contain the marked depths `2, ..., floor(rho m/2) - 1`. After this run the coordinate on that axis is at least `2^{k_0}` and never decreases, so the path never meets the other three axes through the root again, and any later step on the first axis is beyond the marked depths.
- R6 (faces). A plaquette at an active basepoint has all its links at distance at least `rho m - 1` from the four axes through the root. It holds no marked link.
- R7 (who depends on what). Given the exterior: `X` depends on the four ray segments at its own root only, as `X = sum_{j=1}^4 Ad(H_j) X_j` with `X_j` exterior-measurable and `H_j` = fixed two-link prefix times the ordered product of the `k_m` selected links of ray `j`. `Y` likewise at the other root. `U_bridge` is the ordered product of the `b_m` selected bridge links. The six groups of one term (four packets, two bridges) use disjoint sets of selected links.

Finite guide (not a proof step): my own enumeration `scratch/rh41_geom.py` (independent of `arms39.py`) builds the selected set for one copy and counts selected links per plaquette, and walks dyadic paths. Output `scratch/rh41_geom.out`: maximum 1 selected link per plaquette for `m = 32, 64, 128` (with depth 0 kept the maximum is 2; with depth 1 kept it is still 1); every tested path (416 per case, including the corner cases of the margin) uses exactly one full marked ray at its start; all four axes occur.

### 3.2 The Bessel ratio. Verdict: HOLDS (PROVED)

`BL27.1` (`independent27.md` lines 15-32), re-derived:
- `integral D_l(Q) e^{R Re Q} dQ / Z(R) = c_l(R) Id`, `c_l = I_{l+1}/I_1`, by Schur and the class density `2 sin^2(theta)/pi`. PROVED: `chi_l(theta) sin^2(theta) = [cos(l theta) - cos((l+2) theta)]/2`, so the scalar before normalization is `(I_l - I_{l+2})/(l+1) = 2 I_{l+1}/R` (the recurrence `I_{nu-1} - I_{nu+1} = 2 nu I_nu/R`), and the `l = 0` value is `2 I_1/R`.
- `I_j(R) = (R/2)^j/(sqrt(pi) Gamma(j + 1/2)) int_{-1}^{1} e^{Rt} (1 - t^2)^{j - 1/2} dt`. Then `b_j = I_{j+1}/I_j = (R/(2j+1)) E_j(1 - t^2)` (from `Gamma(j + 3/2) = (j + 1/2) Gamma(j + 1/2)`), and integration by parts gives `b_j = E_j t`. PROVED.
- `1 - t^2 <= 2(1 - t)` on `[-1, 1]`, so `(2j+1) b_j <= 2R(1 - b_j)`, that is `b_j <= 2R/(2R + 2j + 1)`. PROVED.
- `c_l(R) = prod_{j=1}^{l} b_j <= prod_{j=1}^{l} 2R/(2R + 2j + 1)`. For `l >= 2` keep the factors `j = 1, 2`; the others are at most 1; each factor increases in `R`. At `R <= 6 beta`: `c_l(R) <= (12 beta)^2/((12 beta + 3)(12 beta + 5)) = h_beta`. At `R = 0`, `c_l = 0`. PROVED.

Remarks. The bound holds for every `l >= 2`; evenness is not used here. Evenness is used only to exclude `l = 1`. And `h_beta <= (4 beta/(4 beta + 1))^2`, the per-link factor of `AR39` in degree two, so (1) is consistent with `AR39` (3) and sharper.
Floating-point guide (not a proof step): `scratch/rh41_bessel.py`, own quadrature and series, `l = 1..12`, `beta` from 0.05 to 200; all inequalities hold; output `scratch/rh41_bessel.out`. A first version of this script printed a meaningless ratio at tiny `R` (float noise in the quadrature); I replaced the quadrature by the positive series for `R <= 40` and reran it.

### 3.3 From the rays to (1). Verdict: HOLDS (PROVED)

Line by line (`rh41.md` line 31):
1. "the conditional segment convolution has norm at most `h_beta^{k_m}` on central-sign-invariant mean-zero functions, even with the fixed prefix". For `psi` on SU(2) put `(C psi)(g) = E[psi(H^{-1} g) | exterior]`. On the degree-`l` block `C` multiplies by the matrix `E[D_l(H)]^*`, and `E[D_l(H)] = D_l(prefix) prod_i c_l(R_i) D_l(A_i)` has norm `prod_i c_l(R_i)`: the prefix and the modes `A_i` are unitary, and a link traversed backward gives an adjoint. Central-sign invariance leaves even `l` only, mean zero removes `l = 0`. So by Peter-Weyl the `L^2`(Haar) norm of `C` on that subspace is at most `max_{l >= 2} prod_i c_l(R_i) <= h_beta^{k_m}`. HOLDS.
2. "each conditional adjoint bridge mean costs `h_beta^{b_m}`". The adjoint is `D_2`; the mean of the ordered product of `b_m` independent links is the product of the means; norm at most `h_beta^{b_m}`. HOLDS.
3. "write `p = Ad_g p_0` with `g` Haar. The phase factors over the rays". With R7: `p . X = sum_j (Ad(H_j^{-1} g) p_0) . X_j`, so `e^{i eta p.X} = prod_j psi_j(H_j^{-1} g)`, `psi_j(g) = exp(i eta (Ad(g) p_0) . X_j)`. The `H_j` are independent given the exterior, so the conditional mean is `prod_j phi_j(g)`, `phi_j = C_j psi_j`. HOLDS.
4. "Each `sin(eta p . X_i)` lies in this mean-zero subspace and has second norm at most one". It depends on `g` through `Ad(g)`: central-sign invariant. `p` is uniform on the sphere and the sine is odd: mean zero. HOLDS.
5. "The imaginary part of the product of the four averaged phases costs at most `4 h_beta^{k_m}` in second norm by telescoping against the conjugate". `|phi_j| <= 1`. `prod phi_j - prod conj(phi_j) = sum_j (prod_{i<j} phi_i)(phi_j - conj(phi_j))(prod_{i>j} conj(phi_i))`, so `|Im prod phi_j| <= sum_j |Im phi_j|` pointwise. `Im phi_j = C_j(Im psi_j)` because the conditional law is real. So `||Im prod_j phi_j||_2 <= 4 h_beta^{k_m}`. HOLDS.
6. "Pair with `u . p` ..., using its second norm `1/sqrt 3` or its first norm `1/2`". `u . E[v(X) | exterior] = int (u . Ad(g) p_0) Im prod_j phi_j(g) dg`. Cauchy-Schwarz with `int (u.p)^2 dp = 1/3`, or the trivial bound `|Im prod| <= 1` with `int |u.p| dp = 1/2`. So `|E[v(X) | exterior]| <= min(1/2, 4 h_beta^{k_m}/sqrt 3)`. HOLDS.
7. "The four independent packets, two independent bridges and filter coefficient sum four give (1)". By R7 the conditional expectation of one term `(J_0 F') F''` is the product of six conditional means, so it is at most `h_beta^{2 b_m} min(1/2, 4 h_beta^{k_m}/sqrt 3)^4` in absolute value, for every exterior. The expansion of `P[(J_0 D) D]` has total absolute coefficient `2 * 2 = 4`: shift averages have mass 1, the spatial filter has absolute sum 1, the time difference has absolute sum 2, and the form is bilinear. This agrees with `MC35` (10) and `AR39` (2). HOLDS.
8. "which passes to the Perron limit". The bound is uniform in the time period and `F` is bounded and local; the Perron vector is simple. HOLDS.

Result: for all large `m` and all `beta >= 0`: `0 <= q_m(beta) <= 4 h_beta^{2 b_m} min(1/2, 4 h_beta^{k_m}/sqrt 3)^4`. This is `RH41` (1). "Large `m`" means `k_m >= 1`, `b_m >= 1`, and the margins of R4-R6.

### 3.4 From (1) to (2). Verdict: HOLDS (PROVED)

- (1) gives `q <= 1/4` (trivial branch) and `q <= (1024/9) h_beta^{4 k_m + 2 b_m}`. So `log(1024/(9q)) >= log(4096/9) > 0` and `(4 k_m + 2 b_m) log(1/h_{beta_m}) <= log(1024/(9q))`.
- `h_beta < 1` increases in `beta`. If `beta_m <= B` on a subsequence, the left side tends to infinity. So `beta_m -> infinity`.
- `log(1/h_beta) = log(1 + 1/(4 beta)) + log(1 + 5/(12 beta))`, and `x - x^2/2 <= log(1 + x) <= x`, so `2/(3 beta) - 17/(144 beta^2) <= log(1/h_beta) <= 2/(3 beta)`. This is the note's `log h_beta = -2/(3 beta) + O(beta^{-2})`.
- Hence `beta_m >= (2/3)(4 k_m + 2 b_m)(1 - 17/(96 beta_m))/log(1024/(9q))`, and `4 k_m >= 2 rho m - 12`. So `liminf beta_m/m >= 4 rho/(3 log(1024/(9q))) > 0`. This is `RH41` (2).
- The factor against `AR39`: the exponent coefficient of `rho m/beta` is `4 * (1/2) * (2/3) = 4/3` here and `8 * (1/8) * (1/4) = 1/4` in `AR39` (3). The ratio is `16/3`, as the note says. Four times from the longer rays, `4/3` from the degree-two Bessel factor.

(2) holds for every sequence with `q_m(beta_m) = q > 0`, not only for a first crossing. It does not need the crossing to exist.

### 3.5 What `beta_m >= c m` means on the asymptotic-freedom trajectory

Dictionary (ARGUED: this is the standard two-loop perturbative relation, the one the brief states; it is not a theorem about the lattice theory). With `beta = 4/g^2` and `b_0 = 11/(24 pi^2)`: `a Lambda = exp(-(3 pi^2/11) beta)` up to a power of `beta`. So a family that keeps the cell of `m` sites at a fixed physical size has `beta(m) = (11/(3 pi^2)) log m (1 + o(1))`, about `0.3715 log m`.

1. **On the asymptotic-freedom trajectory the `MC35` probe dies (PROVED from (1)).** If `beta_m = o(m)`, then `q_m(beta_m) <= (1024/9) exp(-(4 rho m/(3 beta_m))(1 + o(1))) -> 0`. With `beta_m = (11/(3 pi^2)) log m`: `q_m <= exp(-(4 pi^2 rho/11)(m/log m)(1 + o(1)))`, smaller than every power of `a = 1/m`. So `q_m(beta_m) = q > 0` cannot hold there. The unsmoothed reflected norm (9) of `MC35` cannot be normalized on a logarithmic coupling trajectory. `AR39` line 7 says the same: "this test cannot calibrate a logarithmically growing coupling".
2. **At a crossing the physical size is zero (ARGUED through the dictionary).** With `c = 4 rho/(3 log(1024/(9q)))` and `beta_m >= c m (1 - o(1))`, the dictionary gives `a_m Lambda <= exp(-(3 pi^2/11) c m (1 - o(1)))`. The cell has physical side `m a_m <= m exp(-kappa m (1 - o(1))) Lambda^{-1}`, `kappa = 4 pi^2 rho/(11 log(1024/(9q)))`. The whole support of the mark (order `m` sites in each of the four directions, bridge and time buffer included) has physical four-volume at most `C m^4 exp(-4 kappa m (1 - o(1))) Lambda^{-4}`. Both tend to zero exponentially fast in `m`, that is faster than every power of the bookkeeping mesh `1/m`.
3. **Plain statement.** The unit `a = 1/m` of `MC35` section 4 is a bookkeeping unit. It is not a physical unit of the SU(2) theory. Any coupling sequence on which the first crossing (or any crossing at a fixed positive level `q`) happens grows at least linearly in `m`, while asymptotic freedom allows only `log m` at fixed physical size. So the `MC35` first crossing cannot realize a non-zero physical volume in `Lambda_YM^{-1}` units. Read through the dictionary, the renormalized coupling `g^2` at the scale of the cell is at most about `4/(c m) -> 0`: the crossing family looks at the theory at vanishing physical distance, in the asymptotically free regime. This agrees with the notes' own cautions: the high-end comparison value `q_*` is Gaussian, the comparison "is gapless" (`matching35.md` section 5), and the upper bound "does not establish an interacting limit there" (`arms39.md` line 7).
4. The spatial side `n` is free above `m^2`, so the torus can be made physically large. That does not help: the probe itself has vanishing physical size.
5. Consequence for use (not a rejection test): results stated "at the calibrated coupling" of `MC35` section 4, for example the lower heat estimate (12) there, are statements about this non-physical unit. They cannot be moved to the matched family of Task 2 without a new argument.

### 3.6 Task 3 verdicts

| Item | Verdict |
|---|---|
| Conditional independence of the four depth-`k_m` rays at each root and the two straight bridges under `BL27.1` | HOLDS (PROVED; R1-R7). Deleting depth 0 is necessary, deleting depth 1 is spare |
| `c_l(R) <= h_beta` for even `l >= 2`, `R <= 6 beta` | HOLDS (PROVED; true for all `l >= 2`) |
| `RH41` (1) | HOLDS (PROVED; checked line by line) |
| `RH41` (2), constant `4 rho/(3 log(1024/(9q)))`, factor `16/3` over `AR39` | HOLDS (PROVED) |
| `RH41` (3), upper end of the crossing, existence of the crossing | not checked (out of the task's scope) |
| Physical scaling | NEGATIVE: `beta_m >= c m` is off the asymptotic-freedom trajectory `beta ~ (11/(3 pi^2)) log m`; on that trajectory `q_m -> 0` (PROVED from (1)); the first crossing has zero physical volume in `Lambda_YM^{-1}` units (ARGUED through the two-loop dictionary) |

Credit at proved scope: `BL27.1`, `AR39` (3) lower side, and `RH41` (1)-(2) are valid finite-cutoff statements for 4D Wilson SU(2) at every `beta >= 0`. `MC35` (10) is confirmed and sharpened by them. They show a real property of the unsmoothed tree-packet probe: its links are erased by the conditional single-link laws unless `beta` grows linearly in the cell size.

---

## 4. Separate verdicts

| Task | Item | Verdict |
|---|---|---|
| 1(a) | `TR42` section 1, (1)-(3) | HOLDS |
| 1(b) | `DT40` section 2, `NT39` section 1, `GA30.3`, `TR42` (4)-(5); extension to every compact `G` in `U(m)` | HOLDS (connectedness is not used) |
| 1(c) | `ET41` section 2 (3), `TR42` (6)-(7), the window `(0, (3 - delta)/C_*)` above the whole kernel under (H-TR42) | HOLDS |
| 1(d) | `BF42` sections 1-3, `QB42`, `RF42` (1)-(5) | HOLDS (conditional statements) |
| 2, consumer validity | November: mesh-first transport of (H-TR42) | HOLDS as a conditional S1f consumer (Proposition T), premises H1-H5 retained; MS2 not delivered; not new in kind on the record (`build.md` Theorem 243 / (603), unverified) |
| 2, consumer validity | October: mesh-first transport of (H-TR42) | GAP; first unproved step (O1) |
| 2, strict weakening | forward: S1a, (2567), (65*) imply (H-TR42) | HOLDS, with `C_* >= (3 - delta)/m` (S1a) and `C_* >= 2(3 - delta)/m_c` ((2567), (65*)) |
| 2, strict weakening | converse fails | NOT ESTABLISHED: no verified counterexample; S1a separated only at the level ARGUED and on a `Z_2` member; (2567) and (65) open. (H-TR42) is not shown strictly weaker |
| 3, `RH41` | conditional independence, Bessel ratio, (1), (2) | HOLDS |
| 3, physical scaling | first crossing against asymptotic freedom | NEGATIVE: `beta_m >= c m`; on `beta ~ (11/(3 pi^2)) log m` the probe norm tends to zero; no non-zero physical volume in `Lambda_YM^{-1}` units |

None of these findings is a rule 14 rejection test. None is used to reject a route. The negative items say what is not yet proved or not yet shown.

## 5. Credit at proved scope

- `TR42` (1)-(7), `DT40` section 2, `NT39` section 1, `GA30.3`-`GA30.4`, `ET41` (3): valid finite-cutoff inequalities at every `(a, n, beta)`, for every compact `G` in `U(m)`. They give, under (H-TR42), a gap for matched bounded local words above the whole kernel, with the sharp edge `(3 - delta)/C_*` (sharp against Control A).
- `AX42` (1)-(2), `PL42` (6), `BF42` (1)-(3), `QB42` (1)-(5), `RF42` (1)-(5): valid conditional statements (Section 1(d)).
- `BL27.1`, the lower side of `AR39` (3), `RH41` (1)-(2), and through them `MC35` (10): valid finite-cutoff statements at every `beta >= 0`.
- Cited results that this check re-derived in part: the implication (C3) to (C1) and the variational identity of the row 2473 note; the rightmost bound of (5.16) of the row 2476 note (with the presentational correction in 2.5).
- New in this check, each PROVED by hand by this checker: Remark D; Proposition T (relative to the cited `build.md` theorems and H1-H5); Lemma S; Lemma X; (F1), (F2); K1; the identity (E2) for `Z_2`.
- `TR42` is the first cross-provider-checked form of the short-heat detector. `build.md` sections 91-96 hold an earlier form on the periodic matched family by the same author lineage; they are not checked by another provider.

## 6. Record of this check

Who checked what. One checker: Claude Fable 5.2 (Anthropic). All of Sections 0-3 are by this one model, so they are not independent of each other. This is a targeted check and not an audit. The audited notes are by OpenAI GPT-6.3-Astra (and GPT-6.2 for `BL27`), so the check is cross-provider for them. The lane notes that I cite (rows 2245, 2468, 2469, 2472, 2473, 2476) are by other models; I name each where I use it.

Checks run, with results.
1. Own control test (Section 0), written before the target notes were opened. Guide numerics `scratch/control.py`, output `scratch/control.out`: consistent with the hand formulas.
2. Hand re-derivation of Task 1(a)-(d), line by line: all hold. Finite guide `scratch/rf42_disjoint.py` for `RF42` (3), output `scratch/rf42_disjoint.out`: 0 overlaps.
3. Task 2: hand proofs of Remark D, T2-T4, Lemma S, Lemma X, K1, (E1)-(E2). Searches: FINISH rows 1-2476 for a cross-provider check of `build.md` sections 82-99: none found. All 1,216 staged thread files for a citation of Theorems 235-243 or (603): none found.
4. Task 3: hand check of every line of `rh41.md` lines 5-31. Guides: `scratch/rh41_geom.py` (own enumeration; passes), `scratch/rh41_bessel.py` (own numerics; passes after I fixed a float-noise defect in my first version).
5. Lean. File `scratch/Check2479.lean` (17 theorems: the exact rational arithmetic of Lemma S, of (E1)-(E2), of the `RH41`/`AR39` constants and of the asymptotic-freedom coefficient; denominators cleared over Nat; plain `decide`, one proof term; no `native_decide`, no `sorry`). Run on the Mac mini in my own folder under the lean-replay directory, as the process appendix prescribes, with `~/.elan/bin/lean -j1 -M 4000`, toolchain pinned to Lean 4.36.0 by a `lean-toolchain` file (the default toolchain there is 4.37.0). Free memory before the run: 79 percent. Exit code 0. Output, verbatim (also in `scratch/Check2479.out`):

```
'Check2479.s12_stays_small' does not depend on any axioms
'Check2479.s12_ratio' does not depend on any axioms
'Check2479.lemmaS_fifteenth' does not depend on any axioms
'Check2479.lemmaS_256' does not depend on any axioms
'Check2479.lemmaS_constant' does not depend on any axioms
'Check2479.z2_constant' does not depend on any axioms
'Check2479.z2_bulk' depends on axioms: [propext]
'Check2479.z2_flat_count_example' does not depend on any axioms
'Check2479.rh41_1024_9' does not depend on any axioms
'Check2479.rh41_quarter' does not depend on any axioms
'Check2479.rh41_log_positive' does not depend on any axioms
'Check2479.rh41_two_thirds' does not depend on any axioms
'Check2479.rh41_second_order' does not depend on any axioms
'Check2479.rh41_coeff' does not depend on any axioms
'Check2479.ar39_coeff' does not depend on any axioms
'Check2479.rh41_improvement' does not depend on any axioms
'Check2479.af_coeff' does not depend on any axioms
```

   These are one-line integer identities. They certify arithmetic only. The Lean file proves none of the lemmas.

Not done, stated plainly.
- I did not replay or verify the upstream `build.md` theorems (212, 913-943, 1139-1147, the second half of 1153, 1204), nor H1-H5. Proposition T is relative to them.
- I did not verify `build.md` Theorems 235-243. The inventory finding in 2.3 rests on a reading of their statements and of the proof of Lemma 233.
- I did not open the October repository. The October verdict rests on the lane record (rows 2245, 2274, 2304, 2316, the Skeleton).
- (E3) and (E4) of the `Z_2` example are ARGUED, not proved.
- `RH41` (3), the upper ends of `MC35` (11) and `AR39` (1), and the existence of the first crossing were not checked.
- The asymptotic-freedom dictionary in 3.5 is the standard two-loop relation. It is not a theorem here.
- Floating-point runs and finite enumerations are guides. No proof step uses them.

Files. Everything I wrote is under `~/ym4d-lead/check-2479/` (`check.md` and `scratch/`), plus the copy of `Check2479.lean` and a `lean-toolchain` file in my own folder `check-2479-fable` under the lean-replay directory on the Mac mini's SSD. I edited no repository. I committed, pushed and posted nothing.

RESULT: PROVED or CHECKED line by line by Claude Fable 5.2 (one checker, not an audit): Task 1(a)-(d) all HOLD (`TR42` (1)-(7) as finite-cutoff inequalities for every compact `G` in `U(m)`, `ET41` (3), `BF42`/`QB42`/`RF42` (1)-(5)); Task 2: the mesh-first order costs nothing for `TR42` (Remark D) and gives on the November matched family a conditional S1f consumer (Proposition T: `build.md` Theorem 1204 with (2567) replaced by (H-TR42) and rate `(3 - delta)/C_*`, premises H1-H5 retained), and S1a implies (H-TR42) for `C_* >= (3 - delta)/m` (Lemma S) while (2567) and (65*) imply it for `C_* >= 2(3 - delta)/m_c` (Lemma X with the cited row 2473 proof); Task 3: `RH41` (1)-(2) HOLD, including the conditional independence of the rays and bridges and `c_l(R) <= h_beta`. FAILED or negative: the October transport has a GAP (no bounded marks for the unbounded October tokens, cylinder law against periodic tables, parity); strict weakening is NOT established (no verified counterexample; the deconfined `Z_2` member separates (H-TR42) from S1a only, at the level ARGUED, and it passes (2567) and (65*); the comparison with (2567) and (65) is open); the consumer is not new in kind on the record (`build.md` Theorem 243 with (603), same author lineage, unverified, already turns any short-heat power saving into a gap); MS2 is not delivered; the `MC35` first crossing has `beta_m >= c m`, so it is off the asymptotic-freedom trajectory `beta ~ (11/(3 pi^2)) log m`, where the probe norm tends to zero, and it has no non-zero physical volume in `Lambda_YM^{-1}` units. FIRST UNPROVED STEP: (H-TR42) itself on the matched SU(2) family, that is `log M(C_* log L; L^3) <= L^{delta + o(1)}` with `delta < 1` at one `C_*` along one sequence of even cubes; upstream of it H2 has no Lean replay and the all-orders identification in H5 is open; on the October family the first unproved step is (O1).
