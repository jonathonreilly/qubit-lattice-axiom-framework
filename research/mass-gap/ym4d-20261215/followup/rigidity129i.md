# QR129i. Local diagonal reflection at a finite ordinary period

21 December 2026 UTC. Working argument for ordinary pure isotropic SU(2) Wilson fields with probability Haar, cost $\beta(1-\operatorname{ReTr}U_p/2)$, $0<\beta<\infty$ fixed. This quantifies part of the [two-slab draft][two], especially the inversion after (40), the skew test at (273) and joining at (703)–(708). The argument below includes the details it needs. It does not assume reflection positivity across the diagonal of an ordinary torus. The second cut there has a tangential shift, as in (277).

Let $\mu$ be the raw law on an ordinary four-torus with **all** sides at least $n$. Lift bounded boxes locally. In coordinates $(t,u,y,z)$ write $r(t,u,y,z)=(u,t,y,z)$, with inversion on reversed edges. For all sufficiently large $M$ depending on $\beta$, if
$$
                      \log\log n\ge C_\beta M,                       \tag{1}
$$
there is a probability $\lambda$ on the infinite raw links such that

* $\lambda$ is invariant and reflection positive across $t=u$. In fact the reflected halves are conditionally independent copies given a common variable on an enlargement.
* On all links in $[-M,M]^4$ the total variation distance of $\mu$ and $\lambda$ is at most $\exp(-M^6)$.

Changing the fixed power 6 to any larger fixed power is possible by enlarging thresholds. The constants do not depend on the aspect of the original torus. Here and below $C_\beta$ may increase between uses. The proof keeps a very large scale separation to avoid any spectral assumption.

## 1. Build a periodic law of small pressure deficit

Use entropy $H$ against product probability reference, hence nonpositive. For a periodic law the specific entropy is the limit on growing boxes, normalized by the number of sites. For the laws below each finite-list entropy is bounded below by minus a constant per entry. For a stationary law the entropy rate is the infimum of box averages by subadditivity and tiling. For a periodic law group whole period cells first. The rate is unchanged on growing rectangular boxes in unimodular coordinates with all lengths tending to infinity. Indeed tile a large such box with fixed period-aligned ordinary boxes up to vanishing volume fraction, and conversely, using multiples of the periods for the tilings. Rounding the sides or moving individual read conventions in a fixed thickness collar costs a vanishing fraction. The latter two-sided bound also follows by enclosure between boxes and monotonicity of divergence. In applications below any fixed strip length is held fixed in taking the rate.

Write $f$ for the limiting log partition per site. The log integral per site on any ordinary torus differs from $f$ by at most $C_\beta$ times the sum of inverse sides. Tile common multiples and change only seam plaquettes to see this. Write $e$ for the mean log action weight per site, averaged over a period. For a periodic raw law of entropy rate $h$ put $\delta=f-e-h$. This is its limiting relative entropy per site to the ordinary periodic weights on growing boxes. There is only a bounded cost per boundary link for altering the action there. In particular $\delta\ge0$.

Take independent cubes of side $\lfloor n/2\rfloor$ filled with copies of the corresponding $\mu$ marginal, assigning the four positive links to their base. Randomize the offset uniformly. The resulting stationary law $\eta$ has $\delta\le C_\beta/n$. Its entropy rate is at least the normalized entropy on the original torus. Indeed use the chain rule in a common order on the torus and sum over all translated cubes, conditioning on fewer earlier entries in each cube. Mixing offsets can only increase entropy. Its mean score differs by $O_\beta(1/n)$ since only seam plaquettes change. On a box of radius $b\ll n$, variation from $\mu$ is $O((b+1)/n)$ by coupling offsets.

