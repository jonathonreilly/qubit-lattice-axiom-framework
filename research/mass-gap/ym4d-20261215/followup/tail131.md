# YT131. Conditional tails at a Wilson plane and a quadratic pitch sum

21 December 2026 UTC. Working argument. Use pure four-dimensional isotropic SU(2) Wilson theory, probability Haar and action $\sum_f\beta(1-\operatorname{ReTr}U_f/2)$. All heat estimates use the ordinary gauge projection, spatial half weights, temporal integrals and actual Perron divisor. No empirical input or independent verification.

## 1. The half-space assertion

Fix $0<\beta<\infty$ and a stationary translation-ergodic infinite-volume Gibbs probability $\mu$ as in [PH70 §1](phase70.md). Use its periodic rigidity input and ordinary reflection symmetry from [CU52](continuum52.md). Conditional reflection at ordinary planes can be recovered below. Use [TL124 (1)](lifts124.md) with the full heat as upper bound, and the conclusion $a(j)\to0$ of [UC129i](uniform129i.md), where $a(j)$ is the ordinary normalized log heat per spatial site after spatial volume. No rate is needed in this section.

Choose any axis as normal, denote its raw tangential link array at level zero by $X$, and let $\mathcal C_P$ consist of the links in the closed positive half-space outside the radius-$P$ box around the origin. We require both endpoints outside, which can equivalently be relaxed by one layer. With completions modulo null sets,
$$
          \mathcal Y=\bigcap_P(\sigma(X)\vee\sigma(\mathcal C_P))
                        =\sigma(X).                              \tag{1}
$$
This is a conditional assertion. Triviality of the unconditioned tail in [ET54](tail54.md) alone would not justify passing the intersection through the join.

### The entropy of one strip

Let $k$ be a fixed positive integer. Take the closed strip $[0,k]$ in the chosen direction. Take a tangential cube of side $r$ in the other three coordinates. Write $B$ for its entering plane links and $A$ for all its strip links excluding $B$, with endpoints in the indicated rectangle. We claim
$$
                         I_\mu(A;\mathcal Y\mid B)=o(r^3).         \tag{2}
$$
Enclose the strip in the same base extended to height $K>k+2$. Keep the entering links $B$, the top plane links $D$ at height $K$, and a wall $J$ of $O(Kr^2)$ other links. One choice for the wall is all remaining links within two lattice steps of the lateral sides, inside the rectangle. This may include some of $A$, so first remove these links from $A$ at cost $O_\beta(Kr^2)$ in (2). More explicitly, take $P$ so large that the box contains the whole rectangle. Any set of $l$ links has conditional log density relative to product Haar bounded in modulus by $C\beta l$ given arbitrary information on the other links, by the finite Gibbs rule and mixing. Its conditional information with disjoint data given disjoint data is at most $2C\beta l$. Apply this to removed links by the information chain rule, placing them last.

Call the remaining list $A'$. Conditional on $B,D,J$, the Gibbs rule separates $A'$ from the rest of the entering plane and from $\mathcal C_P$. Indeed all unfixed links in the cylinder interior interact only there or with these boundary links. Thus by first revealing $D$, then $J$,
$$
 I(A';\mathcal Y\mid B)\le I((A',B);D)+C_\beta K r^2.
$$
The last mutual information uses separated raw lists. It is unchanged on replacing each by its gauge orbit, since the vertex sets are disjoint and conditional on both orbits their orientations have independent invariant laws. Apply TL124 by finite partitions of these orbit spaces with even auxiliary side comparable to $r$ and large enough to contain the base in its inner cell. At fixed $K,k$, after division by $r^3$ the limsup is at most $C a(2(K-k))$. The pressure term vanishes by the spatial limit. Send $K$ to infinity last. This proves (2).

### Reflecting an enriched entering plane

We detail the variation of the strip joining in [PH70 §1](phase70.md) and its cited two-slab argument (703)–(708). Give the entering plane of a width-$k$ strip the variable $Y$ generating $\mathcal Y$, including $X$. Use a countable generator modulo null sets, possible by separability, adjoining its countably many tangential translates. The exit has just its ordinary whole plane $X_k$. Keep the true joint distribution of the strip, $Y$ and $X_k$. Form a two-sided chain of strips alternating forward and reversed orientation, with common $Y$ at each pair of entering ends and common $X_k$ at each pair of exiting ends. Use independent arms conditional on each common state. This exists by disintegrating the one-strip law in either direction and using consistent products on finite chains. At an exit one draws the whole next reversed strip **and** its remote variable jointly given the exit plane. There is no constraint that an auxiliary $Y$ be computed from the resulting chain. Retain only the raw links for the joined law $\nu$. All plaquettes have the original expected action, since each fits in a strip and $\mu$ is reflection invariant. The law is tangentially stationary and periodic with period $2k$ in the normal.

