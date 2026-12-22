# SP174i. Four-coordinate continuity of the original loop readings

22 December 2026 UTC. OpenAI Codex. Working proof using [PA174i](path174i.md) and [AV174i](planar174i.md). Independent verification open. Keep their infinite-volume laws $\mu_\beta$, $\epsilon=\beta^{-1/2}\le J^{-999/1000}$, $J$ large dyadic. Write $\|\cdot\|_p$ for the raw probability norm, $2\le p<\infty$ fixed. Constants may depend on $p$. Take exactly [LM152i (7)–(8)](motion152i.md)
$$
 A_z=C_z-\operatorname{Ad}_{[z,z+Je_2]} C_{z+Je_2},\qquad
 Q_r=\epsilon^{-1}\operatorname{avg}_{z\in r+[2J,17J/8)^3}
                             \operatorname{Ad}_{W_{r,z}} A_z.                \tag{1}
$$
Here $r$ is the spatial root on the given row, $W_{r,z}$ its three-dimensional dyadic path and $C_z$ the planar average of AV. For $|\ell|_1\le J$ in space, use the coordinate path to compare the two roots. In time use the straight rail and write its transport also as $\operatorname{Ad}$ below. We obtain
$$
 \boxed{\begin{aligned}
 \|Q_0\|_p&\le C_p,\\
 \|\operatorname{Ad}_{[0,\ell]}Q_\ell-Q_0\|_p
                &\le C_p\big(\sqrt{|\ell|_1/J}+J^{-13/100}\big),\\
 \|\operatorname{Ad}_{[0,h e_4]} Q_0(X_h)-Q_0(X_0)\|_p
                &\le C_p\sqrt{h/J}\qquad (h\ge1).
 \end{aligned}}                                                               \tag{2}
$$
The indexing of $Q$ in the last line is by spatial root. The norm and the two bounded radial readings of [JT173i](joint173i.md) therefore have the indicated translation estimates without transports.

## 1. Moment details for signed rows

We give the upgrade to all fixed finite moments. The step in [FM171i §1](moment171i.md) of raising a frozen polynomial to an odd power applies also to AV. Here is a convenient bound encompassing both uses. For one scalar component $g(x,y)$ with polynomial dependence on the second row in the crossing, put
$$
 d=(g(x,y)-g(y,x))/2,\quad e=(g(x,y)+g(y,x))/2,\quad
 B(x,y)^2=\sum_{k\ge1}\frac{(s\epsilon^2)^k}{k!}
                        \|\partial_2^k g(x,y)\|_{\rm HS}^2
$$
at any fixed positive odd integer $s$. Then
$$
                       \|d\|_{2s}\le C_s(\|e\|_{2s}+\|B\|_{2s}).              \tag{3}
$$
Apply the frozen Gram calculation of AV §1 to $g^s$. The constant term is $(e^2-d^2)^s\le-c_s |d|^{2s}+C_s |e|^{2s}$ by separating $|d|\ge2|e|$. For the derivative terms bound each paired product by the average of the two squares, using symmetry. In the order-$k$ Leibniz rule split the ordered slots into $s$ labelled groups and use squared triangle with count $s^k$. Grouping by sizes $k_1,\ldots,k_s$ gives the multinomial $k!/\prod k_j!$ in the sum of squares. Thus after weighting by $\epsilon^{2k}/k!$ all positive orders together cost at most
$$
                         (|g|^2+B^2)^s-|g|^{2s}.
$$
Each term is bounded by arbitrarily small constant times $|d|^{2s}$ plus $C_s(|e|^{2s}+B^{2s})$ with a constant depending also on the chosen small number. Absorb to prove (3). We need the Gram inequality only on finite tori. All integrands at fixed $J,\beta$ are bounded continuous local functions after restoring temporal transport, so pass it to the local limit.

