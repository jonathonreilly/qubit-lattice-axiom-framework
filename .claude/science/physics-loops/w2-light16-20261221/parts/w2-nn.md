lead: anthropic/claude-opus-5-6
lease_until: 2026-12-23T06:00:00Z

# Theorem E: nearest-neighbour hopping plus on-site interactions

## State of attack

- Reads `parts/w2h.md` (Lemmas 5-7) and `parts/w2-finite-range.md` (Lemma 8, Theorem D and its section 4). All of that is `argued` until checked.
- Idea: copy every field onto the neighbouring sites by heavy, linear, nearest-neighbour links. Every interaction of Theorem D then becomes on-site. `R` links vanish at zero momentum, so
  the light mode couples to the interactions only at order `|l|^R`. No stability theorem for a generic perturbation of Weyl fermions is needed.
- Hardest open obligation after this: `tick-stationarity`.

## Obligations

- argued: nn-gates given finite-range, finite-register -> SMG1 W2 under R-GEN
- superseded: generic-weyl-stability (not needed by this route)
- open: tick-stationarity -> SMG1 W2

## 1. Statement

Sites `x` are now the coarse sites of Theorem D, `x in (Z/n)^3`, `n` even; a site carries a finite number of fermion modes. `l` is the momentum on this lattice (a rescaling of the earlier one near 0).

**Theorem E.** There is a finite-dimensional on-site unitary even representation of `Spin(10)` on a finite set of fermion modes per site, and a Hamiltonian

    H_NN = sum_{<x,y>} T_{xy} + sum_x V_x,

with `T_xy` quadratic, number conserving and nearest-neighbour, `V_x` an even on-site polynomial, all terms bounded, `Spin(10)`-invariant one by one, and translation covariant, such that conclusions 1-3 of Theorem D hold for `H_NN`, uniformly in even `n`, with
these changes: the light energies are those of `-v(sigma.l + O(|l|^3))` with some `v > 0`, and the light field is a canonical field `psi(l) = sum_a conj(A_a(l)) c_a(l)` with `A` smooth near `l = 0`; `Z` for the bare on-site field `ell` is a constant in `(0,1]`.

**Corollary (R-GEN data).** For small `tau > 0` the gates `g_{xy} = exp(-i tau (T_xy + (V_x + V_y)/6))`, one per edge, are even two-site unitaries, `Spin(10)`-invariant, with `||X_g|| < pi`. They split into six layers of disjoint edges, covariant under `2Z^3`. The
sum of their generators is `H_U = tau H_NN`. So `H_U` in the owner's R-GEN reading has a unique symmetric finite-volume ground state, and its low spectrum is one free left-handed Weyl 16 and nothing else.
*The tick itself is the product of the layers, not `exp(-i H_U)`. Nothing here says the ground state of `H_U` is stationary under the tick.*

## 2. Target on fermions only

*Rotors as fermions.* Replace the register `R_Q` at a site by modes `f_a`, `a` in an orthonormal basis of `R_Q` (a real representation of `SO(10)`), and `|a><b|` by `f_a^dagger f_b`. Let `n_x = sum_a f_a^dagger f_a`. A term `A_B` of `H_fin` on a block `B` becomes `A_B prod_{x in B} 1(n_x = 1)`, an even polynomial
in the fields of `B`. Set `H_* = (this) + M sum_x (n_x - 1)^2`.

*Gap of the target.* On `{n_x = 1 for all x}` it is Theorem D's operator. Let `U` be a unitary of Theorem D's induction (or of its start), with each term of its generator multiplied in the same way by `prod 1(n_x=1)`. In this frame, the joined operator is `A' + M sum (n_x-1)^2`, where `A'` commutes with every `n_x`, and its terms
differ from an operator that is `>= bN` only near violated sites. Regroup by Lemma 5 so that every term annihilates the product vector. The difference is then bounded by `C sum_x 1(n_x != 1)`. For `M >= 2C + b` the operator is `>= b' N'`, `N'` counting all excited sites. So the start of section 3 of Theorem D holds for `H_*`.

