lead: anthropic/claude-opus-5-6
lease_until: 2026-12-23T06:00:00Z

# Theorem E: nearest-neighbour hopping plus on-site interactions

## State of attack

- Second version. The first (commit `889382a486`) was checked by gpt-6.3-astra (max): **its proof was wrong** (report in `checks/reports/`). Failing points: the register projection also hit the light hopping; the filter was placed on the blocked lattice; the heavy scale `Delta` entered the
  stability constants; oddness alone allows a scalar tilt of the light band. The chain, the on-site lift and the removal of heavy creation terms were confirmed. The repair below follows section 8 of that report, whose estimates A-C are the checker's. This version has not been checked.
- Reads `parts/w2h.md` (Lemmas 5-7), `parts/w2-finite-range.md` (Lemma 8, Theorem D and its proof).
- Hardest open obligation after this: `tick-stationarity`.

## Obligations

- argued: nn-gates given finite-range, finite-register -> SMG1 W2 under R-GEN
- open: tick-stationarity -> SMG1 W2

## 1. Statement

A site `x in (Z/n)^3`, `n` even, is a cell of `K^3` fine points together with a finite register. `p` is the fine momentum, antiperiodic, `|p| >= sqrt3 pi/(Kn)`. Norms `||.||_k` are those of `w2h.md` on the coarse lattice; `K` is fixed.

**Theorem E.** There is a finite set of fermion modes per site with an on-site even unitary representation of `Spin(10)`, and a Hamiltonian

    H_NN = sum_{bonds (x,i)} T_{x,i} + sum_x V_x,

`T_{x,i}` quadratic and supported on `x, x+e_i`; `V_x` even and on-site; all terms bounded, `Spin(10)`-invariant one by one, covariant under coarse translations; such that, uniformly in even `n`:

1. `H_NN` has a unique ground state, `Spin(10)`-invariant, and a gap `>= c/n`.
2. There are `mu_1, g_0 > 0`, `C` such that for dyadic `mu <= mu_1` there is a unitary `D_mu`, commuting with `Spin(10)` and coarse translations, the unit-time evolution of an even `F` with `||F||_j <= C mu^{10}` for a fixed `j > 4`, with
   `(1 - C mu^{10}) H_mu <= D_mu^*(H_NN - E)D_mu <= (1 + C mu^{10}) H_mu`, `H_mu = (sum_{|p| <= mu/2} psi^dagger h_eff psi - its minimum) (x) 1 + 1 (x) R_mu`, `R_mu >= 0` with a one-dimensional kernel and `R_mu >= g_0 mu` on its complement.
   Here `psi(p)` are canonical modes in `C^2 (x) S`, and `h_eff(p) = -v sigma.p + O(|p|^3)`, `v > 0`.
3. The rescaled low-energy excitation spectrum, with multiplicities, momenta and `Spin(10)` labels, converges to that of one free left-handed Weyl field in the 16. The two-point function of the on-site field `ell` has the free Weyl scaling limit with speed `v` and residue `Z in (0,1]`.

**Corollary (R-GEN data).** Put `h_{x,i} = T_{x,i} + (V_x + V_{x+e_i})/6` and `g_{x,i} = exp(-i tau h_{x,i})`, `0 < tau < pi / sup||h_{x,i}||`. These are even two-site `Spin(10)`-invariant gates. Bonds are labelled by `(x,i)`, so for `n = 2` a pair of sites carries two bonds. The six classes (direction `i`, parity of `x_i`) are layers of disjoint bonds, covariant
under translations by two sites. The generators add up to `H_U = tau H_NN`. So `H_U` in the owner's R-GEN reading has the ground state and low spectrum of Theorem E. *The tick is the product of the layers, not `exp(-i H_U)`; nothing here says that the ground state is stationary under it.*

## 2. Target on fermions only

Replace the register `R_Q` at `x` by modes `f_a`, `a` in an orthonormal basis of `R_Q`; `P_x = 1(sum_a f_a^dagger f_a = 1)`. On register operators use the unital, completely positive, equivariant, on-site map

    E_x(B) = P_x (sum B_ab f_a^dagger f_b) P_x + <1|B|1> (1 - P_x),      `|1>` the constant function.

Let `I = I_D[phi_r]` be the interaction of Theorem D (it contains the `rho` terms and `sum Q_j`). Put

    P_int = (tensor_x E_x)(I) + M sum_x (1 - P_x),        H_* = q(-sigma.kappa_r on ell) + P_int.

