# RC44. Fixed local data in the whole slow space and the one-direction obstruction

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, rotationcheck44. Working argument and adverse reading in the same model family. Inputs are the true-law rectangle bounds of [RA37](angle37.md) on the [FK36](fock36.md) crossing estimate. The short proof below of the qualitative fixed-list limit in [T17.4](match17.md) works also against arbitrary unit endpoint states. It gives no rate. No relation between their support probabilities and the cutoff is imposed.

## 1. A norm statement

Use ordinary isotropic pure four-dimensional Wilson SU(2), action $\beta\sum_p(1-\operatorname{Re}U_p)$ with half trace and probability Haar. In the stationary cylinder at spatial period $n$, write $\pi$ for the one-slice law and $R$ for the physical transfer at its actual Perron normalization on $L^2(\pi)$ of gauge-invariant functions. For any fixed finite spatial cell, uniformly over all measurable gauge-invariant marks $|M|\le1$ supported in its links, including cutoff-dependent ones,
$$
 \sup_M\|R^s (M-\pi M) R^s\|\longrightarrow0,\qquad
 \sup_M\|P_a (M-\pi M)P_a\|\longrightarrow0,\qquad
 P_a=1_{[1-a,1]}(R).                                                \tag{1}
$$
The first limit uses $n,\beta,s\to\infty$, the second $n,\beta\to\infty$ and $a\downarrow0$, with no relative rates. Here $M$ also denotes multiplication. The cylinder is taken first at each cutoff. Thus the marginal in the squared density of every unit vector in this band approaches the vacuum marginal in variation on these observations. A rare component of a near-top band is not exempt. This gives no band dimension or energy exclusion. A hidden static label independent of all of these observations would pass (1).

## 2. Weighted fixed-window limit

Work on a stationary slab from $0$ to $b$ with $n\to\infty$, restoring all gauge links. Take
$$
 W=\overline{g(X_0)}h(X_b),\qquad \|g\|_{2,\pi},\|h\|_{2,\pi}\le1
$$
for gauge-invariant $g,h$. Write $\mathbb E$ for the stationary path law. Keep $W$ unnormalized, so $\mathbb E|W|\le1$. Choose the origin anywhere with distances to both time ends tending to infinity. Also allow the ordinary four-torus with every period tending to infinity and $W=1$. Put $\lambda=\sqrt\beta\to\infty$.

For every fixed coordinate rectangle in this frame of sides $m,w$,
$$
 \mathbb E\left[|W|\exp(c\lambda^2|1-U_{\partial(m,w)}|^2/(mw))\right]
       \le C                                                        \tag{2}
$$
eventually, with absolute constants. On the slab this is RA37 (2). Its proof uses contraction between the two endpoint vectors, hence works with $|g|,|h|$ distinct. For any strictly interior spatial mark there is a half transfer step available on either side. For temporal rectangles the tilted spatial path is propagated between the ends, allowing a rectangle to reach either time end. On the torus use RA37 (4)–(6) with a **single** path and the period of the width direction in place of $n$. The two missing endpoint gauge densities cost at most $C^2$ after smoothing, irrespective of spectator periods. Integrating the four Gaussian coefficients as in RA37 gives (2). Only the eventual conditions that the rectangle fit and $m\le\beta$ are needed. In particular all fixed moments of the scaled elementary chord are bounded in the positive finite measure $|W|d\mathbb P$.

Use a fixed rooted tree in $\mathbb Z^4$, with root the origin, for instance fixed coordinate order paths, and its finite windows in the actual geometry. For each fixed set, all its paths eventually fit. Write $G_x$ for transport along the path to $x$, $V_e=G_x U_eG_y^{-1}$ on a positive edge $e=xy$, and $F_p=\lambda\operatorname{Im}(G_x U_pG_x^{-1})$ for a face based at $x$. Products along fixed local loops can be reduced by square swaps and deletion of inverse pairs. By (2) and bi-invariance, $\lambda|1-V_e|$ has bounded moments for each fixed edge, with constants allowed to depend on it. With $A_e=\lambda\operatorname{Im}V_e$, ordinary lattice exterior derivative $d$ and the positive component Laplacian $\Delta$, put
$$
 P=dd^*\Delta^{-1}
$$
on two-forms on $\mathbb Z^4$, independently on each of three colors. This is the orthogonal projection on the closure of exact forms. Indeed in Fourier variables $d$ wedges with the vector of forward difference symbols, $d^*$ contracts with its conjugate, and $\Delta$ multiplies by its squared norm. The value at zero does not enter. For fixed faces, $F_p=(dA)_p+o(1)$ in every fixed moment norm against $|W|d\mathbb P$ by quaternion multiplication. Thus $dF=o(1)$ locally.

We claim for every fixed real finitely supported face test $f$ that
$$
 \mathbb E[W e^{i\langle f,F\rangle}]
       -(\mathbb E W)e^{-\langle f,Pf\rangle/2}\longrightarrow0 .   \tag{3}