*Parity.* `n` is even, so the number of sites is even and the reference state is even.

*Where the light field enters.* In `H_*` the field `ell` occurs in the quadratic kinetic term, and otherwise only through `Phi = phi_r ell`.

## 3. The free nearest-neighbour part

For a field `a_0` with components in a representation `W`, a **chain** is a list of new fields `a_1..a_m, b_1..b_m` and the coupling

    Delta sum_k b_k^dagger (a_k - T_k a_{k-1}) + h.c.,                                          (3)

where `T_k(l)` is a matrix of first-order trigonometric monomials: entries are combinations of `1` and `e^{+-i l_i}`. This is nearest-neighbour and quadratic. Its zero modes are exactly `b = 0`, `a_k = T_k...T_1 a_0`. All other bands are at distance `>= c Delta` from zero: the map `(a_0..a_m) -> (a_k - T_k a_{k-1})_k` is onto with
least singular value bounded below for all `l`, because given `a_0 = 0` it is triangular with unit diagonal.

- *Copies.* With components indexed by shifts, `(T_k a)_{d,+-i} = e^{+-i l_i} a_d` or `a_d`, a chain puts any finite set of shifted fields `e^{i l.d} a_0`, `|d| <= D'`, on site `x`. Multiply `T_1` by `epsilon`. Then all copies carry a factor `epsilon`, and the zero-mode normalization is `N(l) = (1 + O(epsilon^2))^{-1/2}`.
- *Filter.* A trigonometric polynomial that vanishes to order `R` at `0` is a finite sum of (products of `R` factors `e^{+-i l_i} - 1`) times trigonometric polynomials. (The ideal of polynomials in `z_i^{+-1}` vanishing at `z = 1` is generated by the `z_i - 1`.) So `phi_r ell` is a fixed on-site linear combination of the last fields of a chain
  whose first `R` filter links are matrices of the entries `e^{+-i l_i} - 1`, all signs included, and whose other links are copies.

*The quadratic Hamiltonian `h`.* Fields: `ell`, `rho`, `f`; an `epsilon`-chain of unfiltered copies of `ell`; a separate `epsilon`-chain for filtered `ell`, with its last fields called `a_K`; `epsilon`-chains of copies of `rho` and of `f`. Add the on-site bilinear in unfiltered copies of `ell`, divided by `epsilon^2`, that represents `-sigma.kappa_r(l)`.

**Lemma 9.** Fix `r, epsilon`; let `Delta` be large. Near `l = 0` the `ell`-part of `h` has exactly one light band space, `C^2 (x) S`, with a smooth isometry `A(l)` onto it that is `Spin(10)`-equivariant, and light energy `h_eff(l)`, `h_eff A^... := A^* h A`, such that
(a) `h_eff(l) = -v sigma.l + O(|l|^3)`, `v = 1 + O(epsilon^2) + O(1/Delta^2)`;
(b) the component of `A` on every filtered field after the `R`-th link satisfies `|d^j A_K(l)| <= C |l|^{R-j}`, `j <= R`;
(c) after the on-site combination that represents `phi_r`, the light amplitude is `epsilon(phi_r(l) + g(l))` with `|d^j g| <= C_r (epsilon^2 + Delta^{-2}) |l|^{R-j}` near `0`.

*Proof.* The light space is the invariant subspace of `h(l)` continuing the zero modes of (3); it is separated from the rest by a gap `>= c Delta`, so its projector is smooth; `A` is the projector applied to the `ell` component, orthonormalized. Write `A_k, B_k` for the components on `a_k, b_k`. The invariance equation is `h A = A h_eff`, `h_eff` acting from the right.
On the filtered chain nothing else is coupled, so

    B_k h_eff = Delta (A_k - T_k A_{k-1}),    A_k h_eff = Delta (B_k - T_{k+1}^* B_{k+1}),    B_{m+1} = 0.        (4)

