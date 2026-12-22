lead: anthropic/claude-opus-5-6
lease_until: 2026-12-23T06:00:00Z

# W2 in Hamiltonian form: Theorems A, B and C

## State of attack

- Formulation: a supplied fermion-rotor model on Z^3 with on-site Spin(10). Dynamics is a Hamiltonian, not a tick.
- `finite-range` is attacked in `parts/w2-finite-range.md`, `nn-gates` in `parts/w2-nn.md`, `tick-stationarity` in `parts/w2-tick.md`.
- Method: Craig 2026, S2 and S6B, simplified. Differences are listed in "Credit".

## Obligations

- argued: fixed-field-gap given stated-model -> fluctuating-field
- argued: fluctuating-field given fixed-field-gap -> finite-register
- argued: finite-register given fluctuating-field, quasi-local-evolution -> finite-range

## 0. Conventions and model S16

`S` is the 16-dimensional half-spin representation of `Spin(10)`; `V = R^10` its vector representation; `S^9` the unit sphere
of `V`. `J = i sigma_2`. Coarse sites `j in (Z/n)^3`, `n` even. `K` is odd. Each coarse site owns `K^3` fine points; the
fine torus is `Lambda = (Z/Kn)^3`. Fine momenta `l in (-pi,pi]^3`, antiperiodic, so `l = 0` does not occur. `|.|` is Euclidean.

**Fields.** At each fine point: `ell(y), rho(y) in C^2 (x) S`. At each coarse site: a rotor `X_j in S^9`, Hilbert space
`L^2(S^9)` with the normalized invariant measure; `1_j` is the constant function and `Q_j = 1 - |1_j><1_j|`.
`Spin(10)` acts on site `j` by `S` on all its fermions and by rotation of `X_j`. This is an on-site even unitary
representation `U_g`.

**Clifford map.** `N: V -> Sym^2(S*)`, real linear, with `N(X)^dagger N(Y) + N(Y)^dagger N(X) = 2 X.Y` and
`N(gX) = S(g)^{-T} N(X) S(g)^{-1}` in the convention where `N` pairs annihilators (the creation matrix is the adjoint).

**Symbols.** Fix smooth radial `chi` on R^3, `chi = 1` for `|l| <= 1/2`, `chi = 0` for `|l| >= 1`, `0 <= chi <= 1`. Put

    S_i(l) = chi(l) l_i + (1 - chi(l)) sin l_i,   s = sum_i sigma_i S_i,   m = 1 - chi,   E^2 = |S|^2 + m^2.

These are smooth and periodic; `S` is odd and `m` even. For `1/2 <= |l| <= 1`, `|S_i| >= |sin l_i| >= sin(1)|l_i|`, so
`|S|^2 >= sin(1)^2/4 > .177`. For `|l| >= 1`, `m = 1`. For `|l| <= 1/2`, `S = l` and `m = 0`.

**One-body operator at a fine field `X(y) in S^9`.** Quadratic Hamiltonian with number part `-s` on `ell`, `+s` on `rho`, `m`
between `ell` and `rho`, and on-site pairing `J (x) N(X(y))` on `rho`. In Nambu space, rotate hole spins by `J`. Then

    H_X = [ -s tau   m tau      ]
          [  m tau   s tau + T_X ],     tau = diag(1,-1) on (particle, hole),

`T_X` Hermitian, on-site, off-diagonal in `tau`, `T_X^2 = 1`, `{T_X, tau} = 0`, `[T_X, sigma_i] = 0`,
`||T_X(y) - T_X(y')|| = |X(y) - X(y')|`. (Signs: the hole block of `h(l)` is `-conj h(-l)`; `J conj(sigma) J^{-1} = -sigma`; `s`
is odd, `m` even. The last identity is the Clifford relation.)

**Splitting.** Since `m = 0` for `|l| <= 1/2`, the `ell` modes with `|l| < 1/2` ("low") decouple from all others at every `X`. Call the
remaining modes "var": all `rho` and the `ell` with `|l| >= 1/2`. One-body space = low + var, `H_X = H_low + H_X,var`, and
`H_low = -s tau = -sigma.l tau` does not depend on `X`.

