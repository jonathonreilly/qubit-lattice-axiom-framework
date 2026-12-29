# AR258. Absolute exterior influences already fail on typical Wilson fields

29 December 2026 UTC. A limitation of [NS258](star258.md) at large $\beta$, including growing blocks, arbitrary deterministic weights and the true average over exteriors. [Finite controls](adverse258.py). Working argument with same-model criticism. No independent review.

## 1. Which continuation fails

Use the ordinary four-dimensional pure isotropic SU(2) law of NS258 on an even periodic rectangle, all lengths at least 48. Declare the same outgoing links as in NS258 §3 prescribed. They take their actual values. For an update set $B$ of free links and its entire exterior $u$, including prescribed links, let $\mu_B^u$ be the Wilson conditional and $m_i(u)=E_{\mu_B^u}U_i$ an ambient quaternion for $i\in B$. Use the sum chord cost inside $B$ with fixed weights $w_{Bi}\ge0$. At each exterior free link $j$ define
$$
 a_{Bj}(u)=\sup_{|v|=1}\limsup_{t\downarrow0}
 \frac{W_1(\mu_B^u,\mu_B^{u(j,tv)})}{t},                               \tag{1}
$$
where $u(j,tv)$ moves just $U_j$ on a unit-speed great circle with initial velocity $v$. The cost vanishes for non-neighbors. Smooth densities on compact sets give finite measurable costs by Lipschitz duality and differentiation in variation. Set $a_{Bj}=0$ for $j\in B$. For any finite family absorb update frequencies into $w$. Write $z_j=\sum_{B\ni j}w_{Bj}$, $\sum z_j>0$. The absolute comparison requires
$$
                  \sum_B E a_{Bj}\le \alpha z_j\quad\text{for every free }j .       \tag{2}
$$
Use the unselected ordinary law. Taking worst exteriors is stronger. This test changes one exterior coordinate at a time before summation. It does not cover simultaneous transport with cancellations or a metric already quotiented by gauge.

Let $r\ge1$ be an integer with $6r+16$ at most the minimum period. Suppose every $B$ has cardinality at most $r$ or midpoint sup diameter strictly less than $r-1$ in the periodic metric. On the single-rectangle upper of [PR176i (1)](perimeter176i.md), for an absolute constant $C$ and every $\beta\ge2$,
$$
 \boxed{\displaystyle
 \alpha\ge 2\left[1-Cr/\beta\right] .}                         \tag{3}
$$
Thus a comparison of this form cannot contract for $r=o(\beta)$ as $\beta\to\infty$, including logarithmic running with spacing $1/m$ and periods of order at least $m$. This applies even to the smaller costs obtained by measuring just weighted derivatives of conditional means.

## 2. One shared gauge variation

Each free $i=(v,\mu)$ goes between two distinct prescribed lines $A,D$ of respective directions $a,d$. Neither direction is $\mu$ by straightness. They differ, since parallel prescribed links on one face are impossible. The **only** link joining these two lines is $i$. Indeed their fixed $\mu$ coordinates differ, forcing a joining edge in that direction, and the $a,d$ coordinates are then fixed by the other line.

Use the vertex action $U_e\mapsto g_{\rm start}U_e g_{\rm end}^{-1}$. Rotate the two lines with unit Lie algebra generators at the two ends of $i$, transporting those generators along the prescribed links by conjugation to preserve each such link in a face meeting $B$. This imposes no periodic compatibility. In the small-diameter case the affected faces lie in a proper patch of each line. In the cardinality case at most $6r$ faces occur. Transport on each resulting open segment, taking zero on segments away from the respective endpoints of $i$. All other vertices remain fixed. Prescribed values changing outside those faces do not enter the conditional law.

Take a uniform imaginary unit quaternion $X$ at the start of $i$ and at its end take $-m_i^{-1}X m_i$ if $m_i\ne0$. Fix the generators before differentiating. Gauge covariance of the entire conditional integral, including its denominator, gives derivative $2Xm_i$ of the mean. Each other free exterior link has at most one affected end, so its speed is at most one and each nonzero velocity has the uniform tangent distribution. The chain rule, triangle inequality and this common randomization give
$$
 2|m_i(u)|\le
 \sum_{j\notin B\ {\rm free}}\int |D_j m_i(u)[v]|\,d\sigma_j(v),                \tag{4}
$$
also at $m_i=0$. Here $\sigma_j$ is normalized tangent sphere measure. Any coupling costs at least the weighted sum of distances of the means. Apply this for a **single** exterior change, then average over its unit tangent before summing in $j$. Thus
$$
             \sum_j a_{Bj}(u)\ge2\sum_{i\in B}w_{Bi}|m_i(u)|.                   \tag{5}
$$
Taking a separate maximizing exterior direction per output would not prove this. The common tangent law makes the bound valid for a joint conditional coupling.

## 3. A detour measurable in the exterior

