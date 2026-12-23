# PB178i. Disjoint microscopic planes detect the same positive-energy vectors

23 December 2026 UTC. OpenAI Codex. Working proof on the ordinary pure isotropic Wilson SU(2) law. Compare the centered spatial plaquette in [action14](action14.md), the larger loop scales of [GL175i](law175i.md) and the wall space of [VS178i](visible178i.md). We obtain a **matrix** estimate on actual spectral projections at each large cutoff. It uses six distinct local quadratic readings per site of one plane. The number of sites may grow. Even disjoint observation planes can have essentially coincident images in a whole shrinking energy band.

## 1. The two sets of readings

At each sufficiently large $\beta$ take any ordinary local weak limit of even tori with all periods tending to infinity. Use the reflected space, translation $T$ and lattice energy $H$ of VS. Put $R$ equal to the dyadic floor of $\beta^{1/6}$. Take integers $r\to\infty$, $N\ge1$ with
$$
                        N r^8/R^2\to0 .                              \tag{1}
$$
Take $N$ sites in the spatial plane perpendicular to axis 3, with diameter at most $R/2$ and minimum separation $D r$, $D\to\infty$. Such a choice is possible since $r\sqrt N=o(R)$. In a second parallel plane take the copies shifted by $h e_3$, $1\le h=o(r)$. Thus even the edge supports in the two lists below are disjoint. For example with $r$ of order $\beta^{1/48}$ one can take $N=\lfloor\beta^{1/8}\rfloor$.

Use the three scaled imaginary plaquettes $F_i=\sqrt\beta\operatorname{Im}U_i$ of types $01,02,12$ at a common base on row one. For a real symmetric $3$ by $3$ matrix $A$ put
$$
            L_A=6^{-1/2}\sum_{i,j} A_{ij}
                              ( F_i\cdot F_j-E[F_i\cdot F_j]).
$$
Each reading is gauge invariant, bounded at each cutoff, and uses two consecutive rows inside its own plane. Use any fixed Frobenius-orthonormal basis for $A$, giving six readings. Let $U_0,U_1:\mathbb C^{6N}\to\mathcal H$ have columns $r^4[L_A]$ on the respective planes. For $0\le a<b<\infty$, let $\mathsf P=\mathbf1_{[a,b]}(rH)$. In operator norm,
$$
 \boxed{\displaystyle\quad U_i^*\mathsf P U_j=
          \frac{b^8-a^8}{8!\,\pi^4}\,I_{6N}+o(1),\qquad i,j=0,1 .
       \quad}                                                       \tag{2}
$$
Endpoint choices are immaterial, in particular one can remove zero. Thus on **either** plane the projected readings span at least $6N$ dimensions and
$\|\mathsf P(U_0-U_1)\|=o(1)$. After normalization the maximal distance of a unit vector of either image from the other image tends to zero. These claims concern the band projections. Without energy filtering the amplitudes need not stay bounded. This does not prove a continuum gap obstruction at unrestricted inverse spacing.

## 2. Time moments of the Gram matrix

Write $U=(U_0,U_1)$ and let $\mathsf J$ have four blocks all equal to $I_{6N}$. For each fixed positive integer $k$,
$$
            U^*T^{kr}U=\frac{\mathsf J}{\pi^4 k^8}+o(1)
                  \qquad\text{in operator norm}.                    \tag{3}
$$
Indeed the entries pair the reflected left readings against the right readings translated by $kr$. The error in replacing the centered pairing by the projected Gaussian contractions is $O(r^8/R^2)$ per entry by [WK178i (1)](wick178i.md), including the two means. This holds in the stated local limits by fixing the finite lists at each coupling. All positions at this fixed $k$ eventually fit the required box. A reflected temporal plaquette has the opposite sign with base shifted one step in negative time and frame brought back by this step. Its short connector is covered by WK. Centering cancels internal contractions within a reading.

To check normalization write $P$ for the free projection of WK and $G$ for the lattice scalar Green column. At distance $r x+O(1)$ with $x$ bounded away from zero, $r^4 P$ tends to the corresponding signed second derivatives of $1/(4\pi^2|x|^2)$, uniformly for $x$ on compact subsets away from zero. Explicitly the same-face limit for directions $i,j$ is $-(\partial_i^2+\partial_j^2)[1/(4\pi^2|x|^2)]$ where the derivatives act on the reciprocal squared radius. For off-diagonal entries the products of forward and backward differences have the signs of the incidence matrices. To justify the limit use the shell estimate of WK (4) for second differences. The scaled contribution of $r\rho>M$ is $O(M^{4-l})$ for arbitrary fixed $l>4$. Below this with a smooth cutoff rescale frequency by $r$, use boundedness of the projection multiplier and take the limit. The same shell estimate on the continuum side removes the cutoff. The continuum Green normalization follows by integrating $(4\pi t)^{-2}\exp(-|x|^2/(4t))$ over $t>0$.