## 1. Interpolation (Craig S2C, restated with our constants)

**Lemma 1.** Let `p <= 4` and let vertex data be `p-1` uniform orientations `s_1,...` and one coarse configuration
`X = (X_j)`. For almost every vertex data and every barycentric weight `b` in the `p`-simplex there is a field `X(y;b) in S^9` with:

1. `|X(y;b) - X(y';b)| <= 72 |y - y'|_inf / K` for fine points at distance `|y-y'|_inf`;
2. it depends only on the `X_j` at the eight corners of a coarse cube containing `y`; on a face of the simplex it is the field of that
   face; if only `s_i` has weight it is the constant `s_i`; at `b = X` and `y = j` a coarse site, it is `X_j`;
3. it commutes with `SO(10)`, coarse translations and cubic rotations;
4. it is continuous in `b` and smooth on each closed cell of a finite polyhedral subdivision of the simplex independent of `y` and of the
   data, with derivatives bounded by constants depending only on `K`-independent quantities.

*Proof.* Put a unit cube with coarse sites at its corners, `y` relative to its centre, `a_i = 4|y_i| in [0,2]`, `a* = max a_i`.
For `t in (0,1)` fix the coordinates with `a_i > t` to the nearer side. Let `D(t)` be the vertices of the resulting face (none if
no coordinate is fixed), with the centre added if `t > a* - 1`. *The sets `D(t)` form a chain:* while `t < a*` faces grow and the
centre is only ever added; for `t >= a*`, `D = {centre}`, and then `a* < 1`, so the centre was present for every `t` in `(0,1)`.
Some coordinate is fixed whenever corners are present, so `D` has at most 4 corners and the centre. Let `rank D` be the face dimension
plus one if the centre is present, and `rank {centre} = 0`. Rank is strictly increasing along the chain and at most 3.
The centre carries the label `(1/8) sum of the eight corner orientations`.

For `u in (0,1)` let `F(u) = {i : b_i > (1-u)/4}`. It is nonempty because `max b_i >= 1/4`, and increases with `u`. The list of `(D,F)`
has one column per uniform vertex in `F` and, if the vertex `X` is in `F`, one column per label in `D`: at most `3 + 5 = 8` columns.
For almost every data all these lists are linearly independent: a corner is an independent random vector, and the centre label contains
independent corners not in `D`. The *pole* of a list is the normalized point of its affine hull nearest `0`; that point `a` is nonzero and satisfies
`a.v = |a|^2` for every `v` in the affine hull. For nested lists `A in A'` this gives `a.a' = |a'|^2 > 0`.

Let `v_D` be the normalized mean of `pole(D,F(u))` over `rank(D)/4 < u < (rank(D)+1)/4`, and `X(y;b)` the normalized mean of
`v_{D(t)}` over `t in (0,1)`. If `D` is strictly inside `D'` then the `u`-interval of `D` precedes that of `D'`, so all lists used are nested and
all poles have nonnegative scalar products. A mean of unit vectors with nonnegative products and weights `w_1..w_k` has norm
`>= (sum w^2)^{1/2} >= k^{-1/2}`. Here `k <= 4` for `v_D` and `k <= 5` for the mean over `t` (four break points `a_1,a_2,a_3,a*-1`).

(1) `v_D` does not depend on `y`. Moving `y` by `d` (coarse units) moves each of four break points by at most `4|d|_inf`, so the mean
over `t` changes by at most `32|d|_inf` (four intervals of total length `16|d|_inf`, integrand changes by at most 2), and the normalized mean by at most `sqrt5` times that: `32 sqrt5 < 72`. When `y_i` changes
sign, `a_i = 0` and coordinate `i` is never fixed, so there is no jump. On a cube face some `a_i = 2`, so `a* = 2`, the centre is absent and the
coordinate is always fixed: neighbouring cubes agree, and the bound extends along segments. (2), (3) are read off. (4) The weights
of the poles are piecewise linear in `b` with breaks on the hyperplanes `1 - 4b_i = h/4` and `b_i = b_j`, and the norms are bounded below. QED