The `ell` hopping is not touched, and `ell` enters `P_int` only through whole filtered legs `phi_r ell`.

*Bad sites.* `H_*` commutes with every `P_x`. In the sector whose bad set is `J`, `H_* = <1_J|H_fin|1_J> + M|J|`: the registers of `J` are frozen in the constant vector. So the ground state of `H_*` is that of `H_fin` in the sector `J = 0`, and the other sectors lie at least `M` higher.
*Product comparison at the start.* Let `U` be the frame of Theorem D's start, `U^*(H' - E)U >= bN`. In the sector `J` delete from the generator of `U` and from `H'` all terms that meet `J`. By Duhamel and Lemma 8 this changes `U^*H'U` by at most `C'|J|` in norm, `C'` depending on finitely many norms, uniformly for large `r, D`. With
`M > C' + b` the encoded joined operator, in the frame so modified, is `>= b N'` and annihilates the product vector `o` with `f` in the constant one-particle state (`N'` counts sites not in `o`).

## 3. Chains on the fine lattice

A **chain** on a field `a_0` adds fields `a_1..a_m, b_1..b_m` and the quadratic form

    Delta sum_k b_k^dagger (a_k - T_k a_{k-1}) + h.c.                                            (3)

For `ell` and `rho` the entries of `T_k` are `0, 1, e^{+-ip_i}` or `e^{+-ip_i} - 1` (fine shifts); a fine shift stays in a cell or crosses one coarse bond. For `f` they are `0, 1` or coarse shifts. So (3) is a sum of on-site and nearest-neighbour terms. Its zero modes are the graph `b = 0`, `a_k = T_k...T_1 a_0`; all other bands are at distance `>= c_0 Delta` from zero,
because the matrix of (3) without the `a_0` column is triangular with unit diagonal. The first link carries a factor `epsilon`.

- *Unfiltered copies of `ell`*: last fields `~ epsilon e^{ip.d} ell`, `|d| <= D'`, `d` and `-d` treated alike.
- *Filtered legs*: a trigonometric polynomial vanishing to order `R` at `0` is a combination of products of `R` factors `e^{+-ip_i} - 1` with trigonometric polynomials (expand a Laurent polynomial at `z = 1`). So the shifted fields `phi_r ell(y + d)` are fixed on-site combinations, divided by `epsilon`, of last fields of a chain, `R` of whose links have only the entries `e^{+-ip_i} - 1`, `0`.
- Copies of `rho` and `f` at all points of the coarse neighbourhood occurring in `P_int`.

*Hopping of `ell`.* `kappa_{r,i}(p) = sum_d c_{i,d} sin(p.d)`, `c` real and cubic-covariant. Add, between the unfiltered copies `d`, `-d` and `0`,

    V_kin = - epsilon^{-2} sum_{i,d} c_{i,d} sigma_i (1/4i)(E_{0,d} - E_{d,0} - E_{0,-d} + E_{-d,0}).

It is on-site between copies at the same fine point, and on zero modes it gives `-sigma.kappa_r`. Let `h` be the total one-body operator: chains plus `V_kin`.

**Lemma 9.** Fix `r, epsilon` and let `Delta >= Delta_0(r, epsilon)`. At every fine momentum the `ell` part of `h` has one light space `C^2 (x) S`, at distance `>= c_0 Delta/2` from the other bands, with a smooth `Spin(10)`-equivariant isometry `A(p)` onto it, `h A = A h_eff`, and

(a) `h_eff = d(p).sigma`, `d` real, odd, cubic-covariant, `d = -v p + O(|p|^3)`, `v > 0`; `h_eff = -N sigma.kappa_r N + O_{r,epsilon}(Delta^{-2})`, `N(p) = 1 + O_r(epsilon^2)` the normalization of the graph;
(b) the light amplitude on the filtered legs is `phi_r + g`, `|d^j g| <= (C_r epsilon^2 + C_{r,epsilon} Delta^{-2}) |p|^{R-j}` for `j <= R`, `|p| <= 1/4`.

