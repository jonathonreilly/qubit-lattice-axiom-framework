# Row 2331: boundary-influence bound (BI) for 4D SU(2) Wilson tori at one physical size

Status: done 2026-12-07. Author: Claude Fable 5.2 (laptop subagent). Nobody else has checked this note.
Labels: PROVED (complete written proof here), CHECKED (by whom), ARGUED, GUESSED, CITED (file and line).
Floating-point results are guides, never proof steps.
Record read: `~/ym4d-lead/clone`, lane `L = .claude/science/physics-loops/ym4d-hard-route-20261030`.
Read in full: `L/library/cmteo-collar-wilson.md` (row 2327). Read in part: `L/library/cmteo-collar-check.md`
(row 2326) sections 0-3 and 6-11; `L/library/cmteo-complete-cuts.md` (row 2328) sections 0, 1, 5-7;
`L/library/cmteo-check-complete-cuts.md` (row 2329) line 140; FINISH rows 1948, 1953, 2194, 2197, 2245, 2268,
2283, 2286, 2302, 2328, 2329 (the row text only). I did not read committee reports or other runs of this brief.
I did not open the October repository; statements about the family are CITED from row 2327 lines 3 and 15.
Scripts and outputs: `cmtep-boundary-influence/` next to this file.

## 0. Answer in brief

1. **(BI) is NOT proved. No equal success is proved.** The first unproved step is the collar response itself
   (section 7). No Wilson-specific estimate at positive physical distance is proved in this run. No
   counterexample to (BI) was found.
2. **PROVED (new, exact, no parameter integral; section 3).** For each shape j,
   `exp(2 A_j) = 1 + Cov_{mu_00}(rho^_0, rho^_1)`, where `rho^_i` is the density of the boundary law of collar i
   in the time-doubled torus B_(j+1) relative to two independent tori B_j. Hence
   `A_j <= (1/2) chi_{j,0} chi_{j,1}` with chi-square divergences between two *ordinary* torus laws on two slices
   at distance about r/4. This gives a second sufficient form, (BI-chi): `chi_{j,i}^2 <= 1/1000` for all j, i
   implies `Phi_2 <= 15/2000 < 1/100`. It uses no tilted law. It is a reformulation: it moves no estimate.
3. **PROVED (short structural facts on the collar form; section 4).** (a) The s-integral of the collar score is
   exactly the log cross ratio of the one-sheet collar kernel. (b) On the straight edge s = 0 the conditional
   mean m_0 is `-beta` times the conditional mean of the two one-sheet temporal energies; the cross-sheet part
   vanishes identically. (c) For every t, `int_0^1 ||m_0||_(s,t) ds >= 2 TV(mu_(0,t)|calB, mu_(1,t)|calB)`.
4. **ARGUED (new obstruction to the tilted form, not a counterexample; section 5).** For 0 < s < 1 the vertex
   gauge symmetry on the upper slice of the cut is only the diagonal one (PROVED). The relative frame of the two
   sheets is then a physical SU(2) site field on the three-dimensional cut with nearest-neighbour coupling about
   `2 s beta`. It is disordered for `2 s beta < K_c` and ordered above (K_c about 0.94, GUESSED). So the tilted
   law crosses a three-dimensional ordering transition at `s ~ 0.47/beta -> 0` and again at `1 - 0.47/beta`.
   The scalar comparator of row 2326 has no such transition. A proof of (BI) in the tilted law must control
   the conditional mean of the cut score through these two windows. (BI-chi) avoids the windows.
5. **GUIDE (section 1).** Chosen size: `r sqrt(sigma) = 10`. There the spectral model gives
   `int int ||m_0|| ||m_1|| ~ 2e-5 to 4.4e-5` on the largest shape (target 1/1000), and `chi_3^2 ~ 1.1e-5`.
   Both are about three times the size where the entrance E(r) itself is guessed to hold (rows 2283, 2286).
6. **Kill kinds.** K3 for the connected-cluster expansion of the collar log-kernel at this r: its convergence
   needs the crossover entry of rows 2194/2197 (section 6, method A). No K1. No K2.

## 1. GUIDE (criteria fixed before the scripts ran)

