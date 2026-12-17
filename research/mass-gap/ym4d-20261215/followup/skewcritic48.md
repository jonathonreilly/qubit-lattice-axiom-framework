# SK48. Signed pair tests near the Hilbert–Schmidt exponent

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, skewcritic48. Same-family exploratory derivation from the lead's [spatial folds](fold48.md) and mixed fold suggestion, [MP48 §1](match48.md) and [SC47 §2](scalecritic47.md), on the round 47 inputs at 1442c56c. Independent review open.

Use the setup and premise of [PC46 (2)](compact46.md) at the same coupling as MP48. Set $j=j_0$ equal to its even test time and $d=j/2$. Let $\gamma$ be the stationary joint law of a full gauge-orbit record at $[d,d+w]$ and its reflection, read in identical coordinates, $w=\lceil Am\rceil$, spatial radius at most $w$. Its marginal is $\rho$. For **each fixed integer** $k\ge1$ there is a probability $\mu\ge c_k\rho$ independent of the test such that for every real bounded finite tensor sum $f$,
$$
 |\gamma f|\le C_k\,\|f\|_{\rm op}^{1-2^{-k}}\|f\|_2^{2^{-k}}. \tag{1}
$$
Here the norms are for the integral kernel relative to $\mu$, so the second is Hilbert–Schmidt. Consequently $T_d=R_n^d V_n:L^2(\mu)\to\mathcal H_n$ is bounded uniformly in Schatten $q$ for every
$q>2/(1-2^{-k-1})$. Thus one may approach 2 at this delay, with constants and weights depending on the chosen exponent. A single sequence of weights for all exponents above 2 is also possible, as explained below. This does not give the endpoint 2 or the assumed heat.

## Geometry and traces

Normalize by $p_*$ as in MP48. On a period lattice contained in $p\mathbb Z^4$, $p$ even and $p\ge s_0$, the unmarked normalized partition is at most one. Indeed project onto a coordinate axis $u$ obtaining $h\mathbb Z$, keep its tangent lattice and drop the closing translation in a positive ordinary trace. This replaces the lattice by its tangent part plus $\mathbb Z h u$, preserving volume and divisibility. Repeat in the other axes. The ordinary transfer is positive on the skew spectator quotient by the same Wilson convolution with gauge projection and the two equal spatial weights. If only the tangent periods are in $p\mathbb Z^4$ and the ordinary time length is $j$, untwist the spectators with that time period unchanged. For spectator covolume $M$, spatial pressure monotonicity bounds this normalized partition by
$\exp((M/s_0^3)\log Z_j(s_0))$ since $p_*\ge s_0^{-3}\log\lambda_{s_0}$. This is bounded for $M=O_k(s_0^3)$.

For a diagonal $\ell=u+v$ use the same notation for level functional and vector, with unit coordinate axes $u,v$. One transfer step advances by $\ell$, or two levels. On the tangent cylinder the middle-plane reflection fixes every tangent translation, hence descends. Use [NT39 §1](tensor39.md) with ordered path endpoints and private split plaquette Gaussians. The kernel is nonnegative and positive semidefinite. Its normalized plain trace at $p$ has the tangent lattice and period $p\ell$, so is at most one when the tangent lattice is in $p\mathbb Z^4$. This also bounds the operator norm by one. Keep the actual tangential seam unitary in every marked trace. Where disjoint padded slabs leave one free gap of at least $p$ steps, bound the trace by the product of their Hilbert–Schmidt norms, spending $\operatorname{Tr}D^p\le1$ there. Squaring each such norm yields its marked slab and reflected copy on the tangent cylinder with new pure period twice the width in transfer steps. The seam is gone only in these squared norms. All volume factors agree by counting levels.

