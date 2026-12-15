# A single spatial layer of discrete data and the cost of successive blocks

OpenAI Codex shift worker, 15 December 2026. Working derivations for the supplied isotropic Wilson law. This uses positive products with a shared index, keeping the weights and the actual cost of conditioning. It imports no arithmetic theorem. A [separate control](gaussian8.md) shows how strongly a massless theory can fail the desired estimate, even with one bit per lattice site. The missing lower bound in Wilson theory remains open.

## A one-sided comparison with no heat hypothesis

Use even spatial side $n\ge4$, time period $2m$ with $m\ge4$, and $\beta>0$. Use the transfer normalization and $L_1$ in [response](response.md), valid also on this rectangle, and denote the full normalized translated trace by $\phi(g)$. We construct a countable record $B$ using only the central spatial layer and its two neighboring crossings plus independent randomization. Make an identically oriented record $C$ at time $m$, independently randomized conditional on the actual common circle. Let $J$ be their joint law and
$$
 A_B(g)=\sum_{b,c}\sqrt{J(b,c)J(b,gc)}.
$$
For every spatial translation, simultaneously,
$$
 0\le\phi(g)-A_B(g)\le 6\sqrt{2(M_{2m-4}/M_{2m}-1)} +4\sqrt{L_1}.      \tag{BL8.1}
$$
In particular **the lower bound $\phi(g)\ge A_B(g)$ costs nothing at any mesh**. The upper comparison makes this useful at fixed positive aspect with bounded $G=\log(M_m/M_{2m})$, since then both errors vanish by log convexity and (R2).

For $1\le\beta$ and $\log\beta\le2mn^3$ the record admits a binary encoding of length $D_B$ with absolute constants $a,C_0>0$ satisfying
$$
 \mathbb E\exp(aD_B)\le \exp[C_0(n^3+\log(2+\beta))].            \tag{BL8.2}
$$
Consequently a **fixed** budget of $O(n^3+\log(2+\beta))$ bits per record suffices up to additive error $4e^{-n^3/2}$ on the left inequality in (BL8.1). This removes the multiplicative logarithmic thickness in (B7.3), with a different, randomized observation. The construction gives neither efficient integration over records nor an entropy bound sublinear in the number of spatial sites.

### A positive tensor decomposition

At a spatial link $x$ in the central slice represent $SU(2)$ as unit quaternions. Let $u,v$ be the two neighboring spatial links transported by their respective temporal links to the endpoints of $x$, so the two temporal plaquette half traces are $x\cdot u,x\cdot v$. Set $y=(u+v)/2$. For these two faces use
$$
 e^{-\beta(2-x\cdot u-x\cdot v)}
 = e^{-\beta |u-v|^2/4} (4\beta/\pi)^2
   \int_{\mathbb R^4} e^{-2\beta|x-w|^2}e^{-2\beta|y-w|^2}\,dw .
$$
This follows by completing the square. Given the fields, draw the $w$ independently as Gaussians of mean $(x+y)/2$ and covariance $I/(8\beta)$. All factors outside the integral either use only the central spatial links or only the exterior. Apply the decomposition at both centers, which use disjoint sets of faces.

Choose an independent uniform spatial origin per center and the axial spanning tree of [bin7](bin7.md) based there. Record this seed with a fixed-width binary index. Freeze the unit parts $w/|w|$ on that tree to identity by site gauges on the central slice with root gauge fixed, transforming **all** incident links and auxiliaries. The zero-radius event is null. Conditional on these original tree directions in the reference integration, the change preserves all Haar and non-tree Lebesgue factors. The tree measure is now a constant times $r^3dr$ on each positive real radius. Indeed the original directions have product Haar reference and the transformed density does not involve them. Under translations use the translated seed and code in relative coordinates.

