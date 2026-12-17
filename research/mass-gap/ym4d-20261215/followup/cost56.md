# SC56. Surface cost per fresh thermal assignment

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, gap-20261215-lead56. Same-family working estimate. No empirical input, framework premise, independent or formal verification. [BS56 §§1,4](bounded56.md) · [FI56](fixed56.md) · [TT56 §3](tensor56.md) · [H17](heat17.md).

## 1. Fresh conditional assignments from separated arcs

In the actual pure isotropic 4D Wilson SU(2) model of BS56 with $4\le M\le n$ and $\beta\ge2$, one outer assignment experiment and one fresh posterior sign at its displayed records can be generated with an expected
$$
                    O(M n^3)\exp(94\beta n^3)                         \tag{1}
$$
elementary draws and local operations. This replaces BS56 §4's volume in the exponent by a three-dimensional area. It is still impractical. The cost model counts independent Haar and uniform draws, exact evaluations and comparisons at unit cost. The conditional part is uniform over the displayed records. No lower bound on the chance of those particular records enters.

Use two independent complete thermal paths and the randomized assignment of BS56. For the fresh conditional draw, cut each of the two circles just after the last spatial row of each record, making two arcs. Since the two gaps contain at least one step, the four sets of outgoing temporal links across the cuts are unobserved. Keep the displayed spatial wall data and intervening wall time links fixed. Give the first arcs the $w,w'$ labels and the second arcs the $z,z'$ labels in **displayed** order, independently of the proposed assignment. Redraw all four arcs independently from their true pinned laws without the cut crossings. Attach the second arcs either straight or crossed, by a single fresh fair sign, using both seams consistently. The freely integrated arc partition factors are identical as a product in the two wirings. The sign ratio now depends only on the four missing crossings.

With independent probability Haar on the missing time links, accept with probability $\exp(-\beta\sum h_p)$ over those crossings and restart the entire proposal otherwise. The accepted sign has the exact posterior by cancellation of the common proposal factors. There are $12n^3$ missing plaquettes, so the mean number of proposals is at most $e^{24\beta n^3}$. Reusing the same sampled open arcs through rejection could favor assignments with the wrong normalizer.

**An adverse price.** For every fixed open-arc sample and either wiring, this Haar proposal succeeds with probability at most
$$
 I_\beta^{4(n^3-1)},\qquad
 I_\beta=\int e^{-\beta(1-\operatorname{Re}q)}dq
              \le\sqrt{2/\pi}\,\beta^{-3/2},
$$
where $\operatorname{Re}$ uses half trace and $dq$ is probability Haar. In each crossing keep just mixed faces indexed by a spatial spanning tree. Root it and integrate the temporal links at the leaves toward the root. Each remaining mixed face there is a fixed left and right translate of the integrated variable or its inverse, giving the same factor $I_\beta$. The scalar density $2\sqrt{2h-h^2}/\pi$ gives the bound by extending the Gamma integral. This lower cost applies to this Haar rejection scheme only.

Instead draw the root temporal link uniformly and each child conditionally with the tree face tilt normalized by $I_\beta$. That normalizer cancels between wirings and all open-arc values. Accept on the remaining $4(2n^3+1)$ faces. This gives mean at most $e^{8\beta(2n^3+1)}$ outer proposals with each tree draw costing $I_\beta^{-1}$ Haar proposals in mean, polynomial in $\beta$ by integration on $h\le1/\beta$. Neither proposal supplies a useful mixing estimate for the sign.

## 2. The cost of the open arcs and of the true circles

For either a thermal circle or a cut arc with arbitrary pins, assign each positively oriented link to its base site. Retain the fixed links as constants. Bisect all nonsingleton coordinate intervals into two lengths differing by at most one. Generate the child cells independently by recursion using only the plaquettes whose base sites of all four links lie in the same child. Accept the combined draw by the product of the crossing weights omitted in this subdivision. Restart the children independently on rejection. At a singleton draw the free links by Haar. This is exact at each node by induction. An all-fixed factor can be kept or canceled. Test each face exactly at the first split separating its link bases.

At a node of longest side $s$ at most $24s^3$ faces cross. For each of the four coordinates there are at most two cuts counting a possible periodic wrap. A face meeting a cut uses its direction, with three choices of the other direction, and at most $s^3$ choices of transverse coordinates. A face counted twice only increases this bound. The conditional acceptance floor is $e^{-48\beta s^3}$, uniformly in the children. The expected cost of one accepted draw is the mean cost of one trial divided by its success probability, by restarting with fresh randomness. This does not require independence of trial cost and outcome.

Along any descending branch, the sum of cubes of nonsingleton maximum side lengths is at most $27 n^3/19$ since $\lceil s/2\rceil\le2s/3$ for $s\ge2$. Expanding the cost recursion thus charges each underlying tree operation by at most $\exp((1296/19)\beta n^3)$. With no rejected trials the work is $O(Mn^3)$ by listing faces once at their first split or by enumerating the crossing planes there. The sum of the sizes of all leaves is the volume. Multiplying by the Haar seam cost proves (1) since $1296/19+24<94$. The same bound with no seam cost applies to generating each original full circle independently.

## 3. A finite deterministic upper at one cutoff

Let $\sigma,\sigma'$ be the original assignment sign and an independent posterior redraw conditional on the displayed records. Their product has expectation $\mathcal D$. Copying $\sigma$ gives one. Count all elementary random choices and rejection nodes in a fixed implementation, with an explicit upper $C$ on their mean count from the two recursions above. For example count one per sampled link, fair coin and accept/reject node. With Haar seam proposals take $C=1000 M n^3 e^{94\beta n^3}$, since without rejected trials each generation tree has fewer than twice as many nodes as sites and at most four links per site. Stop at $\lceil C/\delta\rceil$ counted operations for $0<\delta<1$. On timeout score $+1$. The mean of the stopped score is an upper on $\mathcal D$ within $2\delta$ by Markov. Centered signs in $\{-1,1\}$ incur no extra small-denominator price in this truncation.

For rational positive $\beta$ this finite upper can itself be enclosed deterministically. Expand the finitely many terminal histories including restarts, reusing each retained Haar variable inside that history. Integrate out the acceptance coins, giving products of factors $e^{-V}$ and $1-e^{-V}$ with $V$ nonnegative polynomials in quaternion coordinates and rational coefficients. The sign coins give rational weights. Truncate $e^{-V}$ at degree $l$ in $V$ with uniform error at most $V_{\max}^{l+1}/(l+1)!$ by Taylor on $[0,V_{\max}]$. For at most $u$ factors of error at most $e$ the product error is at most $(1+e)^u-1$ by telescoping. Sum these errors over the finite list. Integrate each polynomial exactly using zero odd moments and
$$
    \int_{S^3}\prod_{i=1}^4 x_i^{2k_i}\,dx
       =\frac{\prod_i(1/2)_{k_i}}{(2)_{\sum k_i}}
$$
for probability measure and rising factorials, by normalizing four independent standard normals. Truncation of the draw count must also count failed trials and the creation of the observed data themselves. This argument makes no tractability claim. It gives no upper uniform in cutoff and no substitute of a finite confidence interval for that estimate.

[Exact controls](cost56.py) · [output](COST56.txt). A finite two-wiring example tests conditional rejections, including the wrong reuse rule, and a quaternion-subgroup tree tests the seam normalization. The outstanding step remains the thermal bound of [FI56 §1](fixed56.md) at fixed physical duration.