For $g=f(y)-f(x)$ with $f$ an average of open paths as in PA (5), the matched occurrences bound gives $B\le C_s\epsilon\sqrt S$ pointwise. Thus PA (5) holds in every fixed finite norm, by increasing $2s$ as needed. In detail PA (4) holds for all $p\ge2$ by bounding the second derivative of $(a+E|S_0+tD|^p)^{2/p}$ by $2(p-1)\|D\|_p^2$ for $a>0$ using Hölder. Use the same block-local rule at all positions of a run. The independent Haar variable in PA (6) has strictly positive projection moment also at $p$, so the spreading iteration proves PA (1) with that norm as well.

For the $g$ of AV (2), the same matched-occurrence estimate with its aggregate $S$ gives the identical bound on $B$. Its symmetric part has $2s$ norm at most $C_s b_1^2$ by taking both changed factors in $4s$ norm using the just proved path estimates. This proves the one-step estimate needed for the odd mark in that norm. The remainder on each doubled block costs $C_s b_{2h}^2$ by the same argument. Therefore the dyadic sum using PA (4) at $2s$ gives AV (2) in that norm. The products in AV (5) and both connector replacements again use two path factors in $4s$ norm. This proves
$$
                            \|C_z\|_p\le C_p\epsilon J^{7/20}.               \tag{4}
$$
Only the explicit paths in AV §§2–3 are used here, whose individual higher moments follow from PA. No assumption on higher moments of an arbitrary ensemble satisfying only the second and fourth norm conditions of AV is made.

## 2. A transverse estimate with nonuniform weights

Let the three row coordinates be either $1,2,3$ or $1,4,3$ in that order, with the omitted axis used as time. Take a root at the origin and weights $w_z$ on a box within distance $O(J)$, with $|w_z|\le C J^{-3}$ and $q=\sum |w_z|\le C$. Write
$$
                    V=\epsilon^{-1}\sum_z w_z\operatorname{Ad}_{W_z} B_z
$$
where $W_z$ is the three-dimensional dyadic path to $z$ (floor coordinates scaled by $2^j/J$, connect in coordinate order, starting at the root). Use $B_z=A_z$ in the spatial row or $B_z=C_z$ on the $1,4,3$ row. For $h\ge1$ in temporal gauge,
$$
             \|V(X_h)-V(X_0)\|_p\le
                   C_p\sqrt{h/J}\left(\sqrt q+J^{-14/100}\right).            \tag{5}
$$
Prove this first for one step by (3) with $f$ a component of $\epsilon V$. The squared loads of the inner words sum to $O(q/J)$ since each translated word has length $O(J)$, the weights are bounded by $C J^{-3}$ and hence each edge load is at most $C J^{-2}$. For the outer paths at a scale $a=2^j$ the weight of runs using any edge is $O(a^{-2})$. Indeed in the two coordinates not traversed, fixing the rounded coordinates constrains each endpoint coordinate to an interval of length $O(J/a)$, even for the preceding scale. Total load is $O(a)$, so the sum of the square roots of the squared-load sums is bounded by $C\sum_a a^{-1/2}$. This uses no independence of the three coordinates of a weighted point.

Differentiating an outer path retains $B_z$ exactly by linearity. Thus
$$
                     \big\|\|\partial f\|_{\rm HS}\big\|_p
                       \le C_p(\sqrt{q/J}+\epsilon J^{7/20})
$$
by (4), Minkowski on each edge and the square sum, including both occurrences in the conjugation. Higher derivatives need a separate bound. In a pair of independently integrated words with absolute weights, let $M$ count matching edge occurrences. The measures here have bounded mass, without dividing by $q$. The first moment is $O(1)$ by the preceding load bounds. Up through outer stages of size $\sqrt J$ there are $O(\sqrt J)$ occurrences per word with bounded edge multiplicity, also for reverse traversals. Thus matches involving those stages contribute $O(\sqrt J)$ to the second moment by the first moment bound. The remaining matches have first moment $O(1/\sqrt J)$ by the sum over larger stages and the inner estimate. Their maximum is $O(J)$. This proves $\int M^2\le C\sqrt J$ as in [LM173i (4)](motion173i.md). Hence $\|\partial^k f\|_{\rm HS}^2\le C^k J^{k-2}\sqrt J$ for $k\ge2$ by counting $k$ matched occurrences. The part of $B^2$ in (3) from these orders is at most $C_s\epsilon^4\sqrt J$.