Set $a=t-u$, and use tangential coordinates $(t,y,z)$ on each plane. For each $t,u$ square take the two paths $g_\pm$ between its two middle vertices on the same $a$ plane, both oriented towards increasing $t$, via the vertex one layer higher or lower. In unit quaternion coordinates, for standard Gaussian probability $\gamma$ on $\mathbb R^4$,
$$
 w(g,\xi)=\exp(\sqrt\beta\,g\cdot\xi-\beta),\qquad
 \int w(g_+,\xi)w(g_-,\xi)\,d\gamma(\xi)
       =\exp[-\beta(1-g_+\cdot g_-)] .
$$
Adjoin independent Gaussians given the field with means $\sqrt\beta(g_++g_-)$ and identity covariance. Use these two factors instead of the plaquette in the score. The enlarged law has the same deficit, by the Gaussian conditional density formula. In computing the rate the cost of any omitted boundary Gaussians is bounded by $2\beta$ each by conditioning on all raw variables. The separating array on a plane consists of the two spectator link types and all these Gaussian marks indexed by the first middle vertex. Reflection across it fixes this array and interchanges path factors. All score terms lie in closed unit strips.

Take $b=20(M+1)$ rounded up to an integer and the entire strip $0\le a\le b$ of this enlarged law. Reflect it successively into both directions, sampling adjacent strips independently of the past conditional on the common plane. The boundary laws agree since reflection fixes the plane. The finite consecutive-strip probabilities from this construction are consistent at either end by disintegration, so define the two-sided law. It has the required conditional reflection property at zero. It has all tangential periods and period $2b$ along each ordinary axis. The mean enlarged score is unchanged, assigning half of each plane term to each incident strip and counting the two types of path factors separately.

The entropy rate cannot decrease in this joining. Here are details of the inequality. In the original enlarged law, partition a long box in $(a,t,y,z)$ into $b$-step strips in either order. The expected conditional divergence of one strip on a tangential cube of side $d$, excluding its entering plane and including its exit plane, given the **entire** entering plane is at most $bd^3$ times the original divergence rate. First condition on a fixed finite enlargement of the entering patch. The chain rule on the long box bounds divergence below by the sum of these costs on disjoint tangential translates fitting with their conditioning sets. Each strip is charged only for its new variables. Divide by volume, take the box limit, then increase the conditioning sets by monotone convergence of relative entropy on increasing fields. For the joined law start with one entering plane and condition each strip on the entire preceding half. This bounds its divergence from above. Each cost is exactly a conditional strip cost of the type just bounded, with the reflected tangential cube enclosed in one of side $d+O(b+1)$ after a common translation. The first plane costs only a bounded amount per tangential site. This proves the rate inequality. For the finite-list bounds, first condition on all other raw links. Only $O(|S|)$ entering Gaussian marks depend on a raw list $S$. They add at most $2\beta$ each in mean conditional information by comparison with $\gamma$. New marks also cost at most $2\beta$ each given all raw links. This bounds the mean conditional divergence of arbitrary selected entries in the next strip by a constant per entry, using the bounded raw link costs in $\eta$. In the joined law one may condition on the whole preceding half for this upper bound. No pointwise density bound after revealing the Gaussian marks is used.

Project to raw links to get $\lambda$. In a large box retain both Gaussian factors of complete squares and neither for incomplete ones. Boundary score errors are subextensive since the strip marginals give bounded first moments. Its normalized reference has the ordinary Wilson marginal with boundary omissions. Projection of relative entropy gives
$$
                         0\le\delta(\lambda)\le C_\beta/n .         \tag{2}
$$
The large-box limit here is unrelated to the finite input torus. Inside the positive strip the raw law still agrees with $\eta$. The next steps transfer this agreement across zero.

## 2. Two consequences of (2)

Use an ordinary site reflection $\theta$ normal to the $t$ axis at any prescribed integer plane. The estimates apply uniformly at translates. In what follows patches of radius $O(M)$ can use any fixed larger multiple of $M+1$. Put $D=C(M+1)^4$ with a sufficiently large fixed constant for the number of links and neighboring plaquettes in such patches. Write $\|\cdot\|_{\rm var}$ for total variation norm, the full mass variation.