The criteria below were fixed in working notes before `chi2_scalar.py` and `guide_wilson.py` ran. The text
was written afterwards.

**Model (GUESSED).** Let K be the one-sheet transfer kernel across one collar (time `tau ~ r/4`), with
normalized kernel `p = 1 + sum_(n>=1) u_n h_n(x) h_n(y)`, `u_n = (lambda_n/lambda_0)^(tau/a)`, `h_n` orthonormal in
the vacuum law. By section 4 (a) the collar passes from the straight wiring `K(A^0,B^0)K(A^1,B^1)` to the
crossed wiring `K(A^0,B^1)K(A^1,B^0)`. To first order in the u_n the log ratio of two wirings has squared
vacuum L2 norm `4 sum u_n^2 = 4 theta_j`, where

    theta_j = Tr' exp(-(r/2) H)  on the spatial torus with j sides 2r and 3-j sides r

is the excited thermal trace at period r/2 (all states, with multiplicity). The model is
`chi_(j,i)^2 ~ 4 theta_j` and `int int ||m_0|| ||m_1|| ds dt ~ c theta_j` with `7.2 <= c <= 16`.

**Criteria.**
- G1 (calibration). On the massive scalar the exact chi^2 of section 3 must equal `4 theta_j` within a factor 3
  for m r in [20, 48], and the exact U of row 2326 must equal `(1/2) sum_j 2^(3-j) c theta_j` with one c
  within a factor 3 over that range. Otherwise the model is rejected.
- G2 (choice of r). Choose `x = r sqrt(sigma)` so that the model value of the j = 3 integral, with c = 16, is
  at most 1e-4 (margin 10 on 1/1000). It must stay below 1/1000 when every multiplicity is multiplied by 10.
- G3. Flux (torelon) states must contribute less than one percent of theta_j at the chosen x.

**Results (floating point; `chi2_scalar.out`, `guide_wilson.out`).**
- G1 holds. For the scalar, `chi_3^2/(4 theta_3)` is 1.009, 1.001, 1.000, 1.000 at m r = 20, 24, 28, 32
  (D = 256). `X := (1/2) sum_j 2^(3-j) chi_j^2` at D = 256 is 7.86e-3, 2.02e-4, 1.09e-7 at m r = 24, 32, 48.
  Row 2326 gives U = 1.444e-2, 3.63e-4, 1.87e-7 at the same points (CITED: `L/library/cmteo-collar-check.md`
  lines 125-132). So `U/X` = 1.84, 1.80, 1.71 and c = 7.2 +- 0.3. At small m r the first-order model fails:
  `chi_3^2/(4 theta_3)` is 1.33 at m r = 12 and 5.5 at m r = 8, and chi^2 is infinite when some mode has
  `3 exp(-omega delta) >= 1`.
- G2 holds at x = 10. Dilute gas with recalled SU(2) glueball masses in units of sqrt(sigma) (GUESSED:
  0+ 3.74, 2+ 5.62, 0+* 6.0, 0- 6.5, 2- 7.7, 1+ 10.0): `theta_3 = 2.74e-6`, so the j = 3 integral is
  2.0e-5 (c = 7.2) to 4.4e-5 (c = 16), and `chi_3^2 ~ 1.1e-5`. With tenfold multiplicities: 4.4e-4.
  At x = 8 the j = 3 value is 6e-4 to 1.4e-3: no margin. At x = 6 it is 1.8e-2 to 4e-2: fails.
- G3 holds: flux part of theta_3 at x = 10 is below 1e-19 (Luscher energy `sigma L - pi/(3L)`).
- The temperature is `T = 2/r = 0.2 sqrt(sigma)`, about 0.29 T_c (GUESSED T_c ~ 0.7 sqrt(sigma)).

**Chosen scale: r with r sqrt(sigma) = 10** (m_G r about 37; scalar threshold for U is m r ~ 25.5, for X about
23.5).

**Which way the estimate errs.** It can only be too small, for these reasons. (i) The model counts the two
wiring changes once each. The true s-profile of `||m_0||` runs through the two windows of section 5, and
nothing bounds its variation there. (ii) It is first order in the u_n and assumes vacuum laws on the
boundary slices; the tilted law is not that. (iii) The spectrum is GUESSED lattice data. The factor c = 16
against 7.2 is the only allowance. No part of the estimate is an upper bound.

