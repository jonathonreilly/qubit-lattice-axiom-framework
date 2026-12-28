# AF235. Coherent force exclusion on the Wilson resolvent

28 December 2026 UTC. Use [FK235](kernel235.md) and the [SB235](bianchi235.md) operator on the actual [RG233](resolvent233.md) sequence, under the small-deficit hypotheses of HH234.

## Exclusion of a coherent alternating force on the actual resolvent

Use the original logarithmic fields of the preceding signed calculation. For each output link $i$ choose any $l$ free links $J_i$ and left coordinates $\xi_{ij}$ of norm at most one depending measurably on the field **off all of** $J_i$. There is no separation requirement within or between lists. Then for
$$
 R_i=\sqrt\beta\sum_{j\in J_i}\xi_{ij}\cdot\nabla_j V,
 \qquad M=E\sum_i R_i^2 |v_i|^2,
$$
one has
$$
 M\le24lW+2\sqrt{Ml/\beta}\,\|\nabla v\|\le C l W .
$$
Indeed condition on the unselected links. The vector with components $\xi_{ij}$ on those selected and zero elsewhere has zero Haar divergence along the selected links, and its flow is a product geodesic. Apply integration by parts to $R_i|v_i|^2$ along this vector. Its derivative of $R_i$ is $\sqrt\beta B[\xi_i,\xi_i]$. Use $\|B\|_{\rm op}\le24$ and Cauchy on the derivative of the squared norm, then sum over $i$. The last estimate follows by solving the quadratic inequality and using $\|\nabla v\|^2=O(\beta W)$ from RG233. The same proof applies to every Hodge band vector through $\beta$, with deterministic parallel output weights if the weighted derivative bound holds.

In a free cube of side $r$ sites take the internal direction 1 links except the line at one fixed transverse coordinate triple. The unselected edges connect the cube, with transverse paths on slices joined by this line. Thus $l=(r-1)(r^3-1)$. Transport the direction 1 forces at their sources to one root by fixed paths of unselected links, multiply by $(-1)^{x_3+x_4}$ and sum. Each of the three root components after scaling by $\sqrt\beta$ is allowed in the bound above. At the checkerboard all transports preserve $\mathbf k$. The component of each such force before scaling along $\mathbf k$ is
$$
 (-1)^{x_3+x_4}\big(4\sin(2\delta)+4s^3 c\big).
$$
Indeed the two incident faces in each of 13 and 14 contribute one sine each. The two incident 12 terms together differentiate $2\sin^2\theta\,s^2$ at $\theta=\pm\delta$, as the two direction 1 angles are equal and their two separate derivatives sum to this common variation. Thus the scaled vector sum exceeds $l$ in norm for large $\beta$, also on gauge translates.

For the event $E_i$ of exceeding $l$ in an assigned cube, even without any prescribed angles, $E\sum_i1_{E_i}|v_i|^2\le C W/l$. Therefore $\beta E\sum_i1_{E_i}|v_i||(Bv)_i|\le C\beta W/\sqrt l=o(W)$ when $r/\sqrt\beta\to\infty$. This excludes the coherent force from the full signed test on those sizes. The nonlocal face projection is a different test. No estimate on that projection follows by moving the indicators through it.


For fixed smooth $\chi$ there is also a direct estimate on the filtered term. The Chebyshev expansion gives $\|\chi(\mathcal A)h\|_\infty\le C_\chi$ pointwise in the supremum over output entries. Indeed the entries of $h$ have magnitude at most one, and each row of $T_n(\mathcal A/32-1)$ has $O((1+n)^4)$ entries each of magnitude at most one. Assign a cube and its event to each output face. Since $|Z_{p,c}|\le C\sum_{i\in p}|v_i|^2$, the force bound with bounded repetition of anchors gives
$$
 \beta E\sum_{p,c}1_{E_p}|(\chi(\mathcal A)h)_{p,c}|\,|Z_{p,c}|
                 \le C_\chi\beta W/l=o(W)
$$
for $r/\beta^{1/4}\to\infty$. This inserts events on the $Z$ side only and does not apply to the exact kernel projector or uniformly to shrinking spectral windows.


**Decision.** The exact alternating example survives the deterministic comparisons but exhibits a large coherent force. Seek cancellation on fields without this coherence. The physical estimate remains open. [Finite controls](force235.py) check the example and force derivative. Same-lineage only.