From the end: `B_m = A_m h_eff/Delta`, so `A_m = T_m A_{m-1}(1 - h_eff^2/Delta^2)^{-1}`. By downward induction `B_k = L_k(A_k)` with `L_k` a linear operator on matrices, smooth in `l`, of norm `O(1/Delta)`, that ends with a factor `h_eff`; hence `A_k - T_k A_{k-1} = L'_k(A_k)` with `||L'_k|| = O(1/Delta^2)`, and `A_k = (1 - L'_k)^{-1}(T_k A_{k-1})`.
So `A_k` is a composition of smooth linear maps, `R` of which contain a factor vanishing at `l = 0`. This gives (b), and (c) by comparison with `L' = 0`, `N = 1`.
For (a): let `Pi` exchange the component `d` with `-d` and `+-i` with `-+i`, and let `G = Pi` on `a`-type fields and `-Pi` on `b`-type. Then `G h(-l) G^{-1} = -h(l)`: each link changes sign because `T_k(-l) = Pi T_k(l) Pi`, and the kinetic term because it is odd. `G` acts as `1` on the `ell` component. So `h_eff(-l) = -h_eff(l)`: no constant and no second-order term.
Covariance under the proper cubic rotations with spin (the whole of (3) can be taken covariant) makes the linear term a multiple of `sigma.l`; `Spin(10)` makes it a multiple of `1` on `S`. The multiple is `-1` up to the stated errors. QED

`runners/chain_check.py` tests (b) and the oddness in a one-dimensional analogue at 50 digits: halving `l` divides the last amplitude by `2^R` for `R = 2, 4, 6`; the light energy at `l = 0` vanishes, and does not when the oddness is broken by hand.

## 4. The interaction

**Lemma 10 (on-site representation).** Let the heavy bands of (3) be in their ground state `Omega_h` (all negative bands filled). Let `p` be an even polynomial in the fields `Phi, rho, f` at sites within `D'` of `x`. There is an even on-site polynomial `V_x` in the last chain fields at `x`, unique as a polynomial in their linear combinations used, with
`<Omega_h| V_x |Omega_h> = p` evaluated at the zero-mode fields. If `p` is `Spin(10)`-invariant so is `V_x`. Its norm is bounded in terms of `p` and `epsilon`, not `Delta`.
*Proof.* Write `p` by its antisymmetrized (Grassmann) symbol. A linear substitution of fields acts on symbols by substitution. The last chain field is `epsilon *(zero-mode copy) + (heavy modes)`. The partial expectation in the Gaussian state `Omega_h` acts on symbols as `exp` of a contraction of second order, with the covariance of the heavy part at site `x`. That exponential
is a finite sum and is invertible. So take the symbol `exp(-contraction) p(./epsilon)`. The covariance does not depend on `x` or on `Delta` (the heavy projector of (3) does not depend on `Delta`). Everything commutes with `Spin(10)`. QED

Here "zero-mode fields" are `N(l)`-weighted: the canonical zero-mode field `c(l)` has `ell`-component `N(l)c(l)` and copies `epsilon e^{il.d}N(l)c(l)`. Replacing `N` by `1` is an error of norm `C_{k,r,p} epsilon^2`, provided `p` was fixed first; it is a rapid operator, since `N` is smooth, and in the `ell` part it keeps the factor of the filter.

**Definition.** `H_NN` = second-quantized `h`, plus `sum_x V_x` for the terms of `H_*` other than the `ell` kinetic term.

**Order of choices.** `Q`; then `R`; then `r, D` and `M` as in Theorem D and section 2; then `epsilon` small; then `Delta` large. The constants of each step depend only on earlier choices.

## 5. Proof of Theorem E

*Frame.* The zero modes of (3) have a global smooth frame (`N(l)(1, epsilon T_1, ...)`), and so does the complement, with positive and negative parts, since the map in section 3 is onto for all `l` and depends on `l` through a path to `epsilon = 0`. So there is a rapid one-body unitary that maps the lattice fields to `c` (zero-mode fields, same components as
`ell, rho, f`) and `eta` (heavy quasi-particles, annihilating `Omega_h`). In this frame

    H_NN = Delta q(h_heavy) + H_*(c) + epsilon E_1 + E_2,                                       (5)