**Units (ARGUED, conditional).** The brief fixes r in units where `a_N = 1/d_N`. The two-loop relation is
`a_phys Lambda = (beta_0 g^2)^(-51/121) exp(-3 pi^2 beta/11)`. The record states only
`beta/log(1/a_N) -> 11/(3 pi^2)`. If `a_N` equals `exp(-3 pi^2 beta/11)` up to a constant, the physical side of a
fixed r grows like `beta^(51/121)`, and every fixed r reaches `r_phys sqrt(sigma) >= 10` on the tail. If the
family's calibration absorbs the two-loop factor, r is the constant `10/sqrt(sigma)` in its units. I did not
decide which holds (row 2268 treats the drift as a conditional obstruction). No step below crosses between
cutoffs, so no additive error or drift is tracked.

## 2. Falsifiers (criteria fixed before the tests)

A method is rejected (K3) if the step it uses also holds for massless Maxwell, weak 4D compact U(1), weak 5D
SU(2), or the coexistence weights of rows 1948 and 1953. A method must pass the massive scalar at fixed m r,
charge the slow two-state factor, and leave a factor c per connected torus outside the interpolation.

No method in this note reaches a proof, so the table records where each candidate stops.

| Comparator | (BI-chi) as a hypothesis (section 3) | Method A: cluster expansion of the collar log-kernel | Method B: spectral (Hilbert-Schmidt) |
|---|---|---|---|
| Massless Maxwell | Fails, as it must: `chi_0 chi_1 >= exp(2 A_3) - 1 >= (1 + e^(-pi))^2 - 1 > 1/1000` (PROVED from section 3 and the Maxwell test, CITED `L/library/cmteo-collar-wilson.md` line 290) | Fails at entry: no blocked scale has small activities (free field, power-law kernel). ARGUED | Fails: theta_j is of order one at every r (scale invariance). ARGUED |
| Weak 4D compact U(1) | Fails if Phi_2 > 1/100 there; I did not prove that inequality. ARGUED (massless photon, as Maxwell) | Fails at entry (Coulomb phase). ARGUED | Fails (massless photon). ARGUED |
| Weak 5D SU(2) | Heuristic: Coulomb phase at weak coupling, as Maxwell | Fails at entry. Heuristic | Fails. Heuristic |
| Coexistence weights (rows 1948, 1953) | Fails, as it must: Phi_2 > 1/100 for D >= 3 (CITED `L/library/cmteo-collar-wilson.md` line 292), so some `chi_(j,0) chi_(j,1) > 1/1000` | Fails at entry: a KP class has one Gibbs state. ARGUED | Fails: a slow state gives theta of order one |
| Massive scalar, fixed m r | Passes: X < 1/100 for m r >= 24 at D = 64..256 (GUIDE). For m r >= 110 a uniform bound follows from the mode sum of row 2326 Theorem 2 (ARGUED, not rewritten) | Passes at large m l (ARGUED) | Passes |
| Slow two-state factor | Charged: `chi_0 chi_1 >= exp(2 fold) - 1` (PROVED, section 3) | Charged | Charged |
| Factor c per connected torus | The laws are probabilities, so c cancels; `15 log c` is added outside (PROVED, as row 2326 section 3) | Same | Same |

Method A needs, at this r, an effective density at some block side l in the class of row 2194: single-scale
Wilson heads with `|beta| <= 7/10` and gauge-invariant perturbations `||K_X|| <= (1/2) exp(-368 n_X)`. Row 2197
found that the proof forces a per-cell decay of about 278, so a one-cell term is at most about 1e-137
(CITED: FINISH rows 2194, 2197). At `r sqrt(sigma) = 10` the collar is about two such cells long (GUESSED
`l sqrt(sigma) ~ 1.3` from the strong-coupling tension `-log(beta/4)` at beta = 7/10), and a face has about
7000 cells on the largest shape. The spanning sum is then trivially small. The whole cost is the class entry
itself. That is the crossover entry. **K3 for this style at this r, by the brief's rule.**