**Local resampling.** Replace the conditional law inside such a patch by the exact Wilson rule, leaving the exterior unchanged. For any list in the patch the marginal changes by at most
$$
                       \epsilon_0=C_\beta (M+1)^2 n^{-1/2}.       \tag{3}
$$
Indeed place disjoint copies of the patch separated by more than one link on a grid of period multiples with spacing $O(M+1)$. In the reference torus the patch conditionals given the remaining links form a product. In the entropy chain bound their total cost below by the sum of individual conditional divergences, reducing their conditioning to just the plaquette neighbors **outside each patch**. These reduced costs coincide by periodicity. Use (2), then Pinsker and projection. This argument gives the marginal assertion even though the conditioning was reduced. It applies also to the reflected law. In particular, resampling a padded patch gives exactly finite gauge invariance at its interior vertices in the replacement.

**Adjacent strips.** Let $H$ be a real local gauge-invariant function on the strip between the prescribed plane and the next one. We only need a special class. Take the difference of two densities on a fixed such link list obtained by resampling padded patches as above, one for $\lambda$, the other for $\theta\lambda$. Each density is bounded by $e^{C_\beta D}$ and is gauge invariant on the list. We claim, with $p=\lceil(\log n)^{1/3}\rceil$,
$$
              |E_\lambda(H-H\circ\theta)|\le e^{-p/3}.             \tag{4}
$$

In an auxiliary ordinary large even torus insert the tilt $\exp[t_0\sum\pm(H-H\circ\theta)]$ at a grid of translates by periods as in (3). Denote the number of placements by $J$. Overlapping reads or central tangential plaquettes touching two placements can be excluded with the same order spacing. We give a bound on the log integral **relative to the untilted torus per placement**.

Read a marked two-step interval as transfer through the central plane, with the two endpoint rows denoted by $x,y$ and the central one by $z_0$. Gauge the two normal link arrays to identity by endpoint gauges, integrating the resulting independent endpoint gauge averages. This is valid for arbitrary boundary data as those averages are kept in the operator. A mark now uses $H(z_0,x)$ and $H(z_0,y)$, with the same function on both sides. Include its reads in a set $E$ of tangential edge slots per row, $|E|\le D$. The unaveraged temporal kernel there is
$$
               C_E(x,z_0)=\exp[-\beta\sum_{i\in E}(1-x_i\cdot z_{0,i})].
$$
At fixed remaining central data the central spatial weight on these slots is a multiplier $W$ in $[e^{-C_\beta D},1]$, factoring across placements. With exterior factors omitted the local integrated kernel at zero tilt is $C_E W C_E$, and its first derivative up to sign is
$$
          L W C_E-C_E W L^*,\qquad L(x,z_0)=C_E(x,z_0)H(z_0,x).
$$

There exists a real integral operator $S$ such that
$$
       |L-C_E S|\le e^{-2p},\qquad
       \|S\|\le\exp[C_\beta(D+p)\log(2+D+p)].                     \tag{5}
$$
For each conditional density, at fixed exterior integrate out the unused patch links after expanding the exponential of the sum of its plaquette exponents together with that of $C_E$. The conditional normalizer is independent of the displayed variables and its reciprocal costs at most $e^{C_\beta D}$. Taylor truncation at order $p$ yields a polynomial of total degree at most $4p$ in the displayed quaternions, with uniform error bounded by $e^{C_\beta D}(C_\beta D)^{p+1}/(p+1)!$. Substitution of identity normal links is allowed in these continuous densities. Mixing preserves the bound. For inversion, on degree-$l$ spherical harmonics on $S^3$ the one-link kernel has eigenvalue at least $e^{-\beta}\beta^l/[4\cdot6\cdots(2l+2)]$ with empty product one. Indeed integrate the exponential series against a symmetric traceless tensor of order $l$. The uniform sphere moment of order $2j$ sums pairings divided by $4\cdot6\cdots(2j+2)$ by Gaussian radial integration. Only pairings sending all tensor indices to kernel indices survive, with nonnegative coefficients and first term as stated. Products with summed degrees at most $4p$ span the polynomial restriction by removing traces. Invert on this finite space in the first argument. The inverse bound times the polynomial's Hilbert–Schmidt norm proves (5), using (1) for the tail.

