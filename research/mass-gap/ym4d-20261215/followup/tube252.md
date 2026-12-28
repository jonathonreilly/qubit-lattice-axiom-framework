# TU252. Sublinear cost for a full time record on a growing spatial patch

28 December 2026 UTC. Same-family working argument. Use [CY252](cycle252.md)'s true normalized isotropic Wilson SU(2) law and [LL247 §§2–5](local247.md)'s additional inputs including the sharp mean estimate. Probability Haar, face cost $\beta(1-\operatorname{Tr}U_p/2)$. Stationary time first at spatial side $8\mid s$ with both spatial half weights, both Perron ends and division by the true top eigenvalue per step. Then $s/m\to\infty$, $\beta\asymp\log m$, $B=\lfloor\beta^{1/29}\rfloor$. No selection, empirical premises or assumed lower physical edge.

## 1. Statement

Read **all** spatial links of a cube of side $1\le r\le B/100$ at **all** times in an interval of $T\le A\beta$ consecutive rows, with $A$ fixed. Use temporal gauge. Let $f$ be any real invariant unit with $\langle f,(1-P)f\rangle\le a/m$ for fixed $a$ and true unprojected Markov transfer $P$. Denote by $\mu_f$ the path law tilted by $f^2$ on an exterior row $O(B)$ steps before the interval as specified below. There is a probability $\sigma$ on the readings independent of $f$ and for each $f$ a path law $Q_f$ such that
$$
 D_{\rm KL}(Q_f\Vert\mu_f)\le C (1+T/B)r^5,\qquad
 d_{\rm TV}((Q_f)_{\rm read},\sigma)=o(1).                         \tag{1}
$$
Paths can include restored time links, with the common kernel in §2 giving the readings. Errors are uniform over placements and eligible units. Any common randomized function is allowed. Enlarge by one spatial layer for the normalized direction posterior, as in CY252 §1.

