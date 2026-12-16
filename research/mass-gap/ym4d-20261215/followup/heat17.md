# Axial Haar elimination and the singular commuting winding integral

OpenAI Codex heat worker, 15 December 2026. Working estimates for the pure isotropic four-dimensional Wilson SU(2) model, without a passing seed. All logarithms are natural. This addresses an upper thermal bound, but the bound obtained here is still extensive. It does not provide (J9.1) of [joint9](joint9.md).

Let the four periods be integers $n_i\ge4$, $V=\prod_i n_i$ and let probability Haar be used on every link. Put $H=\sum_p h_p$ with $h_p=1-\operatorname{Re} U_p=|1-U_p|^2/2$ and $Z(\beta)=\int e^{-\beta H}$. In particular use the Wilson convention of [tube10](tube10.md), with the constants in the action retained. We obtain an absolute constant $C$ such that for every such rectangle and every $\beta\ge2$,
$$
 e^{-CV}\beta^{-9V/2+3/2}(1+\log\beta)
 \le Z(\beta)\le
 e^{CV}\beta^{-9V/2+3/2}(1+\log\beta).                         \tag{H17.1}
$$
The logarithm comes from simultaneous near commutation of four independent quaternion winding seeds. Neither a regular-manifold Laplace approximation nor the nonsingular Gaussian approximation at every flat field is assumed.

In particular at any fixed spatial cube $n^3$, with $R$ the Perron-normalized transfer and $\Pi$ the full flat-sign neutral projector, this gives
$$
 \log\operatorname{Tr}(\Pi R^u)
 \le C' n^3+\tfrac32\log\beta+\log(1+\log\beta)
                   \quad(u\ge4).                               \tag{H17.2}