## 3. PROVED: an exact covariance identity without parameter integrals, and (BI-chi)

Setting and notation as in the brief and row 2327: `W_00`, `J_i`, `mu_(s,t)`, `Z_(st)`, `A_j = 2F_j - F_(j+1)`,
collar interiors `I_0`, `I_1`, boundary links `calB = calB_0 u calB_1` (calB_i = the two boundary slices of
collar i, both sheets). I use these facts of row 2327, each re-derived:
- (F1) `Z_00 = Z_11 = exp(2 F_j)`, `Z_10 = Z_01 = exp(F_(j+1))`. Re-derivation: relabel the sheets on the strip of
  times 1..D/2. This permutes the stored links, keeps product Haar, and toggles both wirings. With one
  crossed cut the time circle closes after 2D steps and visits each sheet once.
- (F2) `J_i` reads only links of `I_i` (spatial links at times u_i and u_i + 1 and time links of step u_i; the
  boundary slices are at `u_i - w + 2` and `u_i + w - 1`, and w >= 4).
- (F3) Under `mu_00`, given calB, the two interiors are independent, and the conditional law of `I_i` reads
  only `calB_i`. Reason: every plaquette that reads a link of `I_i` reads only links of `I_i` and `calB_i`.

**Theorem 1.** Put `rho_i = E_(mu_00)[exp(J_i) | calB]`. Then `rho_i` is a function of `calB_i`, and

    E_00[rho_0] = E_00[rho_1] = exp(-A_j),     E_00[rho_0 rho_1] = 1,
    exp(2 A_j) = 1 + Cov_(mu_00)(rho^_0, rho^_1),      rho^_i = exp(A_j) rho_i.                    (T1)

Also `rho^_0 = d(mu_10|calB_0)/d(mu_00|calB_0)` and `rho^_1 = d(mu_01|calB_1)/d(mu_00|calB_1)`.

*Proof.* `Z_(st)/Z_00 = E_00[exp(s J_0 + t J_1)]`. By (F1), `E_00[exp(J_i)] = exp(F_(j+1) - 2F_j) = exp(-A_j)` and
`E_00[exp(J_0 + J_1)] = 1`. By (F2) and (F3), `E_00[exp(J_0 + J_1) | calB] = rho_0 rho_1`, and `rho_i` reads only
`calB_i`. The tower property gives the first line. Then `E[rho^_i] = 1` and `E[rho^_0 rho^_1] = exp(2 A_j)`.
The law `mu_10` has density `exp(J_0)/E_00[exp(J_0)]` relative to `mu_00`; its restriction to calB has density
`E_00[exp(J_0)|calB] exp(A_j) = rho^_0`, a function of `calB_0`. The same holds for `mu_01`. All integrands are
bounded (`|J_i| <= 4 beta M_j`), so every step is finite. QED

**Corollary 2 ((BI-chi) is sufficient).** Let `chi_(j,i)^2 = E_00[(rho^_i - 1)^2]`. This is the chi-square
divergence of the law of the two boundary slices of collar i (both sheets) in the torus B_(j+1), relative to
their law in two independent tori B_j. Then

    exp(2 A_j) - 1 <= chi_(j,0) chi_(j,1),      A_j <= (1/2) log(1 + chi_(j,0) chi_(j,1)) <= (1/2) chi_(j,0) chi_(j,1).

If `chi_(j,i)^2 <= 1/1000` for j = 0..3 and i = 0, 1, then `Phi_2 = sum_j 2^(3-j) A_j <= (1/2)(8+4+2+1)/1000
= 15/2000 < 1/100`. *Proof.* Cauchy-Schwarz in (T1), and `log(1+x) <= x`. The last inequality is
`(8+4+2+1)*100 < 2*1000`, checked by the Lean kernel (section 8). QED

**Remarks.**
- (T1) is an identity, so it also gives the lower bound `chi_(j,0) chi_(j,1) >= exp(2 A_j) - 1`. A slow two-state
  factor with fold f on one shape forces `chi_0 chi_1 >= exp(2f) - 1`. No normalization can hide it.