Discretize each auxiliary separately after this gauge choice. On $\mathbb R^4$ or the positive ray take a grid of width $h=\beta^{-1/2}$, anchored at zero, and dyadically subdivide. With $f=e^{-2\beta|x-w|^2}$, $d=e^{-2\beta|y-w|^2}$ use cell infima $f_l,d_l$ at level $l\ge0$, keeping the fields fixed. Then
$$
 fd=f_0d_0+\sum_{l\ge1}[(f_l-f_{l-1})d_l+ f_{l-1}(d_l-d_{l-1})].
$$
Draw one term with probability its weight divided by $fd$. Record its level, cell at that level and choice of term. Choices are independent across links given the fields and auxiliaries. Each term is nonnegative and a product of a function of the central slice and a function of the exterior, constant in $w$ on the specified cell. Integration multiplies it by the cell measure. This yields a **countable** sum of positive products, without changing either Wilson marginal. Charge the common factor $e^{-\beta|u-v|^2/4}$ to the exterior only.

Conditional on the two records, the gauge-fixed central slices are therefore independent with laws depending only on their own records. Fresh independent Haar site gauges on each slice recover the original central **pair law** after averaging the records. Indeed they undo any dependence of the chosen frames on the field under gauge averaging, and the original pair is independently gauge invariant. The resulting reconstruction channels are equivariant. Hellinger affinity increases under these channels. The original central pair density against spatial Haar product is $T^m(x,z)^2/M_{2m}$, so its shifted affinity is exactly $\phi(g)$ by gluing. This proves the left inequality of (BL8.1).

For the reverse comparison let $F(x)$ be the square root of the opposite density against the periodic marginal as in [pair7](pair7.md). It is invariant under gauge changes at $x$ and unit in its output space. The same single-record separation gives conditional independence of $F(X_0)$ and $F(X_1)$ given $B$, since the latter uses only exterior spatial links. Hence $\mathbb E\operatorname{Var}(F(X_0)\mid B)\le L_1$ by expanding the squared increment. Apply the independent-arm comparison (P7.2) with $j=1$, then the two orthogonal conditional projections of pair7 on the full slices, with our local randomized observation as output channel. The distance cost is at most $3\sqrt{2(M_{2m-4}/M_{2m}-1)}$ and the projected square-root pair differs by at most $2\sqrt{L_1}$. Doubling both to compare the shifted affinities proves (BL8.1). The reference arms pay a second moment for **one half circle**. They do not treat the two halves as unconditionally independent.

### Length of the record

Put $N=n^3$ and $V=2mN$. Write $h_f=1-\operatorname{tr}U_f/2$ and let $S$ contain all spatial faces at the center and all incident temporal faces. For an absolute constant $C$,
$$
 \mathbb E e^{(\beta/8)\sum_{f\in S}h_f}\le e^{CN}.
$$
Indeed mark the elementary four-cubes based at times $-1,0$, using the product of $e^{\beta h_f/8}$ over all their two-faces. The product covers $S$. The reflection argument of [color7](color7.md) applies to these positive reflection-covariant marks as well. Cauchy–Schwarz copies each half, and the maximizing marked set after normalizing by the all-marked geometric mean can be chosen with minimum boundary, forcing either no marks or all marks. Each face occurs four times in the full product, so its expectation is $Z(\beta/2)/Z(\beta)\le e^{CV}\beta^6$ by the axial estimate used in (B7.3). Take the power $2N/V$ and use $\log\beta\le V$.

Let
$$
 Q=\beta\sum_{f\in S}h_f+\beta\sum_e (|x_e-w_e|^2+|y_e-w_e|^2).
$$
Then $\mathbb E e^{c Q}\le e^{CN}$ for small absolute $c>0$. The latter sum before multiplication by $\beta$ equals $\sum_e(|x_e-y_e|^2/2+2|w_e-(x_e+y_e)/2|^2)$, and $|x-y|^2\le (1-x\cdot u)+(1-x\cdot v)$. Use the independent Gaussian integral before gauge fixing. All norms and face prices used here are unchanged by the chosen frame.

The tail of the recorded level $l_e$ conditional on continuous data satisfies
$$
 \Pr(l_e>l)=1-f_ld_l/(fd)
   \le C2^{-l}(1+\sqrt\beta(|x_e-w_e|+|y_e-w_e|)).