From now on "field" means `X(.;b)` for generic data; exceptional data have measure zero.

## 2. Theorem A: the gap at fixed field

**Theorem A.** There is `K_0` such that for all odd `K >= K_0`, all even `n`, and every field of Lemma 1,
`(H_X,var)^2 >= 1/10`. For uniform `X`, `(H_X,var)^2 >= .177`. The low modes have `H_low = -sigma.l tau` exactly.

*Proof.* For `u` in the `ell`-part of var and `v` in the `rho` space,

    |H_X(u,v)|^2 = |su - mv|^2 + |mu + sv + tau T v|^2     (multiply both rows by tau, which commutes with s and m).

`s` and `m` commute and are Hermitian, so the terms `-2Re<su,mv> + 2Re<mu,sv>` cancel. With `|tau T v| = |v|`,

    |H_X(u,v)|^2 = <u,E^2 u> + <v,(E^2+1)v> + 2Re<mu, tau T v> + 2Re<sv, tau T v>.

Because `{T,tau} = 0`, `2Re<sv,tau T v> = <v, tau [s,T] v>`. Put `w = tau T v`; `|w| = |v|` and
`<v,E^2 v> = <w,E^2 w> - <v, T[E^2,T] v>`. Hence

    |H_X(u,v)|^2 >= <u,E^2 u> + 2Re<mu,w> + <w,(E^2+1)w> - e |v|^2,    e = ||[s,T]|| + ||[E^2,T]||.

The quadratic form in `(u,w)` is diagonal in `l`. Where `u` is present its matrix `[[E^2, m],[m, E^2+1]]` has least eigenvalue
`E^2 + 1/2 - (1/4 + m^2)^{1/2}`. For `m = 1` this is at least `3/2 - sqrt5/2 > .38`. For `1/2 <= |l| <= 1`, `(1/4+m^2)^{1/2} <= 1/2 + m^2`, so it
is at least `|S|^2 > .177`. Where only `w` is present the form is `>= 1`. So the form is `>= .177 |(u,v)|^2`.

A Fourier multiplier `f` with kernel `f^(d)` has `||[f,T]|| <= sum_d |f^(d)| sup_y |X(y+d)-X(y)| <= (72/K) sum_d |d|_inf |f^(d)|`, using
`||T_X - T_Y|| = |X-Y|`; for `s` replace `|f^(d)|` by `|S^(d)|`. The sums are finite since the symbols are smooth. So `e <= C/K`,
and `e <= .077` for `K >= K_0 = C/.077`. For uniform `X`, `e = 0`. QED

**Corollary (model P16 of T1).** Changing the singlet as in T1 leaves the `X`-dependent block of S2C unchanged: that block contains all
`R'` and the `L'` with `|l| > .34`, and the removed Majorana mass is supported at `|l| < .2`. The `X`-independent block becomes sixteen copies of
the paper's charged-flavour block. So P2 for P16 follows if the paper's bounds hold. *We have not
re-proved the paper's table; P16 stays conditional on it. S16 does not use it.*

**W2.1.** `S (x) S = V + Lambda^3 V + (Lambda^5 V)_+` has no trivial summand, so `Sym^2(S)^{Spin(10)} = 0`. Under the lift of `U(5)` to `Spin(10)` (charges of its Lie algebra; they do not descend to the matrix group), `S = 1_5 + 10_1 + 5bar_{-3}`
and no two charges sum to zero, so it vanishes already for `U(5)`.

## 3. Vacuum phases

Work in the var Fock space of a finite torus. `q(A)` is the traceless Fock lift of a one-body Nambu operator (`[q(A),q(B)] = q([A,B])`). Let `P = P(b)` be the
negative spectral projector of `H_{X(.;b),var}`; `q(H)` has a unique ground line, with `<q(A)> = tr(PA)/2`. Along an edge of a simplex, let `U`
solve `U' = q([P',P])U` (Kato). It carries ground lines to ground lines with zero vacuum expectation of its generator, that is by parallel transport.

**Lemma 2 (flux).** For a triangle with ordered vertices `(1,2,3)` and weights `(1-b1-b2,b1,b2)` put

    Phi(1,2,3) = -(1/2) int tr P [d_1 P, d_2 P] db1 db2   (purely imaginary).

