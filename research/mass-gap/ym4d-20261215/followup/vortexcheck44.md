# VC44. The transverse holonomies in a small box

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, vortexcheck44. Same-family restricted reading of [VT44](vortex44.md) and a working extension. No independent verification or change in standing.

## 1. Bound

In all three conclusions of VT44 (1), with the same lag and limits, one may take
$$
                D_* = \beta+n^2\log(2\min(n,\sqrt\beta)).
                                                                    \tag{1}
$$
For $n\ge\sqrt\beta$ use VT44 directly. For $n\le\sqrt\beta$ the difference from the price $\beta\log(2n)$ matters when $n^2=o(\beta)$. The contribution of the spread flux is $O(\beta)$. We shall choose the initial axes so their variation adds at most $C\beta$ beyond the $O(n^2\log(2n))$ cost. The direct independent-axis estimate in VT44 (4) includes the extra logarithm after summation.

Use the slab or cube law $Q$ of VT44 §2, the same admissible state weight there, and $n\le\sqrt\beta$. Retain the restrictions on $f$ in §6 of that argument when drawing the spectral conclusion. We can assume the dyadic parameter $S\ge s_0$, since a bounded $n$ costs $O(\beta)$ by the one-stack comparison. Then $256S\le n<512S$. Put
$$
             \delta=n^{3/4}/\sqrt\beta\le\beta^{-1/8}.
$$
For any coordinate rectangle of side lengths at most $n$, including a rectangle with a full transverse period, the norm of its chord in $L^p(Q)$ is at most $C_p\delta$ for fixed $p\ge2$. Keep rectangles in the interior on the slab. Subdivide each side into a bounded number of integer pieces of lengths at most $\lfloor n/8\rfloor$ and use VT44 (2). Indeed, splitting one rectangle expresses its boundary word as a product of two conjugated boundary words by canceling the internal side. Use bi-invariance and the triangle inequality, then iterate. This holds also on the periodic lift with repeated links.

## 2. A common initial axis

Keep the unshifted grids and translate only the profile, choosing the $S$ by $S$ placements so that all affected faces have normal coordinates in $[5S,9S]^2$. On the slab take $t_0=1$ and on the torus $t_0=0$. At the root $(x,t,y,z)=(0,t_0,0,0)$ let $Y,Z$ be the positive $y,z$ windings. Put
$$
 d=|YZ-ZY|=2|\operatorname{Im}Y\times\operatorname{Im}Z|,
 \qquad r=\max(|\operatorname{Im}Y|,|\operatorname{Im}Z|).
$$
Use as $J_*$ the normalized imaginary part attaining $r$, preferring $Y$ at a tie, with a fixed unit fallback if $r=0$. Then
$$
 \max_{V=Y,Z}|J_*-\operatorname{Ad}_V J_*|^2
        = d^2/r^2\le 2d,                                         \tag{2}
$$
with zero on both sides of the equality at $r=0$. Indeed one loop fixes the axis and the other gives the commutator divided by $r$ as in [NT43 §4](neutral43.md), with $d\le 2r^2$. The $n$ by $n$ rectangle bounds $\|d\|_p\le C_p\delta$. Both loops use unchanged links.

Initialize every coarsest vertex $a$ with the unit vector $H_a$ obtained by transporting $J_*$ from the root to $a$ in the order $x,t,y,z$, using increasing representatives and no wrap. Reserve the $x,t$ portions of these paths as one **first** tree. It lies at $y=z=0$, disjoint from every later normal tree since $y=0$ is never $s/2$ modulo $s$. It has at most $n$ links on its trunk and at most $n$ on each of $O(n/S)$ branches, hence $O(S)$ normal links. Use the transported $J_*$ at their tails in VT44 (3). In outward order each multiplication uses only preceding and unchanged variables and fixes the transported axis exactly. All $H_a$ therefore survive. Continue with the interpolation, reserved slots, fallback and final translations of VT44 §3. The triangular product Haar proof applies verbatim after this first tree. No Gaussian variable is needed.

For adjacent coarse vertices $a,b$ let $P$ transport back along the positive coarse edge $a\to b$. Except at a cut where $x$ or $t$ wraps,
$$
                  \|H_a-\operatorname{Ad}_P H_b\|_p
                        \le C_p\sqrt\delta .                     \tag{3}
$$
Compare the root route to $a$ followed by the edge with the root route to $b$. For a transverse wrap prepend to the latter route one full positive winding at the root in that coordinate. The two words now have the same lifted displacement. Sorting their bounded lists of runs uses a bounded number of rectangles as in §1, at cost at most $C_p\delta$ in $L^p$. The prepended winding changes the initial vector in $L^p$ by at most $C_p\sqrt\delta$ by (2). For $p=2$ use $\|d\|_1\le\|d\|_2$. The excluded cuts are never needed. An affected later reserved edge is within $2s$ in each normal coordinate of its parent. The part of the parent route to its tail stays in $[3S,11S]^2$ in those coordinates. Coarse cells meeting this larger region avoid both normal cuts and lie inside the slab.

## 3. Normalization and price

