# PC301. A full periodic Wilson cut at square-root lag

30 December 2026 UTC. Conditional working argument on [AD164i](adaptive164i.md) including its inputs, with the rectangular detail below. [Checks](slab301.py). No independent verification or empirical premise.

## 1. All pins and all slow states

Take four-dimensional isotropic pure Wilson SU(2), probability Haar, positive-face cost $\beta(1-\operatorname{Tr}U_p/2)$ counted once. Put $V=s^3$ on the periodic spatial torus. Use [HS300 §2](switch300.md)'s physical transfer $T$ with integrated time links and both spatial half weights, positive unit top $\Omega$, $\lambda=\|T\|$, row law $\pi=\Omega^2\,dX$ and stationary transform $P$. Write $p_j$ for its kernel against $\pi$. For every $\epsilon>0$, all sufficiently large $\beta$, integers $s\ge 8\lceil\sqrt\beta\rceil$ and $j\ge1$, define $d=\min(j,\lceil\sqrt\beta\rceil)$. Then
$$
 \boxed{\quad
 \sup_{x,x',y,y'}\left|\log
 \frac{p_j(x,y)p_j(x',y')}{p_j(x,y')p_j(x',y)}\right|
       \le U_d=C_\epsilon V\beta^{1+\epsilon}/d^3 .
 \quad}                                                               \tag{1}
$$
All row configurations are allowed. At $d_0=\lceil\sqrt\beta\rceil$ this gives
$$
 e^{-U_{d_0}}\le p_j\le e^{U_{d_0}}\quad(j\ge d_0),\qquad
 \boxed{\quad 1-\rho_1\ge d_0^{-1}\exp(-U_{d_0}/2).\quad}               \tag{2}
$$
Here $\rho_1$ is the full centered invariant norm of one step. For the first assertion integrate a pairwise comparison over the other endpoint in each row. For the second, the ratio of two probability rows of $P^{d_0}$ has range $[a,b]$ with $a\le1\le b$ and $b/a\le e^{U_{d_0}}$. The overlap is at least $\max(a,1/b)\ge e^{-U_{d_0}/2}$ by integrating the smaller density. Hence the oscillation of the image of a bounded real function contracts by at least this fraction. Apply to a continuous centered top eigenfunction, available by compactness and the continuous kernel if the centered norm is positive. Positivity in operator order follows as in HS300. Use $1-r^{d_0}\le d_0(1-r)$.

**Comparison.** [RE216 (1)](rare216.md) already implies a lower of order $\exp(-C_\epsilon V\beta^{-1/2+\epsilon})$ on $s\ge4\lceil\beta^2\rceil$ by taking its lag $\lceil\beta^2\rceil$ and using its minorization. Thus this improvement over [WT300 (9)](ward300.md) on large physical cubes was implicit under different hypotheses. The gain in (1) is the **short lag and smaller sides**. There is no $\beta^{3/2}/j$ strip price, parity condition or tiling divisibility. The proof does not use the harmonic-switch estimates.

## 2. Small frames in a bridge

It suffices to prove (1) at $j=d$. For later times factor the positive kernel and integrate the same pointwise comparison at two intermediate rows with the two outgoing factors. At fixed pins the factors $\lambda^{-d}$ and endpoint factors cancel. Work with two independent normalized Wilson fillings on $[0,d]$ with the four spatial rows prescribed in the original pairing. In every unit four-cell retain the quarter fractions of [PA160i §1](pinned160i.md), which give precisely the spatial halves on this slab.

By monotonicity it suffices to take $0<\epsilon<1/100$. Put $\gamma=\epsilon/40$. Fixed powers of $J=1+\log(2\beta)$ are allowed in $\lesssim_*$. If $d<C_0\beta^\gamma$ with $C_0$ a large fixed number, use the direct $C\beta V$ upper by varying only one endpoint in the two path integrals. Otherwise choose frames on a band containing times $[d/3,2d/3]$ for both samples. For the sum $F$ of fourth powers of shortest link logs in those frames one can arrange
$$
                   E F\lesssim_* (V/d^3)\beta^{4\gamma}.             \tag{3}
$$

Use [MG160i §2 (3)–(4)](band160i.md) with largest dyadic patch scale $B$ comparable to a sufficiently small absolute constant times $\min(d,\beta^{1/2-\gamma})$. At scale $l$ take the multiples of $l$ in spatial representatives $[0,s)$ and on the time line in the required neighborhood of the band. The wrap spacing is at most $l$ and at most one shortened interval occurs per circle. This still gives bounded covering multiplicity and a center within $l$ everywhere. A center kept below top scale is within $6l$ of some failed center at the next scale, as in MG. Its proof of (4), by the solid-ball average of local frames and the bound on the number retained, needs only those facts about the grid. All radius-$8l$ patches embed. There are $O(Vd/B^4)$ top centers.