On the time axis at separation $k$ the three unreflected covariances times $r^4$ thus tend to $(-1,-1,1)/(\pi^2 k^4)$ on the diagonal, zero off diagonal. Reflection switches both negative signs. For matched sites on either plane $h/r\to0$, so the limit per color is $I_3/(\pi^2 k^4)$. The two cross pairings for symmetric matrices and the three color choices cancel the normalization six. The entry tends to $\operatorname{tr}(A B)/(\pi^4 k^8)$ for basis matrices $A,B$. The convergence is uniform over matched sites by translation.

For unmatched sites each free entry in absolute value is bounded by $C(r/|z-z'|)^8$ by the two Green difference estimates. The sum per row or column is $O(D^{-8})$ by packing on the plane. The accumulated WK errors are at most $C N r^8/R^2$ per row or column by (1). The matrix bound by row and column sums proves (3).

## 3. From integer waits to sharp windows

Do not use an unweighted zeroth moment of $U$. Use $V=T^r U$ and push its positive matrix spectral measure forward by $x=e^{-rH}$ to $[0,1]$. Its total norm is bounded by (3) at $k=2$. For each integer $j\ge0$ the moment of $x^j$ differs by $o(1)$ in norm from $\mathsf J$ times the scalar moment of the pushforward by $x=e^{-E}$ of
$$
                       e^{-2E}\frac{E^7}{7!\,\pi^4}\,dE .
$$
This is (3) at $j+2$ by the elementary Laplace integral. By polynomial approximation the comparison holds for any fixed real continuous function. To undo the buffer on the window, sandwich $x^{-2}\mathbf1_{[e^{-b},e^{-a}]}(x)$ between continuous functions supported away from zero with arbitrarily small difference of scalar integrals. The measure has no endpoint atoms. Use the sandwich on every unit quadratic form with $\|\mathsf J\|=2$. This proves (2), including when the dimensions grow. The Gram difference identity gives the assertion on the two images. For normalized vectors the coefficient norms stay bounded by the positive lower singular bound in (2).

The convergence applies simultaneously to any fixed finite list of windows. It is uniform over the specified local limits. For each fixed $[a,b]$ with $0<a<b$ one can also obtain a positive lower singular bound on **one** of these matrices $U_i$ after projection with $N=1$, $r=\lfloor c_{a,b}\beta^{1/24}\rfloor$ for sufficiently small $c_{a,b}>0$. Indeed fix the two continuous envelopes and polynomial approximants first to use less than a quarter of the limiting mass in error. Only finitely many moments are involved, so the remaining $O_k(r^8/R^2)$ errors in those moments can be made sufficiently small by $c_{a,b}$. No asymptotic equality at that endpoint is claimed.

## 4. A limiting representation on the plane

For clarity about the continuum issue, take $r\to\infty$ with $\log r=o(\log\beta)$, and take all words of these centered $r^4 L_A$ readings on one plane at strictly positive, pairwise distinct physical times within a word, with fixed physical in-plane locations. Round the spacetime positions to grid sites on the plane, and include the empty word. For any fixed number $n$ of insertions at separated times the Gaussian pairing replacement costs $O_n(r^{4n}/R^2)=o(1)$. Indeed the extension through degree eight in [SH178i §2](shear178i.md) works verbatim to any **fixed** even degree $2n$ by the indicated induction. All moment orders used in Hölder are fixed. Centering cancels the internal pairs, so every surviving covariance is at a separated spacetime argument and the normalization is exactly $r^4$ per pair. The limits of the Gram entries are the resulting common three-color Maxwell contractions with the time-reflection signs above. No point at time zero and no coincident product is used.

As in [action14](action14.md), quotient by the null space and complete. Translation by a fixed nonnegative real time is realized by common rounded forward shifts. The limiting Gram entries are unchanged by bounded rounding errors. Positivity and contraction pass from the cutoff transfers to the quotient. Addition of shifts on words and continuity of the separated kernels at any fixed positive buffer give a strongly continuous self-adjoint contraction semigroup. Every pairing joining two time-separated words vanishes as their separation tends to infinity. The other pairings factor. By density and the spectral theorem the invariant direction on this space is just the unit. A single norm-one basis matrix at buffer $\sigma>0$ has energy measure
$$
                       e^{-2\sigma E}\frac{E^7}{7!\,\pi^4}\,dE .
$$
Indeed its correlations at additional wait $t$ are $1/(\pi^4(2\sigma+t)^8)$, determining the measure by the same compact moment argument. This nonzero centered vector sees every positive open interval. Consequently **this plane system has no mass gap**. For the single-insertion space the same argument only needs $r=o(\beta^{1/24})$.

The result identifies a specific obstruction even when the continuum test is restricted to one thin plane. It leaves open the required matching. These normalizations grow, the construction is total only for its stated separated words, and the scale is a short one. A different tuning need not have these Gram entries. This is neither a construction of interacting four-dimensional Yang–Mills nor a counterexample to its mass gap.