- In (T1) both laws are ordinary periodic Wilson laws. The slices of collar 0 are `(X_l^0, X_h^0, X_l^1, X_h^1)`.
  In two tori B_j the pairs `(X_l^b, X_h^b)` are independent and each has time separation `2w - 3`. In the
  torus B_(j+1) (time period 2D) the same four slices sit at times `l, h + D, l + D, h`.
- By section 4 (a), `rho_0` is the cross ratio of the one-sheet collar kernel. So `chi_(j,0)^2 + 1` is the mean
  of the squared cross ratio in the two-torus law, normalized. Row 2328 (C) asks for the supremum of that
  cross ratio over pins and fails for a gapped scalar. (BI-chi) asks for its second moment.
- **What (BI-chi) costs.** For the Gaussian the per-mode factor is finite only when `3 exp(-omega delta) < 1`
  (section 3a). So (BI-chi) has a large-field condition that (BI) does not have. For Wilson every quantity is
  finite at each cutoff (bounded scores); a uniform bound needs control of the squared cross ratio on rare
  boundary data. I have no such bound.
- (BI) and (BI-chi) are not compared in general. On the scalar, (BI-chi) is smaller by a factor about 1.8.

### 3a. Scalar check of (BI-chi) (hand derivation, unchecked; numbers are guides)

In the Gaussian of row 2326 (boundary layers `-w` and `w+1`, `delta = 2w+1`) only the sheet-odd field
`phi^- = (phi^0 - phi^1)/sqrt2` differs between the two laws. For a transverse mode of frequency omega it lives
on a periodic time ring of length D in two tori and on an antiperiodic ring in the doubled torus. With
`x = omega D/2`, `y = omega delta`, the variance ratios of `(a +- b)/sqrt2` are `1 + eps_(+-)`,

    eps_+ = -(1 + cosh(2x - y)) / ([cosh x + cosh(x - y)] cosh x),
    eps_- =  (cosh(2x - y) - 1) / ([cosh x - cosh(x - y)] cosh x),

and `1 + chi_j^2 = prod_k (1 - eps_+^2)^(-1/2) (1 - eps_-^2)^(-1/2)`. For large x, `eps_(+-) -> -+ 2e^(-y)/(1 +- e^(-y))`,
so `chi_j^2 ~ 4 sum_k exp(-2 omega_k delta) ~ 4 theta_j`. Output `chi2_scalar.out`:

| m r | X (D=64) | X (D=128) | X (D=256) | U of row 2326 (D=256) | Phi (D=256) |
|---|---|---|---|---|---|
| 12 | 1.14 | 1.47 | 1.68 | - | 1.2e-3 |
| 16 | 0.180 | 0.236 | 0.274 | - | 3.3e-5 |
| 20 | 2.91e-2 | 3.97e-2 | 4.70e-2 | 8.70e-2 | 8.3e-7 |
| 24 | 4.62e-3 | 6.49e-3 | 7.86e-3 | 1.444e-2 | 2.0e-8 |
| 28 | 7.20e-4 | 1.03e-3 | 1.28e-3 | 2.32e-3 | 4.5e-10 |
| 32 | 1.11e-4 | 1.61e-4 | 2.02e-4 | 3.63e-4 | 1.0e-11 |
| 48 | 6.3e-8 | 8.4e-8 | 1.09e-7 | 1.87e-7 | (underflow) |

X = `(1/2) sum_j 2^(3-j) chi_j^2`. X rises slowly with D, as U does. The threshold X = 1/100 is near m r = 23.5
at D = 256 (log-linear interpolation), against 25.5 for U. `Phi <= X` holds at every point. Like U, X decays as
`exp(-m r/2)` while Phi decays as `exp(-m r)`.

## 4. PROVED: three facts about the collar factors of (BI)

Write `G_lambda(A, B')` for the collar partition kernel of row 2327 (16), with `A = (A^0, A^1)` and
`B' = (B'^0, B'^1)` the two boundary slices, and `b_0 = d/dlambda log G_lambda`. Let K(X, Y) be the one-sheet kernel
of the same collar with straight wiring.

