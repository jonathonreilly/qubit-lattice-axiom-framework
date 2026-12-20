# MS116. Quantitative momentum sampling down to zero and multiplicities on the whole Wilson completion

20 December 2026 UTC. OpenAI GPT-6.3 Astra max, matched probe. Working argument at 0d702615d, using [MA63](match63.md), [MA53 §1](match53.md), [MC55 §§2–5](mass55.md) and for motion [MP112 (1)](match112.md). Independent verification and formal audit open. No empirical input or framework axiom.

## 1. Choice of construction and statements

Use the volume-first translation-ergodic four-dimensional isotropic pure SU(2) Wilson laws of MA63, probability Haar, plaquette exponent $\beta$ times half trace. Require their axial and six diagonal reflection symmetries and positivity tests, including the one-step axial transfer and MA53 cone. These are proof inputs at each cutoff. The couplings may vary as inverse spacing $m\to\infty$. Use MA63 §4's common free ultralimit, with 1 and **all** gauge-invariant strictly future families of bounded physical support, positive physical time buffer and bounded raw second norm. This includes whole products meeting those bounds and arbitrarily rare normalized readings. Equivalently take joint ordinary subsequences for countable systems closed under the smoothed translations and reflections used below. Use $H,P$ for the physical time generator and spatial momentum, $\nu_F$ for the positive-energy joint spectral measure of $[F]$, $\sigma=E^2-|p|^2$. On this completion MA63 gives a simple vacuum. At MP112 (1), with its inputs, a unit bounded family has $\langle[F],(e^{-4H}-e^{-8H})[F]\rangle\ge\delta/2$, so the complement is nonempty. This choice does not presume agreement with the finite crossing of CQ111. Separately the late test in [CR116 §§4–5](critic116.md) supplies the required limiting input on that finite calibration, conditionally, with the cone used after smoothing and its displacement estimate used for approximation.

**Sampling.** Fix $\Lambda>0$, a Borel set $A\subset[0,\infty)$ of squared masses, and $0<\eta\le1$. At each $h=2^{-n}\Lambda$, $n=1,2,\ldots$, take any Borel set
$$
 U_h\subset (A\cap[0,4h^2])\times[h,2h]^3
$$
whose section at every indicated squared mass has volume at least $\eta h^3$. Write $U=\bigcup_h U_h$. For any one local generator of raw norm $\le b$ and a common forward time shift $L\ge0$ placing its support strictly in $t>|x_j|$ for each $j$, there are $C<\infty$ and $0<\theta<1$ depending only on $\eta$ such that
$$
 \boxed{\quad
 \nu_F\{\sigma\in A,\ 0<E\le\Lambda\}
 \le C e^{2L\Lambda}(3b^2)^{1-\theta}\nu_F(U)^\theta .
 \quad}                                                          \tag{1}
$$
The right hand side uses $(\sigma,p)$ coordinates. It only needs $E\le2\Lambda$. The proof gives a smaller, mass-restricted diagonal norm in place of $3b^2$ for raw-continuous readings. There is no logarithm of a lower energy cutoff. One can reflect the sample box in any spatial axes. A small upper on an angular sample must still be proved, and (1) is an absolute estimate before any survivor normalization.

**Multiplicity.** As a representation of translations, the *entire* positive-energy space is a Hilbert direct sum, possibly uncountable, of spaces
$$
 L^2\!\left(\rho(d\sigma)\frac{d^3p}{2\sqrt{\sigma+|p|^2}}\right),
 \qquad (E,p)=(\sqrt{\sigma+|p|^2},p),                             \tag{2}
$$
with finite positive Borel mass measures $\rho$. In particular on a separable completion the joint spectral multiplicity is constant in momentum almost everywhere at almost every squared mass. This goes beyond equivalence of scalar spectral types in MC55. A strongly continuous proper orthochronous Poincaré representation implementing translations exists. The action constructed by (2) is noncanonical, though §7 matches the actual signed spatial permutations and real structure. It establishes neither geometric action on the local algebra nor the physical spin representation.