Use the replacement
$$
 C_E W^{1/2}(I\pm t_0 B) W^{1/2}C_E,\qquad
 B=W^{-1/2} S W^{1/2}-(W^{-1/2} S W^{1/2})^* .
$$
By (5) and Taylor's formula it dominates the tilted integral pointwise up to a multiplicative cost $\exp[e^{C_\beta D}(t_0 e^{-2p}+t_0^2)]$ and is positive entrywise, taking $t_0=n^{-1/4}$. Indeed the unperturbed entries are at least $e^{-C_\beta D}$ and $t_0 e^{C_\beta D}$ is small. As $B^*=-B$, the middle operator has norm at most $\exp[t_0^2 e^{C_\beta(D+p)\log(2+D+p)}]$ after increasing constants.

Tensor over the marks in the same layer conditional on the other central links. The middle operators act as a direct integral, hence their norm bounds multiply. The remaining factors give the two usual one-step transfers on either side. Explicitly the central $W^{1/2}$ factors together with the exterior central weight split in halves restore the central spatial half weights, and the two endpoint gauge averages commute with the unmarked convolution and spatial weights. The marked two-step operator is therefore bounded entrywise by the indicated factors times a positive-entry replacement $T\mathcal B T$, for the full symmetric Wilson transfer $T$ and the stated middle norm bound. Entrywise comparisons can be multiplied in the cyclic integral. For auxiliary period $N$ use Schatten Hölder on that trace, charging $\|T\|_N$ to each step and operator norm to the middle factors. Since $\|T\|_N^N=\operatorname{Tr}T^N$ for even $N$, the log cost per placement is at most
$$
        e^{C_\beta D}t_0 e^{-2p}
               +t_0^2 e^{C_\beta(D+p)\log(2+D+p)} .
$$
Use the entropy inequality with the $\lambda$ marginal on the auxiliary box, excluding placements crossing its edges. The entropy cost per placement tends in upper limit to at most $C_\beta D/n$ by (2). Divide by $t_0$ and use both signs. This proves (4), since $D=O(M^4)$ and $p\log p=o(\log n)$.

For the chosen difference $H$, (3) shows that the left side of (4) differs from $\int H^2$ by at most $2\epsilon_0 e^{C_\beta D}$. Cauchy with Haar and (3) now give variation at most $e^{-p/10}$ between the actual marginal and its reflection on any such one-step strip patch.

## 3. A quantitative extension through one layer

Suppose two laws, here $\lambda,\theta\lambda$, agree to variation $\epsilon$ on a patch of a known strip at least one step wide. Extend at one end, allowing one spatial collar to be lost. Replace both on a padded box covering all the reads and all links incident to the new vertices by the exact rule as in (3). Use $x$ for the set $E$ of tangential links on the last known layer matching the desired new ones. Keep in $z_0$ the other known links, including all tangential neighbors of $x$, the matching links in the preceding known layer and incident normal links between the two known layers. Let $y$ be the new matching links transported by the new normal links into the last known frame.

The signed difference of the replacements on $(x,z_0,y)$ has density
$$
                  A(x,z_0) C_E(x,y) f(z_0,y).
$$
Indeed $A$ consists of spatial and known-side plaquette weights touching $x$. All remaining dependence on $x$ is in $C_E$. Change variables by the gauges at new vertices removing the new normal links. Equivalently change all their incident links in the padded integral. These normal links have independent Haar law in the transported coordinates, so restoring them costs no variation. The change fixes $x,z_0$. In particular $e^{-C_\beta D}\le A\le1$. The remaining signed density $f$ has sup norm at most $e^{C_\beta D}$ and admits an absolutely convergent expansion in the real components of $y$. In order $k\ge0$ its degree is at most $4k$ and the sum of the sup norms of its coefficients is bounded by
$$
                      e^{C_\beta D}(C_\beta D)^k/k! .