Then `U(2->3) U(1->2) = e^{Phi(1,2,3)} U(1->3)` on the ground line of vertex 1, and for a tetrahedron the alternating sum of the four
`Phi` is **exactly zero**, not only modulo `2 pi i`. *Proof.* The curvature of the transport is `-<[K_1,K_2]>`, `K_i = q([d_iP,P])`, and
`tr P[[d_1P,P],[d_2P,P]] = -tr P[d_1P,d_2P]`. The two-form `tr P dP dP` is closed, because `tr dP dP dP = 0` (`dP` is off-diagonal for `P`).
It is smooth on each polyhedral cell and its pull-backs to a common face agree. Apply Stokes on each cell. QED

**Equivariant uniform vacua.** Fix `e in S^9` and a unit ground vector `Omega_e`. `Stab(e) = Spin(9)` acts on its line by a character, which is trivial
because `Spin(9)` is connected and semisimple. So `Omega_{ge} := U_g Omega_e` is well defined for every point of `S^9`.

**Lemma 3.** For `s != -t`, `U(s->t) Omega_s = Omega_t`. *Proof.* (The edge field between two uniform vertices need not be uniform
inside the edge; this is not used.) `U(s->t)Omega_s = c(s,t)Omega_t`, `|c| = 1`, `c(gs,gt) = c(s,t)`. The edge
field is symmetric under exchanging the vertices, so `c(t,s) = c(s,t)^{-1}`. Some `g in SO(10)` exchanges `s` and `t`, so `c(t,s) = c(s,t)`. Hence
`c = +-1`. It is continuous on the connected set `s != -t`, and `c(s,s) = 1`. QED

**Lemma 4.** For a uniform `s` and a coarse configuration `X` put

    V_s(X) = exp( int_{S^9} Phi(s,t,X) dt ) U(s->X),      Omega(X) = V_s(X) Omega_s.

For each fixed pair `s, u` the two definitions agree for almost every `X`, so they are equal as vectors of `F_var (x) L^2`; and for each fixed `g`, `U_g Omega(X) = Omega(gX)` for almost every `X`.
(There is no single full-measure set of `X` that works for all `s`: `s = -X_j` is always excluded. Only the statement for fixed pairs is used below. Antipodal pairs are compared through a third reference.) *Proof.* By Lemma 3 and Lemma 2 for `(s,u,X)`,
`U(u->X)Omega_u = e^{Phi(s,u,X)} U(s->X)Omega_s`. So the ratio of the definitions with `u` and `s` is the exponential of
`int [Phi(u,t,X) + Phi(s,u,X) - Phi(s,t,X)] dt`, which by the tetrahedron identity equals `f(s,u) = int Phi(s,u,t) dt`. `f` is antisymmetric and
invariant, and some `g` exchanges `s` and `u`, so `f = 0`. Equivariance: all ingredients commute with `g`, so `U_g Omega(X)` is the vector defined with
reference `gs` at `gX`. QED

(The averaging over a second reference is Craig's, who adapts Part VII of the OpenAI Yang-Mills account. Lemma 3 and `f = 0` remove
the remaining constant phase, so no character has to be discussed.)

## 4. Theorem B: the fluctuating field

An operator `sum_{x,r} A_{x,r}` with `A_{x,r}` even and supported in the ball `B_r(x)` is **rapid** if
`||A||_k = sup_x sum_r (1+r)^k ||A_{x,r}|| < infinity` for every `k`, uniformly in `n`.

**Input QL (quasi-local evolution, standard).** If `G_t` is skew and rapid, its evolution over unit time maps rapid operators to rapid operators, with
bounds depending only on the norms of `G` and of the input, whatever the on-site dimension (Lieb-Robinson; Nachtergaele-Sims-Young 2019; a short proof is in Craig S6B).

**Theorem B.** Let `K >= K_0`. On fermions `(x)` rotors there is a self-adjoint `H`, with these properties, uniformly in `n`:

1. `H` is rapid, commutes with the on-site action of `Spin(10)`, and with coarse translations.
2. The Fock space factors as `F_low (x) F_var`, and `H = q(H_low) (x) 1 + 1 (x) H_var`, where `q(H_low)` is the free Hamiltonian
   `sum_{|l|<1/2} ell(l)^dagger (-sigma.l) ell(l)`.
3. `H_var >= 0` has a unique ground state `Psi`, `U_g Psi = Psi`, and `H_var >= g (1 - |Psi><Psi|)` with `g = .42`.

So the excitation spectrum of `H` below `.42`, measured from its ground energy (the filled sea of `H_low`), with multiplicities and symmetry labels, is that of one free left-handed Weyl field in the 16.

*Proof.* Let `h_s = q(H_{s,var}) - E_0 + sum_j Q_j` for uniform `s`. It is a sum of commuting nonnegative terms; its ground state is `Omega_s (x) 1` and its gap is at least
`min(sqrt(.177), 1) > .42`. Let `(W_s Psi)(X) = V_s(X) Psi(X)`, a unitary of `F_var (x) L^2`. Put

    H_var = int_{S^9} W_s h_s W_s^* ds.

`W_s h_s W_s^*` has the unique ground state `W_s(Omega_s (x) 1) = [X -> Omega(X)] =: Psi`, **the same for every `s`** (Lemma 4), and gap `> .42`. So
each integrand is `>= .42 (1 - |Psi><Psi|)`, and so is the average. `U_g W_s h_s W_s^* U_g^* = W_{gs} h_{gs} W_{gs}^*`, so `H_var` is invariant; `(U_g Psi)(X) = U_g Omega(g^{-1}X) = Omega(X)`.
Translations: the construction is covariant, and `Psi` is an eigenvector.

*Locality.* The sharp cut `|l| = 1/2` is not local, so extend to all modes. Let `kappa(l)` be smooth, `1` for `|l| <= 1/8`, `0` for `|l| >= 1/4`, and let `H'_X` be
`H_X` with the fixed extra pairing `kappa(l) T_e` on `ell`. It has smooth symbols, equals `H_X` on var, and on low its square is `|l|^2 + kappa^2 >= 1/64`. Low is decoupled from
var and `H'_{X,low}` does not depend on `X`. So the negative projector `P'` satisfies `dP' = dP` (extended by zero), and `[dP',P'] = [dP,P]`, and the trace in
`Phi` is unchanged. `H'_X` is gapped with rapidly decaying kernel, so smooth functions of it have rapidly decaying kernels, and so do the derivatives of `P'` in `b`; a change of `X`
at distance `r` changes them by `O(r^{-k})`. Hence the generator of `V_s(X)`, including the scalar `int Phi dt = sum_y (local trace at y)`, is a rapid operator on fermions `(x)` rotors
(multiplication in `X`), with one-body part annihilating low. By QL, `W_s (q(H_s) + sum Q_j) W_s^*` is rapid when `W_s` is the lift to all fermions; it equals
`q(H_low) (x) 1 + 1 (x) (W_s h_s W_s^* + const)`. Average over `s`. QED

**Corollary (W2.1-W2.3 in Hamiltonian form).** The field `ell(y)` is a canonical on-site field in the 16. Its two-point function in the ground state of `H` has, for `|l| < 1/2`, exactly
the free left-handed Weyl form with speed 1 at all times, because `ell(l)` for these `l` lies in the low factor. So its scaling limit is the free one with `Z = c = 1`. The state is pure and symmetric. The
last sentence of Theorem B is stronger than "no other light field in the two-point function"; it is a statement about the full spectrum of the ungauged model, for each `n`.

## 5. Stability with a product vacuum

Sites are coarse sites with all their modes and the rotor. `o` is a product vector **of definite fermion parity at each site** (otherwise Lemmas 5 and 7 are false), so all `n_i` are even; perturbations are even and self-adjoint, `c > 0`, and "generated by a rapid operator" means the unitary evolution of a skew one over bounded time.
Here `n_i = 1 - |o_i><o_i|`, `N = sum n_i`, and for a ball `B`, `F_B = 1 - (x)_{i in B}|o_i><o_i| <= sum_{i in B} n_i`.