$$
Take $Y=e^{it\langle f,F\rangle}$ at any fixed $t\in[0,1]$. Vary just one fixed positive edge by infinitesimal left multiplication with $\operatorname{Ad}_{G_x^{-1}}c$, $c$ a fixed unit imaginary quaternion. This is Haar divergence free. If the path to its tail uses the edge, it uses its inverse last, so the same variation is right multiplication with $\operatorname{Ad}_{G_y^{-1}}c$ independent of this edge. Otherwise the left generator is independent of it. With $u$ the one-edge test of value $c$, the derivatives of the full action $S$ and the field satisfy
$$
 D S/\lambda = \langle du,F\rangle+o(1),\qquad
 D F_p/\lambda=(du)_p+o(1)                                        \tag{4}
$$
in first norm against $|W|d\mathbb P$ for the indicated fixed faces. In the trace derivative an insertion at a forward edge is transported by the preceding rooted links. At a reversed edge include the inverse in that prefix and change sign. All these bounded-length transports approach identity in second norm. The trace derivative of $-\operatorname{Re}U_p$ pairs the transported generator positively with $\operatorname{Im}U_p$. For the field derivative the remaining rooted plaquette approaches one and differentiating its frame gives a commutator of size at most $C|\operatorname{Im}U_p|$ after division by $\lambda$. These observations prove (4) including the factor of one. Only interior links vary. Endpoint functions and the Perron boundary factors are fixed on that integration fiber.

Pass along any subsequence to further limits of
$$
 v_p=\mathbb E[WY F_p]-it\,\mathbb E[WY](Pf)_p
$$
for all fixed faces by diagonal selection. The limiting array is bounded uniformly over faces by (2) and $\|Pf\|_2\le\|f\|_2$. It is closed by $dF=o(1)$ and $dP=0$. It is coclosed by (4), Haar integration by parts $\mathbb E[WY DS]=\mathbb E[W DY]$, and $\langle du,Pf\rangle=\langle du,f\rangle$. Thus each component is bounded harmonic on $\mathbb Z^4$, hence constant. For example couple two continuous-time nearest-neighbor walks by running each coordinate independently until that coordinate agrees, then moving it together. The one-dimensional difference before meeting is a symmetric walk that hits zero almost surely by gambler's ruin. Harmonic expectations are unchanged at each time, while boundedness and eventual meeting force equality.

There is a genuine constant ambiguity in the two differential equations. To remove it, sum one oriented component over an $r$ by $r$ square for **fixed** $r$. The sum of $F$ equals the scaled imaginary boundary holonomy in the rooted frame up to vanishing first-norm error, by linearization in $V$ and ordinary telescoping. Thus in the limit this sum paired against $WY$ is at most $Cr$ in magnitude by (2). The projection term costs at most $r\|f\|_2$. The constant times $r^2$ must obey these bounds for every $r$, hence vanishes. It follows that $v_p\to0$ for every fixed $t,p$. Multiplying by $if_p$ and summing yields the characteristic function equation with residual tending to zero pointwise in $t$ and uniformly bounded by (2). Integrate it over $[0,1]$ with the Gaussian integrating factor and use dominated convergence to prove (3). All limits hold along arbitrary choices of endpoint vectors. There is no stationarity assumption on their weighted law.

## 3. Variation, compression and endpoint interpretation

Enclose the observed cell in a fixed free cube with its tree paths internal, choosing the origin accordingly. Use as coordinates the rooted non-tree links of this cube. Every invariant mark is a function of them by finite tree gauge. Write $X$ for their scaled imaginary parts. In first norm against $|W|d\mathbb P$, $X=JF+o(1)$ for a deterministic finite matrix $J$, since every tree cycle bounds a fixed signed sum of squares. This follows also by solving the linear curl equation with zero values on the tree. Thus for every fixed frequency, (3) gives convergence to zero of the Fourier transform of the pushforward by $X$ of $(W-\mathbb E W)d\mathbb P$.

For the variation upgrade use the fixed-dimensional chart step of [T17.7](match17.md). More explicitly retain the upper hemisphere of each non-tree link with smooth cutoff one at $|X_e|\le\lambda/4$ and zero above $\lambda/2$. Discarded variation is $O(\lambda^{-2})$ by fixed loop moments, including the lower hemisphere where the chord is bounded below. Conditional on all other links, the tree frames and endpoint weights are fixed and each chart has Jacobian proportional to $\lambda^{-3}(1-|X_e|^2/\lambda^2)^{-1/2}$. The cutoff and the logarithmic Jacobian derivative cost $O(1/\lambda)$ per coordinate on the contributing chart. The absolute action derivative is bounded by $C\lambda\sum_{p\ni e}|\operatorname{Im}U_p|$, integrable uniformly against $(|W|+1)d\mathbb P$ by (2). Hence the truncated complex density has bounded first derivative in $L^1$ and uniformly bounded second absolute moment. These are integrated bounds. Convolving with a Gaussian of width $\sigma$ costs $O(\sigma)$ in $L^1$. For fixed $\sigma>0$ the smoothed density tends uniformly to zero by Fourier inversion and dominated convergence. Its tails in $L^1$ are uniformly small by the moment bound. Sending $\sigma$ down proves variation convergence. On the retained chart $X$ determines every rooted link. Consequently
$$
 \sup_{g,h,M}|\mathbb E[W(M-\mathbb EM)]|\longrightarrow0          \tag{5}