$$
This follows by expanding the remaining Wilson exponential inside each resampling integral. Each plaquette has bounded coefficient sum, the normalizers depend only on exterior data and integrating the other coordinates preserves these bounds.

Put $\rho=\epsilon+2\epsilon_0$. Division by $A$ gives $\|C_E f\|_{L^1(dx\,dz_0)}\le e^{C_\beta D}\rho$ with the operator acting on the $y$ argument. Hence
$$
          0\le \int \langle f,C_E f\rangle\,dz_0
                                      \le e^{C_\beta D}\rho .
$$
In the exponential expansion of $C_E$, the quadratic form in each degree $l$ is the squared Euclidean norm of the tensor moment of the concatenated vector of $y$ components, times $e^{-\beta |E|}\beta^l/l!$. Thus the integral over $z_0$ of the absolute value of **any** such monomial moment is bounded by
$$
          e^{C_\beta D}\min\{1,\sqrt{l!\,\beta^{-l}}\sqrt\rho\}.
$$
Use the order-$k$ expansion on one factor of $\int f^2$ and this moment estimate up to degree $4k$ on the other. Taking the power $1/4$ of the second entry of the minimum yields
$$
 \int f^2
 \le e^{C_\beta D}\rho^{1/8}
        \sum_{k\ge0}\frac{(C_\beta D)^k(k+1)^{k/2}}{k!}
 \le e^{C_\beta (D+1)^2}\rho^{1/8}.
$$
The last sum is bounded using $k!\ge(k/e)^k$, or Cauchy against the exponential series. Restore the omitted factors and original marginals. The new variation is at most
$$
               2\epsilon_0+e^{C_\beta (D+1)^2}
                                      (\epsilon+2\epsilon_0)^{1/16}.  \tag{6}
$$
This argument uses bounded Taylor costs for the *unknown signed density* as well as positivity of the kernel. Injectivity without a continuity bound would not suffice.

## 4. Return to the original box

Starting at an adjacent strip expand in both directions. For a target box of radius $O(M+1)$ at distance $O(M+1)$ from the reflection plane one needs at most $C_0(M+1)$ expansions. Start with additional tangential radius twice that number plus a fixed collar, dropping two units per extension and projecting unwanted links. The padded resampling region can be taken of radius $O(M+1)$ throughout. By (6) the negative log of the final variation is at least
$$
         16^{-C_0(M+1)}p/10-C_\beta (D+1)^2
$$
whenever this is positive and large. This follows by iterating the affine lower bound on negative logs, capping the input negative log at $-\log\epsilon_0$ if necessary. Under (1), with a large enough coefficient, the displayed lower is at least $M^8$.

Composition of two reflections about successive ordinary $t$ planes translates by two. All patches involved in translating the target by an even distance between $4M+2$ and $4M+5$ stay within the stated radius and displacement allowances. By the variation triangle inequality the translated marginal differs by $O((M+1)e^{-M^8})$. The translated box lies wholly in the positive strip $0\le a\le b$, so has exactly the corresponding marginal of $\eta$. Use stationarity of $\eta$ and its $O((M+1)/n)$ approximation of $\mu$. This gives (1)'s assertion. The proof required no inversion of an oblique kernel, no limit selecting a phase, and no lower bound on the physical edge.

**Check requested.** Check the order of entropies in the joining, the normalization of the two-step insertion at fixed exterior, the Haar restoration of normal links, and the interpolation exponent in (6). This is a very weak quantitative local result. In particular it gives no control for a box of side proportional to $n$.

[two]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/b9c9a5d48b56971ae96ebb6ad9eb7318756d3cb0/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md