**Lemma 5.** Let `A` be rapid, self-adjoint, `A o = 0`. Then `A` can be regrouped as a rapid sum of terms each of which annihilates `o`, with `||A'||_k <= C_k ||A||_{k+c}`; consequently
`|<phi,A phi>| <= C ||A||_c <phi,N phi>`. The same holds for a single quasi-local operator.
*Proof.* For a term `A_Z`, write `A_Z o = c_Z o + sum_{S != 0} v_{Z,S}` with `v_{Z,S}` the part whose set of excited sites is exactly `S`. Then `sum_Z c_Z = 0` and, for each `S`, `sum_Z v_{Z,S} = 0`. Let `B(S)` be the ball
around the first site of `S` with radius `diam S` rounded up to an integer; it depends on `S` only. Subtract `c_Z` and `K_{Z,S} + K_{Z,S}^*`, `K_{Z,S} = |v_{Z,S}><o_{B(S)}|` (tensored with the identity outside). For each `S` the `K_{Z,S}` have the same bra, so they
sum to zero over `Z`. The new term annihilates `o`. For fixed `Z` the `S` are grouped by `B(S)`: at most `|Z| (2r+1)` groups, and in one group the sum of `K` has norm `<= ||A_Z||` by orthogonality.
The support stays within `B_{4r}`. A term annihilating `o` with support in `B` is bounded in form by its norm times `F_B`. Sum. QED

**Lemma 6 (stability).** Let `A` be rapid and self-adjoint, `A o = 0`, `A >= cN`, `c > 0`, and `d` rapid and self-adjoint. There is `lambda_0 > 0`, depending only on `c` and finitely many norms of `A` and `d`, such that for
`0 <= lambda <= lambda_0`: `A + lambda d` has a unique ground state and there is a unitary `U`, generated by a rapid operator with bounds of the same kind, with `U^*(A + lambda d)U - E >= (c/2)N` and
`U^*(A + lambda d)U o = E o`.
*Proof.* Let `w` be the odd function of Hastings' quasi-adiabatic filter for the gap `c/4` (Bachmann-Michalakis-Nachtergaele-Sims 2012): it decays faster than any power, and
`F_lambda = i int w(t) e^{it(A+lambda d)} d e^{-it(A+lambda d)} dt` makes `Y = d + [A + lambda d, F_lambda]` have no matrix element between energies differing by `c/4` or more. `F_lambda` and `Y` are rapid with bounds that do not use any gap; the time integral needs bounds on the evolution that grow only polynomially in `t`, which is Lemma 8 of `w2-finite-range.md`. Let `U' = F U`.
As long as the gap exceeds `c/4`, `U o` spans the ground space. Then `C = U^*(A + lambda d)U - E` annihilates `o`, and so does `C' = U^*YU - E'`. Lemma 5: `|C'| <= M N` in form, `M` depending only on the listed norms.
So `C >= (c - lambda M)N`, hence the gap stays `>= c/2` while `lambda <= c/(2M)`, and it cannot reach `c/4` first. QED

**Lemma 7.** If `Y` is generated by a rapid operator and `Y o` is proportional to `o`, then `Y N Y^* >= c'N`, `c' > 0` depending only on the bounds. *Proof.* `Y^* n_j Y` is quasi-local around `j` and annihilates `o`; by Lemma 5 it is `<= sum_r f(r) F_{B_r(j)}` with
`f` rapidly decaying. Sum over `j`: `Y^* N Y <= C N`. QED

## 6. Theorem C: finite registers

Let `R_Q` be the space of polynomials of degree `<= Q` on `S^9`, `Pi = Pi_Q` the projection of all rotors onto it; it commutes with `U_g`.

**Theorem C.** For `K >= K_0` there is `Q_0` such that for each `Q >= Q_0`, with rotor register `R_Q` (finite dimensional), there is a rapid `H_Q` with the properties 1-3 of Theorem B, with some `g > 0` independent of `n` in place of `.42`. The light factor is
still exactly `q(H_low)`.