On the cells just described use the interpolation proof of VT44 (4), now with the ordinary $L^p(Q)$ norm. The maximum of the neighboring $L^p$ differences per length at the coarsest level is bounded by $C_p\sqrt\delta/n$ by (3) and $S\asymp n$. At level $s$ the matched-corner comparison adds at most $C_p s^{-1/4}/\sqrt\beta$ per length, with an absolute constant covering the last refinement. Thus for each unit edge $v,w$ needed here, before normalization,
$$
 \|H_v-\operatorname{Ad}_{U_{vw}} H_w\|_p
       \le C_p\left(\sqrt\delta/n+\beta^{-1/2}\right)=C_p\alpha .
                                                                    \tag{4}
$$

At a single vertex in one such coarse cell, sort the interpolation paths from each corner as in VT44 (5). The replacement costs $C_p S^{3/4}/\sqrt\beta\le C_p\delta$ in $L^p$, since all transported corner vectors have length one. The sixteen possible sorted terms are within $C_p\sqrt\delta$ in $L^p$ of the term from any one fixed corner. To compare them, first walk between the two corners on at most four edges of the lifted cell using (3), then sort the resulting bounded list of runs to the vertex. In a cell crossing a transverse cut these are the local lifted corners, so (3) has already paid for the wrap. The weights are deterministic and sum to one. Consequently
$$
 \|1-|H_v|\|_{16}\le C\sqrt\delta,
 \qquad Q\{|H_v|<1/2\}\le C\delta^8\le C/\beta .
$$
On the complement normalization costs at most four times the chord in (4), even if the other vector vanishes. Use the diameter on the exceptional set. The mean squared covariant difference of unit directions is at most $C\alpha^2$. This argument never restricts the domain of the Haar map.

For each later reserved tree meeting the shifted profile the mean squared discrepancy of its axis from the final tail direction is at most $C s^2\alpha^2$ by telescoping along the parent route. Thus VT44 (6) applies with $H^{-2}$ replaced by $\alpha^2$ for those trees. For the initial tree use only the squared diameter and the independent profile placement. Its extra contribution to that sum is at most $C S\log(2S)/S^2$. The sign pairing in VT44 (8) now bounds the mean paired action change by
$$
 C\beta\left[
 n^2/S^2+n^2(\alpha^2+\beta^{-1})\log(2S)
                  +\log(2S)/S\right]
 \le C'\left[\beta+n^2\log(2n)\right].
$$
Here $\delta\log(2n)\le n^{-1/4}\log(2n)$ is bounded. Apply Jensen on the cube and the entropy and endpoint comparisons of VT44 §6 on the slab. This proves (1) on the same premises. At fixed coupling as $n$ tends to infinity the large-box area exponent remains unchanged. This gives no subarea comparison or neutral mass bound.

## 4. Adversarial reading and controls

The unrefined last inequality in the initial VT44 draft would have spent $\beta\log(2n)$ at $H=n$. The revised VT44 uses that larger budget. Equations (2)–(4) above are the additional input for (1). I found no further failing step in VT44 §§1–6 on the supplied transfer normalization.

* In the rectangle argument [FK36 (3)](fock36.md) differentiates with the coefficients frozen. [YS43 §3](yshift43.md) only needs the first expected intersection to be small. For the height average the horizontal inclusion squares sum to $m/h$, and the two risers cost at most $2h$. The crossed comparison is pointwise before smoothing. [RA37 §2](angle37.md) retains the full return projection and the independent endpoint increments, producing the density cost once per missing pair after $n$ powers. The original-time trace root is taken at fixed cutoff. Dropping that projection or asserting independence of marked slices would change this argument.
* For a backward reserved traversal the positive tail value equals the current link's adjoint applied to the known head axis. Moving the exponential through the link gives a fixed right translation. The possible shared normal links of distinct parents are excluded first by the dyadic slot, then by the color and the disjoint normal neighborhoods. The path couplings use deterministic weights. For the Gaussian version one projection error is bounded by the entire conditional second norm, uniformly over directions, so no union over directions is required. The inverse radius power $5/2$ is strictly below three.
* On each face the even sine products after sign averaging have at least two factors whenever nonempty. A single changed axis therefore costs its weighted error times the total angle. For the slab the map fixes the two endpoints and the reference twist changes only the output flip after undoing the seam. The two normalizations agree for $|f|$ invariant under this flip. That invariance is needed for the entropy inference even though it is unnecessary in the rectangle lemma. The first-tree variant preserves all these facts.

I read the [prior digest](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round44.md), [handoff](sources43.md), [TW37](twist37.md) and the inputs above. A targeted search for Wilson vortex free energy, spreading and almost commuting holonomies led back to Tamás G. Kovács and E. T. Tomboulis, [equations (1)–(2) and following discussion](https://arxiv.org/pdf/hep-lat/0002004). Their twist is a ratio of two partition functions on the torus and the discussion describes flux spreading “in the two directions perpendicular” to the stack. No simulation or phase assertion enters. The [finite test](vortexcheck44.py) checks the choice in (2), a failure with the smaller imaginary part, a wrap, and the first-tree invariance on noncommuting links. The wrong side of multiplication changes a descendant axis. The test does not sample a Wilson expectation.