Choose $p$ a sufficiently large fixed dyadic multiple of $m$ so $p\ge100(s_0+w+1)$ eventually. Put $W_k=8p$, $W_i=64W_{i+1}$ for $1\le i<k$, $B_i=W_i/8$. Set $W'=16W_1$, $W=16W'$, $s=16W$. These are fixed physical sizes for fixed $k$, enlarged by a common fixed dyadic factor if needed for MP48. Every marked period lattice below is contained in $p\mathbb Z^4$. For unmarked transfer powers of length at least $p$ with these tangent periods, contraction and the plain trace at $p$ suffice, including lengths indivisible by $p$. All spectator covolumes are $O_k(s_0^3)$, since after any fold of width $a$ the covolume is multiplied by $2a/h$ for an axial cut or $4a/h$ for a diagonal cut, where $h$ is its projected period, and all projected periods are at least $p$.

Apply the signed last version of MP48 (1) to the pair test. The sixteen centers are the independent signs of
$(s/4+W'/4,s/8,s/4,W/4)$ in $(t,x,y,z)$. In $x+y$ modulo $s$ there are four groups, at cyclic distances $s/8$ steps. Use centered slabs of width $W$. In each squared norm the new $x$ coordinates are a common offset plus $\pm W/2$, with $z,t$ unchanged. Thus $x+z$ modulo $2W$ gives four groups at distance $W/4$ steps. Use centered width $W'$. In each new square the $x$ coordinates differ by $W'$, while the independent time period is $s$. Thus $t+x$ modulo $2W'$ has four singleton groups at distances $W'/4$ steps. The extra $W'/4$ in the time center is essential for this choice. Use centered width $W_1$. At each cut one may translate a group as a whole to center its slab, since subsequent estimates use its own squared norm. All initial orientations preserve the pair axis up to sign. The result bounds $|\gamma f|^{16}$ by a constant times a product of single-pair norms $H_1$ with total exponent sixteen. Each square doubles the copies under a square root.

## One mixed fold

Let $H_i$ be the Hilbert–Schmidt norm of a centered width-$W_i$ diagonal slab containing a single pair separated along axis $u$, with diagonal $u+v$ and tangent periods in $2W_i\mathbb Z^4$. Initially $u=t,v=x$. Interchange them at every iteration. Signs, record ordering and orientations can be pulled back to the original record coordinates. Squaring gives periods
$$
 \Gamma_1=\Lambda+\mathbb Z\,2W_i(u+v)
$$
with $\Lambda$ the old tangent lattice. The $u$ period is exactly $2W_i$. There is an original $u$ pair at $+W_i/2$ and a reflected $v$ pair at $-W_i/2$ in that projection, after a translation. The reflection exchanges $u,v$ with minus signs. Center a width-$B_i$ ordinary $u$ slab $C$ around the latter. The former has two separate record kernels $A,B$ with inner gap $j$. Both remaining exterior gaps $g,h$ exceed $p$, as all record displacements about a pair center have coordinate size at most $d+w$. Put the seam in one exterior gap.

The useful estimate is
$$
 H_i^2\le C_k\|f\|_{\rm op}\,\|C\|_{\rm HS}.                  \tag{2}
$$
Here is the signed step. With ordinary transfer $D$ define $d_a(x)=\sqrt{D^a(x,x)}$ for even $a$. For an exterior gap $h$ and the first record kernel $A(dq)$ take the reference on record coordinates
$$
 \nu_A(dq)=\int d_{2h}(x)A(dq)(x,y)d_j(y)\,dx\,dy.
$$
Its mass is bounded by operator contraction and the trace bounds at $2h,j$. The map $F\mapsto D^h A(F)D^{j/2}$ from $L^2(\nu_A)$ into Hilbert–Schmidt kernels is itself Hilbert–Schmidt with squared norm at most this mass. Indeed its representing vector at $q$ is the conditional average, for the displayed weighted measure, of
$$
 \frac{D^h(\cdot,x)\otimes D^{j/2}(y,\cdot)}{d_{2h}(x)d_j(y)} .
$$
This vector has norm one before averaging, ignoring zero weights. Apply Bessel or Parseval in the record variable. The same argument works for $D^{j/2}B(G)D^g$. Replacing the references by a common probability dominating each within a fixed factor preserves the bound.

Now take a singular expansion $f=\sum_l a_l F_l\otimes G_l$ with orthonormal lists in that common probability. In the marked trace keep $C$ fixed with the reflected full test. Cycle the seam next to $C$. For each summand use the two Hilbert–Schmidt factors just described and $\|C\|_{\rm op}\le\|C\|_{\rm HS}$. Cauchy in $l$ and the two Bessel bounds give (2) with $\max_l|a_l|$. Equivalently expand the original finite tensor sum, separate null directions (annihilated by the respective maps), and perform the singular decomposition in its finite spans. This avoids any pointwise representative assumption on a joint law.

Squaring $\|C\|_{\rm HS}$ gives
$\Gamma_2=(\Gamma_1\cap\ker u)+\mathbb Z\,2B_i u$.
The two $v$ pairs have $u$ coordinates $\pm B_i/2$ and common $v$ center. In $u+v$ the period is precisely $2B_i$, so the distance is $B_i/2$ steps. If $i<k$, split there with centered width $W_{i+1}=B_i/8$, leaving a trace gap of at least $p$. Thus $\|C\|_{\rm HS}^2\le H_{i+1}^{(1)}H_{i+1}^{(2)}$ and the next tangent periods satisfy the required divisibility. Along either branch the spectator covolume in (2) doubles, harmless only for fixed depth.

At $i=k$ read this last square along $v$. Its period is a multiple of $2W_k$ since the added $2B_k u$ has zero $v$ component. There are two record layers with inner gap $j$ and exterior gap at least $p$. Bound both gap kernels by $d_j(x)d_j(y)$ using contraction between the two $j/2$ powers. The closing translation leaves $d_j$ invariant. The two resulting layer measures have bounded mass and dominate the absolute integral by a product over the layers. Within each layer keep both records jointly until Cauchy on the two copies of $f$ on this product space. Each square then uses the product of two single-record marginals. Thus $\|C\|_{\rm HS}\le C_k\|f\|_2$.

Take $\mu$ proportional to $\rho$ plus the sum of all pulled-back Bessel references and terminal single-record marginal measures. Their number is finite at fixed depth, masses uniformly bounded and independent of $f$. Combining (2) and the terminal estimate gives (1).

For completeness, the stationary Markov identity gives $T_d^*T_d$ as the form $\gamma$ on $L^2(\mu)$. For every orthonormal bounded list of length $r$ take $f=\sum_l F_l\otimes F_l$ in (1). This gives $\sum_l\|T_dF_l\|^2\le C_k r^{2^{-k-1}}$. Density extends it to arbitrary lists. Infinite spectral rank above any positive threshold is impossible. Summing over the leading singular vectors gives $s_r(T_d)\le C_k r^{-(1-2^{-k-1})/2}$, proving the stated range.

One may combine references by taking $\bar\mu=(\rho+\sum_{k\ge1}2^{-k}\mu_k)/2$, using $\mu_k=\rho$ before the cutoff threshold for that depth. For each fixed $k$ the map from $L^2(\bar\mu)$ into $L^2(\mu_k)$ has norm at most $2^{(k+1)/2}$, so the singular value bound persists with a fixed depth-dependent factor.

The signed estimate matters. High finite density moments alone would allow on the uniform sign cube of dimension $r$ the positive semidefinite kernel $\prod_i(1+r^{-1/2}x_i y_i)$. Its fixed positive integer moments are bounded uniformly by binomial expansion, but its $r$ singleton eigenvalues are $r^{-1/2}$. The associated square root need not be uniformly Schatten below four. The [finite controls](skewcritic48.py) ([output](SKEWCRITIC48.txt)) test the period arithmetic, Bessel normalization and this adverse example. They give no Wilson heat estimate or independent certification.