Apply (3) and PA (4) to the row difference and divide by $\epsilon$. After factoring out $\sqrt{h/J}$ the two errors cost $C_p\epsilon(J^{1/2+7/20}+J^{3/4})$. This proves (5). For a single full spatial box $q=1$ it already gives the last line of (2).

## 3. Exchange the two unused axes

We now bound $V$ itself for the spatial case of (5). This step uses the difference inside $A_z$. Average the next $J$ rows including the current one, transporting at the root by the straight time line. By (5) the error costs $C_p(\sqrt q+J^{-14/100})$. In this average keep the planar vectors **intact**. Replace the paths to each such vector by the following ones. Write $u=z_2$, $0\le t<J$ for the averaging time. From the original root go along 2 to coordinate $u$ for the first term, or $u+J$ for the second. Then use the dyadic path in axes $1,4,3$ to coordinates $(z_1,t,z_3)$, identical on the two cuts. The old and new paths differ by $O_p(\epsilon J^{51/100})$ in the sense of an $L^p$ bound, by PA and sorting as in AV. In particular the old route for the second term includes the whole straight 2-line in $A_z$. Apply Hölder at $2p$ using (4). The replacement cost after division by $\epsilon$ is
$$
                           C_p q\epsilon J^{51/100+7/20}
                               \le C_p q J^{-139/1000}.                     \tag{6}
$$
An estimate on individual squares in place of (4) would not vanish here.

At each fixed $u$ the resulting difference is precisely a lag-$J$ comparison in (5) with 2 as time. The row weights on $(z_1,t,z_3)$ are $w_{(z_1,u,z_3)}$, putting the factor $1/J$ **outside** this comparison in the sum over $u$. Denote their total absolute mass by $q_u$. Then $\sum_u q_u/J=q$ and the number of relevant $u$ is $O(J)$. Use (5) and Cauchy in the sum. Together with (6) and the initial comparison this gives
$$
                             \|V\|_p\le C_p(\sqrt q+J^{-13/100}).             \tag{7}
$$
This proves the first line of (2). For the second line move the shifted root to zero. Replace its connectors by the original dyadic rule to the **same** absolute bases, at cost at most (6) with bounded mass, now retaining $A_z$. The remaining weights are the signed difference of the two uniform boxes, with mass at most $C|\ell|_1/J$. Equation (7) proves (2).

## 4. Continuity after refining

For one of the norm or bounded radial readings, translate to every lattice point in four dimensions and interpolate multilinearly at inverse spacing $m$ with $J/m$ bounded above and away from zero. All these random functions are tight for local uniform convergence. Indeed for distinct grid points at distance at most $J$ the error term in (2) is bounded by $(|\ell|_1/J)^{13/100}$ with the full four-distance in the numerator. Larger displacements use the uniform moment. Within a mesh length interpolation costs at most a constant times the distance in mesh units times the adjacent increment bound, by varying one coordinate at a time. For longer displacements use neighboring grid points. This gives the physical $p$-norm modulus $C_p |x-y|^{13/100}$ on bounded boxes, with constants also depending on the scale ratios. Choose $p>400/13$. The union bound on dyadic neighbors in four dimensions gives a summable tail for any Hölder exponent below $13/100-4/p$, and chaining and tightness at the origin suffice. In any limit the additive error in (2) disappears at fixed displacements. Repeating the dyadic argument at arbitrarily high fixed moments gives a version locally Hölder for every exponent below $1/2$.

The support at fixed scale has nonzero physical extent. This continuity of smeared observables is not a construction of point fields or a proof of Euclidean rotation symmetry.