$$
The normalization uses the actual infinite-time Perron top at the same $n,\beta$. Also at every such finite rectangle the elementary face obeys
$$
 \mathbb E e^{\beta h_p/2}\le e^{C''},\qquad
 \|\sqrt\beta(1-U_p)\|_q\le C'''\sqrt q\quad(q\ge2).          \tag{H17.3}
$$
This eliminates the condition on the temporal length relative to $\log\beta$ in the partition-ratio proof of the elementary moments used in [ward10](ward10.md) and [plaquette14](plaquette14.md). No subsequent Ward-expansion length requirement is removed by this alone.

## A triangular set of Haar coordinates

For general dimension $d\ge1$ first choose an axis $t$ of length $P$, with the $(d-1)$-dimensional base torus having $N$ sites. Choose the tree recursively on that base at layer zero, and attach every site of each positive layer to its preceding site by a nonwrap link in direction $t$. Gauge this tree to identity with the root gauge fixed. The other links still have independent Haar reference measure since the tree changes depend only on the initial tree values and use left and right multiplications. At dimension one the tree leaves just the one wrap link at the origin.

By induction, use the previously selected $(d-2)(N-1)$ base plaquettes and $d-1$ base winding links as coordinates at layer zero. For every transverse link at every next layer use its mixed plaquette with the preceding layer. These $(d-1)N(P-1)$ plaquettes sequentially determine all transverse links above the base. The two nonwrap links of each such plaquette in direction $t$ are tree links. Its previous transverse link is known, so inversion or left or right multiplication changes the new independent Haar link to an independent Haar plaquette value.

The final links in direction $t$ are the $N$ wrap links. Leave the one at the origin free and use each mixed wrap plaquette over a base tree edge to determine the next wrap link along that tree. The transverse links at both faces of this plaquette have already been determined. Conditional on the previous values, each new wrap link again changes to an independent Haar plaquette coordinate. This uses a further $N-1$ distinct plaquettes.

The count at dimension $d$ is
$$
 (d-2)(N-1)+(d-1)N(P-1)+(N-1)=(d-1)(NP-1).
$$
In dimension four this is $3V-3$. These coordinates and the four free winding links are independent Haar under the reference measure. Each free winding link $G_i$ is the full holonomy around the corresponding coordinate circle through the origin in tree gauge, since all nonwrap edges on that coordinate path belong to the recursively chosen tree. Array sizes and the selected plaquettes are deterministic. The change is merely a triangular reparametrization of the product measure. It does not claim that the selected plaquettes or the winding links are independent under the weighted Wilson law.

## Four near-commuting quaternions

For four independent Haar $G_i$ write $v_i=\operatorname{Im}G_i\in\mathbb R^3$. Direct quaternion multiplication gives
$$
 |[G_i,G_j]-1|=|G_iG_j-G_jG_i|=2|v_i\times v_j|.
$$
Let $B_h$ be the event $\max_{i<j}|v_i\times v_j|\le h$. Absolute constants $a,A>0$ satisfy
$$
       a h^6(1+\log(1/h))
 \le\Pr_{\mathrm{Haar}}(B_h)
 \le A h^6(1+\log(1/h))\qquad(0<h\le1/2).                    \tag{H17.4}
$$
The imaginary vector under Haar has Lebesgue density $\pi^{-2}(1-|v|^2)^{-1/2}$ on the unit ball. This follows by projecting the upper and lower hemispheres of the unit three-sphere. Its projection onto any two orthogonal coordinates is uniform on the unit disk, by integrating the remaining coordinate.

For the upper bound choose an index realizing the maximum radius $r=\max_i|v_i|$. Sum over the four choices. When $r\le\sqrt h$, all four are in a ball of radius $\sqrt h$, of probability $O(h^6)$, with the constant enlarged for $h$ bounded away from zero. In the interval $\sqrt h<r\le1/2$ the first vector's radial measure is at most $C r^2\,dr$. The other vectors must be within the ball of radius $r$ and have perpendicular distance to the first vector's axis at most $h/r$. Each admissible volume is at most $C r(h/r)^2=C h^2/r$. The integral is therefore at most $C h^6\int_{\sqrt h}^{1/2}dr/r$. For $r>1/2$ simply project the other three onto that perpendicular plane. Each probability is at most $4h^2$ by the uniform disk law independently conditional on the first vector. This contributes at most $64h^6$ per choice of maximum index.

For the lower bound the event all four radii at most $\sqrt h/2$ has probability at least $c h^6$. Also take $|v_1|=r\in[2\sqrt h,1/4]$. Restrict each of the remaining vectors to the cylinder $v_j=a_j v_1/r+w_j$ with $|a_j|\le r/2$, $w_j\perp v_1$, $|w_j|\le h/(4r)$. Every vector stays inside the unit ball. The crosses with $v_1$ are bounded by $h/4$, and the crosses of two other vectors by $h/4+h^2/(16r^2)\le h$. The Haar densities on these cylinders have absolute positive lower bounds and the first vector's radial density is at least $c r^2$. This gives the integral $c h^6\int_{2\sqrt h}^{1/4}dr/r$ whenever the interval is nonempty. Combined with the small-ball lower bound it proves (H17.4) uniformly.

It follows in particular that for $s\ge2$,
$$
 \mathbb E_{\mathrm{Haar}}
     e^{-s\sum_{i<j}|v_i\times v_j|^2}
       \le C s^{-3}(1+\log s).
$$
Use the upper bound in (H17.4) and integrate $2s h e^{-s h^2}\Pr(B_h)$ over $h\ge0$ to bound the expectation of $e^{-s(\max_{i<j}|v_i\times v_j|)^2}$. For $h>1/2$ bound the probability by one. On the remaining part change variables by $h\sqrt s$. Integration of a polynomial times the Gaussian and its logarithm is finite at both endpoints. The lower bound of this same order follows by restricting to $B_{s^{-1/2}}$ for sufficiently large $s$. In particular the logarithm is real, including at fixed periods. It is not a smooth-manifold dimension convention.

## The upper partition bound

For each coordinate pair $i,j$ put $A_{ij}=n_i n_j$. The boundary of the coordinate rectangle of that size on the covering lattice based at the origin equals $[G_i,G_j]$ on the torus. Tile that rectangle by its elementary faces, expressing its boundary holonomy as a product of conjugated plaquettes by successively deleting boundary tiles. The chord distance to identity is invariant under conjugation and satisfies $|1-UV|\le |1-U|+|1-V|$ for unit quaternions. Thus
$$
 |[G_i,G_j]-1|^2\le A_{ij}\sum_{p\text{ in plane}} |1-U_p|^2
                      \le 2 A_{ij} H.
$$
There are six pairs, so with $A_*=\max A_{ij}$ we have $H\ge (3A_*)^{-1}\sum_{i<j}|v_i\times v_j|^2$. On the other hand $H\ge\sum_{p\text{ selected}}h_p$. Split the exponential weight in two equal parts. By the Haar parametrization and the preceding estimates,
$$
 Z(\beta)\le c_{\beta/2}^{3V-3}
       \mathbb E_{\mathrm{Haar}}
          \exp\left(-\frac{\beta}{6A_*}\sum_{i<j}|v_i\times v_j|^2\right),
$$
where $c_\alpha=\int e^{-\alpha(1-\operatorname{Re}G)}dG$. The bound $c_{\beta/2}\le C\beta^{-3/2}$ follows by the one-link integral in (T10.1) of tube10. The second expectation is at most $C A_*^3\beta^{-3}(1+\log\beta)$ by (H17.4); for $\beta<12A_*$ use its trivial bound by one and enlarge the absolute constant. Since $A_*\le V$, absorb that factor into $e^{CV}$. This proves the upper bound (H17.1). No normalization at an unequal temperature remains.

## The lower partition bound

Take the original tree gauge of [tube10](tube10.md), specifically the recursive tree used above. For $\beta\ge4$, put $h=\beta^{-1/2}\le1/2$. The four independent winding seed links are restricted to $B_h$. In a reference field put their actual values on all positive wrap links of their respective axes, and identity elsewhere. This leaves every nonwrap tree link unchanged. The only potentially nonidentity plaquettes are at the intersections of two wrap seams, where their holonomy is a commutator up to conjugation or inversion. Each differs from identity by at most $2h$. Now restrict each of the remaining $3V-3$ non-tree links to a geodesic ball of radius $h$ about its reference value. Their conditional probability before applying the Wilson weight is at least $(c h^3)^{3V-3}$. By telescoping each actual plaquette differs from identity by at most $6h$. Its action is therefore at most $18h^2$. On this event the complete Wilson weight is at least $e^{-108V}$. Integrating and using (H17.4) proves the lower bound of (H17.1), since the powers are $h^{9V-9+6}=\beta^{-9V/2+3/2}$. For $2\le\beta<4$ the assertion follows from the bounded action by another absolute change of constants.

We integrate a genuine neighborhood of singular winding configurations. Treating all four seed angles as independent in a fixed maximal torus would give a smaller lower bound. Treating all four winding seed values as unrestricted in the upper bound would lose the full factor $\beta^{-3}(1+\log\beta)$.

## Transfer, upper heat and local moments

At fixed $n,\beta$ let $\ell$ be log of the unnormalized Perron eigenvalue. The ordinary partition at time period $P$ is the trace of the actual positive transfer power. Taking $P\to\infty$ at fixed $n,\beta$ in (H17.1) gives
$$
 -\tfrac92 n^3\log\beta-Cn^3\le\ell
       \le-\tfrac92 n^3\log\beta+Cn^3.
$$
This can be combined with $P=4$ in (H17.1) before the normalization. The full normalized trace at time four then has logarithm at most $C' n^3+\frac32\log\beta+\log(1+\log\beta)$. All transfer eigenvalues divided by the top are in $[0,1]$ by the positive crossing construction. Its higher trace powers decrease, and projection by $\Pi$ only reduces the trace. This proves (H17.2). There is also a lower bound $\operatorname{Tr}(\Pi R^u)\ge e^{-Cun^3}\beta^{3/2}(1+\log\beta)/8$, via (T10.1) and the lower bound of (H17.1), or via the Perron estimate just derived. This improves the logarithmic factor in tube10 at each fixed volume. It has no useful power at logarithmically growing coupling with macroscopic $n,u$.

Dividing the two bounds at $\beta/2$ and $\beta$ gives $\log(Z(\beta/2)/Z(\beta))\le C V$ for $\beta\ge4$, and bounded action handles $2\le\beta\le4$. The convexity proof in ward10 now gives $\beta\mathbb EH\le CV$ without any length requirement. Translating a face of a fixed orientation gives $V$ such faces, so its first defect moment is controlled without invoking permutations of unequal periods. For the exponential bound use the single-face replication of [stokes11](stokes11.md) at its elementary face moments paragraph, with the actual four periods as Hölder exponents. Start with one insertion $e^{\beta h_p/2}$. For a new unreplicated direction of period $b$, every insertion is in one slice or one crossing. In the slice case write its bounded positive multiplication operator as $M$, and use $\widetilde T=T^{1/2} M T^{1/2}$ with $T$ the ordinary unnormalized transfer in that direction. In the crossing case the modified one-step transfer $\widetilde T$ reduces the specified crossing link couplings to $\beta/2$ and leaves the other crossing weights and the two spatial half weights unchanged. It is positive by the inner-product exponential expansion and Haar gauge projection as in stokes11, since all crossing couplings are positive and their possibly varying link values do not change simultaneous endpoint gauge invariance. The factors are symmetric positive trace class. Trace Hölder gives
$$
 \frac{\operatorname{Tr}(T^{b-1}\widetilde T)}{\operatorname{Tr}T^b}
 \le \left(\frac{\operatorname{Tr}\widetilde T^b}{\operatorname{Tr}T^b}\right)^{1/b}.
$$
The right power partitions with all copies of the insertion in the new direction. Replicating never changes another coordinate that has yet to be replicated, so the same positive-step or positive-slice representation is valid at every stage. After all four directions are replicated the insertion decreases the coupling only for the faces of the original orientation. Its partition is at most $Z(\beta/2)$ since $h_p\ge0$. The four successive roots multiply to $1/V$. This proves (H17.3) including odd periods, without a reflection at an antipode. The moment bound then follows by $x^{q/2}\le(q/(2e))^{q/2}e^x$ for $x\ge0$ and the chord identity.

The same argument shows that the center decoder limitation in [reading-openai](reading-openai.md) is uniform in large rectangles: the union probability of a nonpositive spatial face trace on one slice is at most $3n^3 e^{C''-\beta/2}$. In its notation the difference between total prediction variance and $R_{\rm ad}$ is at most $12n^3 e^{C''-\beta/2}$. It tends to zero when $\beta/2-3\log n\to\infty$. In this regime, even perfect conditional mixing of the center code alone cannot account for a nonvanishing variation across adjoint backgrounds.

## Comparison cost and failure control

The independent selected Haar plaquettes are a coordinate identity only before weighting. Multiplying $r$ independent copies of the Wilson law multiplies the normalized log heat by $r$ if the separate transfers are tensored at the same time. Repetition on one configuration does not multiply the rank. There is a fixed charge for the four winding labels in (H17.1), even when the number of cells diverges. The winding labels are shared within each plane comparison. Merely counting them discards their weighted probabilities of near commutation. These distinctions apply to the weighted price and common-period comparisons of [reading-openai](reading-openai.md) and [reading-alpoge](reading-alpoge.md), without importing a tensor-geometry theorem, arithmetic height or any automorphic lift.

The precise limitation is (H17.2). It bounds the log of a normalized thermal trace, rather than its small tail above the vacuum. In a massless three-dimensional spatial oscillator box the full free Bose log trace at time four is also $O(n^3)$, by summing $-\log(1-e^{-4|p|})$ on the three-dimensional momentum grid excluding zero. At $u=\eta n$ an even two-quantum excitation at the least nonzero momentum still gives thermal excess at least $e^{-4\pi\eta}$, excluding the short neutral test for sufficiently small $\eta$. This example passes the extensive upper bound and remains gapless. No independence, localization or further volume cancellation follows from the Haar elimination. The missing estimate is a bound on the normalized neutral **excess** tending to zero at some short aspect for a sequence of divergent couplings, or a different dynamical mechanism at the matched scale. Neither SU(2) mass gap nor general gauge groups are settled.

The [finite checks](heat17.py) audit the selected-plaquette count and binary rank, the Haar cylinder budget leading to the logarithm, exponent accounting and the massless control. They do not independently certify any analytic argument.