$$
for the stated endpoint and fixed-cell choices, even for a spacetime cell deep inside the slab.

For a spatial cell at time $s$ on a slab of length $2s$, (5) is the first conclusion of (1) by stationarity and the Markov property. For $s\to\infty$ with $sa\to0$ the inverse of $R^s$ on the band has norm at most $(1-a)^{-s}=1+o(1)$. Compress and invert there to obtain the second conclusion. Small endpoint mass has never been divided out. On a normalized positive slab weighted by $|g(X_0)h(X_b)|$, (3) and (5) apply after division if the weight has mass bounded below. They need not give a relative estimate at vanishing mass.

## 4. Adverse reading of the rotation cost

In [RO44](rotation44.md) §§1–4 I found no failed implication given H17.3 and the fixed-list T17.4. One can instead take (2)–(3) above. This permits $n\to\infty$ with no relation to $\lambda$ and also a normalized positive slab as just described, with the moving links strictly interior, tent extended by zero across the two cut slices. Use a slab of length $b\ge2\ell$ centered around or enclosing the active interval. Require RO44 (1) and the selector hypotheses under that law. For a diverging thickness, omit strips of width $\lfloor\sqrt\ell\rfloor$ at the two ends to have uniformly diverging distance. Their expected negative contribution and omitted mass are $o(n^3\ell)$ by RO44 (5) and (2) above. For bounded thickness only the elementary chord bound (2) is needed. Spatial plaquettes charged by the movement lie strictly inside and mixed temporal plaquettes may touch a time end. The endpoint factors cancel on each changed fiber. The ordinary NT43 event of probability at least $1/3$ need not have that mass under asymmetric endpoint weights.

* With $b=\operatorname{Ad}_Y a_j$, the insertion averaged over both signs has vector part $+\tau^2 a_i\times b$. Since $-(a_i-b)\cdot(\operatorname{Im}P\times a_i)=(a_i\times b)\cdot\operatorname{Im}P$, the sign of RO44 (4) is essential. In a common local gauge the mixed curl is right potential minus left plus a gradient. The transverse cost uses the **adjacent** covariance. Its scalar multiplier is $((q+2)/\sqrt{q(q+4)}-1)/2$ away from zero, positive, with square integrable singularity in three dimensions. No eigenvector has to be independent of this pair of fields. The matrix norm in RO44 (11) is invariant under their common random color rotation.
* The Dirichlet score test uses only links fixed when the interior $x$ links of a single cube vary. In the adaptive case replacing those inputs by boundary transports costs $O_R(1/\lambda)$ in fourth norm. The normalized gradient test then costs $O_R(l_C)$ in second norm after pairing with curvature. The average squared error vanishes since the cube size is fixed first. A law conditioned on a rare interior event need not have the same score. The strip and boundary gradient prices are proportional to surface area and require no maximum over the number of cubes.
* In sphere tangent coordinates the exponential derivative after rotating back is the stated integral of adjoints. The sum of the two log determinants is bounded above by $O(\tau^2)\sum_i(l_i+l_i^2)$, using the difference of the two adjoint integrals in the traces. Conditional changes on the moving variables suffice even when the exterior selector is only measurable. A large positive loss on a common event controls variation via $1-\exp(-L)$ on that event for at least one sign. A lower bound for entropy alone would not. The average over rotation sizes uses the group law only for a fixed frozen selector, retaining auxiliary randomness.
* The PW43 rank lower bound needs $K\theta\to\infty$ to force divergence. RO44 excludes vanishing full-law variation at its indicated scales. Marginals can behave differently. In [OT44](outside44.md) §§2,5 the derivative pairs are valid on unread planes only because **all** multipliers ignore these links. The prescribed flow splits across at most $2j$ edges up to the first stopping level and is supported away from the end cuts. The forward mean action cost under the ordinary law for each sign obeys the lower bound since $\log(Z_{xt}/Z)\le0$. The reverse relative entropy has the opposite normalization correction. Both normalized entropies pay the affinity lower cost.

The [prior route](sources43.md), NT43, PW43, H17.3, T17.3–7, RA37, FK36, RO44, OT44 and VT44 informed this reading. A targeted search of main for Liouville Wilson Maxwell and open PRs for Wilson Liouville returned no match. For the elementary coupling compare Sébastien Roch, [Chapter 4, Theorem 4.1.6](https://people.math.wisc.edu/~roch/mdp/roch-mdp-chap4.pdf), which uses a lazy walk. The [finite diagnostic](rotationcheck44.py) tests the differential identities, a surviving constant defect and a rare invisible state. No physical edge, spectral rank control, growing-cell claim, independent verification or priority claim follows.