Use positive coordinate runs and a minus sign for a reverse traversal. Join the ends of $i$ by
$$
                   k a,\quad k d,\quad \mu,\quad -k a,\quad -k d
                 \qquad (1\le k\le r).
$$
The first and last runs use prescribed links. The middle three stay at midpoint sup distance at least $k$ from $i$. As $k$ varies their edge sets are disjoint. The $d$ runs have distinct $a$ coordinates, the $a$ runs have distinct $d$ coordinates and the $\mu$ steps have both offsets $k$. There is no wrap ambiguity. Use $k=r$ in the diameter case. In the cardinality case at most $r-1$ other links of $B$ can obstruct these $r$ alternatives. Choose the first clear one by geometry alone. Its product $P_i$ is a unit quaternion determined by the exterior.

Move the $\mu$ run to the front in two interchanges, then cancel the commutator of the two length-$k$ runs. By the unit norm of every factor the error $|U_i-P_i|$ is at most the sum of the chords of three rectangles, of sizes $k\times1,k\times1,k\times k$. All meet the single-rectangle extent condition of PR176i. Its second moment upper gives $E|U_i-P_i|^2\le Cr/\beta$ after Cauchy, with no independence of these overlapping rectangles. In particular
$$
 E|m_i|\ge E\operatorname{Re}(\overline{P_i}m_i)
          =1-\tfrac12 E|U_i-P_i|^2\ge1-Cr/\beta .                     \tag{6}
$$
Apply (5), sum (2) in $j$ and divide by $\sum z_j$ to prove (3). The right side of (5) divided by $\sum_{i\in B}w_{Bi}>0$ is also at least $2(1-\eta)$ except with probability at most $Cr/(\beta\eta)$ for a fixed block by Markov. This is not a union bound over all blocks.

**Weaker inputs.** With just [H17.3](heat17.md), fill with $k^2+2k$ plaquettes and use Cauchy to replace $Cr$ by $C(r^2+2r)^2$. Even without the full winding estimate, [RC55 §3](rare55.md) gives $E(1-\operatorname{Re}U_p)\le2(62+6\log\beta/V)/\beta$ by the pressure secant and translation in volume $V$. Thus $o(\beta^{1/4})$ blocks already fail at logarithmic running on physical rectangles without the perimeter input. For a nine-link star one face touching only $i$ inside the star suffices for (6).

## 4. Flat-field check and controls

Here is a stricter check for stars at identity, separate from the typical-field proof. Let $D$ be the signed face-edge incidence matrix restricted to faces touching $B$, with columns $D_B$ for the nine spins and $D_E$ for free exterior neighbors. In exponential coordinates the unit-coupling Hessian is the scalar incidence Gram tensored with the identity of the three tangent directions. At identity exterior the unique minimum is identity since every spin has a face meeting no other spin of $B$. In particular $H=D_B^\top D_B\ge2I$ there. For a unit exterior velocity in column $j$ the conditional mean derivatives at identity tend as $\beta\to\infty$ to that same velocity times column $j$ of
$$
                             -H^{-1}D_B^\top D_E .                     \tag{7}
$$
Indeed differentiation at fixed exterior gives minus $\beta$ times the covariance of the spin with the exterior derivative of the unit-coupling action. Scale the nine exponential coordinates by $\sqrt\beta$ about identity. The unique minimum gives exponentially small tails outside any fixed small chart, and a quadratic lower bound gives Gaussian domination inside. The scaled centered observables, subtracting their values at identity before taking covariance, have at most linear growth there by smoothness. Their limiting linear terms are the coordinate projection and the mixed Hessian column. Gaussian covariance gives (7). This calculation makes no uniform expansion on growing blocks.

The [exact calculation](adverse258.py) gives absolute row sums $1307/595,274/119,46/17$ with counts $192,192,48$ over the 48 stars. This includes the combined effect of each exterior edge on every incident face before taking absolute values. Counting only separate face influences is unnecessary. For ordinary small coupling [NS258](star258.md) gives strict success of (2) using one star per free link and unit weights. At large coupling failure of (2) says nothing by itself about the physical gap. For instance an independent hidden sign factor of any energy, including $2\pi/s$ or zero, preserves these local Wilson comparisons if the sign is left out of the tests. The full log heat at period $s$ increases by $\log(1+e^{-2\pi})$ or $\log 2$, respectively. Conversely (4) measures a gauge response of open links. One cannot read it as a surviving gauge-invariant mode.

**Decision.** Retire absolute individual exterior transport at these sizes as a route to [NS258 (6)](star258.md). Try a simultaneous, gauge-quotiented response of face traces. For a local mark invariant under the transported gauge, the signed derivative in that direction vanishes identically, so the test giving (4) loses its lower bound. The signed period comparison, matching and continuum gap are open. The argument grew out of [the block comparison search](../../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round258.md), [ST55 §5](staple55.md) and [PR176i](perimeter176i.md). See [the tensor and period record](sources258.md).