*Proof.* The light projector is a contour integral of the resolvent; take `A` = polar normalization of its action on `ell`. *(b)* On the filtered chain (3) is the only coupling. In `hA = A h_eff` eliminate the chain from its end: `A_k = (1 - L_k)^{-1}(T_k A_{k-1})`, `L_k` a smooth linear map on matrices of norm `O(Delta^{-2})`. So `R` factors vanishing at `p = 0` survive; compare with `L = 0`, `N = 1`.
*(a)* Let `Pi` exchange `d` and `-d`, `e^{ip_i}` and `e^{-ip_i}`, with sign `+` on `a` fields and `-` on `b` fields. Then `Pi h(-p) Pi^{-1} = -h(p)` (links change sign through `b`, `V_kin` by antisymmetry), and `Pi = 1` on `ell`, so `h_eff` is odd. Also `J conj(h(-p)) J^{-1} = h(p)`, `J = i sigma_2`: the link coefficients are real and `V_kin` is `i` times real times `sigma`. So the scalar part of
`h_eff` is even; being also odd it vanishes. Covariance gives `d = -vp + O(|p|^3)`. At `p = 0` the zero modes are exact, `Z = (graph, -Delta^{-1}(...))`, and `Z^* (d_i h) Z = -sigma_i`, so `v = 1/|Z|^2 > 0`. The rest is first-order perturbation theory, even in `1/Delta` by the sign change of `b`. QED

## 4. On-site interaction and the protected families

*Symbols.* Identify even operators with exterior polynomials by antisymmetrized products. For a linear map `C` on one-particle legs (commuting with the hole conjugation) let `Gamma(C)` substitute it in every leg. If `C = cos(alpha)` is a contraction, `Gamma(C)` is: rotate by `alpha` into an auxiliary copy of the modes, then take the normalized trace over the copy. So it is a contraction, with
locality governed by the kernel of `alpha`.

*Lift.* `V_x`: take the symbol of the term of `P_int` centred at `x` and replace each leg by `epsilon^{-1}` times the on-site combination of last fields at `x` that represents it; add the on-site part of (3) and `V_kin`. `V_x` is on-site, even, invariant, with norm bounded in terms of `r, D, M, epsilon`.

**Lemma 10.** In the state `Omega_h` with all negative heavy bands of (3) filled, the partial expectation of the lift is `Gamma(N) P_int` in the canonical zero-mode fields `c`. *Proof.* A linear substitution acts on symbols by substitution. On `a` fields the heavy negative projector is half the projector on heavy modes (the heavy sign operator is off-diagonal between `a` and `b`), so
antisymmetrized products of heavy legs have zero expectation. The zero-mode part of a leg is `N` times the original leg. QED

*Families.* `alpha_mu(p)` smooth, `pi/2` for `|p| <= mu`, `0` for `|p| >= 2mu`, smooth on scale `mu`; between scales interpolate `alpha`. `C_mu = cos(alpha_mu)` on the light `ell` band and `1` elsewhere. With the mass `m_{mu'} = a mu' theta(p/mu') T_e`, `0 < a <= 1/16`, `0 <= theta <= 1`:

    full:     H'_{mu,mu'} = q(h) + Gamma(C_mu) V + mass on psi,        `V` = lift of `P_int`;
    pure c:   G'_{mu,mu'} = q(-N sigma.kappa_r N) + Gamma(C_mu N) P_int + mass on c_ell.

In both, the light modes with `|p| <= mu` are exactly free and decoupled. `G'` does not contain `Delta`.

**Lemma 11 (derivative in the protection).** Along `mu -> mu/2`, `||dot(Gamma(C_mu N) P_int)||_k <= C_k (e_r + C_{r,D,M} epsilon^2) mu^{R - P_k}`, with `C_k, P_k` independent of `r, D, epsilon`. *Proof.* At `N = 1` differentiate the rotation: the derivative is the rotated commutator of `P_int` with the quadratic mixing operator of symbol `dot alpha`. This derivation hits only legs `phi_r ell` and turns them
into `phi_r dot alpha` times the copy field; by (1) of Theorem D and rescaling its kernel norm of order `j` is `<= C_j e_r mu^{R-j-3}`. On `I_D` it acts on the input or, by Duhamel, on the generator; use Lemma 8 with the uniform norms of `I_D`, term by term with whole legs. The maps `E_x` commute with it and are contractions. The dependence on `N` is a finite polynomial substitution whose changed legs keep `phi_r`. QED

## 5. The induction for the pure-`c` family

**Claim 1.** For `r, D` large, then `M`, then `epsilon` small: for every dyadic `mu <= mu_0` and along every interpolation there is a frame in which the centred joined `G'` annihilates `o` and is `>= b mu N`, `b` independent of `r, D, epsilon`; frame generators have finite-order norms `<= C mu^{-P}`.

