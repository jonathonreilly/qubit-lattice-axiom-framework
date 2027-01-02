# The sign and the saving: tools of a number theory proof on the Yang-Mills field (row 2746, end)

gpt-6.3-astra, max, three sessions, ended 29 December 2026 at 15:40 UTC. Written by the author, NOT CHECKED by another model, Lean drafts not run. Summary, sections 2 to 6, 15, 23 and 25 to 30. Whole file: library/astra63-gln-method-full.md.gz.

**Expert prompt, imagined for Michael Aizenman**

> Start with the loss of information across successive Wilson layers. Use reflection positivity and conditional expectations to isolate what can carry momentum across them.
> Independent copies sharpen a valid inequality and high noise controls the tail. Neither supplies the loss at physical coupling.
> Bound the missing integral on the actual field, take the continuum limit first, and isolate any obstruction.

# The sign and the saving

## Current summary and checkpoint

**ARGUED.** Keep the Jaffe–Witten goal for every compact simple group and the full cyclic space in a qualifying phase. No owner action is needed. The arithmetic saving leaves a main term. We need the **whole normalized physical momentum pair** to become small. The latest question about the Wilson integral (30) is the one I would ask. **FAILED to prove (30) or a mass gap.**

**PROVED, latest work, §§25–26.** Even with every report fixed, the extra potentials in the conditioned Wilson action are diagonal in the link indices. A variational heat identity (109) and a cutoff in the original four-dimensional action (112) give a bound that sums the squared force over all links and noise levels without an area factor. For an interior representative a distance \(R\) lattice steps away, retain the fraction \(m/(m+\lambda)\) of each mode of the conditional field diffusion, \(m=K\beta/R^2\). Through \(s_0\) the discarded force has integrated norm bounded by
\[
 C\left(K^{-1/2}e^{-c\sqrt K}+\sqrt{K\beta s_0}/R\right)
 \operatorname{sd}(G).
\]
With the fixed-period inputs (72), (74) and \(K\) growing arbitrarily slowly the error vanishes before taking the period or list length to infinity. This bound covers the full noise interval but leaves the slow modes. The diffusion frequency \(\lambda\) is distinct from the physical excitation energy. The Gaussian calculation in §29 attains the scale in (108).

**PROVED, §§27–28.** At the low-noise end, (115) and (118) directly bound portions of the original force, including the slow modes. Through \(b=\beta^{-2}\) even the best of \(\exp(o(\beta))\) sequential choices with \(o(\beta)\) directions has vanishing cost. Equation (119) controls amplification over longer intervals, subject to the bill outside those directions. The shortcut of a uniform order-\(\beta\) conditional force covariance fails on Wilson's own law. Four three-link detours give order \(\beta^2\) at exceptional reports when \(s=t/\beta\), with two probability bounds (120). Whether those fluctuations couple to momentum is unknown.

**CITED, §§2–3.** In `Orbits/Bezout.lean` and `Orbits/Integrals.lean` two opposing rank estimates charge packed periodic returns to a common deficit. A weak translated test of amplitude \(X^{-1/2}\) balances \(hX+1/h\). Independence of prime powers separates the returns. Proper powers have a separate square-root budget. The full zeros formalism already uses rational RH. Copies in `CurveSquare/Composition` remove a different loss. I took the supplied source as correct and did not build it.

**PROVED on the inputs of §1 and (2), §§4–6.** At \(t_i=4^i t_*\) use \(K_{ij}=(t_i t_j)^4 S(t_i+t_j)\). Conservation compares this matrix with a positive integral of Cauchy kernels. With VT the mean occupied fraction in the copy count \(\det(I+zK)\) at \(z=N\) tends to 1 without a gap and 0 with a gap. On the normalized grid a strict shift contraction, bounded convolution and a gap are equivalent. A triangular test costs order \(N^3\) without a gap. The cited hypotheses include those of `drafts/push/2745.md` and `drafts/push/2730.md` §2.

**PROVED on paper, main calculation, §§15–18 and 23.** Give two observers the same wall, share a variable fraction of their heat noise, then run independently. The covariance of their predictions has nonnegative power-series coefficients. Weight each coefficient by its order and integrate in logarithmic heat time. The result is exactly the clean reflected pair (92). For the specified bare \(SU(2)\) Wilson mark at \(1\ll R\le\beta^{1/1000}\) lattice steps the scaled pair tends to \(6/\pi^4\). The prediction loss occurs at heat of order \(R/\beta\). On growing lists the first two orders pay the entire cubic cost, with fraction \(100/9-35\pi^2/32\) at order two (95). Three free colors give the same answer. **This entire interval shrinks to zero in physical units.** No renormalized identification of this mark is claimed.

**PROVED with stated inputs, §§7–14 and 19–22.** High heat erases every invariant prediction in (22). The full Wilson law pays a sharp \(M\beta^2s^2\) cost for heating its walls at small \(s\). With the fixed-period slab bound (72) at the actual coupling and side and separated moments, only the interval (75) remains for the physical token. A nonlocal spatial weight keeping every Wilson time plaquette lets all fixed orders miss a slow signal (100). The six genuine Wilson staples exclude this specific construction and give (85) for sums of arbitrary readings of \(k\) scattered links per term.

**Checkpoint, 29 December.** The first missing estimate is the squared response of the slow conditional modes in unrestricted directions in §30. Sources are in `work/sources.sha256`. `work/Replica.lean`, `work/Wall.lean` and `work/Conditional.lean` are unrun algebra drafts. Lean is unavailable. All new proofs are on paper.

### 2. The first square root comes before the full energy formalism

**CITED throughout the source account.** Paths in §§2–3 are relative to `_gln/GaussianModel/Foundations/`. I take the supplied mathematics as given and read the relevant declarations and arguments. I have not built it. This is a route to the Weil inequality and a separate use of the square, not an account of all the reciprocity theorems.

Write \(X(u)=\exp(\operatorname{pos}u)\), \(X=X(z)\). For the first bound the flow is commutative. A small continuous, nonnegative bump \(\psi\) has
\[
 \int\psi=\int X(\sigma)\psi(\sigma)\,d\sigma=\mu>0,\qquad
 f(u)=\int X(\sigma)\psi(\sigma)\psi(\sigma u)\,d\sigma .
\]
In particular \(f(1)>0\), \(\int X f=\mu^2\). The conclusion is an **upper** bound on a positive weighted count, for suitable bumps in arbitrarily small neighborhoods. It is not a two-sided estimate for a sharp interval, or an estimate for every bump.

1. **A return costs conditions.** For a periodic orbit with primitive period \(\tau_\gamma\), take one return \(\pi=\tau_\gamma^{j_\gamma}\), weighted by \(\ell_\gamma=\operatorname{pos}\tau_\gamma\). A rectangle of two overlapping conditions costs, from below, its area less two quadratic losses. In `Orbits/Integrals.lean` the signed density is
\[
 X(\sigma)\{A(\sigma)B(\sigma\pi)
       -C B(\sigma\pi)^2-CX(\pi)^{-1}A(\sigma)^2\}.
\]
This density can be negative. See `Orbits/Staircase.lean, area_le` for the lower bound by small rectangles using the two box estimates. The periodicity in the valued fibre lets the two different tests hit the same conditions. `Orbits/IndependentConditions.lean, Periodic.sum_conditions_le` makes their sum across packed pieces of inequivalent orbits at most the global missing rank plus an error tending to zero, for each fixed finite list with arbitrarily large auxiliary width. This is a hard packing assertion.
2. **Two disjoint tests pay once.** Normalize the two disjoint profiles to total mass \(k\). Their kernels have ranks adding to \(k\) and zero intersection. In a second, disjoint set of sites the corresponding spaces of multiples still intersect trivially. The section lower bound for each is \(k'\operatorname{rk}K-\operatorname{ht}K\). By modularity the missing rank of their sum is at most the sum of the two heights, with the entire \(k'k\) term gone. These are `Orbits/Bezout.lean, exc_top_multiples_sup_le, bezout`. The two rank inequalities face opposite ways. No integer rounding wins this sign.
3. **Choose the small amplitude.** The bump height bound there is \(\operatorname{ht}K_k(h\,\mathrm{shift}_z\psi)\le hX(\mu k+Dh)\). Use \(\psi,h\,\mathrm{shift}_z\psi\), disjoint for large \(X\), scaled by \(1/((1+h)\mu)\) to take \(k=1\). Undoing the common scale gives the budget
\[
 (1+h)\mu^2+D+hX((1+h)\mu^2+Dh).
\]
Each active return, before weighting, contributes at least
\[
 h f(\pi z^{-1})-C f(1)\{h^2/X(\pi z^{-1})+1/X(\pi)\}.
\]
See `IsBump.crossings` and `Orbits/Integrals.lean, le_integral_crossing, crossings_of_bezout`. On the compact active window \(X(\pi)\asymp X\). After division by \(h\), the global excess costs \(O(1+1/h+hX)\) and the loss per unit length costs \(O(h+1/(hX))\). Set \(h=X^{-1/2}\). Positivity of \(f\) near 1 and a finite cover of the window by translates first give total active primitive length \(O(X)\) by absorption. Thus restoring the per-length error costs \(O(\sqrt X)\) too. See `Orbits/WeilInequality.lean, hasOrbitSumBound_of_isCompact, sum_pow_le`. The main term \(\mu^2 X\) survives.
4. **Which things are counted?** `Defs/Code.lean` has positive prime heights, equidistribution, disjoint degree-one divisors, a congruence and a Lipschitz version uniform in powers. Independence of primes means no collision of positive powers, a different property from tensor independence. `Theta/Main.lean, exists_code_of_level, weilBound` supplies codes on quotients of idèle classes. `Orbits/Main.lean, codesGiveWeil` passes to curves. `Orbits/Primes.lean, exists_periodic` and `Orbits/Theorems.lean, exists_orbit` put all but finitely many prime classes on powers of periods of length \(>1\). Distinct primes cannot use the same primitive orbit. Proper powers up to height \(T\) use lengths at most \(T/2\), hence cost \(O(e^{T/2})\) in weighted count by `card_le, sparse, primes_le` in `Orbits/WeilInequality.lean`. This is a second source of the exponent \(1/2\). The result is
\[
    \sum_p \operatorname{pos}(p) f(p z^{-1})\le \mu^2 X+O_\psi(\sqrt X).
\]
`Theta/WeilInequality.lean` transfers this to the idèles. The analytic side uses the nonnegative slack and transforms, see `Hecke/WeilInequality.lean, slack, residues, converges, residue_eq_zero`, and for the rational conclusion `Assembly/RiemannHypothesis.lean, Join.weilBound` and `Hecke/Main.lean, zeta`.

**ARGUED.** For mass gap work the useful move is to couple a strong test and a much weaker translated one, arrange that every desired contribution occurs linearly in the weak amplitude, and prove a *joint* cost estimate with quadratic losses. One must either account for the whole main term separately or arrange that the desired signal is an excess over it. The mere inequality for the count would allow a nonzero limiting density.



### 3. What the second machine adds

**CITED.** There is a useful dependency check. `Zeros/Main.lean` has `instance [Zeros.Riemann] : HasZeros c` and `Curve.hasZeros … (rh : _root_.RiemannHypothesis)`. For example `Moduli/Integers/Smooth.lean, zeros` calls it with `(Join.weilBound ℚ).zeta`. `Zeros/Primes.lean, exists_solved` calls the energy formula with the finite-loss result and uses theta nonnegativity for integrality. Thus using that formula as the explanation of the first rational RH bound reverses a dependency. The geometry of graphs and ranks is already present in §2.

**CITED.** The count in `CurveSquare/Defs.lean` is a scaled variational value. For an auxiliary factor \(F\) of sufficient width it is
\[
 V_A(w,w')=F.\mathrm{width}\ h^0(0,K_F(A)\wedge T_F(w);w').
\]
Here \(h^0\) optimizes degree increment plus \(w'\) times rank increment over intervening admissible subobjects. In slope variables this integrates \((x+w')_+\), see `Slopes/RankDegreeLattice.lean, h0` and `Slopes/SubquotientSlopes.lean, le_h0, h0_eq_integral`. It is a real dimension count, not a random number of sections. Write \(m=\int A,\ \bar m=\int X A\). `CurveSquare/Volume.lean, h0_K_T, V_adj, V_le_add, V_le, defect_mono` give independence of the auxiliary choice, the transposed count, vanishing up to the second threshold \(\bar m\), then growth at most \((w-m)_+\) per unit of second width. Consequently
\[
  D_A(a,b)=ab-V_A(m+a,\bar m+b)\ge0,\qquad E(A)=\sup_{a,b\ge0}D_A(a,b)
\]
on the finite domain. \(D\) is increasing in each surplus. `CurveSquare/Jets.lean, defect_shift, Fin.shift, Fin.smul` scales the second surplus by \(X(z)\) under a right shift, both surpluses by \(t\) under multiplication of the profile by \(t>0\). Thus \(E\) scales by \(X(z)\) and \(t^2\), respectively. Convexity of fixed-width sublevel sets gives the triangle inequality for \(\sqrt E\) by normalizing each summand (`Convexity/Main.lean, subadditive`).

**CITED.** Two limits that are easy to confuse are distinguished in `CurveSquare/Defs.lean, Flat, OneWidth`.

* For a profile **already finite**, \(e(a)=\lim_{b\to\infty}D_A(a,b)\) is increasing, concave and bounded. For \(a>0\) the hard inequality between supporting slopes at \(a,2a\) is \(d_a\le d_{2a}\). See `WidthIndependence/Points.lean, concave_energy` and `WidthIndependence/Main.lean, tangent_sub_le, tangent_le`. The latter compares two cuts of surplus \(a\) inside a cut of surplus \(2a\), via a thin generic condition and a comparison with a disjoint copy. Iteration gives \(2^na d_a\le E-e(0)\), so \(d_a\le0\), hence \(e(a)=E\) for every **positive** \(a\). There can be a jump at zero.
* The input for **finiteness** is a uniform bound in **all** \(b\ge0\) at one positive \(a\). A single finite rectangle would say nothing. `Convexity/Main.lean, oneWidth` regularizes with a mass-one bump of shrinking support, uses flatness for the finite regularizations and passes back by approximation. `CurveSquare/Main.lean, ht_K_eq_energy` identifies the width-independent intercept in \(\operatorname{ht}(K_k(A)\wedge T_k(w))=(w-m)\bar m+E(A)\) when \(m<w\le k\).