`h_heavy >= c_0` on the `eta`; `E_1` rapid, acting on `c` only, with bounds independent of `epsilon, Delta`; `E_2` rapid with bounds `C_epsilon` independent of `Delta`, each of whose terms contains at least one `eta` or `eta^dagger` after normal ordering in `eta`.

*Start.* Take `mu_0 = 1/8` and form the protected, joined version as in Theorem D: subtract from every last filtered field its light-band component with cutoff `chi_mu` (`a_K -> a_K - A_K chi_mu psi`), leave `h` unchanged, and add the pairing on the light band modes `psi` with `|l| < mu'/2`. At fixed `r` the subtraction differs from its
counterpart in Theorem D by `O(epsilon^2 + Delta^{-2})` in every norm, by (c). Let `U_0` be the frame of `H_*` (section 2). In it the `c` part is `>= b N_c` and annihilates `o`. The part of `E_2` that creates `eta` from `Omega_h` without annihilating any is removed by a unitary with rapid generator `S`, `[Delta q(h_heavy), S] = -(E_2^{create} + h.c.)`, `||S||_k <= C_{epsilon,k}/Delta`:
invert by a filter in time at scale `1/Delta`, which is possible since `h_heavy >= c_0`. What remains of `E_2` is bounded in form by `C_epsilon N_eta` plus a rapid operator of size `C_epsilon/Delta`. So in the new frame the operator is `>= (c_0 Delta - C_epsilon)N_eta + b N_c + d`, `d` rapid of size `C epsilon + C_epsilon/Delta`. With `epsilon` small and then `Delta` large, Lemma 6 applies.
This is the start of the induction, with constants uniform in `n`.

*Induction.* Now `epsilon, Delta` are fixed numbers. The light band is `psi(l)`, `|l| <= 2 mu`, exact free modes of `h` that enter `sum V_x` only through `a_K`, with amplitude bounded by Lemma 9 (b), (c). Section 4 of Theorem D applies word for word, with `l` replaced by `h_eff(l)` in step (i) (`|h_eff(l)|` is a scalar up to `O(|l|^3)`, comparable to `|l|`, and commutes with the pairing after the usual rotation of holes,
because `h_eff` is odd), and with (2) replaced by the same bound with `e_r + C_r(epsilon^2 + Delta^{-2})` for `e_r`. This is as small as wanted by the order of choices. `P` is the same universal exponent.

*Conclusions.* As in section 5 of Theorem D. The light factor at scale `mu` is `sum_{|l| <= mu/2} psi^dagger h_eff psi`, exactly. Its rescaled limit is the Weyl Hamiltonian `-v sigma.l`, with relative error `O(mu^2)` from the dispersion. On-site `ell` has light amplitude `A_ell(0) != 0`, which gives `Z`. QED

*Gates.* `n` even: six layers (three directions, two parities) cover each edge once. Each site has six edges, so `(V_x + V_y)/6` per edge adds up to `sum V_x`. Each `X_g` is even, invariant and bounded; take `tau < pi/(max ||X_g||)`. QED

## 6. Sharpened W2 and what is missing

With Theorem E the content of W2 under R-GEN, clauses W2.1-W2.3, is an argued existence statement for **supplied** finite site content. It also proves, for the model, the exclusion of every other light mode in finite volume, which is one possible reading of W2-LIGHT. The owner has not chosen that reading.

Missing:

- **`tick-stationarity`.** The ground state of `H_U` need not be invariant under the tick `U`. For small `tau`, `U` is close to `exp(-i tau H')` with `H' = H_NN + O(tau)` only up to an exponentially slow heating term, and the model is gapless. This is the remaining dynamical obligation of W2.
- **Site content.** Large, finite and not computed. Nothing connects it to the framework's one-site algebra or its candidate laws. SMG1's other rungs (gauging, `Lambda^bullet C^5` on the five-mode laws) are untouched.
- **Infinite volume.** All statements are uniform on finite tori. The infinite-volume limit of the state is not written out.
- No claim on generations, gauge group or the origin of the symmetry.