*Proof.* *Start.* At `mu_0 = 1/8` all of these are `O(e_r) + O_{r,D,M}(epsilon^2)` in the norms needed: the change of the interaction by the cut (`phi_r = O(e_r)` for `|p| <= 1/4`), the difference between this cut and the one used in Theorem D, the difference of `N kappa_r N` from the protected symbol there, `N - 1`. So Lemma 6 transfers the start of section 2. *Step (i), mass:* the absolute value of
`d.sigma tau + mass` is the scalar `(|d|^2 + a^2 mu'^2 theta^2)^{1/2}` because `h_eff` has no scalar part; `|d| >= |p|/2` on the support; as in Theorem D the new energies are at least half the old ones. *Step (ii), protection:* as in Theorem D with Lemma 11 in place of (2); the smallness needed is of `e_r + C_{r,D,M} epsilon^2`. QED

## 6. From pure `c` to the full model at scales `mu >= mu_* = Delta^{-delta}`

From here on `r, D, M, epsilon` are fixed; constants may depend on them. Exponents may not.

**Lemma 12 (stability with a large base).** Let `A` be self-adjoint, `A o = 0`, `A >= b mu N`, with finite-order norms `<= C(1+Delta) mu^{-P}`, and `d` self-adjoint, even, of size `lambda`. If `lambda <= c (1+Delta)^{-L} mu^{P'}` then the conclusion of Lemma 6 holds, with gap `>= b mu/2` and frame norms polynomial in `Delta, 1/mu`. `L, P'` depend only on the orders used in Lemmas 5, 6, 8 and on `P`; `L` does not depend on `P`.
*Proof.* Repeat the proof of Lemma 6 with filter at gap `b mu/4`. Each use of Lemma 8, of the filter moments and of a commutator costs fixed powers. QED