*Proof.* Let `G_s(t)` be the generator of `W_s` and `W_{s,Q}` the evolution generated by `Pi G_s(t) Pi` on the finite registers. Put `H_{var,Q} = int ds W_{s,Q} h_s W_{s,Q}^*`. (Constants lie in `R_Q`, so `h_s` acts.) Symmetry, translation covariance, rapidity (bounds uniform in `Q`: `Pi` is a
product of on-site projections) and the splitting of the low factor hold as before, since the one-body part of `G_s` annihilates low. Each integrand still has gap `> .42`, but its ground state `Psi_{s,Q} = W_{s,Q}(Omega_s (x) 1)` now depends on `s`. We show the average keeps a gap.

*(a) Add a fixed gapped low sector.* Let `h'_s = h_s + [q(H'_{low}) - const]`, with the pairing `kappa T_e` on low for **every** `s`. Low is a separate factor, so a gap of the resulting average implies the gap of `H_{var,Q}`. The purpose is a product reference state.

*(b) Product frame.* The uniform operator `H'_e` is joined to an on-site pairing by a gapped path: add `a T_e` on `ell`, raising `a(l)` from `kappa` to 1, then scale `s` and `m` to zero. With pairings `aT` on `ell` and `T` on `rho` the square is `[[E^2 + a^2, (1-a) m tau T],[., E^2 + 1]]` with `0 <= a <= 1`; it is bounded
below uniformly: its determinant is at least `(E^2+a^2)(E^2+1) - (1-a)^2 E^2 = (E^2+a)^2`, its trace is bounded, and `E^2 + a >= 1/64`. At `a = 1` it is `E^2 + 1`. Kato transport along the path is the Fock lift of a one-body unitary with rapid kernel: call it `D_e`, and `o` the on-site paired vacuum `(x)` constants. For other `s` let `D_s = K_{e->s} D_e`, `K_{e->s}` the var Kato transport along
the geodesic of uniform fields (`s != -e`; its speed is at most `pi`, so the bounds are uniform in `s`). Then `D_s o` is the ground state of `h'_s` up to a phase.

*(c) Positive local terms.* `A_s = D_s^* h'_s D_s - const` is a quadratic form `sum a_i^dagger h_{ij} a_j + sum_j Q_j` in operators `a_i` annihilating `o`, `h >= 1/8`. Writing `h = 1/16 + (h - 1/16)` and taking the square root of the second term (a smooth function of a gapped rapid kernel) gives `A_s = sum_x A_{s,x}`, `A_{s,x} >= 0`, `A_{s,x} o = 0`,
quasi-local around `x`, and `A_s >= N/16`.

*(d) Closeness.* Frame `T = W_{e,Q} D_e`. `T^* (W_{s,Q} h'_s W_{s,Q}^* - const) T = Y_s A_s Y_s^*`, `Y_s = T^* W_{s,Q} D_s`. Let `B_x = Y_s A_{s,x} Y_s^* >= 0`. (For `s = -e` take any one meridian in (b).) *Claim:* `eta_Q = sup_{n,s,x} ||B_x o|| -> 0` as `Q -> infinity`.
By unitarity `||B_x o|| = ||A_{s,x} D_s^* W_{s,Q}^* phi_Q||`, `phi_Q = W_{e,Q} D_e o`.
(i) *Reduction to finitely many patch problems.* Approximate the generators of `W_s` and `D_e` by terms built from finite lists of lattice paths: smooth hoppings cut at range `h`, and projectors expanded in a convergent power series of the gapped `H'_X`, cut at order `h`. The error beats every power of `h`, uniformly in `n, s`. Such a term is given by the same formula for
every `n` larger than a size fixed by `h`, after a translation that puts the antiperiodic seam elsewhere; below that size there are finitely many tori. By QL, dropping all generator terms except those inside `B_R(x)` changes `||B_x o||` by at most `tail(R)`, uniformly in `n, s` and `Q <= infinity` (compression does not increase norms). So at fixed `R` only finitely many patch problems occur.
*This uniformity in `n` does not follow from rapid decay alone; it uses that the interaction is the same local formula at every volume.* (ii) *One patch problem.* `Pi_Q -> 1` strongly and the restricted generators are bounded, so `W_{e,Q}` and its adjoint converge strongly. `W_{s,Q}^* phi_Q = U_g W_{e,Q}^* U_g^* phi_Q`, `s = ge`. Since `phi_Q -> phi` in norm and `{U_g^* phi}` is
compact, the convergence is uniform in `s`; `A_{s,x} D_s^*` is bounded and does not depend on `Q`. (iii) At `Q = infinity` on the full torus `B_x o = 0` by Lemma 4. So `limsup_Q eta_Q <= 2 tail(R)` for every `R`. Hence the claim.