**(a) Integrated score = log cross ratio.** `G_0 = K(A^0,B'^0) K(A^1,B'^1)` and `G_1 = K(A^0,B'^1) K(A^1,B'^0)`.
So

    int_0^1 b_0(lambda; A, B') dlambda = log [ K(A^0,B'^1) K(A^1,B'^0) / (K(A^0,B'^0) K(A^1,B'^1)) ] = log rho_0 .

*Proof.* At lambda = 0 the interior weight is a product over the sheets. At lambda = 1 relabel the sheets on the
interior times above the cut and on the upper boundary slice; this is a bijection of the links that keeps
Haar and turns the crossed join into a straight one. The log weight is linear in lambda, `G_lambda > 0`, and the
score is bounded, so the fundamental theorem of calculus applies. `G_1/G_0 = E_00[exp(J_0) | calB]` by (F3). QED
The integral is at fixed boundary data. The norms in (BI) are taken in a law that changes with s, so (a) gives
no bound on (BI) by itself.

**(b) The straight edge.** For s = 0 and every t,

    E_mu[J_0 | calB] = -beta ( E_mu[E^0 | calB_0] + E_mu[E^1 | calB_0] ),      E^b = sum_e B_e^b . C_e^b ,

the one-sheet sum of temporal half traces at the cut step. In particular
`||m_0||_(mu_00)^2 = 2 beta^2 Var_(B_j)( E[E_(u_0) | X_l, X_h] )`.
*Proof.* `J_0 = -beta sum_e (B^0.C^0 + B^1.C^1 - B^0.C^1 - B^1.C^0)`. At s = 0 the conditional law of `I_0` given
calB is a product over the sheets (it does not depend on t). It is invariant under a vertex gauge
transformation `g_y` at the upper vertex `(y, u_0 + 1)` of sheet 0 alone, which is an interior vertex. This maps
`B_e^0 -> g_x^(-1) B_e^0 g_y` for e = (x, y) and fixes `C_e^1`. The Haar mean over `g_y` of `Re tr(M g_y)` is zero,
and x != y. So `E[B_e^0 . C_e^1 | calB] = 0`, and the same for the other cross term. The two sheets are
independent and identically distributed under `mu_00`, which gives the variance. QED
So at the straight edge the collar factor is the dependence, on slices at distance r/8, of the conditional
mean of a gauge-invariant one-sheet energy. It is not bare-visible. It needs a physical decay.

**(c) Lower bound by total variation.** For every t,
`int_0^1 ||m_0||_(mu_(s,t)) ds >= 2 TV( mu_(0,t)|calB , mu_(1,t)|calB )`.
*Proof.* For a calB-measurable g with |g| <= 1, `d/ds E_(s,t)[g] = Cov(g, J_0) = Cov(g, m_0)`, of absolute value at
most `||m_0||_2`. Integrate in s and take the supremum over g. QED
This is a lower bound on one factor of (BI) by a distance between boundary laws of different wirings. It
gives no cutoff-uniform positive number without a lower bound on physical correlations, which I do not have.
It is not a counterexample.

## 5. The tilted law crosses a wall transition (PROVED symmetry statement; ARGUED consequence)

**PROVED.** At a cut with 0 < s < 1 the log weight contains
`beta sum_e [(1-s)(B^0.C^0 + B^1.C^1) + s(B^0.C^1 + B^1.C^0)]`, `B_e^b = (H_x^b)^(-1) X_e^b H_y^b`.
It is invariant under `H^b -> H^b g`, `C^b -> g^(-1) C^b g` with the same site field g on both sheets. Under the
relative transformation `C^1 -> phi^(-1) C^1 phi` alone (with the links above the slice on sheet 1 transformed
accordingly, which is a symmetry of the rest of the weight) the crossed terms become
`B_e^0 . (phi_x^(-1) C_e^1 phi_y)`, which is not constant in phi. At s = 0 and s = 1 the full two-sheet vertex
symmetry holds. So for 0 < s < 1 the relative frame `phi_x` in SU(2) on the cut is not a gauge direction.

**ARGUED.** Around a configuration with `C^1 = phi^(-1) phi` pure gauge and `H^1 = phi`, the two crossed terms each
equal `n_x . n_y` for the unit 4-vector n of phi. So phi is a three-dimensional O(4) field with coupling
`K = 2 s beta` in a weakly fluctuating background (`g^2 = 4/beta`). For `K < K_c` (K_c ~ 0.94, GUESSED, the simple
cubic O(4) value) it is disordered, the crossed terms give only short closed loops, and the sheets stay
decoupled. For `K > K_c` it orders, the sheet-odd spatial field gets a cutoff-scale mass, and the sheets are
glued along the cut. By the relabeling symmetry the same happens at `1 - s`. So the wiring changes in two
windows near `s_c ~ 0.47/beta` and `1 - s_c`. They shrink like `1/log D` on the running tail.

**Consequences (ARGUED).**
- By section 4 (a) the changes of `log G_lambda` across the two windows add up to the log cross ratio. The
  profile of `||m_0||` in s is concentrated in the windows, where the cut is a near-critical three-dimensional
  system coupled to the four-dimensional field. A proof of (BI) must bound the boundary influence on the
  window's energy uniformly in the mesh. This is extra work that the gap alone does not supply.
- The scalar of row 2326 has no frame. Its windows are at the edges, of width O(a), and are paid exactly
  (CITED `L/library/cmteo-collar-check.md` line 30). So that calibration does not transfer to the s-profile of
  the Wilson law. Noncompact Maxwell behaves like the scalar (the frame is Gaussian and never disordered).
- The two-state control of row 2326 shows the same scaling: the score is of order log D and the tilt windows
  shrink like 1/log D (CITED `L/library/cmteo-collar-check.md` line 148).
- (BI-chi) has no interior parameter and no window. Its cost is the large-field condition of section 3.

## 6. Attempts at an upper bound, and where each stops

**Method A (connected-cluster expansion of the collar log-kernel, row 2329 L7).** Applied to `log rho_0` (section
4 (a)), clusters that touch one boundary slice cancel in the cross ratio. At the bare scale the expansion
parameter is `I_2(beta)/I_1(beta) -> 1` on the running tail: no convergence. At a blocked scale it needs the class
of row 2194. See section 2: K3 by the crossover rule. Smallness needed: Wilson head `|beta| <= 7/10` with
perturbations at most `(1/2) exp(-368 n_X)` at block side `l sqrt(sigma) ~ 1.3`.

**Method B (spectral).** `chi_(j,i)^2 ~ 4 theta_j` and `||m_i||` are controlled by the excited trace at period r/2
on the four spatial shapes. That is a thermal trace at physical size, the same kind of statement as E(r) at
half the period. It is the target restated. Not pursued.

**Method C (pointwise comparison of conditional laws at the bare scale).** Row 2327 already shows the Birkhoff
factor of one step tends to one (CITED `L/library/cmteo-collar-wilson.md` lines 258-268). Dobrushin-type
conditions need beta of order one. Nothing new.

**Method D (use of sections 3-5).** The exact identities (T1), 4 (a), 4 (b) contain no estimate. I looked for
a Wilson-specific inequality on `chi^2` or on `Var(E[E_u | X_l, X_h])` from reflection positivity, centre
symmetry or gauge covariance. Reflection positivity through the middle of a collar gives
`E[f theta f] >= 0`, a sign, not a rate. Centre symmetry splits `rho^_0 - 1` into flux sectors without bounding
any. I found no inequality. **No partial result of the kind asked in task item 4 is proved.**

## 7. The first unproved step, exactly

Family: the October construction, one witness and refinement, `beta = C.path.beta N p N` on every box, arbitrarily
fine jointly good meshes at cofinally many refined periods. Scale: `r sqrt(sigma) = 10` (GUIDE). Shapes
j = 0..3 (the laws involve B_j and B_(j+1), so all five boxes). Sectors: all; no gauge fixing, no flux
projection. Multiplicities: all (the norms are L2 norms of the full conditional mean or density).

Either of these is the first unproved step:

    (BI)      int_[0,1]^2 ||m_0||_2 ||m_1||_2 ds dt <= 1/1000        in the tilted laws mu_(s,t);
    (BI-chi)  chi^2( law of collar-i boundary slices in B_(j+1)  ||  the same in two tori B_j ) <= 1/1000 .

**Plainly: the first unproved step is the collar response itself. It is a covariance at physical separation
(r/8 from the cut, r/4 across the collar), restated. No Wilson-specific estimate at positive physical
distance is proved here.** (BI-chi) is a cleaner statement of it, between two ordinary torus laws. It is not
progress on the estimate.

## 8. Sources of the upper bounds

| Bound | Source |
|---|---|
| `A_j <= (1/2) chi_(j,0) chi_(j,1)`, `Phi_2 <= 15/2000` under (BI-chi) | Exact corner integrals, conditional independence across the collar boundaries, Cauchy-Schwarz. No expansion, no positivity, no coupling restriction. Algebra only |
| Scalar X < 1/100 for m r >= 24 | Exact Gaussian mode formulas, evaluated in floating point (GUIDE) |
| Wilson value at `r sqrt(sigma) = 10` | Spectral model with GUESSED data (GUIDE). Not a bound |
| Method A | Convergent expansion in block activities; needs the class of row 2194 at `|beta| <= 7/10`. Not available |

There is no upper bound on a Wilson quantity at positive physical distance in this note.

## 9. Lean, numerics, provenance

Lean 4.36.0 on the Mac mini, folder `/Volumes/SANDISK SSD/lean-replay/r2331`, 65 percent free memory before the
run. File `cmtep-boundary-influence/R2331.lean`, SHA-256
`828dcf442ff3d04aadd566beb7072c916679c2b0c79bf647a1bbabf07ea7514c` (same hash on the Mini). Command
`~/.elan/bin/lean -j1 -M 4000 R2331.lean`, exit 0, plain `decide`, no native_decide, no sorry. Output verbatim:

```text
'R2331.budget' does not depend on any axioms
```

The kernel checked exactly one statement: `(8 + 4 + 2 + 1) * 100 < 2 * 1000` over Nat. This is
`(1/2)(8+4+2+1)/1000 < 1/100` with denominators cleared. No other step of this note is kernel-checked.

Numerics: Python with numpy, `nice -n 15`, one BLAS/OMP thread, well under 2 GB. `chi2_scalar.py` /
`chi2_scalar.out` (its Phi column underflows for m r >= 40); `guide_wilson.py` / `guide_wilson.out`. Guides only.

Not done. The per-mode Gaussian formulas of section 3a were derived by hand and not checked by a second
derivation. The scalar U values are cited from row 2326, not recomputed. The October source was not read. The
wall transition of section 5 is argued, not simulated. No obstruction work beyond sections 4 (c) and 5 was done.

RESULT: (BI) is NOT proved, and no equal success is proved. PROVED (hand proofs, unchecked by another model):
the exact identity exp(2 A_j) = 1 + Cov_{mu_00}(rho^_0, rho^_1) between ordinary torus laws, hence the
interpolation-free sufficient form (BI-chi): chi-square <= 1/1000 on each collar and shape gives
Phi_2 <= 15/2000 (the one integer inequality is Lean-checked); the integrated collar score equals the log cross
ratio of the one-sheet collar kernel; on the straight edge m_0 is -beta times the conditional mean of the two
one-sheet temporal energies; int_0^1 ||m_0|| ds >= 2 TV of the boundary laws at s = 0 and s = 1; for 0 < s < 1
only the diagonal vertex symmetry survives on the cut. ARGUED: the tilted law crosses a three-dimensional
frame-ordering transition near s = 0.47/beta and 1 - 0.47/beta, absent in the scalar comparator, so (BI) in the
tilted law needs more than a gap. GUIDE (GUESSED data): at r sqrt(sigma) = 10 the collar budget on the largest
shape is about 2e-5 to 4.4e-5 against 1/1000; the estimate can only err low. FAILED: no cutoff-uniform Wilson
bound at positive physical distance, on any part of ||m_i||, of (17), or of chi^2. K3 for the connected-cluster
expansion of the collar log-kernel at this r (it needs the crossover entry of rows 2194/2197: Wilson head
|beta| <= 7/10 with perturbations <= (1/2) exp(-368 n_X)). No K1, no counterexample. First unproved step: the
collar response itself, (BI) or equivalently-purposed (BI-chi), which is a covariance at physical separation
restated, with no Wilson-specific estimate proved.