**Lemma 13 (removing heavy creation to order `m`).** For each `m` there is a rapid skew `S`, `||S||_k <= C Delta^{-1} mu^{-a}`, such that in the frame of the bands of `h`

    e^{-S} (H'_{mu,mu} - const) e^{S} = Delta q(b_heavy) + G'_{mu,mu} + E_c + E_mix + E_rem,

`b_heavy >= c_0` on heavy quasi-particles `eta`; `E_c` acts on `c` only, of size `C Delta^{-1} mu^{-a}`; every term of `E_mix` has an `eta^dagger` on the left and an `eta` on the right, so `|E_mix| <= C mu^{-a} N_eta`; `||E_rem|| <= C Delta^{-m} mu^{-a}`. The exponents `a = a(k,m)` do not depend on `r, D, R, epsilon`.
*Proof.* The one-body frame is explicit: with `L` the matrix of (3), the columns (graph, 0) and `(L^*(LL^*)^{-1/2}, +-1)/sqrt2` at `Delta = infinity`, corrected by `O(Delta^{-1})` smooth terms. Normal order in `eta`. By Lemma 10 the part without `eta` is `G'` plus `O(Delta^{-1})`. A monomial creating `j >= 1` `eta`'s and no `eta` annihilator is inverted under `[q(b_heavy), .]` by dividing its creation
kernel by `b^{(1)}+...+b^{(j)} >= j c_0`, a smooth bounded symbol. Do this order by order in `1/Delta`, `m` times, keeping the pure-`c` and mixed parts produced. The Taylor remainder is `E_rem`. *Exponents:* the scale `mu` enters through smooth functions of `p/mu` times fixed smooth symbols; their kernels have `l^1` norm `O(1)` and `k`-th moment `O(mu^{-k})`. For a monomial of any degree the
`k`-th power of the radius is at most the sum of `k`-th powers over legs, so one leg pays `mu^{-k}`. The number of operations, not the degree, fixes the exponent. QED

**Claim 2.** Choose `m > L` (Lemma 12), then `delta > 0` small, then `Delta` large. For `mu >= mu_* = Delta^{-delta}`, also along the interpolations, there is a frame in which the centred joined `H'` annihilates `o'` (the product of `o` and the `eta` vacuum, in the band frame) and is `>= (b/4) mu N`; its norms are polynomial in `Delta, 1/mu` with exponents independent of `R, r, D, epsilon`.
*Proof.* `G' + E_c`: Lemma 6 with polynomial costs in `1/mu` only, since `Delta^{-1} mu^{-a} << 1`; its frame acts on `c` only. `E_mix` is absorbed by `c_0 Delta N_eta/2`; it kills the `eta` vacuum and still does after a `c`-only frame change. So the operator without `E_rem` satisfies the hypothesis of Lemma 12. `E_rem` is allowed if `C Delta^{L-m} mu^{-A} << 1`, true for `mu >= Delta^{-delta}`, `delta` small. QED

(The band frame maps on-site fields to `c, eta` by a smooth one-body unitary; it is the last factor of the frame. Its reference vector is on-site in the new modes, of even parity at each site after counting the odd `f` particle as a fixed label; Lemmas 5-7 need definite parity at each site only.)

## 7. Scales below `mu_*`

**Claim 3.** If also `delta (R - P'' - 12) > L''`, where `L'', P''` are exponents fixed before `R`, then for `Delta` large the bound of Claim 2, with `b/8`, holds for all dyadic `mu <= mu_*`.
*Proof.* The light modes enter `Gamma(C_mu)V` only through filtered legs, with amplitude `phi_r + g` (Lemma 9 (b)). So `||dot H'||_k <= C mu^{R - P_k}`, uniformly in `Delta >= Delta_0`. Start from Claim 2 at `mu_*`, whose frame norms are polynomial in `Delta` and `1/mu_* <= 1/mu`. Steps (i), (ii) as before. All costs are fixed powers, so in the moving frame `|dot C| <= C (1+Delta)^{L''} mu^{R-P''} N`. For `mu <= Delta^{-delta}`
this is `<= C Delta^{L'' - delta(R-P''-12)} mu^{12} N`, as small as wanted times `mu^{12} N`. The losses in `b` are summable. As in Theorem D one application of Lemma 8 to the whole frame suffices; there is no iteration of orders. QED

**Order of choices.** `K, Q`; the finite list of orders; `L, m, delta` and all exponents; `R`; `r, D`; `M`; `epsilon`; `Delta`. The exponents in Lemmas 11-13 do not depend on `R`: they count operations and tested orders, and the favourable factor `mu^R` is discarded whenever a generator is only bounded.

## 8. Conclusions

1. On a given torus let `mu` be the largest dyadic scale `<= mu_0` with `2mu <` the least `|p|`. Then the cut and the mass vanish at all allowed momenta, `H'_{mu,mu} = H_NN`, and Claims 2 and 3 give a unique ground state and a gap `>= c/n`. `Spin(10)` acts trivially on it.
2. `mu_1 = mu_*`. In step (ii) `dot H'` lies in the algebra of the modes other than `psi(p)`, `|p| <= mu/2`; the unjoined operator gives the same filter `F`, which is invariant and translation covariant. Turn the form bound into a relative one with `N <= C (centred operator)/mu`, test on the joined light vacuum, restore the unjoined light factor, and compose the bounds over the scales
   below `mu`. The generators are `O(mu^{12})` through order `j` once `R` is large enough for that order.
3. As for Theorem D: min-max in each sector with `mu ~ L^{-1/2}`; the dispersion error is `O(|p|^3)`, relative size `O(mu^2)`. For the field: `ell(u)` changes by `O(mu^{10})|u|` under `D_mu`. In `H_mu`, `ell` is its light part with amplitude `A_ell(p)` plus a part odd in the rest factor; the latter only reaches rest states of energy `>= g_0 mu`, so after smearing in time at scale `L` it
   vanishes faster than any power of `L mu`. `Z = |A_ell(0)|^2 = 1/|Z(0)|^2`. QED

*Gates.* Each site has six bond ends, so `(V_x + V_{x+e_i})/6` summed over bonds gives `sum V_x`. For `n` even, bonds of one direction and one parity of `x_i` are disjoint. QED

## 9. Sharpened W2 and what is missing

If this proof survives its check, clauses W2.1-W2.3 hold for the generator `H_U` of a finite-depth nearest-neighbour circuit with **supplied** finite site content, on every even torus; and the model has no other light excitation at any fixed rescaled energy. That last property is one possible reading of W2-LIGHT; the owner has not chosen one.

- **`tick-stationarity`** is open: the ground state of `H_U` is not shown to be invariant under the tick. The model is gapless, so prethermal arguments do not give an exact statement.
- `ell` and `psi` are in the 16; the auxiliary register modes `f` are in other representations. On the enlarged site, W2.1 is a statement about the light field.
- The site content is finite but not computed, and surely large. It is not connected to the framework's one-site algebra or its candidate laws. SMG1's other rungs (gauging, the five-mode laws) are untouched.
- Finite tori only; the infinite-volume state is not constructed. No claim about generations, the gauge group or the origin of the symmetry.