*(e) Correct each term.* Let `p_x` be the projection onto `o` on `B_R(x)` and `B''_x = (1-p_x)B_x(1-p_x)`. Then `B''_x >= 0`, `B''_x o = 0`, and `||B''_x - B_x|| <= 3||B_x p_x|| <= 3 eta_Q + tail(R)`. Take `Q` with `eta_Q <= tail(R)`. Then `sum_x (B''_x - B_x) = lambda d` with `lambda = tail(R)^{1/2}` and all norms of `d` bounded independently of `R`, `Q`, `s`
(terms of radius `<= R` have norm `<= C tail(R)`, longer ones `<= tail(r)`, and `tail` beats every power). So `B''_s = Y_s (A_s + lambda d_s) Y_s^*` with `d_s` rapid. For `R` large, Lemma 6 gives it a unique ground state and a gap. Since `B''_s >= 0` and `B''_s o = 0`, that ground state is `o`, and `E = 0`. So
`B''_s >= (1/32) Y' N Y'^*` with `Y' = Y_s U`, `Y'o` proportional to `o`, and Lemma 7 gives `B''_s >= c'N` with `c'` independent of `s, Q, R, n`.

*(f) Average.* `int B''_s ds >= c'N` annihilates `o` and is rapid. The average of the true operators differs from it by `lambda d'`, `d'` rapid with bounds independent of `R`, `Q`. For `R` large Lemma 6 applies again: unique ground state, gap `>= c'/2`. The ground state of `H_{var,Q}` is unique, so `Spin(10)` acts on it by a character, which is trivial. The average of nonnegative terms need not have ground energy exactly `0`; subtract it, which is `O(1)` per site. QED

## 7. What this is and is not

- It is the ungauged Hamiltonian form of W2, clauses W2.1-W2.3, on supplied content: `64 K^3` fermion modes and one finite rotor register per site, one family.
- Interactions decay faster than any power. They are **not** of finite range, so this is not yet a law of the SMG1 type. The gate form NN-a, the owner's R-GEN reading and tick stationarity are not addressed.
- `K_0`, `Q_0` and `g` in Theorem C are finite but not computed.
- No gauge field. No claim about the axioms: the fermions, rotors, symmetry group and Hamiltonian are supplied.

## Check history

Checked once at commit `f4119edaf4` by gpt-6.3-astra (max), a different provider, working from the text without the author's view: see `checks/`. Its corrections are in this version: the quantifier in Lemma 4, ground-energy subtraction in Theorem B, parity and self-adjointness hypotheses in Lemmas 5-7,
and the uniformity in volume in C(d), whose repair is the checker's.

## Credit

The mechanism is Kitaev's and Wen's; the construction with a fine lattice, the interpolation, the Kato transport with averaged reference phase, the averaging of the Hamiltonian, and the stability strategy are Craig's (S2C-S2F).
Changes made here: a light 16 and exact `Spin(10)` (Craig has a light 10+5bar, `SU(5)` and a Majorana singlet); no separate coarse fermions, since nothing is gauged; a hand proof of the fixed-field gap for large `K` in place of a computer-assisted
bound at `K = 19`; exact splitting of the light modes in place of a temporary copy; Lemma 3 and `f = 0`; the short argument (d)-(f) in place of explicit constants. Other sources: Kato; Hastings; Bachmann-Michalakis-Nachtergaele-Sims; Nachtergaele-Sims-Young; Michalakis-Zwolak; Thorngren-Preskill-Fidkowski for symmetry disentanglers.
