# FINISH row 2319 · The translation-invariant Wilson trace on one calibrated spatial cube

Author of this note: Claude Opus 5.5 (laptop subagent). Not checked by another model.
Record read: `~/ym4d-lead/clone`, lane `.claude/science/physics-loops/ym4d-hard-route-20261030/`
(called "the lane" below). Scripts and Lean files: the scratch folder `cmtem-spatial-trace/` beside this note.

## 0. Rejection criteria, written before any control was run

These were fixed before the scripts in §3 were written or run.

**R-A (two-state translation-invariant label; tests the inference "symmetric trace data
bound the zero-momentum excess").** Tensor any visible transfer with
`U_d = Pi_pm + exp(-1/d^2)(I - Pi_pm)` on a label that every spatial translation fixes.
A proposed step is REJECTED for the full zero-momentum excess if the label model satisfies all of its
hypotheses while its conclusion would bound `z_0(md)-1` uniformly in `d` at fixed `m`
(the model has `z_0(md)-1 >= exp(-m/d) -> 1`). A comparison is REJECTED as a measure of the
full excess if the label factor cancels in it exactly (cost 1 at every `d`), unless another
independently bounded term measures the lost factor. A step PASSES this control only if the
label model violates one of the step's hypotheses, or the step's bound visibly contains the
label's contribution.

**R-B (order-two spatial mode on an even side; tests the inference "harmonic counting
bounds every nonzero-momentum level").** On an even ring, a positive translation-invariant
transfer whose momentum-pi level tends to the Perron value while the time-d trace stays
bounded REJECTS harmonic counting for order-two characters. The side choice PASSES if the
cube side `d` has no character of order `<= J` (so no order-two character), and FAILS if
some character of order `<= J` survives on the cube. On the shapes `(2d)^j d^(3-j)` the
surviving characters must be listed. A numerical run is a guide only: the harmonic
inequality must hold exactly (to rounding 1e-9) for every nonzero-momentum eigenvector of
every toy transfer whose character order exceeds the number of harmonics used; one
violation REJECTS the lemma as stated.

**R-C (Wilson bound).** An argument for `z_0(md)-1 <= 1/8` is REJECTED if `m` grows with `k`,
if the physical size `a d` shrinks, if it estimates only nonzero momentum, if a step is an
identity whose entire size is assumed, or if it passes R-A.

## 1. Inputs and notation

**CITED.** Row 2306 (`library/cmtek-checkuvanchor-astra62.md`, lines 74–83 and 164–175):
on one common existential choice of SA data (odd `L >= L_0`, table, `M_0`, `delta_SA`, `K_0`),
for each `0<g_0<delta_SA` there are finite `n_*, S_0` with
`0 <= Phi_2(n L^k; beta_k) <= S_0 n^4` for all `k >= K_0`, integer `n` with `L | n`, `n >= n_*`.
Here `Phi_2(s) = 16 log Z(s^4) - log Z((2s)^4)` at the single `beta_k = betaAt(L,M_0,k,g_0)`.
Row 2306 C7 (lines 98–112) and row 2307 C1 (lines 17–38): for every box `B` and integer `t>=1`,
`Z(B x t) = Tr T_B^t` with all eight electric sectors, any axis can be time, and
`Tr[(T_s/lambda_s)^s] <= exp(Phi_2(s)/8)` at every integer side `s` (no parity used).
Row 2307 C1 also gives `sum_{j=0}^3 2^(3-j) log(1+theta_{B_j}(s)) <= Phi_2(s)` on the shapes
`B_j = (2s)^j s^(3-j)`.

Fix `r` with `32L | r` and `r/4 > n_*`. Put `D = r L^k`, `a = L^(-k)`. All partition functions
and transfers at cutoff `k` below use `beta_k`. `v_i = (lambda_i/lambda_d)^d` are the
normalised time-`d` eigenvalues of the cube transfer `T_d`, with multiplicity, `v_0 = 1`,
`E_i = -log v_i`. `k_i` is the spatial momentum of eigenvector `f_i` (a joint eigenbasis of `T_d`
and the translations exists because they commute).

## 2. Check of the proposed side choice — HOLDS (with two small sharpenings)

### 2.1 Pressure defect at a non-block side — PROVED

Let `g(n_1,...,n_4) = log Z(n_1 x ... x n_4)/(n_1 n_2 n_3 n_4)`.

**Lemma 1 (PROVED by hand).** `g` is non-increasing in each coordinate separately.
*Proof.* Fix the other three sides; they form a box `B` with `|B|` sites. Use the transfer in the
remaining direction: `log Z(B x t) = t log lambda_B + log(1+theta_B(t))`, with
`theta_B(t) = sum_{a>0}(lambda_a/lambda_B)^t`. Since `T_B` is positive semidefinite,
`0 <= lambda_a/lambda_B <= 1`, so `theta_B(t)` is non-increasing in `t`. So
`g = [log lambda_B + log(1+theta_B(t))/t]/|B|` has a non-negative non-increasing numerator over
an increasing denominator in its second term. QED. (The transfer identity at every `t>=1` and on
every rectangular box is row 2307 C1.)

**Lemma 2 (PROVED by hand).** For `D <= d <= 2D` (same `beta`):
`Phi_2(d) <= (d/D)^4 Phi_4(D)/16 <= Phi_4(D) = 16 Phi_2(D) + Phi_2(2D)`.
*Proof.* Write `f(s) = g(s,s,s,s)`. Lemma 1 along the four coordinates one at a time gives
`f(d) <= f(D)` (as `d >= D`) and `f(2d) >= f(4D)` (as `2d <= 4D`), and also `f(D) >= f(4D)`. Hence
`Phi_2(d) = 16 d^4 [f(d)-f(2d)] <= 16 d^4 [f(D)-f(4D)] = (d/D)^4 Phi_4(D)/16`, with
`Phi_4(D) = 256 D^4[f(D)-f(4D)] = 16 Phi_2(D) + Phi_2(2D)` (telescoping). Use `d <= 2D`. QED.

With the anchor at `n = r` and `n = 2r` (both multiples of `L`, both `>= n_*`):
`Phi_2(d) <= 16 S_0 r^4 + 16 S_0 r^4 = 32 S_0 r^4`. So the proposed inference holds. Lemma 2 is
sharper: as `d/D -> 1` it gives `Phi_2(d) <= 2 S_0 r^4 (1+o(1))`. I keep the brief's constant.
The anchor itself is used only at the block sides `D, 2D`; at `d` only Lemma 2 and the
parity-free trace inequality are used. So
`Tr[(T_d/lambda_d)^d] <= exp(Phi_2(d)/8) <= M := exp(32 S_0 r^4/8) = exp(4 S_0 r^4)`. **PROVED.**

### 2.2 The side and its characters — PROVED (and kernel-checked arithmetic)

Choose an integer `J >= M` (the brief asks `J > M`; `J > M-1` suffices, §2.3). Let
`k_1 = min{k >= K_0 : J! <= r L^k}` and, for `k >= k_1`, `d_k = ` the least integer `>= D` with
`d_k = 1 (mod J!)`. Then `D <= d_k < D + J! <= 2D`, `d_k` is odd (`2 | J!`), and
`a d_k in [r, r + J! L^(-k))`, so `a d_k -> r`.

**Lemma 3.** If `d = 1 (mod J!)`, `e | d` and `e > 1`, then `e > J`. *Proof:* if `e <= J` then `e | J!`
and `e | d`, so `e | d - J!*floor(d/J!) = 1`. The order of a character of `(Z/d)^3` divides `d`.
So **every nontrivial translation character of the cube has order `> J`**; in particular none has
order two. **CHECKED by the Lean 4.36.0 kernel** (`Row2319.order_gt`, general `J,d,e`).

### 2.3 Harmonic counting on the odd cube — PROVED by hand

*Kernel and measure.* `psi > 0` is the unique Perron vector of `T_d` (strictly positive continuous
kernel; row 2307 C1, row 2309). Put `pi = psi^2 x` product Haar on spatial links and
`P = psi^(-1) (T_d/lambda_d)^d psi`. `P` has a non-negative symmetric kernel `p(x,y)` with respect
to `pi`, is Markov, self-adjoint and positive semidefinite on `L^2(pi)`, and
`Tr P = Tr[(T_d/lambda_d)^d] <= M`. *Group invariance:* a translation permutes the links, so it
preserves product Haar and maps gauge orbits to gauge orbits. It commutes with `T_d`. Uniqueness
of the Perron vector gives `psi o tau = psi`. So `tau` preserves `pi` and `p(tau x, tau y) = p(x,y)`.
Gauge: `psi`, `|u|` and `arg u` of a gauge-invariant `u` are gauge invariant. The centre flips also
preserve `pi`; they play no role below.

*Lemma 4 (phase harmonics).* Let `u` be a joint eigenfunction, `Pu = v u`, `u o tau_x = chi(x) u`,
`||u||_pi = 1`, `chi` of order `o > J`. Put `w_j = |u| e^{i j arg u}` (zero where `u = 0`),
`1 <= j <= J`. Then:
(i) `||w_j|| = 1` and `w_j o tau_x = chi(x)^j w_j`; the characters `chi^1,...,chi^J` are distinct and
nontrivial, so the `w_j` are orthonormal and orthogonal to the constants.
(ii) `z -> |z| e^{ij arg z}` is `j`-Lipschitz: with `z = rho e^{i a}`, `w = sigma e^{i b}`,
`|phi_j(z)-phi_j(w)|^2 = (rho-sigma)^2 + 4 rho sigma sin^2(j(a-b)/2) <= j^2 |z-w|^2`, by
`|sin(jt)| <= j|sin t|`.
(iii) For the reversible kernel, `<w,(I-P)w> = (1/2) int int |w(x)-w(y)|^2 p(x,y) pi(dx) pi(dy)` for
complex `w` (the cross term is real by symmetry of `p`). So `<w_j,(I-P)w_j> <= j^2 (1-v)` and
`<w_j, P w_j> >= 1 - j^2 (1-v)`.
(iv) `P >= 0` and the `w_j` are orthonormal and orthogonal to `1`, so
`sum_j <w_j,P w_j> <= Tr P - <1,P1> = Tr P - 1 <= M - 1`.
Hence `J - (1-v) sum_{j<=J} j^2 <= M - 1`, i.e.

    1 - v >= delta_* := (J + 1 - M) / (J(J+1)(2J+1)/6)  >=  delta = (J - M)/sum_{j=1}^J j^2 .

*Theorem N (PROVED by hand; one model, not checked by another).* For every `k >= k_1`, every
eigenvalue of `T_{d_k}` with nonzero spatial momentum satisfies `(lambda_i/lambda_d)^d <= 1-delta_*`.
Consequently, for every integer `m >= 1`,

    Tr[(1 - Pi_tr)(T_d/lambda_d)^(md)] = sum_{k_i != 0} v_i^m
        <= (1-delta_*)^(m-1) sum_{k_i != 0} v_i  <= (M-1)(1-delta_*)^(m-1) <= M (1-delta)^(m-1).

The constants `M, J, delta` depend only on `S_0, r`; none depends on `k`. Let `m_N` be the least
even integer with `M(1-delta)^(m_N - 1) <= 1/16`. Then the nonzero-momentum remainder is `<= 1/16`
for all `m >= m_N` and all `k >= k_1`. In physical units every nonzero-momentum level on the cube of
side `a d_k` has energy at least `delta_*/(a d_k)`. Optimising `J ~ 3M/2` gives `delta_* ~ 4/(9 M^2)`.

*Directions checked.* The Dirichlet form is bounded **above** (Lipschitz), giving Rayleigh quotients
bounded **below**; the trace is an **upper** bound on the diagonal sum of a positive operator over an
orthonormal family (Ky Fan); the final step uses `v^m <= (max v)^(m-1) v`. All directions agree.
The `-1` in (iv) uses orthogonality to the vacuum; the brief's `delta` omits it and is weaker.

### 2.4 A separate check by per-sector min–max and by compactness — PROVED

*Min–max form.* `P` commutes with translations, so it is block diagonal over the isotypic spaces
`H_chi`. The vector `w_j` lies in `H_{chi^j}`, so the top eigenvalue of `P` on `H_{chi^j}` is at least
`<w_j,Pw_j> >= 1 - j^2 (1-v)`. The `J` blocks are distinct, nontrivial and distinct from the vacuum
block. Summing top eigenvalues of `J+1` blocks: `M >= Tr P >= 1 + sum_j (1 - j^2(1-v))`, the same bound.
This replaces the Ky Fan step by block min–max; it uses the same harmonic family, so it is **not an
independent derivation of the harmonic step**, only of the trace step.
*Compactness form.* If along some `k` a nonzero-momentum `v_k -> 1`, then for each fixed `J' <= J`
the blocks `chi^1..chi^{J'}` each carry an eigenvalue `>= 1 - J'^2(1-v_k) -> 1`, so
`liminf Tr P >= 1 + J'`; `J' = J >= M` contradicts `Tr P <= M`. This gives the qualitative uniform gap.

*Numerical guide (CHECKED by the author; a guide only).* `cmtem-spatial-trace/controls.py`, Part H:
22 positive, symmetric, translation-invariant transfers on rings of 5–9 sites (random kernels
`A^2` and transverse-field Ising `exp(-tH)`), every nonzero-momentum joint eigenvector, harmonics up to
`min(order-1, 12)`. Minimum of `RQ_j - (1 - j^2(1-v))`: `-2.3e-15`; minimum of
`(Tr-1) - sum_j RQ_j`: `+0.187`; Gram matrices within `2.5e-15` of the identity. Verdict PASS
(rejection threshold `-1e-9`). Output: `cmtem-spatial-trace/controls.out`.

### 2.5 The four shapes and the order-two survivors — PROVED

Row 2307 C1 gives `log(1+theta_{B_j}(d)) <= Phi_2(d)/2^(3-j) <= Phi_2(d) <= 32 S_0 r^4` on
`B_j = (2d)^j d^(3-j)`, so `Tr[(T_{B_j}/lambda)^d] <= exp(32 S_0 r^4) = M^8`. Choosing at the outset
`J > exp(32 S_0 r^4)` (and `d = 1 mod J!` as before) makes Lemma 4 work on all four shapes for
every character of order `> J`, with `delta_j = (J+1-M^8)/sum j^2`.

Orders of characters of `Z_{2d}^j x Z_d^(3-j)` divide `2d`. A divisor `e <= J` of `2d` divides 2
(**CHECKED by the Lean kernel**, `Row2319.shape_order`: `gcd(e,d) = 1` by Lemma 3, then
`e | gcd(2d,2e) = 2`). So the characters that **survive** are exactly the `2^j - 1` order-two
characters

    chi_S(x) = (-1)^{sum_{i in S} x_i},   S a nonempty subset of the j doubled directions,

which are `-1` under the unit translation and under the deck translation by `d` (odd) in each
direction of `S`. For these the harmonics give only one nontrivial character (`w_2 = |u|` is
translation invariant), so the counting says nothing. They are fine-lattice momentum `pi/a`.
On the cube (`j = 0`) no character survives. Every product of an order-two character with a
character of order `> J` has order `> J` and is controlled.

## 3. The two controls, executed

### 3.1 Control A: a translation-invariant two-state factor — R-A applied

**PROVED (exact, model).** Tensor any visible transfer with `U_d = Pi_pm + e^{-1/d^2}(I-Pi_pm)`
on a label fixed by every translation. Then `Tr(Pi_tr (T x U)^t) = Tr(Pi_tr T^t) Tr(U^t)` and the
Perron value is unchanged. With `x = e^{-m/d}` at `t = md`:

| quantity | label factor | limit at fixed `m`, `d -> infinity` |
|---|---|---|
| time-`d` full trace (the `M` input) | `1 + e^{-1/d} <= 2` | 2 (bounded: hypothesis of §2 still holds) |
| shift average `z_0(md)` | `1 + x` | 2, so `z_0(md) - 1 >= x -> 1 > 1/8` |
| ratio with the unshifted cylinder of the same length, `Tr(tau_x T^t)/Tr(T^t)` | `1` | 1 (the label cancels exactly) |
| projected time fold `z_0(md)^2/z_0(2md)` | `(1+x)^2/(1+x^2)` | 2 `> 4/3` |
| harmonic counting of §2 | no effect | the label has zero momentum |

The fold factor exceeds `4/3` iff `x^2 - 6x + 1 < 0`, i.e. `x > 3 - 2 sqrt 2`, i.e. for every
`m < 1.76 d`. Lean checks the cleared values at `x = 1/5` and `x = 1`
(`Row2319.label_fold`). **CHECKED numerically** (Part A of `controls.out`): at `m = 16`, `d = 32769`
the shift-average factor is `1.99951`, the ratio factor `1`, the fold `1.99999988`.

*What the control tests.* (a) The inference "bounded symmetric trace data at time `d` plus
translation invariance bound the zero-momentum excess": REJECTED, the label satisfies every such
hypothesis. (b) The inference "a shifted/unshifted ratio measures the excess": REJECTED by R-A, the
label cancels exactly. So no comparison of a shifted cylinder with the unshifted one of the same length
can bound `z_0 - 1` unless the unshifted trace `z(md) - 1` is bounded independently, and that term
contains the label in full. Theorem N bounds precisely the lost term `z - z_0`; it cannot bound `z_0 - 1`.

*A local realisation (CHECKED numerically, guide).* The ferromagnetic transverse Ising ring
(`H = -sum ZZ - 0.3 sum X`, Part F) is local, positive and translation invariant. Its tunnelling level
has zero momentum. At `n = 11`, `v_1^n = 0.999993`, `Tr[(T/lambda)^n] = 1.99999`,
`z_0(2n) - 1 = 0.999987`, `z_0/z = 1.000000`, projected fold `2.000000`; nonzero momentum `v^n <= 1e-14`.

### 3.2 Control B: an order-two spatial mode on an even side — R-B applied

**CHECKED numerically (guide), Part B.** Antiferromagnetic ring `H = sum ZZ - 0.3 sum X`,
`T = e^{-H}`, time equal to the side. Even sides `n = 6, 8, 10`: the momentum-`pi` (order-two)
level has `v = 0.99793, 0.99979, 0.99998`, while `Tr[(T/lambda)^n] = 1.9979, 1.99979, 1.99998` stays
below 2. For order two Lemma 4 has only `J = 1` harmonic and yields `1 - v >= 2 - Tr`, which is
attained and tends to 0. The counting argument is defeated, as R-B predicts. Odd sides
`n = 5, 7, 9, 11`: there is no order-two character; the Néel pair becomes a frustrated kink band whose
levels carry characters of order `n` (and 3 at `n = 9`); their largest `v^n` is
`0.46, 0.56, 0.63, 0.69` and the band is paid for in the trace (`2.13 -> 2.97`).

*How the side choice deals with it.* On the calibrated block side `D = r L^k` (even, `32 | D`) the
cube has 7 order-two characters and further characters of orders 4, 8, 16, 32 and the divisors of
`L^k`; Lemma 4 controls none of the orders `<= M`. On `d = 1 mod J!` the cube has **no** character of
order `<= J` (Lemma 3), so R-B passes on the cube. On `(2d)^j d^(3-j)` the `2^j - 1` order-two
characters of §2.5 survive; there R-B fails and harmonic counting gives nothing for them.

## 4. The Wilson bound on the zero-momentum excess — NOT PROVED

### 4.1 What the target is (PROVED, exact)

With `s_m := z_0(md) - 1 = sum_{i>0, k_i = 0} v_i^m`:
* `s_m <= 1/8` for one fixed `m` on an infinite set `K` implies `E_i >= (log 8)/m` for every excited
  zero-momentum level, all eight electric sectors, on `K`.
* Conversely `E_i >= c > 0` on zero momentum gives `s_m <= (M-1) e^{-(m-1)c}`.
So the target is **equivalent** to a cutoff-uniform zero-momentum gap on the fixed physical cube.
It is also implied by the record's open scale step at side `d`: `Phi_2(d) <= 8 log(9/8)` gives
`z(d) - 1 <= 1/8` with `m = 1`, through `Phi_2(d) >= 8 log z(d)`.

### 4.2 The fold version and the full fold (PROVED)

`R_0(m) := Tr(Pi_tr T^(md))^2/Tr(Pi_tr T^(2md)) = (1+s_m)^2/(1+s_{2m}) >= 1 + s_m`, since
`v_i^{2m} <= v_i^m`. So `R_0(m) <= 4/3` gives `s_m <= 1/3`, hence `v_i^m <= 1/3` for each zero-momentum
excited level, hence `s_{m'} <= 3^{-(m'-m)/m} s_m <= 3^{-m'/m}`, and at `m' = 2m`: `s_{2m} <= 1/9 < 1/8`.
With Theorem N at `m >= m_N` and `s_m <= 1/8`:
`z(md) = 1 + s_m + (nonzero part) <= 19/16`, and the full fold `z(md)^2/z(2md) <= z(md)^2 <= (19/16)^2
= 361/256 < 3/2` (as `z(2md) >= 1`; `722 < 768`). Constants: `Row2319.fold_constants`.

### 4.3 Gluing two shifted cylinders in a common cover (PROVED identity, not an estimate)

`Tr(tau_x T^t) Tr(tau_y T^t)` cuts the cover `Tr(tau_{x+y} T^(2t)) = Tr(tau_x T^t tau_y T^t)` at its two
seams (temporal gauge kept, spatial identification kept). In vacuum units the signed cost is

    C(x,y) = sum_{i != j} chi_i(x) chi_j(y) v_i v_j        (t = md),

of indefinite sign for single `x, y`. Its shift average is
`z_0(md)^2 - z_0(2md) = 2 s_m + s_m^2 - s_{2m} in [2 s_m, 2 s_m + s_m^2]`. It does **not** cancel the
label (cost `2x -> 2`), so it passes R-A. But it is an identity: bounding it is the same as bounding
`s_m`. Every Wilson rewriting of it that I found (rotation to another time axis, Fourier over the
centre flips) is again an identity. Rotation: for `x = (x_1,0,0)` with `g = gcd(x_1,d)`, the sheared
torus is a time-`g` trace on a `d x d x (m d^2/g)` box with a shift; for `g = 1` it is a one-step trace
and carries no spectral smallness.
Centre Fourier: with `z_0^{(c)}` the shift-averaged trace with a temporal 't Hooft twist `c`,
the nonzero-electric part of `s_m` equals `(7/8) z_0 - (1/8) sum_{c != 0} z_0^{(c)}`. Bounding it needs
a **lower** bound on twisted Wilson integrals; Jensen gives only `Z_c/Z >= e^{-2 beta_k d^2}`, useless.

*Structural observation (ARGUED).* Every reflection, chessboard or Cauchy–Schwarz inequality on these
integrals bounds a glued integral by a product of smaller ones. On the time circle that yields
`z_0 >= 1`, `R_0 >= 1`, `z_0(t)^2 >= z_0(2t)`: lower bounds on the excess. The only upper bound in hand
is the anchor-driven trace at time `d`, and the label satisfies it with constant 2.

### 4.4 The strongest smaller bound I can prove

Let `Y` be the holonomies of a coarse spatial grid on the odd cube (`r` cells per direction with
`floor(d/r)` or `floor(d/r)+1` fine links per edge; non-uniform spacing keeps row 2309's residue
argument, since grid planes are at distance `>= 2`), and `Pi_Y` the conditional expectation. For any
`E_0 > 0`, fixed even `m`, and `k >= k_1`:

    z_0(md) - 1  <=  rho_k^2  +  (M-1) e^{-(m-1)E_0}  +  H^{0,<=E_0}_{m,k},
    H^{0,<=E_0}_{m,k} = sum_{i>0, k_i=0, E_i<=E_0} e^{-m E_i} (1 - ||Pi_Y f_i||^2).

* Second term: **PROVED** (`v^m <= e^{-(m-1)E_0} v` on `E > E_0`, and `sum v <= M - 1`).
* First term: **ARGUED** port of row 2309 (3) (`library/cmtel-cylinder-splitting.md`, lines 79–102, a
  hand proof not yet reviewed by another model): `sum_{i>0} v_i^m ||Pi_Y f_i||^2 = ||Pi_Y P_{md/2} - Pi||_HS^2
  <= rho_k^2`, `rho_k = o(D^{-N})` for all `N`. The half time `md/2` is an integer because `m` is even
  and `d` is odd. Caution: this smallness comes from ultraviolet randomisation of **bare** holonomies of
  about `L^k` links (their conditional law is nearly Haar once `b >> beta_k^{7/2}`), so it constrains
  no physical observable such as a smeared Polyakov loop.
* Third term: **the first unbounded contribution**. It is a sum of non-negative terms (sign `+`) over at
  most `e^{E_0}(M-1)` zero-momentum slots, all electric sectors. It **can contain the
  translation-invariant two-state contribution in full**: the label has `||Pi_Y f|| = 0`, `E = 1/d`, and
  contributes `e^{-m/d} -> 1`. So do small-volume electric-flux tunnelling levels and zero-mode levels.

At `E_0 = 1`, with `m` so large that `(M-1)e^{-(m-1)} <= 1/32` and `k` so late that `rho_k^2 <= 1/32`, the
target follows from `H^{0,<=1}_{m,k} <= 1/16`. That inequality is open.

## 5. What an affirmative result would leave

* **Ordinary time.** `z_0(t)` is non-increasing in `t`, so the bound at `md` covers every time
  `t >= md`, not shorter times. It would give a zero-momentum gap `>= log 8/(m a d_k)` and, with
  Theorem N, a full finite-volume gap of the transfer on the auxiliary odd cube of physical side
  `a d_k -> r`. It says nothing about the calibrated even cube of side `D`: no spectral comparison between
  sides `D` and `d_k` is known (Lemma 1 compares pressures, not spectra), and `D` carries low-order characters.
* **Other spatial shapes.** Harmonic counting extends to `(2d)^j d^(3-j)` except the `2^j-1` order-two
  characters (§2.5). The zero-momentum excess and those order-two sectors need a separate estimate on
  each shape. Non-cubic or sheared tori are not covered.
* **Infinite volume.** All constants grow with `r` (`M = exp(4 S_0 r^4)`, `delta ~ M^{-2}`), and the
  energy floors scale like `1/r` at best. A massless free field passes every fixed-aspect statement here
  while its gap tends to zero as `r -> infinity` (row 2309, volume control). A mass gap needs the
  scale-moving step of row 2306 (a side with small `Phi_2` on infinitely many cutoffs), which is open.

## 6. Verification record

* **Lean 4.36.0 kernel** on the Mac mini, folder `/Volumes/SANDISK SSD/lean-replay/r2319`,
  `lean -j1 -M 4000 R2319.lean`, free memory 68% at launch, exit 0, 0.48 s, SHA-256
  `84d2154e12449a7e50687dc8bc3ae7dfc196d3d498add9f043b0022a08662af6`. Plain `decide` and proof terms,
  no `native_decide`, no `sorry`. Output verbatim:

```text
'Row2319.dvd_fact' depends on axioms: [propext]
'Row2319.order_gt' depends on axioms: [propext, Quot.sound]
'Row2319.shape_order' depends on axioms: [propext, Quot.sound]
'Row2319.instance121' does not depend on any axioms
'Row2319.label_fold' does not depend on any axioms
'Row2319.fold_constants' does not depend on any axioms
'Row2319.sum_squares_30' does not depend on any axioms
```
  `propext` and `Quot.sound` enter through `omega`, `simp` and the structural recursion; no project axiom.
  The kernel checks only the arithmetic (Lemma 3, the shape lemma, a concrete instance `d = 121`,
  `J = 5`, the fold constants, `6 sum j^2 = J(J+1)(2J+1)` for `J <= 30`). All analytic steps are hand proofs.
* **Numerics** (guide only): `controls.py`, `nice`, one BLAS thread, 4.7 s, peak 0.64 GB.
  Output `controls.out`.
* Files: `cmtem-spatial-trace/controls.py`, `controls.out`, `R2319.lean`, `lean.out` beside this note.
* Not done: no other model has checked any hand proof here. Row 2309 (3), used in §4.4, is itself unreviewed.

RESULT: PROVED by hand (one model, unchecked) that the proposed side choice works: by monotonicity of the per-site log partition function along each axis, Phi_2(d) <= 16 Phi_2(D) + Phi_2(2D) <= 32 S_0 r^4 at every D <= d <= 2D, so Tr[(T_d/lambda_d)^d] <= M = exp(4 S_0 r^4) on the odd side d_k = least d >= rL^k with d = 1 mod J!, all of whose nontrivial translation characters have order > J (Lean-checked arithmetic); phase harmonics then give every nonzero-momentum level (lambda_i/lambda_d)^d <= 1 - delta_*, delta_* = (J+1-M)/sum_{j<=J} j^2, hence Tr[(1-Pi_tr)(T_d/lambda_d)^(md)] <= (M-1)(1-delta_*)^(m-1) <= 1/16 for one fixed even m on the explicit common set K = {k >= k_1}, k_1 = min{k >= K_0 : J! <= rL^k}. On the shapes (2d)^j d^(3-j) with J > exp(32 S_0 r^4) exactly the 2^j - 1 order-two characters (-1)^{sum_{i in S} x_i} survive. Controls: the translation-invariant two-state label costs a factor 1+e^{-m/d} -> 2 in the shift average, 1 in the shifted/unshifted ratio (so that comparison is rejected for the full excess), and (1+x)^2/(1+x^2) -> 2 in the projected fold; an order-two mode defeats harmonic counting on even sides and is removed on the cube by d = 1 mod J!. FAILED: the zero-momentum excess z_0(md)-1 <= 1/8 is not proved; it is equivalent to a cutoff-uniform zero-momentum gap on the fixed cube, and every gluing or rotation of the shifted Wilson tori that I found is an identity. Strongest smaller bound: z_0(md)-1 <= rho_k^2 + (M-1)e^{-(m-1)E_0} + H^{0,<=E_0}_{m,k} (the first term an unreviewed port of row 2309 (3)). First unproved step: H^{0,<=1}_{m,k} <= 1/16, the non-negative weight of the low-energy (E <= 1) zero-momentum levels outside the bare grid algebra, at one fixed even m on infinitely many common cutoffs; this term can contain the translation-invariant two-state label in full.
