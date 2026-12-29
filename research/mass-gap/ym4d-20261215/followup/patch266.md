# DP266. A dense Wilson patch with all other middle links pinned

29 December 2026 UTC. Working derivation using [LL247 §§2–5](local247.md) with its mean and reflection inputs, [OP265 §2](operator265.md) and the [proposed insertion](sources265.md#remaining-test-on-a-dense-patch). [Finite controls](patch266.py). No independent or formal verification.

## 1. Two different comparisons

Use ordinary isotropic four-dimensional pure Wilson SU(2), probability Haar and $\beta(1-\operatorname{Tr}U_p/2)$ per face. Integrate time links in $T$, retaining both spatial halves. Write $R=T/\|T\|$, $\Omega$ for the positive unit top vector and $E$ for the stationary path law with intermediate temporal links restored. Take stationary time first, $8\mid s$ on the spatial cube, $s\ge\beta^4$, $\beta\asymp\log m\to\infty$. All constants can depend on fixed $b>0$ and the running bounds. Put
$$
 B=\lfloor\beta^{1/29}\rfloor,\quad n=4B,\quad
 H=\mathbf1_{[e^{-b/m},1]}(R).
$$
Take any unit vector $\Psi=\Omega F$ in the band with any auxiliary Hilbert space $K$. In particular it may be a normalized survivor after any wait. Let $P_a$ be all middle-row links with at least one endpoint strictly inside the centered spatial cube of radius $a$ in maximum norm. Its vertices include the bounding shell. Use integer radii, rounding fixed ratios harmlessly. Here $a\ll l$ means $a/l\to0$, and likewise for the other radii.

Take $1\le a\ll l\ll B$. Write $A=P_a$ and let $C$ consist of the remaining row edges with both endpoints of radius at most $l$. Pin the **entire** row except $A$ and the exterior of the radius-$l$ four-cube, including its tangential wall links. Let $\mu$ be the conditional distribution of $A$. There is a single measurable nonnegative Haar unit $q_C$ on $A$, depending just on the raw collar, independent of the state and the pins elsewhere, with
$$
 \boxed{\quad E\!\left[w\,\mathsf H^2(\mu,q_C^2)\right]
       \le C_b\big[(a/l)^4+(l/B)^4+\sqrt{B/m}\big],
 \qquad w=\|F(X_{-n})\|\|F(X_n)\|.\quad}                            \tag{1}
$$
Here $\mathsf H^2=\int(\sqrt{d\mu}-\sqrt{d\nu})^2$. This is an average under a specified weight. No estimate on every exceptional pin is asserted.

For $a\ll l\ll r\ll L\ll B$ let $D$ be the **quantum** record of every row edge outside the radius-$L$ cube together with $K$. Write $\rho$ for the state of $\Psi$. There is a state $\omega_A$ independent of $\Psi,K$ such that
$$
 \|\rho_{AD}-\omega_A\otimes\rho_D\|_1
 \le C_b\left[(a/l)^2+(l/r)^2+(r/L)^2+(L/B)^2+(B/m)^{1/4}\right].       \tag{2}
$$
For example choose the three intermediate radii in geometric progression from $a$ to $B$. This includes all $a=o(B)$ with a suitable buffer. The $s$ range includes $s=2M$ at any fixed $M/m>0$ with the indicated divisibility. Neither estimate assumes the physical heat upper.

## 2. Retain the wall before changing the distribution

Use the probability tilt $d\mathbb P_f=\|F(X_{-n})\|^2d\mathbb P$. Its first-norm distance from $w\,d\mathbb P$ and from the tilt by $\|F(X_0)\|^2$ is $O_b(\sqrt{B/m})$. Indeed $E\|F(X_t)-F(X_0)\|^2\le 2b|t|/m$ by spectral calculus. The norm of $F$ is an invariant real unit with one-step Dirichlet cost at most $b/m$ by the positive path law.

Here is the local input we need. Inside a centered four-box of side comparable to $B$, with the tilt outside, condition on its exterior. On **all raw links** of a concentric four-box of radius $j\ll B$, the average squared Hellinger cost to a common centered Gaussian in a tree frame, converted back to SU(2) with independent vertex gauges, is
$$
                          O_b((j/B)^4).                              \tag{3}
$$
The outer exterior may be retained in this comparison. We detail the use of LL247 because a comparison after discarding the pins would not prove (1).

* LL247 (2)–(5) apply at this finite side. The periods in [DA33.1](divergence33.md) need only be even and at least $1024$ times a dyadic rounding of $\beta^{5/16}$. For the norm estimate take the trace period to infinity at fixed side. The side hypothesis here exceeds that requirement throughout the tilt interval. The density shift, single-cell bound and box chart in LL247 use no further lower bound on $s/m$. Thus at central faces the conditional Gaussian mean curl $h$ has $E_f[1_{\rm good}|h_p|^2]\le C_b B^{-4}$. The squared Hellinger cost of the Gaussian approximation on the good chart, plus the exceptional probabilities averaged over the exterior, is $O_b(B^{-4})$ by LL247 (4)–(5). The centered curl covariance $P$ in each color is the projection onto curls of variations zero on the outer tangential boundary.
* Use a tree on the small record, extended to one on the interior with a single boundary attachment. We only use trees of depth $O(B)$, including the trees below. Retain the non-tree coordinates given by the linear loop readings of the curl. On the small box remove the mean by a primitive in coordinate order, then cut it off to zero inside radius $3j$. Each primitive component is a sum of $O(j)$ face readings. The cutoff derivative is $O(1/j)$. Hence the expected squared norm of the correcting curl on good exteriors is $O_b(j^4/B^4)$. It realizes all the required shifts, regardless of the chosen tree. The minimum-norm Gaussian shift bound of LL247 §5 proves (3). This argument uses four-dimensional volume, also for a spacetime record.
* Use a rotation-equivariant injective continuation of the scaled positive-real chart on each non-tree coordinate. For example continue the imaginary radius $u=|z|/\sqrt\beta$ above $1/2$ by $1-\tfrac12 e^{-2(u-1/2)}$. The chart on the comparison region is unchanged. Interior gauge invariance makes the lift from the orbit to the raw record the same Haar kernel for both laws. This remains true conditioned on the outer wall since the record lies strictly inside. Projection to a subgraph contracts Hellinger distance. Alternatively take a tree of the desired connected subgraph first and retain only its chord readings.

By the Wilson specification the conditional law in (1) depends on the full pins only through the connected graph $Y$ made of $C$ and the tangential four-box wall. Indeed the other inside links are integrated and no face with an interior variable reaches a strictly exterior edge. The tilt is outside. The unconditional **joint** law of $(A,Y)$ under $\mathbb P_f$ is therefore enough to estimate the averaged conditional loss. Apply (3) with $j=l$ to this graph.

Choose the spanning tree first on $C$, extend over $Y$, then attach the interior vertices of $A$ by a forest. Such trees of depth $O(l)$ exist by straight paths to the shell and paths around the faces, or by breadth first search after contracting each connected part already spanned. Extend through the larger box similarly. Root at a collar vertex. In the Gaussian model non-tree readings of $A$, denoted by $X$, use only $A$ and the $C$ tree. The $C$ readings are a subset of the $Y$ readings. After restoring gauges, fixing the pinned tree recovers the pinned readings up to one simultaneous conjugation. The tree variables are independent Haar, since a product of vertex Haar measures splits into the root and the tree increments. The remaining conjugation preserves the joint Gaussian by color symmetry. The free forest increments are independent Haar in both comparisons. Consequently the Gaussian conditional kernel of $X$ given the collar, converted to raw $A$ using these increments and the actual collar tree, is a kernel on $C$ alone. Call its Haar density $q_C^2$. It has a density by the nondegeneracy below and the chart Jacobian. Use Haar on invalid chart inputs. The same construction conditional on $Y$ uses the same output map. This avoids a data-dependent gauge on $A$ obtained from a remote record.

## 3. The conditional Gaussian estimate

Work first in one color. All projections below act on face space. Inside $\operatorname{ran}P$ let $P_C,P_Y$ denote the orthogonal projections to zero loop readings on $C,Y$ respectively. Then $P_Y\le P_C$. Write $J$ for the linear reading map of $X$. The conditional covariances are $S_C=JP_CJ^*$ and $S_Y=JP_YJ^*$. Arbitrary non-tree values on $A$ can be extended by setting all other edge values to zero. This gives $S_Y\ge c I$ by the bounded curl norm and the least norm formula. We claim
$$
 \operatorname{tr}\left[S_Y^{-1/2}(S_C-S_Y)S_Y^{-1/2}\right]
                         \le C(a/l)^4 .                              \tag{4}
$$
Let $w_0$ be a vector in $\operatorname{ran}(P_C-P_Y)$. Take $h$ of least norm in $\operatorname{ran}P_Y$ with $Jh=Jw_0$ and put $d=w_0-h$. These depend linearly on $w_0$. We use two facts.

**Local extension.** There is a curl $v\in\operatorname{ran}P_Y$ supported inside a spacetime cube of radius $O(a)$, with $Jv=Jh$ and $\|v\|_2\le C\|h\|_2$. Here are details for $l$ larger than a fixed multiple of $a$. Choose a potential of $h$ and change it by a gradient so its spatial edges at zero vanish on the annulus $C$. This is possible since the loop readings there vanish. Use temporal gauge near the patch, preserving this row, and call the spatial potential $U(t)$. In a spatial cube of radius $6a$ one has $\|U(t)-U(0)\|_2\le C\sqrt a\|h\|_2$ for $|t|\le6a$, by telescoping time faces. Some slice $a\le t\le 2a$ has spatial curl norm at most $\|h\|_2/\sqrt a$. On a cube of side $O(a)$ a spatial one-form differs from a gradient by at most $Ca$ times its curl norm in second norm. To see this, diagonalize the cochain Laplacian on the product of three paths. On a path the vertex difference has nonzero singular values $2\sin(k\pi/(2N))$, $1\le k<N$ for $N$ vertices, by the cosine basis. In the product the mixed terms cancel by alternating signs. Each one-form component has at least one edge factor and hence Laplacian at least $c/a^2$. Subtract the projection to gradients so the divergence term vanishes. This proves the bound with free boundary and internal faces.

Thus $\|U(0)-\nabla\phi\|_2\le C\sqrt a\|h\|_2$ for a scalar $\phi$. On the shell from $a$ to $2a$ the same bound holds for $\nabla\phi$ itself. Subtract the shell mean, then taper $\phi$ to zero from $a$ to $2a$. This preserves the bound up to a constant by the shell Poincaré inequality with length $Ca$. Indeed cover the shell by six rectangular slabs of comparable sides. The path inequality applies on each, and adjacent slabs overlap on a fixed volume fraction, controlling their mean differences by their deviations. Use the resulting scalar at every time. The new potential has spatial second norm at most $C\sqrt a\|h\|_2$ on each slice and vanishes on row zero outside radius $2a$ within this cube. Multiply by an edge cutoff equal to one through radius $3a$, zero outside $5a$ and varying by at most $C/a$ on a face. Its curl $v$ has the asserted bound by the product difference formula. Its whole middle-row potential agrees with the original there up to a gradient, and the scalar change is zero at the wall. All $Y$ and $A$ loop requirements follow. Fixed small radii can equally use the direct extension by zero on non-patch edges.

**Harmonic estimate.** The tangential faces of $d$ in the middle slice vanish since all row loop readings agree. Off the slice, inside the wall, $d$ is closed and co-closed. In fact curl tests of individual edges away from the wall and off the pinned spatial row belong to $\operatorname{ran}P_Y\cap\ker J$, perpendicular to both $w_0$ and $h$. This includes the time edges incident on the slice. Extend the upper half by negative pullback across the slice. Closedness on cubes touching it follows from the zero tangential faces. The codifferential at a spatial edge on the slice vanishes because the two normal faces have equal components and opposite incidences. The other tests follow by reflection. Repeat for the lower half. The scalar harmonic estimate of LL247 §4 now gives
$$
            |d_p|\le C l^{-2}\|d\|_2 \qquad (p\text{ within }6a).
$$
The reflected field on each half uses at most twice the original squared norm.

Since $v-h\in\operatorname{ran}P_Y\cap\ker J$ and $w_0\perp h$,
$$
 \|h\|^2=-\langle d,h\rangle=-\langle d,v\rangle
       \le C\|h\|\|d_{\rm local}\|,\qquad
 \|d_{\rm local}\|\le C(a/l)^2(\|w_0\|+\|h\|).
$$
Absorb for $a/l$ small. The linear map $w_0\mapsto d$ is bounded in operator norm. Each local coordinate of that map is thus a functional of norm at most $Cl^{-2}$. Sum its squared values on an orthonormal basis of the difference space, **before** summing over $O(a^4)$ faces. The first inequality gives $\sum\|h\|^2\le C(a/l)^4$. By $\|h\|^2=\|S_Y^{-1/2}Jw_0\|^2$ this is exactly (4). There is no further factor for the number of readings. Three colors cost a factor of three.

## 4. Return to the normalized transfer

The Gaussian average relative entropy of the $X|Y$ kernel against $X|C$ is $\frac12\log(\det S_C/\det S_Y)$ by Gaussian conditioning and subtraction of the two conditional entropies. It bounds squared Hellinger distance by Jensen, and is at most half the trace in (4) per color. Conversion back to raw links contracts the latter distance. For the true tilted joint law $p$ and the Gaussian image $g$, the triangle inequality gives
$$
 \mathsf H(p,p_Y q_C^2)\le
 2\mathsf H(p,g)+\mathsf H(g,g_Y q_C^2).
$$
Indeed appending the same kernel preserves the marginal distance. Squaring the left gives precisely the average conditional cost. Use (3), (4), then replace the tilt by $w$ using $\mathsf H^2\le2$. This proves (1).

Write $Q_{a,l}$ for the fiberwise projection of the patch onto $q_C$ controlled by $C$, tensored with the identity elsewhere. Then
$$
 \|(1-Q_{a,l})\Psi\|^2\le C_b[(a/l)^4+(l/B)^4+\sqrt{B/m}].             \tag{5}
$$
To verify the normalization, first place $R^n$ on either side of the projection at cost at most $2bn/m$ in its expectation. The stationary integral uses $\|T\|^{-2n}$, both endpoint Perron factors and the two inner spatial halves. With the pins of (1) fixed, write $L_\pm(x)$ for the two positive factors obtained on integrating the free halves of the small box at patch value $x$. All remaining exterior factors are common. The conditional law is proportional to $L_+ L_-$ and the ratio inserted by $Q_{a,l}$ is
$$
 W=\frac{\langle q_C,L_+\rangle\langle q_C,L_-\rangle}{\int L_+L_-}
     \ge\left(\int q_C\sqrt\mu\right)^2\ge 1-\mathsf H^2(\mu,q_C^2).
$$
Use Cauchy on the numerator. Also $EwW\le1$ by contraction applied to the scalar unit $\Omega\|F\|$, and $Ew\ge1-2bn/m$ by comparison with the real part of the endpoint inner product. Thus $Ew|W-1|\le 2bn/m+2Ew\mathsf H^2$. The change with the actual endpoint inner product is at most this by Cauchy on $K$. This proves (5) including arbitrary phases of the vector.

To prove (2), measure $C$ and retain $D$, discarding the other links. We show the resulting classical-quantum state is close in first norm to $\gamma_C\otimes\rho_D$ for a common probability law $\gamma_C$. Project first with $Q_{r,L}$. This costs at most twice the square root of (5) with $r,L$, even for the subnormalized output, by the rank-one difference formula. Denote its controlling outer collar by $Z$. On tracing $Z$, the projected output is an integral of a product of the $C$ law of $q_Z^2$ and a positive operator on $D$ depending on $Z$. This is because $C\subset P_r$ and the projected vector factors at fixed $Z$. Its distance to the corresponding product with $\gamma_C$ is bounded by the integral of the conditional first-norm errors against the trace measure of $Z$. That integral equals the first-norm distance of the projected classical joint $CZ$ law to $\gamma_C$ times its $Z$ marginal. Return both classical laws and the $D$ marginal to the original state at the same order of cost.

In the original state the classical joint law is exactly the stationary row law tilted by $\|F(X_0)\|^2$. Move the tilt to $-n$. Conditional on the exterior of a centered four-box of radius about $r/2$, the central $C$ record is within average squared Hellinger cost $O_b((l/r)^4+(l/B)^4)$ of one $\gamma_C$. This exterior contains $Z$. Use the proof of (3) with outer radius comparable to $r$ in place of $B$. Explicitly LL247 (4) has error $O(r^{10}(\log\beta)^{3/2}/\sqrt\beta)$, at most $O(B^{-4})$. The cell upper of §2 is unchanged, the centered projection deficit at depth comparable to $r$ is $O(r^{-4})$, and the comparison of these two terms in LL247 §4 gives a mean-square bound $O_b(r^{-4}+B^{-4})$ for each central mean curl. The bad probabilities stay negligible by the same tail bound. The primitive cutoff now costs $O(l^4)$ times that bound. Thus the classical joint error is $O_b((l/r)^2+(l/B)^2+\sqrt{B/m})$ by Cauchy. This proves the claimed comparison of $C$ with the whole remote quantum record.

Finally measure $C$ and prepare $|q_C\rangle\langle q_C|$ on $A$ in this output. The resulting state differs from the true $AD$ state by at most four times the square root of (5). Indeed this channel gives exactly the $AD$ marginal for the vector projected by $Q_{a,l}$, and both reductions contract first norm. Taking $\omega_A=\int |q_C\rangle\langle q_C|\,d\gamma_C$ proves (2).

## 5. Decision and limits

This removes the pinning and remote-reference steps in the local test on the cited inputs. The pinning bound is in squared Hellinger distance, while the coherent output has a first-norm loss. They apply at shrinking physical radii. The comparison is uniform over the whole energy band, with no lower bound on initial overlap, and no claim of a contraction of this band. A charged global sector can survive outside any one such buffer in controls. The finite-group example [NF265](finite265.md) warns against combining individually successful erasures. Even at independent placements, summing a power error in $\beta$ over order $(m/B)^3$ regions would be prohibitive. Keep the complete ordinary exchange of [SP265 (6)](spin265.md) on [UV235](outside235.md) as the discriminating test. A strict limiting purity above $41/50$ for $s=2M$ at some fixed positive $M/m$ would give the all-wait loss on the entire centered space by [OR263](orbit263.md). No such bound, matched nontrivial total construction, simple unselected vacuum, physical gap or general-group result is obtained here.