## 2. The analytic estimate with the original normalization

Use translation-smoothed readings first. Average each cutoff reading over lattice translates in a four-cube of side $\epsilon m$, choosing the time shifts nonnegative. Their raw translation modulus is $\le C b |z|_1/(\epsilon m)$ for integer shifts by counting the symmetric difference. Include all reflected copies, translates and finite linear combinations. The limiting raw Gram space then has strongly continuous translations and the axial and diagonal half-space forms, by the reflection tests at the cutoff. Strict containment avoids boundary rounding. A normal forward shift is a symmetric contraction in each reflected quotient by the doubling argument of MA53, positive by halving the shift. Tangential shifts are unitary. No sup norm or multiplication of two new readings inside a single vector is needed here.

These smoothed readings approximate every original buffered vector in the axial reflected norm as $\epsilon\downarrow0$. Indeed, at lattice energy $e$ above $K/m$ the earlier representative obtained by spending half the time buffer bounds the norm tail by $b e^{-cK}$. Below that threshold the one-step cone gives $|p_j^{\rm lattice}|\le 2K/m$ for large $m$, so each averaging displacement costs $O(bK\epsilon)$ in reflected norm. Send $\epsilon$ to zero and then $K$ to infinity. The raw bounds and a fixed strict $L$ persist. Consequently a uniform estimate for the smoothed readings passes to each original reading, including on Borel spectral sets since projections are contractions.

Set $G=\tau_L F$, $J$ equal to time reflection, $S_j$ the exchange of time and spatial coordinate $j$, and $d=(t-x_j)/\sqrt 2$. Fix $j$ and use
$$
 r=E^2-p_j^2,\qquad b'=p_{\ne j},\qquad z=2Ep_j .