Here is why it is Gibbs. On a box of base side $r$ and $N$ consecutive strips, use relative entropy against product Haar. Add the initial plane, then each strip excluding its entering plane in chain order. The cost of adding a strip given the finite preceding record is at most its mean conditional cost given the generating whole seam state, by convexity. This is its original cost given the finite entering plane plus (2) on the $Y$ side. On the ordinary side use the same bound after reversal, since an entering whole plane is included in its enriched state. Under $\mu$ conditioning on the whole finite preceding record costs **at least** conditioning on its finite entering plane. Hence
$$
 D(\nu_{\rm box}\Vert{\rm Haar})\le
 D(\mu_{\rm box}\Vert{\rm Haar})+N o(r^3).
$$
The error per strip is independent of $N$. As the expected actions agree, replace Haar on both sides by the same free box Gibbs law. The right-hand relative entropy for $\mu$ costs only $O_\beta(r^3+Nkr^2)$ by the crossing action. Let $N,r\to\infty$ with $k$ fixed. To see that zero specific cost forces the local Gibbs rule here, pack disjoint, noninteracting translates of a finite test block with a fixed finite exterior observation window, preserving the period. Condition on the complement of the blocks. The reference conditional is a product of the individual specifications. The relative entropy is bounded below by the sum of the conditional divergences for the blocks, each reduced by convexity to its specified window containing all neighbors. Positive packing density forces each such divergence to be zero. Increase the window to all exterior data.

By the periodic rigidity in PH70 §1, $\nu$ is stationary. Each pattern fitting inside one strip therefore has its original distribution wherever translated. For a real bounded positive-half cylinder $F$ of width from the seam less than $k/2$, translate the pair $F,\theta F$ across a $Y$ seam into a single strip (take $k$ larger if needed). With $\theta$ reflection at zero,
$$
 E_\mu[E_\mu(F\mid\mathcal Y)^2]
      =E_\nu[F\,\theta F]=E_\mu[F\,\theta F]
      =E_\mu[E_\mu(F\mid X)^2].
$$
For the last equality repeat the same joining with the ordinary $X$ replacing $Y$ at entering ends. Inequality (2) still holds by inclusion, and the identical entropy proof gives the same expectation of the reflected pair. In fact use two different bounded half-space tests in this ordinary joining to obtain $E_\mu[F\theta G]=E_\mu[E_\mu(F\mid X)E_\mu(G\mid X)]$. Multiplication by bounded finite plane tests and approximation give conditional independence of the two halves. This recovers the ordinary input of PH70 without assuming it separately. Since $\sigma(X)\subset\mathcal Y$, the projections coincide. Increase $k$ for every finite cylinder and use density in the positive half. This gives (1), with no quantitative conditional mixing rate.

## 2. From three powers of pitch to two

In [CR131 (1)](critic131.md) one may now **omit $U_\beta$**, on the above inputs. In particular a sufficient condition at $d/m\to\infty$ for edge at least $E>0$ on the [WH129 §3](whole129.md) buffered completion is, for every fixed $K>0$,
$$
 e^{K W_m}m\left[\sum_{p=d,2d,4d,\ldots}p^2a_{\beta_m}(2p)
                 + e^{2d E/m} d^2 a_{\beta_m}(2d)\right]\to0.      \tag{3}
$$
Here $m$ is inverse spacing, $W_m$ is [PI129 (2)](pins129.md), and use the same selected phases and fixed-window refinement hypotheses as CR131. The series can converge even with a massless $a(n)\asymp n^{-3}$. Such a lower bound with a uniform positive coefficient fails the early exponential since $(m/d)e^{2dE/m}\to\infty$.

Indeed use the binary event labels in [CR130 (2)](critic130.md) with one fixed spatial pitch $4v$, the other two at $4d$, for $d,v$ larger than the even enclosing width $w\ge2$. Order by the first spatial coordinate first. Double only the two transverse pitches up to a fixed terminal $4P$ by the three insertions of [OC128 (4)](octaves128.md). Use the floor counts of CR130. First take the auxiliary side to infinity at this cutoff with the finite ladder fixed. The entropy difference per site between terminal and dense arrays has limsup at most $C v\sum_{p<P} p^2 a(2p)$ over these dyadic pitches, since each insertion has at least $c s^3/(v p^2)$ old sites at side $s$.