**CITED.** `CurveSquare/Composition/Main.lean, exists_leaves, Setting.compare, le_V, E_le, E_adj_conv` uses disjoint copies for a different purpose. The weights of a finite chain of cells are rank increments, summing to \(q=m(A)+m(B)<1\) after scaling. The mean slope moves give heights by telescoping. The upper and lower estimates on the same construction are compared at order \(q^n(n/q)^2\). `LargeNumbers.lean, eventually_steady, Near.adds` bounds first-moment slope errors by smoothing absolute value to \(\sqrt{T^2+u^2}\). `walk_le` controls atypical cell frequencies by a quadratic majorant whose expected excess is \(O(1/n)\). In particular one needs estimates on the iterated object with the **same** constants. The intermediate product bound is
\[
 E(A^\dagger* B)\le [E(A)+(1-q)\bar m(A)] [E(B)+(1-q)\bar m(B)] .
\]
Scale both by \(t=(m(A)+m(B)+b)^{-1}\), divide by \(t^4\), then let \(b\downarrow0\). This removes the linear corrections. Adjoint invariance gives \(E(A*B)\le E(A)E(B)\). The averaging step alone would never have produced the comparison.

**CITED.** The lattice sign belongs to \(E-m\bar m\), see `Volume.lean, Fin.lattice` and `Zeros/Energy.lean`. For disjoint increments \(B,C\), apply it to \(A+B,A+C\). The negative mixed difference of this corrected energy is nonnegative. Its independence of \(A\) takes a further argument (`Zeros/Crossings/Main.lean, exists_crosses` applies `cross_le` both ways). Then `Zeros/CrossingMeasure.lean, exists_measure, exists_crosses` represents it by a positive measure on relative displacement off the identity, acting on \(\int X(\sigma) B(\sigma) C(\sigma u)\,d\sigma\). `Zeros/Primes.lean, Orbits.le_atom, Solved.cross` links periods and, under the solved hypotheses, the positive height projection to the von Mangoldt measure. An arbitrary positive two-point measure lacks this identification.



### 4. A count for Yang–Mills. Can most scales carry independent conditions?

**ARGUED.** The flow I will use is translation of \(u=\log(t/t_*)\), where \(t_*>0\) fixes units (put \(t_*=1\)). It acts on tests. It need not act as a symmetry on fields. Use many time heights over **one** reflection plane. For any real list \(u_i\), put \(t_i=e^{u_i}\) and
\[
 v_i=t_i^4 e^{-t_i H}p_1(0)\Omega,\qquad
 K_{ij}=\langle v_i,v_j\rangle=(t_i t_j)^4 S(t_i+t_j).                  \tag{1}
\]
The energy of a signed test \(a\) is \(\mathcal E(a)=\|\sum a_i v_i\|^2\). It controls the actual pair by evaluation on one site, \(K_{ii}=2^{-8}Z(2t_i)\). It has genuine off-diagonal terms. Its sign is reflection positivity. Independent copies will count independent directions of this energy. There is no need to make physical dilations independent.

**CITED, comparison only.** `record/ym4d-fresh-attack-astra63/build.md`, Theorems 1048–1049, (2224)–(2229), already has large spin-two weight and large shear readings on sets of high logarithmic density, under its own hypotheses. The extra question is whether **signed combinations**, chosen after seeing the entire two-point table, can still be cheap on a subspace of positive fractional dimension. Large diagonal entries of a positive matrix by themselves would allow rank one. I use VT directly below.

#### 4.1 A measure inequality from rotations

**PROVED, given the stated two-point input.** Write \(B=S\), \(A\) for the centered energy-density pair, and \(P,Y\) for the pairs of the spatial shear \(J_{11}-J_{22}\) along axes 1 and 3. Use the positive Laplace measures of these four readings. Denote those of \(B\) and \(D=B+A/3\) by \(\mu,\lambda\), and that of \(P+Y/2+6B\) by \(\nu\). The only extra two-point input needed is
\[
 \mu\le\lambda\le2\mu,\qquad -rD'(r)=P(r)+Y(r)/2+6B(r).
                                                               \tag{2}
\]
**CITED.** These are (3)–(4) in `drafts/push/2730.md` §2, with \(D,Y\) called \(H,Z\) there. They use centered stress, Euclidean rotation covariance of separated pairs with the time-index signs, conservation, the spectral cone and positive heat representations. The cone and conservation bound \(dA\) in spectral notation by three times the momentum measure. In particular the comparison is on *measures*. No null-energy positivity or classification of massless particles is assumed.

**Proof of the consequence.** For \(y>0\) let \(M(y)=\mu([0,y])=W(y)^2\), using spatial rotations. Since \(\nu\ge6\mu\), dividing (2) by \(r\) and using Tonelli gives
\[
 \int e^{-ry}y\,d\lambda(y)=\int_0^\infty e^{-ry}\nu([0,y])\,dy,\qquad
 \boxed{\quad d\mu(y)\ \ge\ 3 M(y)\,{dy\over y}.\quad}              \tag{3}
\]
Indeed uniqueness gives \(y\,d\lambda=\nu([0,y])\,dy\). For uniqueness weight both measures by \(e^{-y}\) and push forward by \(e^{-y}\) to \([0,1]\). All polynomial moments agree, hence all continuous integrals. Now use \(\lambda\le2\mu\). There is no origin atom by centering and uniqueness of the vacuum. In particular \(\mu\) is absolutely continuous off zero by \(\mu\le\lambda\). Also \(M(y)/y^3\) is nondecreasing by differentiation on compact positive intervals. This is the feature that a model with isolated atoms in *energy*, even very high ones, misses. It comes from the Ward identities, not a hypothesis of a regular density at zero.

#### 4.2 An all-scale consequence of the one-width test

**PROVED, using VT and (2).** Define
\[
 b(u)=e^{8u}M(e^{-u}),\qquad \beta=2L-8,\qquad c=\epsilon_L^2.
\]
For \(v\ge u\), \(b(v)\le e^{5(v-u)}b(u)\) by (3). If there is spectrum in \((0,1/(2e^T))\), every \(0\le v\le T\) fails VT's smallness test. Thus
\[
 g(v)=\log\left(c^{-1}\sup_{u\le v} e^{-\beta(v-u)} b(u)\right)>0.
\]
In fact if the witnessing energy is \(y\le e^{-v}\), \(b(v)>c\) by monotonicity of \(M\). If \(y=e^{-u}>e^{-v}\), bound \(1+e^v y\) below by \(e^{v-u}\). Finiteness at the left end follows from \(M(y)\le C^2(1+y)^{2d}\) and \(L>d\). If going beyond \(T\) is needed, assume gaplessness.