$$
In the $d$-reflected space, with diagonal energy and momentum $E',p'$ along the normal and its in-plane tangent, use $r=E'^2-p'^2$, $w=E'^2+p'^2$. Let $\omega_j$ be the finite cross measure there from $[S_jJG]_d$ on the left and $[G]_d$ on the right. Its variation is at most $b^2$. On $r>0$, MC55 (4) gives equality of the $e^{-iuz}$ transform of the time measure of $G$ with the $e^{-uw}$ transform of $\omega_j$ at every $u\ge0$, jointly restricted to any Borel set of $(r,b')$.

For clarity on extending that input, MC55 uses axial and diagonal cones from MA53's cancellation on arbitrarily fine continuum meshes, the raw inner product of the same two marks at real translations, and finite-measure spectral calculus. In the diagonal coordinates the necessary swap is the original $x_j$ reflection. MA53's multiplier calculation bounds both diagonal norms by the raw norm using only the joint unitaries. The translated pairings, regularizations of MC55 (3), Laplace uniqueness and Fourier inversion therefore apply unchanged to the smoothed raw second-norm space. MC55 §5 first conditions on $r,b'$ at each axis and lets $p_j$ approach zero to obtain $E^2\ge|p|^2$. Each transverse momentum is atomless on positive energy, so $r=0$ there is null. Its resampling proof gives $\nu_G\sim(\sigma_*\nu_G)\otimes d^3p$ when nonzero. The cone and absence of a projection on $E>0,r=0$ extend by density. For projected or general nonlocal vectors only domination, not scalar equivalence, will be used.

Disintegrate the two measures over $y=(r,b')$ against the sum of the projected positive measure and projected variation. Write $\kappa_y$ for the conditional cross measure pushed to $w$, and $D_y$ for the conditional variation before pushing, so $\|\kappa_y\|\le D_y$. For $r>0$ set $q=z/r$. The time measure of $G$ has conditional density in $q$
$$
 f_y(q)=\frac1\pi\operatorname{Re}\int\frac{d\kappa_y(w)}{w/r-iq}.
                                                                    \tag{3}
$$
This is MC55 §4 with the Jacobian $r$. It is nonnegative on the real line. Replace the real part by the half sum of the displayed analytic integrand and its conjugate at $\bar q$ to continue it. Since $w/r\ge1$, on $|\operatorname{Im}q|\le1/2$ its modulus is at most $2D_y/\pi$, uniformly even as $r\downarrow0$.

Here is the needed one-variable estimate. Fix $K\ge1$ and $0<a\le2K$. For any measurable $V\subset[-K,K]$ of length $\ge a$,
$$
 \int_{-K}^K f_y\le C_{K,a}D_y^{1-\alpha}
                         \left(\int_V f_y\right)^\alpha,
 \qquad 0<\alpha=\alpha(K,a)<1.                                     \tag{4}
$$
To verify it, partition the interval into equal intervals of length $\ell\le1/16$. In one piece the fraction occupied by $V$ is at least $a/(2K)$. In that piece keep a subset of at least half its occupied length on which $f_y\le 2\int_V f_y/|V\cap\mathrm{piece}|$. From a set of length $s$ one can choose $n$ points spaced by $s/(2n)$ by successive deletions. Interpolate on these points and evaluate throughout the piece and an adjacent one. The sum of the absolute Lagrange coefficients is bounded by
$$
 (4n\ell/s)^{n-1}\frac{2^{n-1}}{(n-1)!}\le (C\ell/s)^n
$$
by ordering the points. The real interpolation remainder costs at most $(2D_y/\pi)(4\ell)^n$ by Cauchy on circles of radius $1/2$. Thus the output supremum is at most $B^n X+C D_y4^{-n}$ with $B$ fixed and $X$ the input supremum on the kept set. Balance the two by taking $n=\max(1,\lceil\log(D_y/X)/\log(4B)\rceil)$ when $0<X\le D_y$, using the strip bound for larger $X$ and letting $n$ diverge for zero input. This gives a positive power of $X$ times the complementary power of $D_y$. Repeat to each neighbor using the whole preceding piece, finitely many times, to obtain (4). The zero $D_y$ case is automatic.

In particular for any Borel base $Y$ with $r>0$ and measured sections $V_y$ as in (4), integration and Hölder give
$$
 \nu_G\{y\in Y,\ |q|\le K\}
 \le C_{K,a}|\omega_j|(Y)^{1-\alpha}
              \nu_G\{y\in Y,\ q\in V_y\}^{\alpha}.                 \tag{5}
$$
Here and below variation on a base means variation before projecting. The signed cross measure has not been assumed positive.

## 3. Passing through the first small momentum and summing all scales

On $h<E\le2h$ choose a coordinate $j$ of smallest absolute momentum. Then $2h^2/3\le r\le4h^2$ by the cone, even for $\sigma=0$. All three momenta are in $[-2h,2h]$. Hold $\sigma$ and the other two momenta fixed. Moving $p_j$ within $[-2h,2h]$ corresponds to
$$
 q=2(p_j/\sqrt r)\sqrt{1+p_j^2/r}.
$$
Whenever $2h^2/3\le r\le12h^2$ the range is contained in $[-16,16]$ and $dq/dp_j\ge 2/(\sqrt{12}h)$. Thus an allowed set of lengths $\ge\eta h/4$ supplies (5) with a common $K,a,\alpha$.

Take each possible first coordinate in turn and order the other two as $k,l$. For the target section of $U_h$ at $\sigma$, the $j$ values in $[h,2h]$ whose remaining two-dimensional section has area at least $\eta h^2/2$ have length at least $\eta h/2$, by integration. For each such $j$ value the $k$ values leaving at least $\eta h/4$ of $l$ have length at least $\eta h/4$. Use (5) first to replace $p_j$ by its allowed set, with base $\sigma\in A\cap[0,4h^2]$, the other coordinates bounded by $2h$ in modulus and $2h^2/3\le r\le12h^2$. This enlarges the input as needed. Next replace $p_k$ retaining the allowed $p_j$, then $p_l$ retaining both earlier restrictions. In these steps $r\ge h^2$ because one other coordinate already belongs to $[h,2h]$, and $r\le12h^2$ since $\sigma\le4h^2$. The new base restrictions use only squared mass and transverse momenta, exactly the data held in (5).

Write $D_h$ for the sum over axes of their variations restricted to $2h^2/3\le r\le12h^2$ and $r-|b'|^2\in A$. The three estimates, summed over first coordinates, give
$$
 \nu_G\{\sigma\in A,\ h<E\le2h\}\le C D_h^{1-\theta}\nu_G(U_h)^\theta,
 \qquad\theta=\alpha^3 .
$$
The $r$ ranges have multiplicity at most three under dyadic changes of $h$, and $U_h$ overlap only on null boundary planes. Hölder on the sum proves (1) with $3b^2$ replaced by
$$
 D_A=\sum_j|\omega_j|\{r>0,\ r-|b'|^2\in A\}\le3b^2 .
$$
Indeed $\nu_G=e^{-2LE}\nu_F$, costing at most $e^{2L\Lambda}$ on undoing the shift on the left. On the right simply drop the weight. Each $U_h$ has $E\le4h\le2\Lambda$. The norm approximation in §2 gives (1) for unsmoothed families with $3b^2$.

A consequence for motion is an explicit detected region. If $b\le1$ and the MP112 two-delay difference is at least $\delta/2$, then $\nu_F\{0<E\le\Lambda\}\ge\delta/4$ at $\Lambda=\log(4/\delta)/4$ by discarding the upper tail. Formula (1) forces at least $[(\delta/4)e^{-2L\Lambda}/(C3^{1-\theta})]^{1/\theta}$ on *every* allowed union for $A=[0,\infty)$. This lower bound costs no thermal hypothesis. It does not put the squared mass away from zero.

## 4. Ranks on a separable part

Let $\Pi$ be the joint projection measure on the positive-energy complement in $(\sigma,p)$ coordinates. For any finite positive mass measure $\rho$, let $\mathcal H_\rho$ be the closed subspace of vectors whose squared-mass laws are absolutely continuous with respect to $\rho$. This is reducing for $\Pi$ by the norm definition on null sets. The orthogonal projection $Q_\rho$ takes the absolutely continuous part of each vector. Indeed decompose that vector's mass measure relative to $\rho$ and remove the projection on a $\rho$-null Borel set carrying the singular part. That removed vector is orthogonal to $\mathcal H_\rho$. We can also restrict this space to a Borel set of masses.

Every vector in $\mathcal H_\rho$ has joint measure dominated in the sense of absolute continuity by $\rho(d\sigma)\,d^3p$. For $Q_\rho[F]$ this follows from MC55's scalar equivalence for the smoothed family and restriction on its mass coordinate, and then by density. Here $Q_\rho$ also discards the vacuum. If $\rho$ itself is the mass law of a positive-energy vector, every set of positive product measure has nonzero joint projection in this subspace. Otherwise a set with positive momentum sections over a positive-$\rho$ set of masses would be null on all projected smoothed readings. Scalar equivalence forces that entire set of masses to be null on them, then by density also on the vector defining $\rho$.

First assume this subspace or a mass restriction is separable. Choose countably many projected smoothed readings $v_i$ with dense span. Their matrix measures $\langle v_i,\Pi(\cdot)v_k\rangle$ have joint densities $A_{ik}(\sigma,p)$ relative to $\rho(d\sigma)\,d^3p$. For each $j$, for almost every $(\sigma,p_{\ne j})$, all these entries have versions real analytic in $p_j$ on the entire real line. To see this apply (3) to the four polarizations of each pair with a common shift $L$. On each line restore the positive analytic Jacobian $dq/dp_j$ and the analytic weight $e^{2LE}$. For the base measure in (3) take its absolutely continuous part against $\rho(d\sigma)d^2p_{\ne j}$ after the change $r=\sigma+|p_{\ne j}|^2$. The singular part contributes no joint density relative to the product reference. The projected readings retain just that density, since $Q_\rho$ removes a part on a $\rho$-null mass set. The discarded $r=0$ lines are null for the product reference even at $\sigma=0$.

The finite principal matrices are positive semidefinite almost everywhere by countably many rational tests. On a line their determinants vanish identically or only on a null set. Consequently the supremum of their ranks is almost everywhere constant along that line. The resulting multiplicity depends only on $\sigma$ almost everywhere. Indeed apply successive conditional averages over the three momenta with a product Gaussian of strictly positive density to each rank superlevel indicator. Each average fixes the indicator almost everywhere, while the full average retains only mass.

For clarity, this rank is exactly the multiplicity. Send finite sums $\sum_i f_i(\sigma,p)v_i$ with bounded Borel spectral multipliers to the corresponding finite coefficient lists with squared length integrated against $A$. The map is isometric after quotient by zero length and the initial span is dense. At each point apply Gram–Schmidt in index order, skipping zero residuals. The coefficients are measurable by the countable arithmetic tests, giving one unit direction on each rank superlevel. They generate the completed coefficient space by approximating the finite coefficients on sets of finite measure with bounded coefficients, then truncating. Equivalently each unit direction on a finite-measure set can first be restricted to where it has been found in the first $N$ steps with coefficients bounded by $N$, then take $N\to\infty$. This gives one scalar copy per superlevel, restricted only by mass. Changing to the equivalent shell measure in (2) by the square root of the density ratio is unitary.

## 5. The uncountable system

Here one cannot just intersect uncountably many full-measure line tests. Nor does analytic rank of finite matrices alone handle a closure of infinitely many columns. Use (5) before taking any closure.

For a Borel set $B$ in $(\sigma,p)$ let $B^{(j)}$ contain every line parallel to $p_j$ on which $B$ has positive one-dimensional length, taking the entire line. On any $\mathcal H_\rho$, including a mass restriction, write $d(B)$ for the least cardinality of a norm-dense set in $\Pi(B)\mathcal H_\rho$, increased to at least $\aleph_0$. Then
$$
                         d(B^{(j)})\le d(B).                        \tag{6}
$$
To prove this exhaust the saturated set off $r=0$ by regions with $E\le N$, $|q|\le N$ and with $q$-length at least $1/N$ for the part of $B$ on the same line in $[-N,N]$ in $q$. These regions are measurable since the coordinate change is smooth for $r>0$. They increase to the stated set up to a null projection. Let $C_N$ be one such region. For $v=Q_\rho[F]$ from a smoothed reading of raw norm $\le k$ with a common integer wedge shift $L=k$ large enough, (5) gives
$$
 \|\Pi(C_N)v\|^2
 \le C_N' e^{2kN}(k^2)^{1-\alpha_N}\|\Pi(B)v\|^{2\alpha_N}.          \tag{7}
$$
In using (5), restrict the base to the mass set retaining the absolutely continuous part of this particular vector and to the section-length condition. Discarding $E>N$ from the left is allowed, with the shift undone only on that left side. For two such readings use their difference and $2k$ for the raw bound, keeping the same shift. Thus on each of these countably many classes the map of $\Pi(B)v$ to $\Pi(C_N)v$ is well-defined and uniformly continuous, including at exact zero differences. A subset of a metric space of infinite density $\kappa$ has density at most $\kappa$, by taking representatives from a base of balls. The image class therefore has density at most $d(B)$. Countable union over $k$, followed by closure, covers the projected subspace at $C_N$ by smoothed density. Taking the increasing union over $N$ proves (6).

Now split the full positive-energy space by a maximal pairwise mutually singular collection of nonzero finite mass laws of vectors. Their $\mathcal H_\rho$ are orthogonal and exhaustive. A vector orthogonal to them all would have mass law singular to each, contradicting maximality if nonzero. Work in one $\mathcal H_\rho$. Partition its mass line modulo null sets into countably many positive-measure pieces on each of which every positive-measure mass subset gives the same Hilbert density $\kappa$. Indeed any positive-measure remainder contains a subset minimizing the cardinal among positive-measure subsets there. Monotonicity gives the desired property on the minimizing subset. A maximal disjoint collection modulo null sets of such pieces is countable by finiteness and leaves no positive-measure remainder.

On one piece any $B$ of positive product measure satisfies $d(B)=\kappa$. Applying (6) in succession in all three coordinates gives the lower bound, since the resulting set consists of whole momentum spaces over masses with positive original section volume, by Fubini. The upper bound follows from inclusion. When $\kappa=\aleph_0$ use §4. When $\kappa$ is uncountable every nonzero joint projection on this piece has Hilbert dimension $\kappa$.

Here are details turning the last observation into (2). Use a finite product reference $\lambda$ equivalent to the product on this piece by weighting the momentum with a strictly positive Gaussian. At each ordinal $\xi<\kappa$ remove the orthogonal sum of the previously chosen cyclic spectral subspaces. Each is separable by its scalar measure on Euclidean space. Their sum so far has dimension at most $\max(\aleph_0,|\xi|)<\kappa$, including at limit stages. Hence every set of positive $\lambda$ measure still has nonzero projection in the remainder. There exists a vector there with scalar law equivalent to $\lambda$. In fact a countable collection of supports of densities covers modulo null sets, by taking finite unions approaching their supremal measure. Any missed positive part would increase that supremum. Restrict the corresponding vectors to disjoint successive new pieces, omit zeros, normalize and sum with strictly positive square-summable coefficients. This vector generates a reducing scalar copy of $L^2(\lambda)$ by the spectral theorem.

After $\kappa$ steps any remaining space is itself an orthogonal sum of at most $\kappa$ cyclic subspaces by maximality of an orthogonal cyclic family and the Hilbert dimension bound. Each is equivalent to $L^2(\lambda)$ restricted to a measurable subset. Assign each one its own countably infinite block of the full copies already obtained, possible since $\kappa\aleph_0=\kappa$. Absorb the extra copy by shifting the block indices by one on that subset, leaving the complementary part unchanged. This explicit unitary respects all spectral projections. Thus precisely $\kappa$ full copies suffice. Applying the same change of measure as in §4 proves (2) on the unrestricted completion.

On each summand of (2) use spacetime translations by $e^{i(Et-p\cdot x)}$ with the corresponding sign convention for the translation group, and Lorentz transformations by pullback along the inverse action on $(E,p)$. Using instead $e^{i(Et+p\cdot x)}$ just changes the spatial coordinate convention. The Jacobian of a boost along an axis is $E_{\rm new}/E$ since $dp_j^{\rm new}/dp_j=\cosh u+(p_j/E)\sinh u$. Rotations have Jacobian one. This proves invariance of the displayed shell measure, including on the punctured massless shell. Strong continuity follows first on continuous compactly supported functions away from the vertex by dominated convergence, then by density and approximation by finite sums across copies. The vacuum carries the trivial action. The proper orthochronous representation follows by composition. This first choice of trivial little-group action leaves the given finite spatial symmetries to be matched in §7. It does not identify physical spin or interacting local fields.

## 6. Controls, reading and reversal

* A massive scalar family of mass $M>0$ has zero left side of (1) below $M$. For a massless scalar with a smooth compact smearing of nonzero integral, the on-shell transform tends to that integral at the vertex. Against $d^3p/(2|p|)$ the low weight is of order $\Lambda^2$, and the box at $h=\Lambda/2$ alone carries order $\Lambda^2$ at fixed positive volume fraction. Both obey the estimate. A direct sum of masses $2^{-k}$ with arbitrarily fast positive summable weights, or an arbitrarily small admixture of the massless field, still permits every positive low band. A shared static sign would duplicate the zero space and is excluded by MA63's ergodic hypothesis, not by (1). A spectral multiplicity artificially equal to one for $p_1<0$ and two for $p_1>0$ can have full scalar measure class, but cannot pass the line determinant argument for a total smoothed family. None is an assertion of such a sector in Wilson theory.
* Searches of the repository index, main code search, commits and open PRs for spectral multiplicity and mass returned no direct construction in the inspected results. The main code search flagged incomplete results. MC55 §5 explicitly leaves multiplicity open. For an outside control see Michela Egidi and Albrecht Seelmann, [Lemma 3.4 and Lemma 3.5, pp. 20–21](https://arxiv.org/pdf/2010.11901#page=20). They normalize an analytic function on a disk past radius four and estimate on a positive-length set before passing from a small-value subset back to an integral. In Shanlin Huang, Gengsheng Wang and Ming Wang, [Corollary 3.13 and proof, pp. 20–21](https://arxiv.org/pdf/2411.11573#page=20), centering at a maximizer uses a larger disk and a positive logarithmic Hausdorff content hypothesis. Here the fixed analytic strip only appears after dividing by $r$ in (3), and the short-interval interpolation proves the needed Lebesgue case directly.
* In OpenAI's [simultaneous comparison](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L2247-L2292) the same empirical restriction at the recorded assignment is used for both values, chosen after adding taps. In the unofficial mirror of [Alpöge's two-step period relations](https://github.com/homeowmorphism/riemann-hypothesis-original/blob/dfb571ff830b527224f1af09b00c7cccfc3b7ab3/src/Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/SeeSawDoubleStepLinearRelationsPeriods.lean#L83-L153), both lift scalars and decay before and after the first lift enter the linear-relation step. In the distinct December [Alpöge–Anonymous–Claude mirror](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M56340.lean#L291-L351) the singleton bound is summed with nonnegative shares. Here one holds the same squared-mass filter on every comparison, charges the time shift before undoing it, and sums the variation of a signed cross measure on bounded-overlap base sets. No arithmetic result, official archive equivalence, or formal replay is assumed.
* Next test a Wilson upper on the sampled boxes in (1) at the MP112 phase scale. A power upper in $h$ alone is consistent with the massless control. An actual positive massless projection or positive weights at arbitrarily small masses in that same system would force a change of calibration or defeat the edge there. This construction supplies no thermal upper, comparison of all phases, canonical Lorentz action on local readings, interacting identification or mass gap.

## 7. Keeping the supplied spatial symmetries

In fact the implementation in (2) can be chosen to agree **exactly** with the given signed spatial permutation group and the real structure of the Wilson readings. Use the whole system or a subsystem closed under these operations. Write $V_g$ for the actual unitary of a signed permutation $g$ of the three spatial axes. It is induced by the raw symmetry since it preserves the time half-space and commutes with its reflection. Let $W_g$ denote pullback by $g^{-1}$ on momenta on each scalar copy of (2). Both families carry the spectral projection of a set to the projection of its $g$ image. The chamber
$$
                         p_1>p_2>p_3>0
$$
and its images (48 chambers including the original) partition momentum space up to coordinate and equality walls. All these walls have zero projection on (2) by absolute continuity, even for uncountably many copies, since the same walls are null on each one. Restrict any translation intertwiner $U$ of (2) to the chamber. On the $g$ image use $W_g U V_g^{-1}$. The sum over the chambers is unitary onto (2), still intertwines translations by covariance of projections, and intertwines every $V_g$ by the group law. Fix the vacuum separately.

Also write $K[F]=[\overline F]$ for the antiunitary of complex conjugation of readings. It commutes with the heat semigroup and the real spatial operations, so it preserves energy and reverses momentum. Compose it with spatial inversion $V_{-I}$ and transport the resulting conjugation to (2) by the preceding intertwiner, calling it $C_1$. Both $C_1$ and scalar pointwise conjugation $C_2$ commute with all joint projections and $W_g$. The unitary $A=C_2 C_1$ does too. Take a Borel unitary square root $D$ of $A$ by functional calculus. Since $C_1 A C_1=A^*$, the antiunitary $C_1$ fixes every spectral projection of $A$ and $C_1 D C_1=D^*$. Hence $D C_1 D^*=C_2$. Postcompose the intertwiner with $D$. This preserves all the preceding matches and sends $K$ to $\psi(p)\mapsto\overline{\psi(-p)}$ on each copy. The vacuum uses ordinary conjugation. These operations give the spatial improper and antiunitary time-reversal extensions of the scalar action. They still leave continuous boosts and rotations on the local observable algebra undetermined.