Consequently if $r=o(B^{1/5})$, for any test $0\le F\le1$ on the record and every two such units,
$$
    \max\{E_{\mu_+}(1-F), E_{\mu_-}F\}
       \ \ge\ \exp[-C'(1+T/B)r^5]=e^{-o(\beta)}.                    \tag{2}
$$
One error under $\sigma$ is at least half, hence at least $1/3$ under its corresponding changed law, and binary relative entropy gives the bound. This excludes discrimination at the $O((T+B+1)/m)$ accuracy of a slow nodal sign **even on the whole time window**. It need not bound the error below by a fixed constant.

## 2. Protect one tree in spacetime

Restore temporal links with probability Haar base and temporal face interactions. The ends and tilt are gauge invariant, so successive changes along each temporal column recover the temporal-gauge law. One can then apply independent Haar gauges at the spatial vertices constant in time without changing the law.

Pad the interval to $h\le C(1+T/B)$ consecutive time intervals of $B$ bonds, each with a common spatial box of side $B$ around the patch and margins at least $B/4$. Include both bounding rows. Extend the stationary segment one row beyond each outer end, putting the tilt at its earlier end. Use the full padded tube. Choose a corner root and the same coordinate-ordered spatial tree on each patch row. Include the whole temporal column at the root. These links form a tree of the tube. Call them protected.

In this tree gauge, each unprotected spatial chord is a loop filled by $O(r)$ swaps on that row, by commuting the appended edge through the later axes. Each unprotected time link is a loop filled by the vertical ribbon over the tree path, using $O(r)$ temporal plaquettes on that bond. Both statements are up to a common transport to the initial root. There are $O(r^3)$ entries per row or bond. The tree-gauge list determines the tube up to vertex transformations. To recover the readings set its tree links to identity, cancel temporal links by column transport, then apply independent Haar frames at the initial vertices. Any other representative gives the same output kernel because only a time-constant gauge remains. This covers tests not invariant in temporal gauge.

Use the disjoint-interior four-boxes above, conditioning on their exterior including links tangential to boundary faces as in LL247 §3. Choose each interior gauge tree to include the patch spatial trees on every strictly interior row and the root temporal column **from the lower boundary up to the last interior row**. Attach once to the boundary by this column. Extend by breadth first search from the connected prescribed subtree, only into vertices not yet reached. Its depth is $O(B)$ since the prescribed tree has depth $O(B+r)$ and the interior grid diameter is $O(B)$. The upper exit edge stays free. The chart proof of LL247 only needs this depth and total box size. Interior tree variables are independent Haar, independent of the remaining gauge-fixed coordinates conditional on the exterior.

Call a row or time bond interior for the comparison if all its times are at least 12 steps from both temporal boundaries in one box. Every unprotected entry on such a row or bond is a **core** variable, a free nontree link in that box. The remaining unprotected entries are the **seams**, $O(hr^3)$ in number.

## 3. Keep the fluctuations and center just the observed coordinates

Use LL247 §3's exterior goodness test, linear curl $d$, chart radius $M=C_0B^2\sqrt{\log\beta}$ and enlarged radius $10M$ per scalar coordinate. Under the single exterior tilt, (3) of that note holds in every box by shifting $O_A(\beta+B)$ rows at first-norm cost $O_a(\sqrt{(\beta+B)/m})$. Even multiplied by $\beta$ this is smaller than every fixed inverse power of $\beta$. Condition the exterior on all boxes being good, of probability at least $1-O_a(h\beta^{-24})$. Conditional interior laws are independent. On each good exterior the original probability $q$ of the enlarged chart is at least half. Within it the normalized density ratio against the conditioned Gaussian of LL247 (4) is $e^{\pm2\delta}$ with $\delta=o(1)$. The full Gaussian with precision from $\|dz\|^2$ has covariance $C_D$, free mean $u$ of scalar size at most $3M$ and scalar standard deviations at most $CB^2$.

Set $k_i=u_i$ on core coordinates and zero elsewhere. Use the Gaussian with mean $u-k$ and unchanged covariance, conditioned on the enlarged chart and mapped to links, preserving the tree Haar variables. Both Gaussian chart failure probabilities are $O(\beta^{-24})$ by the same tails. On full real coordinates the entropy cost is
$$
         \tfrac12 k^t C_D^{-1}k=\tfrac12\|dk\|^2
                        \le C\sum_{\rm core}|u_i|^2.                \tag{3}
$$
Conditioning both laws on the chart costs at most division of this entropy by the shifted chart probability, by the chain rule on the chart indicator. Comparison to the true law costs at most $2\delta-\log q$ more per box.

At temporal depth $l\ge12$ a core coordinate is a linear sum of $O(r)$ curl terms by §2, since the common access path cancels in the linear tree gauge. Every filling face has depth at least $c l$. By LL247 (5) the expected squared harmonic mean on each such face restricted to good exteriors is at most $C_a l^{-4}$. Conditioning on joint goodness costs at most a further factor $1+o(1)$ by nonnegativity. Thus $E|u_i|^2\le C_a r^2 l^{-4}$. Sum over $O(r^3)$ entries per depth and use $\sum_{l\ge12}l^{-4}<\infty$. Including exterior conditioning, the path law $Q_f^0$ so far costs at most $C_a h r^5$.

Before chart restriction the observed core coordinates have centered Gaussian law independent of all exterior values, with color identity in their covariance. The quaternion map can use identity on vector overflow and commutes with conjugation. Chart restriction changes the marginal by $O(\beta^{-24})$ per box. In the global tube list the entries from one box are conjugated together. The frame is determined by root transport through **preceding** boxes, exterior boundary frames and the entrance tree. Between the lower boundary and these core rows the root column belongs to the fixed tree. The current exit link is never needed for this orientation. Conditional on that past the centered law is conjugation invariant. Sequential comparison therefore costs at most $O(h\beta^{-24})$ in variation to independent centered core lists. This is a statement under the changed law. The shift entropy in (3) need not vanish.

## 4. Join the lists without assuming independence at a seam

Given all nonseam links of $Q_f^0$, replace the seam links independently by uniform chord balls of radius $\beta^{-1/2}$ about identity in the global tube tree gauge. Call the result $Q_f$. The frame uses only protected links. All core entries therefore stay unchanged, and the new list differs in variation by $o(1)$ from the common product in §3 with the independent seam balls appended. Apply the kernel in §2.

Here are the details of the action cost. For any face touching a box variation, under $Q_f^0$ its expected action is bounded by
$$
              C+C\sum_{i\subset p} E|k_i|^2 .                     \tag{4}
$$
Indeed, on the enlarged chart the face action differs from the linear squared curl divided by two by $o(1)$ uniformly, as in LL247 (4). Under the original conditional law the nonnegative action on the chart bounds below a constant times the full unshifted Gaussian squared curl mean, up to a bounded additive error. Use $q\ge1/2$, the density comparison and Gaussian chart tails with mean $O(M)$ and variance at most one for each curl component. Averaging uses the uniform original face bound of CY252 (3). Under the changed Gaussian the same squared curl has extra shift $-dk$, giving (4) by the squared triangle inequality. Exterior-only faces use the original upper with the conditioning on joint goodness.

Each seam spatial chord's filling lies on a wholly omitted row. Each seam temporal loop uses vertical plaquettes over spatial tree edges on a wholly omitted bond. **None of these filling faces contains a shifted core variable**, even if a neighboring row is retained. By (4) and the fillings the expected squared chord from identity of a seam entry in tree gauge is $O(r^2/\beta)$. This also bounds its expected squared displacement up to a constant. The expected total action $S_*$ of all faces affected by seam replacements after the change is at most $C h r^5$. Use bounded incidence, the displacement bound, (4) and the sum in (3). No summation of a worst-case shift once per filling is needed.

For $j$ seam links the original Gibbs normalizer conditional on their complement is at most $(C\beta^{-3/2})^j$. Keep the incoming temporal plaquette for each changed spatial chord and the temporal plaquette on the parent spatial tree edge for each changed nonroot temporal link. These are distinct, and the padded segment has an outside bond for the first row. Integrate spatial chords latest first, then temporal links at each bond from leaves to root. Each integral costs at most $C\beta^{-3/2}$. The second group never uses spatial chords. The new conditional density is at most $(C\beta^{3/2})^j$. Both Perron ends and the tilt are outside. Thus the conditional entropy averaged over the nonseam marginal is at most $Cj+E_{Q_f} S_*$. The entropy of that marginal costs at most the original joint cost of $Q_f^0$, by data processing. This proves (1).

## 5. Physical discrimination and limits

For a centered real invariant eigenfunction with level $q_*\ge e^{-a/m}$, apply (2) to its two separately normalized nodal parts. Any classifier of its sign at a row of the record with both nodal errors at most $\epsilon$ satisfies
$$
             2\epsilon+C(T+B+1)(1-q_*)\ge e^{-C'(1+T/B)r^5}.       \tag{5}
$$
Use the stationary squared triangle estimate as in [CY252 (7)](cycle252.md). In particular errors $O((T+B+1)/m)$ are impossible on this patch if $r=o(B^{1/5})$. This includes $(2R+1)$ consecutive rows of [CW251](crit251.md) with $R=O(\log m)$. The classifier here refers to the true nodal parts. A statement about the nodal parts of a different capped operator would require its own form-cost comparison.

The loss from (2) may still vanish. In the noisy-sign control of CY252 §6 let only one reading per $B$-step interval be fresh and repeat it throughout that interval. The fair reference costs order $T/B$ against either sign, and majority can have errors exponentially small in $T/B$. The underlying sign may be static or have arbitrarily small physical energy. Thus sublinear entropy alone does not prove a fixed fractional contraction after arbitrarily long waits. With $p$ independent copies the entropy bound costs $p$ times (1) and total variation at most $p$ times the single error. These product statements require fresh full paths. Conditional redraws on one common record use one kernel as in CY252 §6. The same independent-sampling estimate there applies with the lower in (2).

**Decision.** The full logarithmic time record on this patch is insufficient at the required nodal accuracy, including the posterior at any fixed radius parameter. Retire the per-entry cost on such patches. Next control dependence on the spatial boundary for many adjacent patches. Conditioning on the exterior of each separately and adding the costs would reuse different exteriors and alter transported loops crossing patch boundaries. The full all-split loss, [GA30.5](activation30.md#limits-and-discrimination), interacting total match and unselected vacuum remain open. See [CY252 §6](cycle252.md) for the separate tensor and common-period source tests. The shared object here is the protected spacetime tree. No arithmetic assertion supplies a comparison. The lead and same-model critic developed the tube and seam estimates, with [finite checks](tube252.py). No independent or formal standing.