The function \(g\) has incremental slopes between \(-\beta\) and 5. Old candidates decay with slope \(-\beta\) on the log scale, new ones start below the old envelope times the permitted growth. Wherever \(b(v)<c\), the envelope strictly exceeds the current value and for a short right interval only old candidates can win. Thus \(g'=-\beta\) almost everywhere there. Integration yields
\[
 \left|\{v\in[0,T]: b(v)<c\}\right|\le {5T+g(0)\over \beta+5}.         \tag{4}
\]
One may replace \(g(0)\) by its positive part in this bound. The possibly very small \(c=c(L)\) is fixed **before** lengthening the list. Letting \(L\) be arbitrarily large is legitimate because (N) holds with one fixed exponent. No rate for \(\epsilon_L\) is used.

#### 4.3 Interference cannot erase a positive fraction

**PROVED, main packing theorem.** Fix a spacing \(h>0\), \(u_i=ih,\ 0\le i<N\). Assume §1 and (2). For each \(0<\eta<1\) there is \(k_\eta>0\) such that, for all sufficiently large \(N\), if there is spectrum in \((0,e^{-Nh}/2)\), there exists a subset \(J\) of at least \((1-\eta)N\) indices with
\[
             \mathcal E(a)\ge k_\eta\sum_{i\in J}|a_i|^2
             \qquad(\operatorname{supp}a\subset J).                  \tag{5}
\]
In particular at most \(\eta N\) eigenvalues of the whole matrix can be smaller than \(k_\eta\). The dependence on the theory in the starting length is allowed. No upper bound on the normalized infrared readings is required.

**Proof.** Put \(\phi(x)=e^{4x}\exp(-e^x)\). With \(y=e^{-u}\), (3) gives the following lower bound on the entire form, including its signed tests,
\[
 \mathcal E(a)=\int\Big|\sum_i a_i t_i^4 e^{-t_i y}\Big|^2d\mu(y)
 \ \ge\ 3\int_{\mathbb R} b(u)\Big|\sum_i a_i\phi(ih-u)\Big|^2du.      \tag{6}
\]
The fourth power on each leg cancels the full eighth power in (3). First use Lebesgue measure without \(b\). The Fourier transform with kernel \(e^{-i\xi x}\) is \(\Gamma(4-i\xi)\) by \(s=e^x\). It has no real-frequency zero. For example the beta integral gives \(\Gamma(z)=\lim_{n\to\infty} n^z n!/[z(z+1)\cdots(z+n)]\) for \(\Re z>0\) by dominated convergence after rescaling. The modulus ratio at \(4-i\xi\) and 4 is the positive product \(\prod_{j\ge0}(1+\xi^2/(4+j)^2)^{-1/2}\). Plancherel on the band \([-\pi/h,\pi/h]\) and orthogonality there give a lower bound \(m_h\sum|a_i|^2\) with
\[
 m_h=h^{-1}\min_{|\xi|\le\pi/h}|\Gamma(4-i\xi)|^2>0.
\]

Delete the set \(U\) consisting of the bad set in (4) with \(T=Nh\), and both exterior half-lines. Put \(F_N(u)=\sum_{i<N}\phi(ih-u)\). The positive kernel lost has row sums \(r_i=\int_U\phi(ih-u)F_N(u)\,du\). There is a finite \(C_h\) with
\[
 \sum_i r_i=\int_U F_N(u)^2\,du\le C_h(1+|U\cap[0,Nh]|).
\]
Indeed \(\phi(x)\le C e^{-|x|}\), so the full grid sum is bounded by geometric series and off the interval the finite sum is at most a constant times \(e^{-\operatorname{dist}(u,[0,Nh])}\). Drop the indices with \(r_i>m_h/2\). There are at most \(2C_h(1+(5Nh+g(0))/(\beta+5))/m_h\) of them. First choose \(L\) large, then \(N\) large to make this at most \(\eta N\). On the remaining indices the lost form is at most \(\sum r_i|a_i|^2\) by \(2|a_i a_j|\le |a_i|^2+|a_j|^2\). On the retained integration set \(b\ge c\), so (6) gives (5) with \(k_\eta=3c m_h/2\). A larger subspace of small eigenvectors would intersect this coordinate subspace nontrivially. This proves the claim.

**PROVED, free control.** For \(S(t)=C t^{-8}\), \(C>0\), \(\mu(dy)=C y^7dy/7!\). Thus (6) with constant weight \(C/7!\) in place of \(3b\) is equality, and no index needs dropping. Equivalently \(K_{ij}=C[2\cosh((i-j)h/2)]^{-8}\). A simultaneous translation leaves the energy unchanged. The Maxwell law for this reading follows from the two differentiated free propagators and Wick contraction, see `drafts/push/2730.md` §2, controls.



### 5. Copies, and a test with a universal threshold

**PROVED, conditional on §4 for the spectral implications.** Put
\[
 D_N(z)=\det(I+zK),\qquad d_N(z)=z\,\partial_z\log D_N(z)
  =\operatorname{Tr}\frac{zK}{I+zK}\quad(z>0).
\]
This is a real count between 0 and \(N\). There is a particularly simple answer at \(z=N\).
\[
\begin{array}{c|cc}
 &\displaystyle\lim_{N\to\infty} d_N(N)/N
 &\displaystyle\lim_{N\to\infty}N^{-1}\log [D_N(2N)/D_N(N)]\\ \hline
 \text{gapless} & 1 & \log 2\\
 \text{gapped} & 0 & 0
\end{array}                                                       \tag{7}
\]
To see the first row, apply (5) to the eigenvalues, using \(\eta>0\) arbitrary and \(Nk_\eta\to\infty\). For the second, \(K_{ii}\le t_i^8 S(1)e^{-m(2t_i-1)}\) here for \(t_i\ge1\). Hence \(\sum_{i\ge0}K_{ii}<\infty\). The positive matrix \(zK(I+zK)^{-1}\) is bounded by \(I\) and by \(zK\). Charge the first \(j\) diagonal entries one each and bound the rest by \(z\sum_{i\ge j}K_{ii}\), divide by \(N\) for \(z\le2N\), then let \(j\to\infty\). Integrating \(d_N(z)/N\) against \(dz/z\) gives the other column. So a **fixed loss from the maximal slope on any subsequence** suffices, with no value of the VT constant required. For example \(D_N(2N)\le (2-\delta)^N D_N(N)\) for a fixed \(0<\delta<1\) on such a subsequence.

**PROVED, how copies realize the count.** For \(J=\{i_1,\ldots,i_s\}\), the vector
\[
 (s!)^{-1/2}\sum_{\pi\in S_s}\operatorname{sgn}(\pi)\,
      v_{i_{\pi(1)}}\otimes\cdots\otimes v_{i_{\pi(s)}}
\]
in \(s\) independent theories has squared norm \(\det K_J\), by expanding both permutations and grouping by relative permutation. The empty norm is 1. Expanding the determinant gives \(D_N(z)=\sum_J z^{|J|}\det K_J\), hence \(d_N(z)\) is the mean occupied size in this positive law. This exact sign uses copies **and antisymmetry**. A repeated direction has zero price after antisymmetrization. Repeated occurrences of a single very large eigenvalue would still be counted by a trace of \(K\). The law of the size has generating function \(D_N(sz)/D_N(z)\), so it is the law of a sum of independent Bernoulli variables with probabilities \(z\lambda_i/(1+z\lambda_i)\), \(\lambda_i\) the eigenvalues. No independence between nearby field insertions is asserted.

**PROVED, mixture.** Let \(\overline K\) be the matrix obtained by averaging pairs, with finite measurable entries and the same \(h\). If a positive probability of phases is gapless and satisfies the assumptions, the first row of (7) holds for \(\overline K\). Indeed if the first entry stays below \(1-\delta\) on a subsequence, choose \(A>0\) so \(1/(1+A)<\delta/2\). The spectral subspace of \(\overline K\) for eigenvalues \(\le A/N\) has dimension at least \(\delta N/2\), since each deficit is \(1/(1+N\lambda_i)\). For its projector \(Q_N\),
\[
 0\le {1\over N}\operatorname{Tr}(Q_N\overline K)\le A/N .
\]
In each gapless phase this quantity before averaging has lower limit at least \(k_{\delta/4}\delta/4>0\), by (5) and the dimension of intersection with the good coordinate subspace. Fatou gives a contradiction. The second entry then follows by monotonicity. In particular a strict loss for either count on the *ordinary table* gives a gap almost surely if the hypotheses hold almost surely. This says nothing about a specified exceptional vacuum. The reverse implication for a mixture without uniform gap control is not claimed.

**PROVED, variational interpretation.** If \(V\) has columns \(v_i\), then
\[
 N-d_N(z)=\max_C\{2\Re\operatorname{Tr}C-\|C\|_{\rm HS}^2
                                      -z\|VC\|_{\rm HS}^2\},         \tag{8}
\]
by completing the square with maximizer \((I+zK)^{-1}\). More flexibly one can seek projectors \(Q_N\) of rank \(\ge\delta N\) satisfying \(\operatorname{Tr}(Q_N K)=o(N)\) even without a rate. The intersection argument in the preceding paragraph works directly. This permits large readings and poor approximation in all complementary directions. For example the purely algebraic matrices \({\bf 1}{\bf 1}^*+N^{-2}I\), with \({\bf 1}\) all ones, have no small diagonal, but pass the projector test. These matrices illustrate the difference between tests, not a suggested relativistic spectrum.

**PROVED, shift caution.** The natural energy (1) cannot obey a strict contraction under positive shifts for all signed tests on a half-line if it has the nonzero canonical ultraviolet coefficient specified below. This obstruction persists in a gapped theory. More precisely, suppose \(\mu\) has positive lower edge \(m\) and positive mass in \([m,qm)\), \(q>1\). The shifted form on \(t\ge t_0>0\) is the same Laplace test with measure \(q^8(y\mapsto qy)_*\mu\). If the original form were bounded above by any multiple of this shifted form, the same order would hold on the measures, impossible in \([m,qm)\). To see the order, test at \(t=t_0+n\), absorb \(t^4\) into arbitrary coefficients, and approximate square roots of nonnegative continuous functions of \(e^{-y}\) by polynomials after weighting the measures by \(e^{-2t_0y}\). Thus **two-sided equality** up to a positive shift factor is impossible. In the forward direction the corresponding necessary and sufficient condition for a bound \(q^{-\delta}\) is
\[
                     q^8(y\mapsto qy)_*\mu\le q^{-\delta}\mu .       \tag{9}
\]
If \(S(t)\sim c_0t^{-8}\) at zero with \(c_0>0\), (9) fails for \(\delta>0\) by integration against \(e^{-ty}\) as \(t\downarrow0\). The order test allows this extrapolation even from a late half-line. This last conclusion uses arbitrary time lists with arbitrary signs. On positive profiles only, the diagonal inequality \(q^8S(qt)\le q^{-\delta}S(t)\) for \(t\ge2t_0\) implies the whole inequality termwise and is also necessary. It would already give VT decay. A claim about a single geometrically spaced grid is different again.



### 6. A sharper energy comparison and a product theorem

There is a stronger way to do the interference part of §4. It also says what **cannot** be gained from the determinants. Keep (2), but do not assume VT until stated. This section is about inequalities on the scale grid. All comparisons are uniform in the length, starting time and spectrum.

**PROVED, comparison on the entire grid.** For \(t_j=t_* q^j,\ q=e^h>1\), let \(w_j=K_{jj}\). There are positive constants \(l_h,U_h\) with
\[
         l_h\sum_j w_j |a_j|^2\ \le\ \mathcal E(a)\
             \le U_h\sum_j w_j |a_j|^2 .                            \tag{10}
\]
There is no deletion, and no bound on individual weights. The result also holds for a mixture by integration.

**Proof.** In (3), \(d\lambda=f(y)\,dy\) with \(f(y)=\nu([0,y])/y\). On positive energies, as Stieltjes measures,
\[
                         df=(d\nu-d\lambda)/y\ge0
\]
since \(\nu\ge6\mu\ge3\lambda\). Include \(f(0+)\) at zero in the positive measure \(\zeta=df\), so \(f(y)=\zeta([0,y])\). Tonelli gives the useful identity
\[
                   D(r)={1\over r}\int e^{-ry}\,d\zeta(y).
                                                                    \tag{11}
\]
For fixed \(y\) this gives a matrix with entries \(e^{-t_i y}e^{-t_j y}/(t_i+t_j)\). After diagonal normalization it is exactly
\[
                C_{ij}={2\sqrt{t_it_j}\over t_i+t_j}
                         =\operatorname{sech}((i-j)h/2).
\]
The row sums are bounded by \(M_h=1+4\sum_{k\ge1}e^{-kh/2}\). For the lower bound \(C\) is the Gram matrix of \(\sqrt2\,\phi_{1/2}(ih-u)\) on the line with \(\phi_s(x)=\exp(sx-e^x)\), up to common translation. The same beta-integral argument as in §4.3 with 4 replaced by \(1/2\) gives the lower bound \(m'_h=2h^{-1}\min_{|\xi|\le\pi/h}|\Gamma(1/2-i\xi)|^2>0\). Undo the normalization including the powers \(t_i^4\), then integrate in \(y\). The bounds hold relative to the diagonal of the matrix built from \(D\). Since \(\mu\le\lambda\le2\mu\) as measures, this matrix is between \(K\) and \(2K\) in quadratic form order, and likewise on the diagonal. Take \(l_h=m'_h/2,\ U_h=2M_h\).

This gives another derivation of (5). In each interval \([ih,ih+h]\), a point \(u\) with \(b(u)\ge c\) implies \(w_i\ge e^{-2} e^{-8h}c\), by keeping \(y\le e^{-u}\) in \(S(2t_i)\) in units \(t_*=1\). The other intervals have total length bounded by (4). Use (10). In particular (10) rules out a tempting escape. Any proposed low-rank proof for (1) must actually reduce the diagonal on many scales. It cannot exploit cancellations between time heights while leaving those heights individually bright.

#### 6.1 A faithful transfer of the product question

**PROVED.** Give each time measurement unit independent reference variance and express its signal in units of total standard deviation. Equivalently set
\[
 x_j={v_j\over\sqrt{1+w_j}},\quad p_j={w_j\over 1+w_j},\qquad
 {\cal G}(a)=\left\|\sum_{j\ge1} a_j x_j\right\|^2,\qquad
 (a*b)_n=\sum_{i+j=n}a_i b_j .
\]
Here \(p_j\) in this subsection denotes a number, unrelated to the field index in §1. This fixed normalization is part of the theorem. It keeps a large spike from making the right hand side of a proposed product law arbitrarily large. Equations (10) hold with \({\cal G},p_j\) in place of \(\mathcal E,w_j\). \({\cal G}\) has the triangle inequality for its square root, but no lattice sign is assumed.

Take \(q>2\), say \(q=4\), and any fixed \(t_*>0\). Work in a single phase under the assumptions of §4. The following are equivalent.

1. There is a gap.
2. Some finite \(C\) satisfies \({\cal G}(a*b)\le C{\cal G}(a){\cal G}(b)\) for **all** finitely supported signed or complex profiles on the positive integers.
3. With \(a^{(n)}={\bf1}_{[1,n]}\), along some \(n\to\infty\),
\[
      {\cal G}(a^{(n)}*a^{(n)})\le o(n)\,{\cal G}(a^{(n)})^2 .        \tag{12}
\]
4. The operator shifting tests one grid site later has norm strictly less than one in \(\sqrt{\mathcal G}\) on some tail.

In fact in a gapped phase the product constant can be taken **one on a tail**, with the original index addition. The shift norms there go to zero. In a gapless phase (12) fails by a linear factor relative to a constant product bound. Thus the free test gets the order of loss right even for an interacting gapless phase.

**Proof, gapless side.** A shift contraction implies \(p_j\to0\) by iteration on a single site, excluded by (4) as in the paragraph after (11). At least a fixed positive fraction of the indices between \(n/2\) and \(n\) have \(p_j\ge c'>0\) for all large \(n\), taking e.g. \(\eta=1/8\) in the diagonal argument. The convolution has value \(j-1\) on these indices. Consequently its energy is at least a fixed multiple of \(n^3\), while the original energy is at most \(U_h n\). This excludes (12). Conversely the convolution costs at most \(2U_h n^3\) and the input costs at least a fixed multiple of \(n\), giving the matching order for this particular test. A constant clearly suffices for (12).

**Proof, gapped side.** The zero measure is trivial. Otherwise let \(m>0\) be the lower support edge of \(\mu\), which may exceed the full gap. Choose \(m<m'<qm/2\). For constants \(c_1,c_2>0\), keeping the interval through \(m'\) below and reserving a fixed heat factor above gives
\[
 c_1 t_j^8 e^{-2m't_j}\le p_j\le c_2 t_j^8 e^{-2m t_j}
\]
since \(\sup w_j<\infty\). Thus \(p_{j+1}/p_j\to0\), giving the shift assertion by (10). For \(i,j\ge1\), \(t_i+t_j\le(2/q)t_{i+j}\), and \(t_{i+j}=t_it_j/t_*\). Hence
\[
  {p_{i+j}\over p_i p_j}\le C_* e^{-2(m-2m'/q)t_{i+j}} .
\]
The double sum of the right side is finite. The triangle inequality and Cauchy–Schwarz bound \(\sqrt{{\cal G}(a*b)}\) by
\[
 \sum_{i,j}|a_i b_j|\sqrt{p_{i+j}}
 \le\left(\sum_{i,j}{p_{i+j}\over p_i p_j}\right)^{1/2}
     {\sqrt{{\cal G}(a){\cal G}(b)}\over l_h}.
\]
The restricted sum on \(i,j\ge J\) tends to zero, proving the constant-one assertion. The same gapped proof works for the raw \(w_j\). This completes all implications.

**PROVED, size of the obstruction.** For Maxwell the single-site weights are constant, so a shift is isometric and the block test costs order \(n^3\) against order \(n^2\). The reason is the \(j-1\) coincident ways to make output \(j\). Tensoring two independent copies gives the squared norm of the array \(a_i b_j\,x_i\otimes x_j\) after summation, equal to \({\cal G}(a){\cal G}(b)\). Mapping each term to \(a_i b_j x_{i+j}\) requires controlling these coincidences. On the full Hilbert tensor product with its ordinary norm the squared norm of this map is, up to the constants in (10),
\[
                         \sup_n \sum_{i+j=n}{p_n\over p_i p_j}.         \tag{13}
\]
Indeed weighted coordinate spaces have orthogonal fibres of the addition map and Cauchy–Schwarz on each fibre is sharp. Use (10) in each factor and on the target. Assume nonzero weights. Tensor-product boundedness would be stronger than just testing decomposable vectors. For constant weights the squared loss on a fibre is linear in its size. Typicality of independent draws does not correct this loss. The extra map from independent copies back to **one** common output is exactly where a dynamical estimate must enter.

**FAILED, raw product as a purely spectral argument.** The upper cap matters. For instance take the abstract positive energy density \(d\mu(y)=y^7(1+\log_+(1/y))^2dy\). Then \(w_j\asymp(1+j)^2\) by \(s=t_jy\), restricting to \(1\le s\le2\) for the lower bound on the tail and using integrability of \(s^7e^{-2s}(1+|\log s|)^2\) above. Its density is increasing, so the proof of (10) works with \(D=S\) using (11) directly. Formula (13) for the **raw** weights is bounded since each summand is \(O((1+i)^{-2}+(1+j)^{-2})\). The raw product rule up to a constant therefore holds without a gap. Rescaling the whole energy absorbs that constant. This is a comparator for the Hilbert-space inference, not a local Yang–Mills construction.



### 15. A calculation on a growing interval for the actual Wilson action

**PROVED, at distances in lattice spacings.** One can go further than (48) using the accuracy in the volume comparison. Define the same fixed local gauge-invariant polynomial for both laws,
\[
                 J=\beta\sum_{b=2,3}
                         \operatorname{Im}P_b\cdot\operatorname{Im}Q_b
\]
as in §§13.1 and 14.3. Write \(S_J(R)\) for its centered reflected pair, the first mark oriented outwards in negative time at the origin, the second in positive time at \((R,0)\). Use even four-tori, \(n\ge\beta^{10}\), \(\beta\to\infty\), integer \(R\). Then
\[
\boxed{\begin{array}{rl}
 R^8 S_J(R)\longrightarrow 6/\pi^4
       &\quad\text{Wilson},\qquad 1\ll R\le\beta^{1/1000},\\
 R^8 S_J(R)\longrightarrow 2/\pi^4
       &\quad\text{third control},\qquad \log(2+\beta)\ll R\ll n .
\end{array}}                                                       \tag{52}
\]
Here \(a\ll b\) in the range indicates \(a/b\to0\). In particular \(R=\lceil(\log(2+\beta))^2\rceil\) separates the models by a factor of three, despite their agreement on all the tests of (48). The small exponent is chosen for convenience in a volume bound. This \(J\) is a specified bare plaquette mark. Its identification at fixed physical distance with a chosen renormalized stress token has not been assumed.

**Proof.** The second limit is §14.3 with physical time sum one. For the first, compare each of the two single means and the uncentered product mean with the corresponding linearized Gaussian means on a periodic cube of side \(l=\lfloor\beta^{1/36}\rfloor\) as in §8.1. The comparison error is \(O(\beta^{-1/100})\), uniform in the stated range. Here are the details since a fixed-patch convergence assertion without a rate could lose the entire signal.

Clip each scaled imaginary face vector to the Euclidean ball of radius \(K=(C_0\log\beta)^{1/2}\) by nearest-point projection before using it. In the Wilson law \(\beta|\operatorname{Im}U_p|^2\le2\beta s_p\), so (16), a union bound over the fixed number of face arguments and Cauchy–Schwarz bound the change in the expectations by \(O(\beta^{-1})\) for large \(C_0\). This applies also to the comparison Gaussians by their bounded component variances. The clipped single and product tests are bounded by \(C K^4\) and Lipschitz with constant \(C K^3\) in their joint face vectors, since the projection is nonexpansive. They are invariant under separate common rotations at the two sites.

Take the translated average as in §14.1. Outside full good cubes and near their boundaries the absolute error of discarding terms is at most
\[
        C K^4\left(\beta^{-1/24}+{R+3\over l}\right)
                         =o(\beta^{-1/100})
\]
off the exceptional bad-cube event in §8.1. In a good cube the error due to replacing scaled face vectors by linear curls with the correct orientation is at most \(C K^3 l^2\beta^{-3/10}\) per test by the tree chart. The two marks have no connecting line to expand. In the projection coupling of §14.1 the average error in replacing the open Gaussian by the periodic one is bounded by \(C K^3/\sqrt l\), still \(o(\beta^{-1/100})\). The key uniformity is that any face appears in only a bounded number of translated tests, independently of their separation. Each periodic expectation at retained translations is the same by periodicity. Discarding a small fraction of tests also costs at most the displayed boundary and bad-cube error in this mean.

For each retained-cube choice the Gaussian average divided by the full volume has Lipschitz constant at most \(C K^3/\sqrt{V_4}\) by bounded multiplicity. With tolerance \(\beta^{-1/100}\) its log probability bound contains
\[
                -c V_4\beta^{-2/100}/K^6 .
\]
It absorbs the entire comparison overhead of §8.1, since \(2/100<1/36\). The exponentially small exceptional probabilities still vanish faster than \(\beta^{-1}\) after multiplication by \(K^4\), since \(n\ge\beta^{10}\). Integrate the translated estimate and undo the clipping. This proves the claimed uniform expectation comparison. The two single means remain bounded by (16), so the centered comparison has the same error. Multiplication by \(R^8\) now costs at most \(\beta^{8/1000}\), leaving an error tending to zero.

The periodic linearized curl has three independent colors, and this \(J\) becomes the sum of the three electric-magnetic products. In the connected pair, different colors give zero. Each contributes \(2/\pi^4\) in the scaled limit by the Fourier and outward-difference calculation of §10.2 with \(r=R,\ n\) there replaced by \(l\), plus the negligible zero-mode term of §13.1. Here \(R/l\to0\). This proves (52).

**PROVED, returning to the count.** For the Wilson law take the grid of all powers of four between \((\log(2+\beta))^2\) and \(\tfrac12\beta^{1/1000}\) in lattice units. Its length \(N_\beta\) tends to infinity. Use the centered \(J\) marks weighted by the fourth power of the height and take their reflected Gram matrix. Uniformly, the entries are
\[
       (6/\pi^4+o(1))\,{(t_i t_j)^4\over(t_i+t_j)^8}.
\]
Uniformity follows by selecting a violating sequence if it failed in (52). The fixed comparison kernel has diagonal \(2^{-8}\). Relative to this diagonal a neighbor costs \((4/5)^8\) and the tail on each side from distance two onwards costs at most \(\sum_{k\ge2}2^8 4^{-4k}=1/255\). Twice their sum is strictly less than 1. Thus all eigenvalues lie between fixed positive constants by bounding the off-diagonal form with \(2|a_i a_j|\le |a_i|^2+|a_j|^2\). It follows directly that \(d_{N_\beta}(N_\beta)/N_\beta\to1\) on these **actual** Wilson matrices. With the list indexed from 1, a block of length \(\lfloor N_\beta/2\rfloor\) has convolution energy of order \(N_\beta^3\) even with the normalization of §6.1. Indeed the cost in ordinary squared norm for length \(m\) is \((2m^3+m)/3\). The third control gives the same saturation with a different diagonal coefficient.

**FAILED extrapolation.** This is an obstruction to looking for a strict loss from copying at *every* sufficiently wide interval, even on the interacting lattice. On the matching logarithmic trajectory the entire interval above collapses to physical distance zero. The required order in §7.1 holds physical distances fixed through the cutoff limit and only then sends them to infinity. The calculation gives no positive lower bound in that order. In particular no massless phase of the pure Wilson theory has been inferred.



### 23. An exact count from two copies, and which orders pay

**PROVED, finite wall law.** The heat calculation that gave (87) provides a second count besides (7), this time of positive contributions to the *unresolved integral itself*. It keeps the nonlinear posterior. Allow any clean wall prior \(\pi\) and centered \(f\in L^2(\pi)\), in particular \(f=\mathbb E[F\mid X]\). Use independent heat of §7 and write \(q_s(y)=\mathbb E[f\mid Y_s=y]\), \(u_s=P_s q_s\). Define
\[
 \mathcal J_s(u)=\sum_{k\ge0}\frac{(2s/3)^k}{k!}
      \sum_{i_1,\ldots,i_k}\|\partial_{i_1}\cdots\partial_{i_k}u\|_\pi^2,
 \qquad w_k(s)=\text{term }k\text{ of }\mathcal J_s(u_s).
\]
The slot \(k=0\) is the squared norm. The indices are ordered. This order \(k\) counts derivatives and can revisit a link. It differs from the number of **distinct links** in each summand of §22.

For fixed \(s>0\) start two reports from the same true \(X\). Run the same heat to \(zs\) and then independent heats to \(s\), \(0\le z\le1\). With superscripts denoting these reports,
\[
 \begin{split}
  W_s(z)&=\mathbb E\,\overline{q_s(Y_s^1)}q_s(Y_s^2)
                 =\sum_{k\ge0} z^k w_k(s),\\
  V(s)&=\|q_s\|_2^2=W_s(1)
       =\sup_{u\ \mathrm{polynomial}}\{2\Re\langle f,u\rangle_\pi
                                                 -\mathcal J_s(u)\},\\
        -s V'(s)&=\sum_{k\ge1} k\, w_k(s),\qquad
     \boxed{\ \|f\|_\pi^2=\sum_{k\ge1} k\int_0^\infty w_k(s)\,d\log s\ }.
                                                                    \tag{92}
 \end{split}
\]
Thus an energy on the logarithmic noise axis is exactly counted by derivatives, with a copy experiment for its generating function. A saving in the number of occupied orders would help only together with a bound on their weights.

**Proof.** Conditioning on the common report gives \(W_s(z)=\int P_{zs}|P_{(1-z)s}q_s|^2d\pi\). First use a polynomial instead of \(q_s\) and apply (87) with time \(zs\) and input \(P_s q_s\). For the extension, approximate \(q_s\) by polynomials in \(L^2\) of its report law \(\pi P_s\). The report density at each positive time is smooth and bounded above and away from zero on the fixed compact lattice. The polynomial identity at \(z=1\) for differences makes the weighted derivative arrays Cauchy in the Hilbert direct sum. At each fixed order the limit is the derivative of \(P_s q_s\) by smooth heat convolution. This proves the first equality including the endpoint. For the supremum put \(u=P_s v\). Polynomials range through the same space under this map and \(\mathcal J_s(P_s v)=\|v\|_{\pi P_s}^2\). Complete the square against \(q_s\).

Differentiating the common-report expression at \(z=1\) from the left gives
\((2s/3)\int |\nabla q_s|^2d(\pi P_s)\)
by the product rule. Positive coefficients give the series for this derivative by monotone convergence. The quotient heat calculation of (29) gives the same number for \(-s V'(s)\). At time zero one has \(V(s)\to\|f\|^2\) by approximating \(f\) by continuous functions and using them directly on the report. At infinity the heat kernel converges uniformly to 1 on each fixed finite lattice. Integrate and use Tonelli to obtain (92). In the physical application the left side of (30), up to \(3/2\) and the list normalization, is the integrated count with the indicated time cut.

#### 23.1 Only the first two orders survive on the Wilson interval

**PROVED.** For a fixed depth \(t\) of §17 and the bare mark there put
\[
 D_a(T)=\frac1{6\pi^2}\int_0^\infty
                    \frac{p^3 e^{-Tp}}{(1+2ap)^2}\,dp,\qquad
 C_t=6t^8,\quad L=L_a(2t),\quad D=D_a(2t).
\]
For every \(a>0\) we have on the actual Wilson law
\[
        \lim_{r\to\infty} W_{s_r(a)}(z)
                     = C_t[ D+z(L-D)]^2 .                         \tag{93}
\]
More strongly the finite positive measures on orders \(k\ge1\) and \(\log a\) with densities \(k w_k(s_r(a))\) converge in **total variation** to
\[
 \begin{array}{c|c}
    k & \text{density against }d\log a\\ \hline
    1 & 2 C_t D(L-D)\\
    2 & 2 C_t (L-D)^2\\
    k\ge3 & 0 .
 \end{array}                                                       \tag{94}
\]
This assertion includes both tails of the integral. Merely proving a quadratic limit at a fixed shared fraction would have allowed the force to escape to arbitrarily large orders.

**Proof.** Use the observable polynomial approximants in the proof following (64) on both reports. Their \(L^2\) errors on the two sides have the same bounds as before, regardless of the coupling, so the mixed expectation errors tend to zero by Cauchy–Schwarz in the successive approximation limits. In (60) the two noises for a given edge now have common part of scaled variance \(za\) and private parts of scaled variance \((1-z)a\). Indeed multiply their independent heat increments after the common one, taking imaginary parts in the true frame. The scaled link remainder after linear addition is \(O_b(\sqrt\lambda)\) in units of \(\sqrt\lambda\) by the product expansion and the moment estimates of §17.4. The centered remainders are independent across edges by isotropy and fresh increments, so the linear noise sums have vanishing fourth-norm error by the bounded sum of coefficient squares. The shared and private parts have the joint Gaussian moments used there, including at \(z=0,1\). The clean field is common to both reports.

In (64) each optimized test still uses current \(\widehat j/(1+2ap)\). Its covariance across the reports now has weight
\[
                \frac{1+2z a p}{2p(1+2ap)^2}
\]
by (63). This weight is bounded by the one in (64), so the same approximations of the currents suffice. Angular integration and Gaussian pairing give (93). At fixed \(a\) the coefficient sums are bounded by (53). From any subsequence one can extract simultaneous limits of each fixed coefficient. For \(0\le z<1\) the remainder after degree \(j\) is bounded by a constant times \(z^{j+1}\). Uniqueness of the power series in (93) therefore gives convergence at every fixed degree without extraction.

Finally \(a\,\partial_a L=-(L-D)\) by differentiation. The sum of the two limiting densities in (94) equals \(-a\partial_a(C_t L^2)\), with integral \(C_t L_0(2t)^2\). This is precisely the limiting total mass by (52) and (92). For nonnegative densities, pointwise convergence and convergence of masses imply convergence in \(L^1\): the pointwise minimum with the limit has convergent integral by dominated convergence. Use counting measure times \(d\log a\). This proves (94). The proof also works for any fixed real linear combination of the marks by polarizing (93) with \(t+u\) and weights \(6(tu)^4\), then applying the mass argument to the resulting nonnegative densities. No assertion about a growing list follows just by this polarization.

**FAILED as a source of a strict infrared saving.** Gaussian light has exactly these orders and pays the same normalized cost. The factor \(k\) and positivity in (92) come for free under independent link heat. They do not link an increase in physical separation to a decrease of the count. The nontrivial equality for Wilson in (94) comes from the clean reflected norm and the score comparison at the distances of §17. Both are needed to make the two-copy calculation sharp.


#### 23.2 The full growing-list count, with exact shares

**PROVED.** Use the normalized triangular list of (65). Form \(w_k(s)\) for its sum \(F\) by (92), starting with the clean forecast of that sum. Push
\[
           N^{-3} k w_k(s)\,d\log s
\]
to \(x=\log_4(\beta s/r_1)/N\), retaining the integer \(k\ge1\). The limit on logarithmic position and order is
\[
 \boxed{\displaystyle
  K_*\,\min(x,1-x)^2{\bf1}_{[0,1]}(x)\,dx
       \left((1-\theta)\delta_1+\theta\delta_2\right),
       \qquad \theta=\frac{100}{9}-\frac{35\pi^2}{32}.}             \tag{95}
\]
Here convergence is weak with convergence of masses, and the total normalized charge at all orders above two tends to zero. The same fractions occur at each macroscopic position in the open interval. The two orders refer to differentiation in the heat experiment. They are not spin or particle numbers.

**Summing the cross terms.** Let \(\mu_{ij}\) be the polarized force measure from (92) on \((k,\log s)\) for the \(i,j\) single normalized marks. Thus the force for coefficients \(b_i\) is \(\sum b_i b_j\mu_{ij}\). Every restriction to a measurable subset is positive as a matrix, and on any set \(E\)
\[
        |\mu_{ij}|(E)\le\sqrt{\mu_{ii}(E)\mu_{jj}(E)}
\]
by the derivative inner products and Cauchy–Schwarz. The diagonal total masses are bounded. Discarding the first \(\lceil\sqrt N\rceil\) indices costs \(o(1)\) in the normalized measure, even in variation, by Cauchy–Schwarz for the two blocks and the clean norm estimate of §18.2, using (92).

For the remaining indices, at lag \(l=j-i>0\), use \(s=(r_i r_j)^{1/2}/\beta\) to split the line. The late tail for \(i\) and the early part for \(j\) have masses at most \(C(1+l)^{-6}\). To specify the rate, use the construction of §18.1 with the accuracy parameter \(N\) in the profiles and real-space cutoffs replaced by \(1+l\). All profiles still have bounds polynomial in \(N+1\) and \(r_i,r_j\ge4^{\sqrt N-1}\), so the lattice errors are smaller than every inverse power of \(N\), uniformly in \(l\le N\). The continuum and representation norm errors in (67) are at most \(C(1+l)^{-3}\). The large-time remaining squared forecast is bounded by \(C(1+l)^{-6}+\operatorname{poly}(1+l)4^{-l/2}\) by the heat gradient estimate there. On the small-time side the same bound holds for the squared forecast **difference**, by (60) with \(\beta s/r_j=4^{-l/2}\) and the clean approximation. This squared difference is the early mass by projection. Enlarge the constant for bounded \(l\). Splitting Cauchy–Schwarz at this time yields the summable bound
\[
                              |\mu_{ij}|(\text{all})\le C(1+l)^{-3}. \tag{96}
\]

Fix a lag \(l\ge0\). With scale \(r_i\), use §23.1 on depths \(1,4^l\) and polarize by the sum and difference. This gives total variation convergence of the cross measures in \(k,\log a\), including both tails, uniformly over the retained starting indices by the sequence criterion. Divide by the two single normalizers, tending to the common product \(1+k_0\). The integral in each order is its share times \(k_l/(1+k_0)\), since after \(p\mapsto p(1+4^l)\) in (93) the normalized profile depends only on \(2a/(1+4^l)\), and logarithmic integration is translation invariant. In particular the two shares sum to 1 and are independent of \(l\). In the \(x\) coordinate these profiles concentrate at \((i-1)/N\): the added quantity is \(\log_4(3a/2)/N\), which vanishes on any fixed compact interval of \(\log a\). Integrate a bounded continuous test by first discarding the small tails. Sum at this fixed lag by the Riemann calculation of §18.2, then use (96) for the remaining lags. This proves the limit with the shares in (94), including the assertion about the sum over high orders.

**The constant.** With \(p\) distributed by \(p^3e^{-p}dp/6\) and \(\psi(x)=e^x/(1+e^x)^2\), (94) gives
\[
                 \theta=2\int_{\mathbb R}(\mathbb E\psi(x+\log p))^2dx .
\]
This already gives \(0<\theta<1/3\), since \(2\int\psi^2=1/3\) by elementary substitution and the translated profiles are not almost surely identical. For the exact value the Fourier transform of \(\psi\) is \(\pi y/\sinh(\pi y)\). For instance integrate \(e^{iyz}\psi(z)\) over a rectangle of height \(2\pi i\) and let the vertical sides recede. The double pole at \(i\pi\) has residue \(-iy e^{-\pi y}\), and the top edge supplies the factor \(-e^{-2\pi y}\); use continuity at zero. Also \(|\Gamma(1+iy)|^2\) equals the same transform by changing variables in the two defining gamma integrals to the sum of their positive arguments and the log of their ratio. Therefore \(|\mathbb E p^{iy}|^2\) equals this transform times \((1+y^2)(4+y^2)(9+y^2)/36\) by the gamma recurrence. Plancherel yields
\[
 \theta=\frac{1}{18\pi^2}\sum_{j=0}^{3}
    c_j\,(3+2j)!\,\pi^{-2j}
                      (O_{2+2j}-O_{4+2j}),\qquad
    (c_0,c_1,c_2,c_3)=(36,49,14,1),
\]
where \(O_l=\sum_{m>0\ {\rm odd}}m^{-l}\). Indeed set \(v=\pi |y|\), expand \(1/\sinh^3 v=\sum_{m>0\ {\rm odd}}(m^2-1)e^{-mv}\) and integrate each nonnegative term.

For completeness the successive \(O_{2l}/\pi^{2l}\) through \(l=5\) are
\[
                \frac18,\quad\frac1{96},\quad\frac1{960},
                      \quad\frac{17}{161280},\quad\frac{31}{2903040}.
\]
Expand \(\sum_{m>0\ {\rm odd}}1/(m^2-z^2)=\pi\tan(\pi z/2)/(4z)\) for \(|z|<1\), using \(\tan' =1+\tan^2\). To verify the identity, expand \(\sin(z(\pi/2-x))\) on \([0,\pi/2]\) in the odd-frequency cosines. Two integrations by parts give coefficients \(4z\cos(\pi z/2)/(\pi(m^2-z^2))\). The series converges absolutely and represents the function by even extension at zero and odd extension at \(\pi/2\). Evaluate at zero. Substitution of the five values gives (95).

**Meaning.** The count uses independent evolutions after a common initial segment. Its sign is exact and the sum after integration is exactly the clean cost. On a growing interval of the actual noncommutative Wilson law **both** the mass and its division into orders coincide to leading order with three free colors. Even proving that only the two lowest orders survive would not supply the saving in (30).



### 25. What can contribute in the interior of (75)?

**ARGUED.** I take the owner's 14:45 amendment literally. Leave the product bound and tests (97)–(101) aside. Work on the **unmodified** channel in (30), including arbitrary numbers of different links and the varying field at intermediate observations. There is an estimate at physical separation on this whole interval. It removes the contribution of fast relaxation in the conditional field. No relaxation hypothesis is needed for that estimate. The estimate of the slow part is missing.

#### 25.1 A uniform bound under every heat likelihood

**PROVED, finite Wilson law.** Let \(s>0\), fix the entire report \(y\), and write \(\nu=\nu_{s,y}\) for the distribution of the *full* Wilson field conditional on that report. Relative to product Haar its negative log density up to an additive constant is
\[
  U=\beta S_{\rm W}-\sum_{e\ {\rm on\ walls}}\log k_s(X_e,y_e),
\]
where \(k_s\) is the one-link heat density. All potentials are smooth at each fixed positive time. Write \(d\) for exterior differentiation on configuration space, \(\delta\) for its adjoint in this probability, \(L=\delta d\) on scalars, \(\mathscr H=d\delta+\delta d\) on one-forms. These are nonnegative. The normalization here has no factor \(1/3\) or inverse link count. On this compact connected manifold take the ordinary self-adjoint realizations by the energy forms. The only scalar null functions are constants. These generators depend on \(s,y\). They have no assumed relation of scales to the physical Hamiltonian.

Use the graph with vertices the links of the four-torus and adjacency by a common plaquette. If the arguments of \(g,h\) are separated by graph distance at least \(r\ge1\), for \(0<m\le\beta\) and integral \(k\ge1\), then
\[
 \left|\left\langle g,
       \big[1-\{m/(m+L)\}^{k}\big]h\right\rangle_\nu\right|
 \ \le\ 2^{k+1}e^{-c r\sqrt{m/\beta}}\,
              \|g-\nu g\|_\nu\|h-\nu h\|_\nu .                    \tag{102}
\]
Here \(c>0\) is absolute. Importantly, the smallness or irregularity of the heat likelihood never enters the constant. The bound holds with **any** additional smooth one-link potentials. It does not replace those factors by a free boundary condition.

**CITED, starting calculation.** The undeformed one-resolvent argument is (15), (18) with \(z=1\) in `drafts/push/2719.md`, §§3–4. Here we need it after conditioning and with high powers, to take care of an entire array of force readings. I give the details.

**Proof.** By the product connection formula the quadratic form of \(\mathscr H\) is
\[
 Q(u)=\|\delta u\|^2+\|du\|^2
     =\|\nabla u\|^2+\langle u,(2I+\nabla^2 U)u\rangle .
\]
Indeed, commuting the covariant derivatives in the unweighted formula gives the Ricci curvature \(2I\) of the unit three-spheres. Adding contraction with \(\nabla U\) to the adjoint gives the drift in the weighted rough Laplacian and the Hessian of \(U\). Only the Wilson plaquettes can connect distinct link indices. Their mixed blocks have norm at most \(\beta\) per face by differentiating the product of four unit quaternions in unit directions. At most 18 other indices per link are counted with multiplicity.

Put \(w_e=\exp(\alpha\min(r,\operatorname{dist}(e,\operatorname{supp}h)))\), with support referring to the link arguments. For \(\alpha\le1\) the paired terms of a mixed block in
\(Q(wu)-\Re\langle w^2u,\mathscr H u\rangle\)
have the factor \(-(w_e-w_b)^2\) on the real pairing of the two components. All link-diagonal terms cancel, **including** the entire Hessian of the pinning. Thus the absolute difference is at most \(C\beta\alpha^2\|wu\|^2\). Set \(\alpha=c\sqrt{m/\beta}\) with \(c\) small enough that this is at most \(m\|wu\|^2/2\).

Center the inputs and start with smooth functions. Set \(u_j=(\mathscr H+m)^{-1}[m/(\mathscr H+m)]^j dh\) and \(E_j^2=Q(wu_j)+m\|wu_j\|^2\). For \(j=0\),
\[
 E_0^2/2\le \Re\langle u_0,dh\rangle
   =\langle h,L(L+m)^{-1}h\rangle\le\|h\|^2 .
\]
The equality uses \(\mathscr H d=dL\), which follows from \(d^2=0\). For \(j>0\), \(E_j^2/2\le m\|wu_j\|\|wu_{j-1}\|\le E_j E_{j-1}\). Consequently
\[
 |\langle dg,u_j\rangle|
  =e^{-\alpha r}|\langle g,\delta(wu_j)\rangle|
  \le e^{-\alpha r}\|g\| E_j .
\]
Sum \(j=0,\ldots,k-1\), using the geometric series in \(m/(L+m)\). This proves (102). The calculation can be made on smooth forms by the compact elliptic resolvent and extended in the scalar inputs by density on their respective link sets. The possible large norm of \(dh\) does not figure in the estimate.

#### 25.2 The estimate on the actual low-noise force

**PROVED.** Given \(A>0\), define
\[
 \lambda_* = C_A\beta\,{\log^2 n\over r^2},\qquad
 Q_*={\bf1}_{(0,\lambda_*]}(L),\qquad
 T_* = Q_* \{\lambda_*/(\lambda_*+L)\}^{k},\quad
 k=\lceil (A+1)\log_2 n\rceil .                                  \tag{103}
\]
Use \(r\gg\log n\) so that \(\lambda_*\le\beta\) eventually. \(T_*\) acts on centered variables. The discarded part of the power on the spectrum above \(\lambda_*\) has norm at most \(2^{-k}\). With \(C_A\) sufficiently large, (102) now gives, for the separated arguments,
\[
 \left|\operatorname{Cov}_\nu(g,h)-
   \langle g,T_* h\rangle_\nu\right|
 \le 2 n^{-A}\operatorname{sd}_\nu(g)\operatorname{sd}_\nu(h).
                                                                    \tag{104}
\]
Here covariance conjugates the first argument. In particular this is a **smooth weight on the retained frequencies**. One cannot delete the weights all the way to the upper endpoint on the strength of (102).

For the list in (30) take a single interior variable \(G\) with the same conditional mean as \(F\) at the clean wall, carried a distance at least \(r\) from all the supports of the \(\sigma_i\), \(i=(e,a)\). One may take \(G=F\) at finite cutoff. For uniform norms take the conditional expectation on the two inner planes as in §22.2, with \(r\ge c_{P,n'} n\) for a fixed period and list. Each score reads just its six faces. Given \(X\) the conditional mean of \(G\) agrees with that of \(F\) by separation. Equality of the resulting \({\cal C}\)'s follows by differentiating the identical report forecasts as in (29). Conditioning on the two inner planes also directly preserves the pairing with the score, since these planes separate the score from the insertion.

At every \(s,y\) put
\[
             D_i(s,y)=\langle\sigma_i,T_*G\rangle_{\nu_{s,y}} .
\]
The real \(\sigma_i\) have absolute value at most \(6\beta\). Integration of (104) gives for **any** measurable set \(I\subset(0,s_0)\)
\[
 \left(\int_I\mathbb E\sum_i |{\cal C}_F(i;s)-D_i(s,Y_s)|^2ds\right)^{1/2}
        \le C n^{-A}\beta\sqrt{M |I|}\,\|G\|_\mu .                 \tag{105}
\]
The integrand on the left uses the report density at its own time. This is a bound on the vector before taking its norm, so it controls all cross terms with a bounded vector as well. The varying spectral operations are measurable, for instance by conjugating to Haar, using continuous resolvents locally at positive heat time and approximating spectral intervals by bounded continuous functions. For resolvent continuity the conjugated scalar operator is a fixed Laplacian plus a potential continuous in the uniform norm locally in the parameters, by the product rule.

**PROVED, physical scope.** With the inputs (72), (74) of §20, \(\|G\|_\mu=O_{P,n'}(1)\). Indeed the short insertion operator bounded there fits between the two inner planes with a positive physical buffer on either side. The two long transition rows in the numerator have bounded \(L^2\) norm and the unmarked bridge in the denominator is bounded below. Choosing the inner planes with a smaller clearance if necessary works for the full finite list. This use of (72) still requires it at the actual coupling and side. Alternatively any polynomial \(L^2\) bound on such an interior representative is enough by increasing \(A\). The public continuity and stencil conditions by themselves give no such polynomial bound.

On the logarithmic trajectory, \(M=6n^3,\ s_0=O(\log n)\), (105) tends to zero with \(A=4\) under the stated boundedness. The original force has bounded integrated squared norm at fixed \(P,n'\) by (14), (29) and separated moments. Thus changing the integrand of (30) to \(\sum_i|D_i|^2\) costs \(o(1)\) in the inner limit **uniformly in the portion integrated**, including the entire low-noise range. No additional limit of the conditional law is assumed. In lattice units all the retained scalar diffusion frequencies are at most \(O_{P,n'}(\log^3 n/n^2)\). This calculation does not show that the integrated norm of the retained vector is small.



### 26. Removing the entire link count from the propagation estimate

**PROVED.** There is a stronger estimate for a smooth separation of rates. It avoids both the \(\sqrt M\) in (105) and a growing logarithmic price in the distance scale. It sums over *every* link and derivative in (30), with the posterior normalization intact. The trick is to price a change of the observation by a minimum calculated on the full field. At the two ends this is a comparison in **one** Wilson measure, where a spatial cutoff pays for the difference. Here is the estimate, first at a fixed lattice.

Let \(G\) read links at graph distance at least \(R\ge 2\) from all the wall links. For \(m>0\), at \(s,y\) let
\[
 h=h_{s,y}=m(m+L)^{-1}G,\qquad
 a_i=\partial_{y_i}\log k_s(X_e,y_e).
\]
The positive parameter \(m\) is a diffusion rate, unrelated to a physical mass. Define two vectors, indexed as in (29),
\[
 B_i=\nu[(G-h)a_i],\qquad
 C_i^{>}=\nu[(G-h)\sigma_i].
\]
They are covariances because \(\nu h=\nu G\). Use norms from the indicated posterior, and denote the ordinary **unconditioned** weighted scalar Laplacian by \(L_0^\mu\). Put
\[
 U_m=\langle G,L_0^\mu(m+L_0^\mu)^{-2}G\rangle_\mu,\qquad
 N_G^2=\operatorname{Var}_\mu G .
\]
For absolute \(c,C>0\), with \(b_m=\min(1,\sqrt{m/\beta})\),
\[
\begin{split}
 \int_0^\infty \mathbb E\sum_i |B_i|^2\,ds
 &\le {C\beta\over R^2}\,
     \min\left(U_m,{e^{-c R b_m}\over m}N_G^2\right),                \tag{106}\\
 \|C^{>}\|_{L^2(I)}
 &\le \|B\|_{L^2(I)}+\tfrac12\sqrt{m|I|}\,N_G .                   \tag{107}
\end{split}
\]
Here \(I\) is any finite-length noise set and the norm includes squared summation, report probability and \(ds\). The total force is exactly \(\nu[(G-\nu G)\sigma_i]\). Thus \(C^{>}\) is its part with the scalar multiplier \(\lambda/(m+\lambda)\) at *each own posterior*, before the square. All the cross terms remain available. In particular
\[
 \int_0^\infty\!\!dm\int_0^\infty\!\!ds\
               \mathbb E\sum_i |B_i|^2
            \ \le\ {C\beta\over R^2}N_G^2 .                        \tag{108}
\]
There is no assumption on the rate at which the full field, with or without the observations, relaxes. Both the off-diagonal propagation and the absence of an area factor are important here.

#### 26.1 A variational heat identity

**PROVED.** For a probability \(p\) on fields write
\[
 {\cal D}_m(p)=\min_v
     p\left[|G-v|^2+m^{-1}|dv|^2\right].
\]
At the singular clean conditional law with \(X\) fixed, only derivatives in the unfixed variables enter. Elsewhere use all the variables. Let \(D_m(s)=\mathbb E{\cal D}_m(\nu_{s,Y_s})\). At \(s>0\) the minimizer is \(h\) above, with
\[
        \nu[(G-h)\overline v]=m^{-1}\nu[dh\cdot d\overline v].
\]
Derivatives \(\partial_{y_i}\) of this solution, with field held fixed, satisfy
\[
 \boxed{\quad
 D_m'(s)={2\over3}\mathbb E\sum_i
   \nu\left[|\partial_{y_i}h|^2+
                 m^{-1}|d\partial_{y_i}h|^2\right],
 \qquad \nu[\partial_{y_i}h]= B_i .\quad}                         \tag{109}
\]

Indeed minimize in each row with the **unnormalized** joint density \(p_s(U,y)\) in field and report Haar. This density solves \(\partial_s p_s=\sum_i\partial_{y_i}^2p_s/3\). The first variation vanishes, so in differentiating the minimum only the density need be differentiated. Integrating by parts once on the report gives the pairing of \(\partial_{y_i}p_s\) with
\[
 2\Re[(G-h)\overline{\partial_{y_i}h}
             -m^{-1}dh\cdot d\overline{\partial_{y_i}h}]/3 .
\]
Differentiate the normal equation at fixed \(v\), then substitute \(v=\partial_{y_i}h\). This turns the pairing into the stated sum of squares. The constant test gives the other assertion. All these derivatives exist locally in positive time by the bounded inverse of the coercive form on \(H^1\) at fixed lattice, with densities bounded above and below on compact parameter neighborhoods. Differentiating the inverse follows by the resolvent identity for the forms. The report derivatives are skew-adjoint in Haar. The argument works for complex \(G\) by splitting the real and imaginary parts.

Write \(D_{\rm fix}=\mathbb E{\cal D}_m(\mu(\cdot\mid X))\). Then
\[
              D_{\rm fix}\le D_m(s)\le{\cal D}_m(\mu).
\]
For the first inequality discard the \(X\) gradients and minimize at each \(X,y\), where the remaining law is precisely the clean conditional. For the second use an estimator independent of \(y\). Thus
\[
 {2\over3}\int_0^\infty\mathbb E\sum_i |B_i|^2 ds
       \le {\cal D}_m(\mu)-D_{\rm fix} .                           \tag{110}
\]
This inequality does not require passing a derivative through the singular zero-time law. In fact the endpoint values are exact. At infinity the likelihoods converge uniformly to 1 on each fixed lattice, so the costs converge by positive comparison. At zero take an arbitrarily near-optimal smooth trial for \(D_{\rm fix}\) and replace its clean argument \(X\) by \(y\), keeping all other field arguments. Its hidden wall gradient is now zero and its cost converges to the clean trial cost. Smooth trials suffice by density in the norm with just the off-wall derivatives, by ordinary product smoothing at fixed lattice where the Wilson density is bounded above and away from zero. Equivalently the clean minimizers are a measurable family by the same coercive inverse argument. This proves the endpoint statements.

To convert (109) to Wilson scores, simultaneous left rotations leave \(k_s\) unchanged. Integrating a true-link derivative of \((G-h)p_s\) gives
\[
           C_i^{>}=B_i+\nu[\partial_{X_i}h] .
\]
Only \(h\) differentiates in the first factor. Functional calculus yields
\(\nu|dh|^2\le (m/4)\operatorname{Var}_\nu G\)
since \(\lambda m^2/(m+\lambda)^2\le m/4\). Sum by Jensen and integrate to obtain (107).

#### 26.2 The spatial estimate for the two minima

**PROVED.** Work in \(\mu\) throughout this paragraph. Denote the unpinned one-form operator by \(\mathscr H_\mu\), with form \(Q\) as in §25. The full minimum is the value of the dual maximum
\[
 {\cal D}_m(\mu)=
 \max_v\left(2\Re\langle dG,v\rangle-Q(v)-m\|v\|^2\right),
 \qquad u=(\mathscr H_\mu+m)^{-1}dG
        =d(L_0^\mu+m)^{-1}G                                      \tag{111}
\]
at its maximizer \(u\). To check this, completing the square gives the value
\(\langle G,L_0^\mu(L_0^\mu+m)^{-1}G\rangle\), also obtained from the scalar minimum. In particular \(\|u\|^2=U_m\). Center \(G\) without cost. Smooth approximation suffices as in (102).

In the same maximization restrict \(v\) to vanish on the wall **components**. Its coefficients may read every link. Then its divergence is exactly the one in the unfixed coordinates at fixed \(X\), since the normalization at fixed \(X\) differentiates to zero there. Its squared exterior derivative includes all terms of the conditional one and additional squares. Thus the value at every such trial is at most \(D_{\rm fix}\). This is the direction needed to upper bound (110).

Choose a scalar cutoff \(\chi_e\) on link indices equal to 0 on the wall, rising linearly in graph distance to 1 at \(R/2\) and constant thereafter. Use \(v=\chi u\). By completion of the square the error of this trial is
\[
 Q(\eta u)+m\|\eta u\|^2,\qquad \eta=1-\chi .
\]
The pairing of \(\eta^2 u\) with \((\mathscr H_\mu+m)u=dG\) vanishes. Subtract it. As in (102), only the mixed Hessian blocks remain, with the **square** of the cutoff difference. These are bounded by \(C\beta/R^2\) per adjacent pair. With \({\cal N}\) the links within \(R/2+1\) of the wall, we have proved
\[
 0\le {\cal D}_m(\mu)-D_{\rm fix}
     \le C\beta R^{-2}\|{\bf1}_{\cal N}u\|^2 .                     \tag{112}
\]
Discard the restriction to obtain the \(U_m\) bound. Alternatively use the \(j=0\) weighted bound in §25.1 with the weight growing from the support of \(G\), capped at \(R\), and \(\alpha=c b_m\). It gives \(m\|wu\|^2\le 2N_G^2\). On \({\cal N}\) the weight is at least \(\exp(\alpha(R/2-1))\). This proves the other bound in (106), including small \(R\) by enlarging the constant. Finally \(\int_0^\infty U_m dm=N_G^2\) by the scalar spectral integral on the positive spectrum. This proves (108).

**Independent check on the cutoff step.** In coordinates the restricted trial has \(\delta v=\sum_{e\notin X}(-\operatorname{div}_e v_e+\partial_e(\beta S_{\rm W})\cdot v_e)\). The extra squares are exactly the derivatives of the non-wall components in wall variables. This also shows why setting those components to zero in a formula for the *marginal* wall Hessian would give the wrong comparison. The cost in (112) uses the nearest-neighbor Wilson weight all the way from the support to the wall.

#### 26.3 Size in the required limits

**PROVED on the physical inputs of §25.2.** For the full list use \(m=K\beta/R^2\), \(K\ge1\) fixed during mesh removal, \(R\asymp_{P,n'}n\). Then
\[
 \left(\int_0^{s_0}\mathbb E\sum_i |C_i^{>}|^2ds\right)^{1/2}
 \le C N_G\left(K^{-1/2} e^{-c\sqrt K}
                      +{\sqrt{K\beta s_0}\over R}\right).           \tag{113}
\]
The second term vanishes at fixed period and list. The first can be made arbitrarily small **at that period and list** by increasing \(K\). Or take \(K\to\infty\) as slowly as desired in mesh removal. There is no \(\log n\) loss forced in \(K\). Neither the bound on \(N_G\) nor the mesh threshold was taken uniform in \(P,n'\). With the slowly growing choice the error in the physical integral disappears before those limits. Thus the unbounded link count, large number of distinct links in a prediction, and small values of the report density no longer obstruct this part of (30).

**FAILED so far.** The part with multiplier \(m/(m+\lambda)\) is still present. The signed and squared errors in discarding the other part are small by (113) and (29). This does not make the retained part small. In particular setting \(K\) small instead makes the upper bound in (113) useless. One-loop considerations about the wrong relaxation clock in `drafts/push/2732.md` §1 would make concentration at even slower rates plausible. No such consideration is used as a theorem.



### 27. Direct bounds at small noise, including the slow component

**PROVED.** Return to the *unfiltered* force. The following bounds apply even when all the rate on the right of (113) escapes to zero. They distinguish two kinds of collective response. Even a reading using a very large number of links can be harmless if its directions can be chosen in sequence. A direction chosen with unrestricted access to the full report can behave differently.

Write \(J(s,y)\) for the vector of covariances in (29), with mark \(H\) measurable off the walls. Set
\[
 q=\mathbb E[H\mid Y_s],\qquad D_y=\nu_{s,y}|H-q|^2,\qquad
 D(s)=\mathbb E D_y,\qquad |H|\le B .
\]
Use real direction vectors in the three left coordinates per link, extending projections to complex vectors. In particular \(D'(s)=(2/3)\mathbb E|J|^2\) and \(D(0)=\mathbb E\operatorname{Var}(H\mid X)\). First we give bounds for arbitrary bounded \(H\), then the physical application with the actual mark.

#### 27.1 Arbitrary feedback with a derivative price

**PROVED.** For a smooth vector field \(v(y)\) on the report manifold, in the left frames, one has
\[
 \mathbb E|\langle v,J\rangle|^2\le B^2
  \left[(2+C\beta)\mathbb E|v|^2+
     \mathbb E\sum_{i,j}\nabla_i v_j\,\nabla_j v_i\right].          \tag{114}
\]
Here the derivatives are covariant for the product metric. In particular the derivative term can be bounded by \(\mathbb E\|\nabla v\|_{\rm HS}^2\); the signed expression can cost much less.

Indeed draw the report as \(Y_e=X_e W_e\) with independent right noises. At fixed \(W\), simultaneous changes of \(X,Y\) are related by a product isometry. Pull \(v\) back to a field on the true walls, with all other components zero. Its weighted divergence with sign reversed is
\(-\operatorname{div}_y v-\sigma\cdot v\). Its covariance against \(H\) at fixed report equals \(-v\cdot J\), since \(\operatorname{div}_y v\) is observable. Cauchy–Schwarz costs \(D_y\le B^2\). For each fixed noise use the integrated identity of §25.1 in the **original** field law and subtract \(\|dv\|^2\) from both sides. The gradient square minus the exterior derivative square is the displayed transpose pairing, by expanding \(\sum_{i<j}|\nabla_i v_j-\nabla_j v_i|^2\). The Wilson Hessian has operator norm \(\le C\beta\) by bounded incidence, including the diagonal. Integrate out the noises. This proves (114).

For a report-dependent orthonormal frame of \(k\) such directions, write \(P_y\) for the projection on its span. In particular, uniformly in the number of links and with all feedback allowed,
\[
 \int_0^b\mathbb E|P_{Y_s}J|^2ds
 \le B^2\left[(2+C\beta)kb+
       \int_0^b\mathbb E\sum_{l=1}^k\|\nabla v_l\|_{\rm HS}^2ds\right].
                                                                    \tag{115}
\]
The choice of frame may depend on \(s\). This prices the *orientation* only. Arbitrary amplitudes in this span are allowed. In particular a whole component of the original integral vanishes for \(kb=o(1/\beta)\) if the integrated derivative bill tends to zero. Compare \(b=\beta^{-2}\), allowing \(k=o(\beta)\), with the much smaller starting time in (75).

#### 27.2 A bound without differentiating the direction rule

**PROVED.** Order the \(M\) links in any fixed way. In each of \(L_1\) candidate orthonormal frames of \(k\) vectors, the three coefficients at a link may be arbitrary measurable functions of **all earlier reports** in the frame's order. They may not use the report at that link or later ones. Allow the final selection of the frame to use *all* the reports, with arbitrary new amplitudes. The orders, rules and selection can change with \(s\). Put \(K_1=k+\log L_1\). For every \(\epsilon>0\), \(0<D(s)\le B^2\), the selected projection satisfies
\[
 {2\over3}\mathbb E|P_{Y_s}J|^2
 \le b_\epsilon(s)\,D(s)
       \left(\log {B^2\over D(s)}+C_\epsilon K_1\right),
 \quad b_\epsilon(s)=\min\{C_\epsilon\beta,(2+\epsilon)/s\}.        \tag{116}
\]
At zero variance the left side vanishes. The constant at small \(s\) uses the exact Wilson single-link law. The later bound uses the heat channel. No stochastic independence is assumed of the chosen frame and the hidden field.

**Proof, Wilson.** For a single candidate take any fixed real unit linear combination of its columns, giving a field \(v\) of norm one. Color wall links with \(d_0=O(1)\) colors so that links of one color do not share a plaquette. In one color condition on the complementary *true* links and their reports. The remaining true links are independent, each with a density \(\exp(b\cdot x)/Z\) with \(|b|\le6\beta\), and the corresponding heat channels are independent. Expose these remaining pairs in order. For a current coefficient \(u\) determined before that exposure, the scalar \(S=u\cdot\sigma_e\) satisfies
\[
              \mathbb E e^{tS}\le e^{3\beta t^2 |u|^2}.
\]
Indeed the score is the derivative of \(b\cdot x\) along \(\exp(\tau u)x\), and its derivative once more has absolute value at most \(6\beta|u|^2\). Integrating the derivative of \(e^{t S}\) against this density gives
\(\mathbb E S e^{tS}=-t\mathbb E[(\partial_u S)e^{tS}]\).
Integrate the logarithmic derivative for \(t\ge0\), then use \(-u\). Iterating the conditional bound with its predictable subtraction gives
\[
 \mathbb E\exp\left(t\sum_{e\ {\rm in\ color}}v_e\cdot\sigma_e
                  -3\beta t^2\sum_{e\ {\rm in\ color}}|v_e|^2\right)
 \le 1 .
\]
Hölder over colors with \(d_0 t\) and the norm-one condition give the joint exponential bound for \(v\cdot\sigma\) with variance proxy \(6d_0\beta\). This step would be invalid for coefficients allowed to read the current true link through its own report.

**Proof, heat.** In the other direction fix the whole clean field. For the one-link output score \(a\) of §26 the variance proxy is \(3/(2s)\) in every unit direction. To see the constant, let \(P_s\) be one-link heat. For a smooth positive function \(F\),
\[
 P_s(F\log F)-(P_sF)\log(P_sF)
 ={1\over3}\int_0^s P_{s-u}
              {|\nabla P_uF|^2\over P_uF}\,du
 \ge {s\over3}{|\nabla P_sF|^2\over P_sF}.
\]
Differentiate the interpolated entropy for the equality. Each left derivative commutes with heat, so Cauchy–Schwarz gives the inequality. At the starting link, normalize \(P_s F=1\). Simultaneous rotation gives \(\nabla P_s F=-P_s(Fa)\). Thus the entropy of a tilt of the output density is at least \(s/3\) times its squared score mean. Apply this to the normalized exponential tilt by \(t\,u\cdot a\), completing the square in the tilted mean, to get \(\log P_s e^{t\,u\cdot a}\le 3t^2|u|^2/(4s)\). Iterate in the link order as before without colors. Since \(H\) misses the walls, \(J=\operatorname{Cov}_\nu(H,a)\) by the same integration by parts as (107), or by differentiating the likelihood. Thus either set of scores computes the same answer.

**Proof, selecting after seeing the reports.** Write \(\xi\) for the score with smaller variance proxy \(V=\min(6d_0\beta,3/(2s))\). The squared norm \(Z\) of its largest candidate projection is bounded by \((1-\eta)^{-2}\) times the largest square among \(L_1(1+2/\eta)^k\) such linear tests, for \(0<\eta<1/2\). A maximal \(\eta\)-separated set on the coefficient sphere has this size bound by disjoint balls, and covers the sphere. Each scalar has two-sided tail at most \(2e^{-x^2/(2V)}\). Consequently
\(\log\mathbb E e^{(1-\eta)^3 Z/(2V)}\le C_\eta K_1\),
by integrating the tail. Conditional Cauchy–Schwarz gives
\(\mathbb E |P J|^2\le\mathbb E[D_y Z]\).
The density \(D_y/D(s)\) on the joint experiment has entropy at most \(\log(B^2/D(s))\). Jensen for the logarithm with this density and the exponential bound proves (116) with \(\eta\) chosen sufficiently small. In particular the arbitrary selection has already been charged.

#### 27.3 What this removes from the physical integral

**PROVED with (72), (74).** Fix the period and list of (30) for mesh removal. Write \(f=\mathbb E[F\mid X]\), let \(X^+\) be the walls advanced one lattice step as in §20, and take
\(H=f(X^+)\). By (73) and the supremum bound there,
\[
 \|H\|_\infty\le B_{P,n'},\qquad
 \|H-f\|_2^2\le C_{P,n'}/n,\qquad D(0)\le C_{P,n'}/n.
\]
All these bounds are for the sum after the normalizations of (30). In particular, if \(J_F\) is its actual force, (29) by subtraction gives
\[
         {2\over3}\int_0^\infty
                   \mathbb E|J_F-J|^2 ds\le C_{P,n'}/n.            \tag{117}
\]
A constant shift does not enter this identity. Thus (115) and (116) are estimates on portions of the full force with an \(o(1)\) norm error. The first unconditional consequence of (116), using \(x\log(1/x)\le1/e\), is
\[
 \boxed{\quad
  b\beta K_1\longrightarrow0
  \quad\Longrightarrow\quad
  \int_0^b \mathbb E\max_{\text{candidate }P}
                    |P_{Y_s}J_F(s,Y_s)|^2ds\longrightarrow 0 .
 \quad}                                                           \tag{118}
\]
For example through \(b=\beta^{-2}\) even the best of \(\exp(o(\beta))\) sequential rules with \(o(\beta)\) columns accounts for vanishing cost, irrespective of how many links each column uses. The squared maximum is bounded by the same estimates by choosing the maximizing index with a fixed tie rule. This holds **also for the remaining vector** from (113) by the triangle inequality and the slowly growing \(K\) there.

There is also control of amplification until a specified amount has entered in other directions. For the selected projection let
\[
 T(b)={2\over3}\int_0^b\mathbb E|(1-P_{Y_s})J|^2ds,\quad
 E_0=D(0)+T(b),\quad A(b)=\int_0^b b_\epsilon(s)ds .
\]
Increase \(C_\epsilon\) so that \(C_\epsilon K_1\ge2\). For \(E_0>0\),
\[
 {D(b)\over B^2}
 \le \min\left(1,\exp\left[
 C_\epsilon K_1(1-e^{-A(b)})
     -e^{-A(b)}\log{B^2\over E_0}\right]\right).                  \tag{119}
\]
The continuous value for \(E_0=0\) is zero. Indeed the right hand side of (116) is increasing in \(D\) on this range. Move the entire nonnegative complement bill to the initial value in the integral inequality and solve the scalar comparison equation by differentiating \(\log(B^2/D)\). Stop the comparison at \(B^2\). A positive initial regularization followed by a limit handles zero. For every fixed \(c>0\), bounded \(K_1\) and \(b=c/\beta\), this bounds \(D(b)\) by a fixed positive power of \(E_0\) times a constant. Hence vanishing cost outside those directions implies vanishing cost **including them**, with no prescribed rate. More quantitatively, let \(1/2<\alpha<1\) and \(b=\beta^{-\alpha}\). Then
\[
 e^{-A(b)}\ge c_\epsilon \beta^{-(1-\alpha)(2+\epsilon)} .
\]
Choose \(\epsilon\) so the exponent is less than one. Since \(\beta\asymp\log n\), for bounded \(K_1\) a complementary cost \(O(n^{-\delta})\) for any \(\delta>0\) would force the full cost through this \(b\) to vanish. The same implications use the complement of \(J_F\) by (117), with the squared-norm error \(O(n^{-1})\) in the elementary two-term upper bound.

**FAILED, scope of (119).** The smallness of the complement is not proved in either example. A vector consisting of the normalized force itself would trivially leave zero complement. Its coefficients at one link can depend on every other report and its own. The exponential estimate in the proof has no such freedom. Equation (115) does allow that choice after smoothing the normalization, but gives no bound on the derivative bill then. This is a many-link obstruction in the original low-noise integral, distinct from losing a factor equal to the number of lattice links in (105).



### 28. A large conditional force variance under the Wilson law itself

**PROVED.** There is a problem with trying to remove the restriction on directions in (116) by a uniform posterior covariance bound. It occurs on the *original* periodic \(SU(2)\) law, in the low-noise interval, with all the other reports still being used. The obstruction can already be seen on one coordinate. It is important to specify its probability.

For one spatial wall edge \(e\) write
\[
      V_e(y)=\operatorname{tr}\operatorname{Cov}_{\nu_{s,y}}
                         (\sigma_e,\sigma_e)
\]
for the sum of three variances. Fix \(t\) a sufficiently large constant and put \(s=t/\beta\). Uniformly on sufficiently large tori as in §7,
\[
 \begin{split}
 &\Pr\{V_e(Y_s)\ge c/s^2\mid Y_{s,\ne e}\}
       \ \ge\ c_t s^{3/2}\exp[-3\pi^2/(4s)]
       \quad\text{except on a set of other reports of probability }o(1),\\
 &\Pr\{V_e(Y_s)\ge c/s^2\}\le C \exp[-c_t'\beta].                  \tag{120}
 \end{split}
\]
Here \(c>0\) is absolute and the second exponent is positive for each fixed \(t\). The lower argument works uniformly for \(t\) in any fixed compact interval above a sufficiently large absolute threshold. In particular this is not a single exceptional value of heat time.

The upper bound follows from \(V_e\le\nu|\sigma_e|^2\), Jensen for its exponential divided by \(C\beta\), and the one-link subgaussian bound of §27.2 on each of the three fixed axes. The lower bound uses the four different three-link detours around an edge in a three-dimensional wall. There are enough of them that \(4/3>1\). The comparison needs this strict inequality.

#### 28.1 Heat near the opposite point of the sphere

**PROVED.** Let \(\theta\in[0,\pi]\) be geodesic distance, \(a=3/4\). For small \(s\) the density relative to probability Haar and its Laplacian obey the uniform bounds
\[
 \begin{split}
 c s^{-3/2}e^{-a\theta^2/s}
     &\le k_s(\theta)\le C s^{-5/2}e^{-a\theta^2/s},\\
 {\Delta k_s\over k_s}(\theta)&\ge -C/s,\qquad
 {\Delta k_s\over k_s}(\theta)\ge c_d/s^2\quad(\theta\ge d>0).
                                                                    \tag{121}
 \end{split}
\]
The last constant is allowed to depend on \(d\), with \(s\) sufficiently small for that \(d\).

To verify the bounds also at \(\pi\), the spherical harmonic series used in §22.2 gives, with a positive absolute prefactor,
\[
 k_s(\theta)=C_0 e^{s/3}s^{-3/2}
    \frac{\sum_{j\in\mathbb Z}(\theta+2\pi j)
                        e^{-a(\theta+2\pi j)^2/s}}{\sin\theta}.
\]
Indeed the series before summation is \(\sum_{l\ge1}l e^{-(l^2-1)s/3}\sin(l\theta)/\sin\theta\). The formula follows by taking the Fourier coefficients of the periodized real Gaussian by integration on the line and differentiating in \(\theta\). For \(0\le\theta\le\pi/2\) keep the central term. The others paired at opposite indices are \(O(\theta s^{-C} e^{-a(3\pi/2)^2/s})\) by a derivative bound and summation. The same bound with a larger power holds for their \(s\)-derivative.

For \(\pi/2\le\theta\le\pi\) put \(u=\pi-\theta\). Keep the terms of lengths \(\theta,2\pi-\theta\) with opposite signs. Their sum is
\[
 e^{-a\theta^2/s}\theta(1-e^{-z}),\qquad
 z=4a\pi u/s-\log[(\pi+u)/(\pi-u)] .
\]
Here \(z\asymp u/s\) for small \(s\), \(0\le u\le\pi/2\). Thus the quotient of the last factor \(1-e^{-z}\) by \(\sin u\) is between an absolute positive constant and \(C/s\). Its log derivative in \(s\) is bounded in absolute value by \(C/s\) since \(|\partial_s z|/(e^z-1)\le C/s\). Take the continuous limit at zero. The other terms pair about \(\pi\) and obey the previous error estimate with \(u\) in place of \(\theta\) and shortest possible length \(5\pi/2\), also after time differentiation. These estimates give (121) since \(\Delta k_s/k_s=3\partial_s\log k_s\).

#### 28.2 The other reports keep the true link localized

**PROVED.** Denote by \(p\) the conditional distribution of \(X_e\) given the other reports, excluding its own. For each of the four wall squares through \(e\), let \(T_j\) be the oriented product of the other three reported links from the tail to the head of \(e\). These paths have disjoint edge sets. Use bi-invariant geodesic distance \(d\). Fix a sufficiently small constant \(\delta>0\). For all \(x\in[\delta,\pi]\),
\[
 \Pr\{\min_j d(X_e,T_j)\ge x\}
                 \le C_\delta\,e^{-1.2 a x^2/s} .                 \tag{122}
\]
In fact the distance for path \(j\) is at most the angle of the clean plaquette plus the sum of its three report errors. If any of the four clean angles exceeds \(x/100\), (16), \(1-\cos z\ge 2z^2/\pi^2\) and \(s=t/\beta\) bound the probability by \(C e^{-c_0 t x^2/s}\) with \(c_0>0\) absolute. Choose \(t\) large enough. Otherwise the sum of squares of the twelve independent error angles is at least \(4(0.99x)^2/3\). The density upper bound (121) gives the desired exponent since \(4(0.99)^2/3>1.2\) and \(x\ge\delta\) absorbs a fixed power of \(1/s\). No independence of plaquettes is used.

With probability tending to one in the other reports, the four \(T_j\)'s are all within \(\delta\) of \(u=T_1\), and \(p\{d(X_e,u)\le\delta\}\ge1/2\). Indeed every detour is close in probability to \(X_e\) by (16) and the heat bound, and the conditional assertion follows by averaging. Moreover on a set of these reports of probability tending to one,
\[
             p\{d(X_e,u)\ge x\}\le e^{-1.1 a x^2/s}
                          \qquad(1/4\le x\le\pi).                 \tag{123}
\]
For details, use (122) on a fixed grid of spacing at most \(\delta\) from \(\delta\) to \(\pi\). At all grid points the conditional probabilities of the events with the minimum in (122) are at most \(e^{-1.15 a x^2/s}\) except on a set of vanishing probability by Markov's inequality and the finite union bound. On the stated close-detour event round \(x-\delta\) downward. Choose \(\delta\) small enough that \(1.15(x-2\delta)^2\ge1.1x^2\) throughout the displayed range, for example \(\delta=10^{-4}\).

#### 28.3 A minimum of the one-report density

**PROVED.** For a good choice of the other reports let \(b(y)=\int k_s(x,y)\,dp(x)\) on the remaining sphere. It is strictly positive. If \(r=d(u,y)\le1\), its value is at least \(\tfrac c2 s^{-3/2}\exp[-a(1+\delta)^2/s]\). At the opposite point \(-u\), split at \(d(X_e,u)=\pi/2\). By (121) and (123) its value is at most \(C s^{-5/2}\exp[-a\pi^2/(4s)]\). Hence any minimum \(y_*\) has \(d(u,y_*)>1\).

In fact at **every** \(y\) with \(r\ge1\) the final posterior gives exponentially little probability to \(d(X_e,y)\le 1/100\). Its numerator is at most \(Cs^{-5/2}\exp[-1.1a(r-1/100)^2/s]\) by (123). Its denominator is at least \(\tfrac c2 s^{-3/2}\exp[-a(r+\delta)^2/s]\). The exponent margin is positive uniformly. By (121),
\[
              {\Delta b\over b}(y)\ge c_1/s^2
                           \qquad(d(u,y)\ge1).
\]
At \(y_*\) the score mean \(\nu\sigma_e=\nabla\log b\) vanishes. Moving two derivatives of the kernel onto the true Wilson weight, by self-adjointness at this one edge, gives
\[
          {\Delta b\over b}=\nu\big[|\sigma_e|^2
                                   +\Delta_e(-\beta S_{\rm W})\big].
\]
The Laplacian term is bounded by \(18\beta\) since each of the six half traces is linear in the unit quaternion. It follows that \(V_e(y_*)\ge c_2/s^2\) for small enough \(s=t/\beta\).

The size of a neighborhood on which this holds matters. Differentiating \(\nu A\) in one observed left direction moves the derivative onto \(A\) in that true direction and adds \(\operatorname{Cov}_\nu(A,\sigma_{e,i})\). Apply this to \(\sigma_e\) and \(|\sigma_e|^2\); the scores and their first derivatives are \(O(\beta)\) by the six faces. Consequently \(|\nabla V_e|\le C\beta^3\). A ball of radius \(c_t s\) about the minimum keeps at least half the lower bound. Its Haar mass is at least \(c_t s^3\) and the density \(b\) is everywhere at least \(c s^{-3/2}\exp[-a\pi^2/s]\) by (121). This proves (120).

**PROVED, consequence and limitation.** A bound of the form
\(\|\operatorname{Cov}_\nu(\sigma,\sigma)\|_{\rm op}\le C\beta\)
uniform in reports, even almost surely on each finite law with one common \(C\), is false. The covariance matrix contains this three-dimensional block. On \(\beta\asymp\log n\), for any fixed \(\eta>0\) one can take \(t\) large and fixed so that the expected number of links exceeding the threshold in (120) is at least \(n^{3-\eta}\) eventually. Use the upper constant in \(\beta/\log n\) and sum the lower probabilities. This is an **expectation**, with no independence between different bad reports asserted. Their expected fraction still tends to zero.

For any fixed selected link the contribution of its exceptional event to the integral for bounded \(H\) over \(t\in[t_1,t_2]\), \(ds=dt/\beta\), is at most \(C_{t_1,t_2} B^2\beta e^{-c_{t_1,t_2}\beta}\) by the upper probability and the deterministic force bound. This estimate cannot just be multiplied by \(M\) and discarded for all these \(t\). Nor does a large conditional variance imply large covariance with the physical mark. Indeed it might reside entirely in the fast part removed in (113), or in variation invisible to a gauge-invariant signal. The calculation blocks a specific attempt at the missing uniform estimate. It supplies no lower bound on (30).



### 29. How much is lost on the slow part?

**PROVED, sharp scale for the geometric estimate alone.** The power of \(R\) in (108) is attained in a quadratic nearest-neighbor field. The following direct inverse calculation also checks the distinction between the two scores in (107). Use a real chain with zeros at \(-R,2R\), density proportional to
\(\exp[-\tfrac\beta2\sum_{j=-R}^{2R-1}(x_{j+1}-x_j)^2]\).
Write \(Q\) for its precision, \(e_j\) for the coordinate vectors, and
\[
        v_m=(Q+mI)^{-1}_{00},\quad
        c_m=(Q+mI)^{-1}_{0R},\quad v=v_0 .
\]
Read \(Y=x_0+\sqrt u\,Z\), \(Z\) an independent standard real normal, \(u=2s/3\). Take \(G=x_R/\sqrt v\). By reflection this has unit variance. Given the report, the precision is \(Q_y=Q+u^{-1}e_0e_0^t\). On linear functions of the centered hidden field the weighted scalar Laplacian acts on the coefficients by \(Q_y\), directly by differentiation. Thus the conditional covariance of \(G-h\) with \(x_0\) is \((Q_y+m I)^{-1}_{0R}/\sqrt v\): the factor \(Q_y\) from the filter cancels the covariance. Solving the one-row perturbation by substitution gives
\[
      B_m={c_m\over\sqrt v\,(u+v_m)},\qquad
      C^{>}_m=(1+m u)B_m,\qquad
      \int_0^\infty |B_m|^2 ds={3c_m^2\over 2 v v_m}.               \tag{124}
\]
Here the likelihood score is \((x_0-Y)/u\), the force is \(-(Qx)_0\), and the factor \(1+mu\) follows by writing \(Q=Q_y-u^{-1}e_0e_0^t\). This checks why only the **likelihood** estimate in (106) is stated on the infinite time interval. Without the filter, \(m=0\), the integral is \(3/8\), independent of \(R\).

Indeed put \(\cosh z=1+m/(2\beta)\). Solving the difference equation with zero endpoints gives
\[
 v_m={\sinh(Rz)\sinh(2Rz)\over\beta\sinh z\,\sinh(3Rz)},
 \qquad c_m={\sinh^2(Rz)\over\beta\sinh z\,\sinh(3Rz)} .
\]
For a source at zero take the homogeneous solutions \(\sinh((j+R)z)\) on the left and \(\sinh((2R-j)z)\) on the right, match the value at zero and impose the unit source there. The normalization comes from
\(\sinh((R+1)z)\sinh(2Rz)-\sinh(Rz)\sinh((2R-1)z)=\sinh z\,\sinh(3Rz)\).
At zero take limits to get \(v=2R/(3\beta)\), \(c_0=v/2\). For \(m\in[\beta/R^2,2\beta/R^2]\) the quantity \(Rz\) stays in a compact positive interval, so \(v_m,c_m\asymp v\). Equation (124) integrated over this range alone is at least \(c\beta/R^2\). At fixed \(K=mR^2/\beta\), as \(R\to\infty\), \(Rz\to\sqrt K\) and the ratio \(c_m/v_m\to1/(2\cosh\sqrt K)\). An exponentially small contribution from \(K\gg1\) coexists with the full nonvanishing cost as \(K\downarrow0\). This computation only tests the nearest-neighbor propagation mechanism. The chain has neither Wilson's gauge law nor the physical length and dimension of the requested theory.



### 30. What is still unpaid

**FAILED, first missing estimate.** In (30) use its normalized triangular sum, the inner-plane representative \(G\) of §25.2, and \(R\) the distance of that representative from the walls. With the hypotheses stated there, one may now retain just
\[
 \mathbb E \sum_i
 \left|\nu_{s,Y_s}
 \left[\sigma_i\left({m\over m+L}G-\nu_{s,Y_s}G\right)\right]\right|^2,
 \qquad m={\beta\over R^2}\log\log(3+n).
\]
Here the expectation outside the sum is over the actual reports. Integrate over (75), first remove the mesh, then take the period to infinity, then ask for \(o((n')^3)\) on a subsequence. This is the unproved part of (30) after the bounds above. It still uses the conditional law of the interacting field in the interior. In particular there is no estimate here that forces any decrease when the *physical* distance is multiplied by four. If (72) is unavailable at the actual side and coupling, the uniform representative bound used in this formulation is itself an additional input. The finite estimates hold without (72).

**ARGUED, what I would and would not carry over.** The following are the stopping points of the approaches I found relevant. The tool names refer to files under `_math-tools/tools/`. I used their arguments as leads. The estimates for Wilson in §§25–28 have their own proofs.

| Approach | Where it stops |
|---|---|
| Arithmetic independent conditions and the copy product | The arithmetic rank comparison pays for separated returns, with a main term still allowed. The physical product map must identify each whole fibre of coincident shifts. Its cost (13) is already of the missing order. |
| Independent reports and overlap expansions, including `replica-loss.md` and `heat-score-purity.md` | Relative information or the integrated squared score is positive. In the bulk of (75) it can contain the full clean signal. The close-to-Haar expansion controls only the large-noise end. The actual Wilson calculation on growing bare scales retains cubic cost. |
| Centered density comparisons and one-link smoothing | The change of full law in (68) pays for every wall link. The six-staple bounds (85)–(91) constrain sparse readings, with an exponential cost as the number of distinct links grows. |
| Signed posterior drift, `response-drift.md`, `noisy-boundary-patches-2026-12-25-b19.md` | No entrywise sign or sharp row bound is available after conditioning. Centering two copies does not supply either one. The one-link tilted estimates in `tilted-link-jets.md` condition on the exterior, which the physical observer does not know. |
| `invariant-localization.md`, `stopped-covariance.md`, `stopped-square-tilt.md` | A covariance budget in the relevant directions would control growth as in (119). The uniform order-\(\beta\) version for the whole force is false by (120). Removing exceptional reports would require a bound on their contribution **weighted by the response**, allowing the direction to depend on all the reports. A small probability at a named edge is insufficient. |
| Localized inverse and transport, including `drafts/push/2719.md`, `band-trace.md`, `slice-affinity-2026-12-27-b03.md` | The spatial cutoff controls the regularized response without any dimension factor. At \(m=0\) the useful factor in (112) contains the unbounded inverse moment of the source. The gain for forms with one direction missing in 2719 cannot be applied to a general gradient. A fitted divergence lifting or a new time normalization would still need an estimate on the fully coupled field. |
| Adaptive use of the actual observations | The bounds (115)–(119) handle all amplitudes along the stated directions. No bound controls the variation of the normalized optimal direction with the wall, or its approximation by sequential directions. At \(s\) comparable to \(1/\beta\) even small uncontrolled seeds can matter. |

I do not see a further use of these tools that controls this last response. Continuing to count derivative orders, shrinking the discarded part of the spectrum, or locating more rare pins would leave the same physical estimate outstanding. I would close this job. This judgment concerns these methods only.

**CITED, record of work.** The added work is §§25–30 and the updated opening and summary. The finite pieces in `work/Conditional.lean` concern the mixed-block cancellation, the scalar extremum, the derivative cap, the heat and detour arithmetic and the one-row Gaussian correction. They do not formalize the analytic argument. No Lean run, numerical inference, build of the arithmetic source, edit of the record or external submission was made in this continuation.

RESULT: PROVED on paper the area-independent bound (106)–(113) for the fast part of the Wilson force, the small-noise directional bounds (115)–(119) and the exceptional Wilson posterior estimate (120). The physical applications retain (72) and (74). FAILED to prove (30) or a gap. The first unproved step is subcubic integrated squared response of the slow conditional modes in unrestricted directions in §30, in the physical order of limits.