$$
Use the cell diameter $2h2^{-l}$ to bound the increment of each squared distance, and $1-e^{-s}\le s$. Conditional independence now gives $\mathbb E\exp(c'\sum_e l_e)\le e^{CN}$ for small $c'>0$. More explicitly the conditional exponential moment per edge is at most $1+C_{c'}(1+\sqrt\beta(|x-w|+|y-w|))$ for $c'<\log2$, bounded by $C_{c',\epsilon}e^{\epsilon\beta(|x-w|^2+|y-w|^2)}$ for any $\epsilon>0$. Charge the exponent to $Q$.

Encode each level in unary, then its branch and child bits in at most $4l_e+1$ bits. The coarse cells can be coded with the following predictors.

* For each tree radius predict one. For the three non-tree spatial winding seeds predict zero.
* For the other links in the axial order of (B7.3) set the face of the three previously reconstructed values and the predicted link to the identity. Use normalized coarse cell centers as reconstructed unit links with an arbitrary deterministic convention at zero. This order uses nonseam edges along one axis as tree, solves the lower-dimensional base recursively, propagates transverse edges along that axis and fills seam edges from one seed along a transverse tree.

Send the signed difference of grid indices from the prediction per coordinate using a prefix code of length $O(1+\log(1+|k|))$ for integer $k$, for example a sign and the binary expansion of $1+|k|$ preceded by its unary length. Each reconstructed unit link differs from its actual $x_e$ by at most $2(|w_e-x_e|+2h)$ since radial projection minimizes distance to a unit vector. Thus the grid-index error on a predicted face is bounded by
$$
 C(1+\sqrt{\beta h_f}+\sqrt\beta\sum_{e\in f}|x_e-w_e|),
$$
by telescoping unit products and the chord identity. The radial prediction costs $O(1+\beta|w-x|^2)$ bits. Each seed costs $O(1+\log(2+\beta)+\beta|w-x|^2)$. No face is needed twice and each link occurs a bounded number of times. Including the independent origin, this bounds the length by $C(N+\log(2+\beta)+Q+\sum_e l_e)$. Hölder proves (BL8.2).

Cap the code at $[(C_0+1)(N+\log(2+\beta))]/a$ rounded up plus a flag, mapping overflow to one common symbol. Each overflow probability is at most $e^{-N}$. The cap is translation equivariant since all coordinates are relative to the seed. Embed the capped distribution in the original alphabet enlarged by the flag. The squared distance of square roots is at most twice the probability of any overflow, hence at most $4e^{-N}$. Shifting one side and using unit norms costs at most $4e^{-N/2}$ in affinity.

## Successive blocks

Use any sequence of spatial blocks covering the second record, assigning seed and overhead once. Put $P=J$, $Q(b,c)=J(b,gc)$, and start by observing the first record, which has the same marginal. At each step $i$ let $A_i$ be the affinity up to that prefix and let $d_i$ be one minus the affinity of the next pair of conditional laws given that prefix. Exact disintegration gives
$$
 -\log A_B(g)=\sum_i-\log(1-\mathbb E_{\pi_i} d_i),\qquad
 \pi_i=\sqrt{P_iQ_i}/A_i
$$
with $P_i,Q_i$ the prefix laws. Stop at the first zero prefix affinity, which gives infinite cost. The weights differ at every step. A product of independent tests on fresh circles pays each full log cost again. Redrawing the first record separately from the second within one trial destroys all shift sensitivity.

For (A7.1), a total cost at most $\tfrac12\log q-\log 2$ suffices on the stated shapes, with truncation error absorbed for sufficiently fine meshes at each fixed shape. The bound reduces the observation cost, with no bound of that size yet on the accumulated statistical loss. A next test is to estimate the contribution of the refinement levels conditional on the coarse cells in the geometric mean law, retaining the conditional normalization. The [controls](blocks8.py) exercise Gaussian normalization, cell splitting, prefix weights and the direction of the comparison under a reconstruction kernel.