For a mark in the terminal order all previous labels are either on the far side of a plane at least $v$ before it along the first axis, or in the remote transverse exterior on its own layer. Enlarge the information by the entire separating plane and its negative half-space, and on the positive side by the remote exterior at radius $P$ relative to the plane (for $P$ sufficiently large at fixed $v,w$). Given the plane the two halves are independent by PH70. Thus the negative half adds nothing to predicting the mark from the plane and the positive exterior. By (1) and reverse martingales, as $P\to\infty$ the terminal conditional entropy per entry is bounded below in the limit by that given the plane. For a binary label of mass $b$ the deficit from unconditional entropy is at most
$$
 \frac{\operatorname{Var}(E_\mu(1_A\mid X))}{b(1-b)}
                         \le C(w/v)^2
$$
by the binary chi-square upper, conditional reflection and [MA63 (2)](match63.md) along that axis. For the normalized predictor one must avoid dividing this last bound by $b$ again. Instead, for each dense prefix predictor $q_i$ and the predictor $l_i$ from its transverse residue class, the mean squared difference is bounded by half their mean conditional divergence. Summing those divergences gives exactly the class-minus-dense entropy difference. For exact class sizes take transverse counts divisible by $P/d$ by discarding fewer than $P/d$ sites from each count before the spatial limit. Intermediate counts likewise tend to the same density and satisfy the insertion lower bound. By the preceding projection argument $\limsup E(l_i-b)^2/b\le C(w/v)^2$ uniformly in sites after the two limits. The case $b=1$ is trivial.

Use the triangle inequality for $q_i-b$ and the early reflected-array test of CR130 with count at least $c s^3/(v d^2)$. This proves precisely CR131 (1) with $U_\beta$ deleted. Apply its §2 with $v=m^2$. The early heat bound, sufficient tail decay, nontrivial matched continuum and uniqueness on that target remain open. The estimate only gives the spectral conclusion under its named inputs. Finite checks of the strip construction and the need to control a conditional tail are in [tail131.py](tail131.py).

## 3. What motion forces on the same sequence

Suppose the centered moving mark of [MP112](match112.md) has bounded height $B$, reflected norm at most $M$, support width $O(m)$ and return at time four minus return at time eight at least $\Delta>0$ on the chosen cutoffs. If using a limiting difference, take $\Delta$ strictly smaller and restrict to the corresponding cutoffs. For each $E>E_+$ of [DB130 §2](doubling130.md), there is $c_E>0$ such that at **every** integer $d\ge C_0 m$ on those cutoffs,
$$
 m\left[\sum_{p=d,2d,4d,\ldots}p^2 a(2p)
                + e^{2dE/m}d^2a(2d)\right]\ge c_E.                \tag{4}
$$
Here $C_0$ covers the fixed support. Indeed $f(h)=e^{-4h}-e^{-8h}$ has $\sup_{h>E}f(h)<\Delta/M^2$, so the squared norm through $E$ is at least $4(\Delta-M^2\sup_{h>E} f(h))>0$. The §2 argument on the moving mark uses independent binary labels with conditional mean the mark divided by $B$ as in [CR62 §1](critic62.md). The terminal conditional mean of the label is the plane forecast of the mark divided by $B$ in the limiting bound, since the coins are private. Multiply forecasts by $B$ before pairing with the real reflected array. Exactly as in CR62, average the predictors over earlier coins, use conditional Jensen for their norms, and the information chain against the opposite real readings. This gives a band norm upper
$$
 C_B\left[w/v+\left(v\sum_p p^2 a(2p)\right)^{1/2}
                  +\left(v e^{2dE/m}d^2 a(2d)\right)^{1/4}\right].
$$
Take $v$ a sufficiently large fixed multiple of $m$ to absorb the first term. This proves (4). In particular when the first term in brackets in (4) is below $c_E/(2m)$, [RMJ131 (1)](remote131.md) must allow
$$
 T(2d)\ \ge\ \frac{c'_E}{\beta_m m^2 d^2}\,e^{-4dE/m}.
$$
Indeed $a(2d)\ge c_Ee^{-2dE/m}/(2md^2)$, and at least one term of RMJ131 (1) must cover half of this lower bound. This rules out excessively fast suppression of the response statistic on a moving calibration. It gives no upper on it.