At each scale group the centers in $O(V/d^3)$ coordinate boxes of diameter at most $d/100$ in maximum norm. Each group, including its tests, lies in a closed cube of radius $\lfloor d/25\rfloor$ inside a cube of radius $\lfloor d/10\rfloor$ disjoint from the prescribed ends. Take $C_0$ large and the factor in $B$ small. By disintegrating at the larger cube's tangential pins, [AD164i (1)](adaptive164i.md) with one unrestricted event compares the probability of **any** event of this group to that under the stationary dyadic reference in [SX161i §2](sharp161i.md), at a log price
$$
              C_\gamma\beta^\gamma(d^3/\sqrt\beta+\beta)
                         \le C'_\gamma\beta^{1+\gamma}.
$$
Both sides are mixtures of fillings, every pair of which enjoys that comparison. This uses AD on ordinary embedded cubes only. No comparison of full cylinders and no independence of neighboring groups is assumed.

Within the group split at any spatial seam before lifting, then color centers modulo $32$ in units of $l$. Each resulting class is a translated subset of the grid of SX161i §2. For the reference, the joint failure probability of any prescribed $k$ tests in one class is at most $\exp(-c\beta^{1-\gamma}k)$ by that section's patch estimate with parameter $\gamma$. For their failure count $N$ expand $E\prod_i(1+(e^t-1)1_{\rm fail,i})$ at $t=c\beta^{1-\gamma}/2$. In the bridge,
$$
             t E N\le C_\gamma\beta^{1+\gamma}
                         +(\#\text{tests})e^{-t}.
$$
Pay the comparison once for the whole class. Summing over groups and scales costs $\lesssim_* (V/d^3)\beta^{2\gamma}$ failures, since $d\le\lceil\sqrt\beta\rceil$. The top count is $O((V/d^3)\beta^{4\gamma})$. MG (4) gives (3) by comparability of log lengths and chords. Measurable minimizing frames suffice and are fixed before choosing the grid or the cut.

## 3. Periodic grid and changes of boundary frame

Take a dyadic $L\asymp c d\beta^{-\gamma}$ with small fixed $c$. Split a spatial circle into $n=\lceil s/L\rceil$ intervals of integer **step lengths** differing by at most one. Rotate the whole grid by a uniform integer on the circle, independently on the three axes. Use a time grid of length $L$ with uniform offset. At successive depths bisect every interval into floor and ceiling halves, with a fixed choice of order. At nominal length $l=L/2^i$ each actual length lies in $[l/2,l]$, by the root bound $\lfloor s/n\rfloor\ge L/2$ and induction through $l=2$. The probability that any specified link meets a wall as a tangential link is $\le C/l$ by the rotations and time offset. The number of incidences on that scale is bounded. All four-dimensional tiles at nominal length two are treated at crude $C\beta$ cost.

For $l\ge4$ apply the following rectangular version of [TC164i (1)](tile164i.md), with $l$ the nominal length in its test. Here is why no exact cube is needed.

* [HW161i §1](wall161i.md) gives the kernels on precisely this aspect range, with lengths in $[l/2,l]$. Each layer in TC §2 still lies in eight three-planes. Tangential shell counts are $O((1+r)^3)$ in balls of radius $r$, and telescoping the third power on each component line divides by a length at least $l/2$ up to the endpoint convention. Thus the four inequalities TC (2) have unchanged powers, using the bounded-aspect trace and fourth norm estimates of PA §2.
* The relative projection and the change to a common boundary chart in TC §3 use [PA §2](pinned160i.md), including its bounded-aspect boundary extension, and the determinant estimate used there and in TC. The trace cancellation is by color. Its error uses $\sum |A|^2\le C l^2\|A\|_4^2$. The Gaussian factor is that rectangle's own $G_\beta$, the same in the two assignments. The relative curl has weight one on its nonzero faces.
* In TC §4 bounded incidence, the three independent colors and the curl projection are unchanged. There are $O(l^4)$ links with bounded Gaussian evaluation variance after multiplying by $\sqrt\beta$, so the Gaussian fourth moment sum is $O(l^4/\beta^2)$. The operator and trace bounds for the boundary potential follow from the first bullet. The same small-chart argument gives the restricted upper and unrestricted lower with errors $C\beta$ for $l\le c'\sqrt\beta$. This does not extend the upper beyond the good event.

## 4. Price of selecting the exchange

Choose the level $a$ uniformly among integers in $[2d/5,3d/5]$, independently of the grid. Color vertices by $t<a$ or $t\ge a$. All root tiles seeing both colors lie in the framed band. Use [AD164i §§3–4](adaptive164i.md)'s traversal, splitting a mixed tile unless both chosen frames pass the TC test with $\tau=J^{-40}$ or it has reached nominal length two. Stop at single-color children without further work. Let $N_*$ count visited mixed tiles. For stopped passing tiles of length at least four let $D_*$ sum the nonnegative bounds for the two quadratic changes obtained by summing the absolute affected wall entries of HW. Allow each new wall straddler log length at most $\beta^{-1}$.

For fixed framed draws,
$$
 E_{\rm grid,a}(N_*+D_*)\lesssim_*
                   V/L^3+(L/d)F.                                     \tag{4}
$$
There are $O(V/L^3)$ mixed roots at each level $a$. At scale $l$ the expected sum of tests over all tiles inside the band is $O(F)$ by the wall incidence estimate. A failed parent can contribute at most sixteen children and sees both colors on at most $l$ levels. Thus the expected number of nonroot visits is $\lesssim_* (L/d)F$ by dyadic summation. For the wall estimate, each entry $e,f$ can change its paired sum on at most $C(1+|z_e-z_f|)$ levels, including crossings of either edge. Multiply by HW's kernel bound of order $-4$, use $2|u v|\le |u|^2+|v|^2$ and sum over the three-dimensional walls. For a fixed passing tile the expected contribution is bounded by
$$
            (CJ/d)\big(\textstyle\sum_{\partial T}|b|^2+l^3/\beta^2\big)
              \le CJl/d .
$$
The test and the wall count give the last inequality. Include the $O(Vd/L^4)$ potential roots. For every other potential contribution keep the condition that its parent failed **before** averaging the level. There are at most $C F/\tau$ such children in grid expectation at each scale. This proves (4).

For clarity, at fixed grid, level and traversal pattern integrate out every stopped interior and all straddling links. Exchange the retained links of one color, including its endpoint row. The latter row is a parameter and the other retained exchange is a Haar permutation. Remainder cells are single-color and their paired contribution is unchanged. The new boundary gauge comes from the old field supplying that vertex, compatible across large and small tiles. Each stopped tile contributes at most $Cl^2$ straddling wall links on the flat cut. Integrate each distinct one in a cap of radius $\beta^{-1}$ around the identity in that frame, costing at most $CJ\beta N_*$ in negative log Haar volume since $l^2\le C\beta$. The new wall tests are bounded by $2\tau+Cl^3\beta^{-4}\le10\tau$.

As in [AD (5)](adaptive164i.md), the old restricted interior integral at given retained and old straddling wall variables is bounded by the product of TC restricted uppers for **any** realizing draw's allowed boundary frames. The new unrestricted integral at the permuted retained variables dominates this times $\exp(-CJ\beta N_*-\beta D_*)$, including the caps and the crude bottom tiles. Average over the realizing draws, then the old straddling wall Haar variables. This avoids making a data-dependent translation of the old Haar variables. A prefix code uses at most one bit per visited mixed tile. Multiply each pattern's lower bound by $2^{-N_*}$ before adding, since the left side always uses the entire new integral. Jensen, (3) and (4) now bound the negative log ratio by
$$
           C J\beta E(N_*+D_*)\lesssim_*
           \frac{V}{d^3}\beta^{1+3\gamma}\le C_\epsilon
           \frac{V}{d^3}\beta^{1+\epsilon}.
$$
Reverse the endpoints to obtain (1).

## 5. Discrimination and decision

For any centered unit after any wait with nonzero survivor, renormalize it and run $M$ further steps. Its squared loss is at least
$$
           1-(1-e^{-U_{d_0}/2})^{2M/d_0}.
$$
The whole band $P^{d_0}\ge b>0$ has squared evaluation norm at most $e^{U_{d_0}}/b$ by the positive diagonal, and $\log\operatorname{Tr}P^{d_0}\le U_{d_0}$. These include arbitrarily small overlaps.

A fair refresh sign of one-step loss $\exp(-V\beta^{-9/20})$ violates (2) eventually at $\epsilon<1/20$. A sign of loss $\exp(-V/\sqrt\beta)$ fits even (1), as its log cross ratio at every positive time is at most $2\log(2/\text{loss})$. Independent gapped signs in a fixed number and the lowest nonzero massless frequency of order $1/s$ pass the spectral lower as well. No pointwise density comparison to an unbounded Gaussian state space is intended. The physical guarantee still tends to zero for $\beta\asymp\log m$, $M/m\to A>0$, $s\ge 2M$, and in the spatial limit first. The heat upper is far too large for [GA30.5](activation30.md#limits-and-discrimination).

**Decision.** The slab removes the spatial strip at a short lag but a uniform comparison of all pins still pays for every spectator. Use (1) to price genuinely rare inputs and common-period replications. For a fixed physical loss seek a bound on the conditional spread of a compressed reading retaining all directions, or the ordinary compact heat seed [OR263 (1)](orbit263.md). The interacting total match, simple limiting vacuum and physical edge remain open.
