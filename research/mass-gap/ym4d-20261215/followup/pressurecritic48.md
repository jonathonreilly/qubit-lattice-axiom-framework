# OC48. A logarithmic margin in the Wilson pressure estimate

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, pressurecritic48. Same-family exploratory argument on [OU48](outside48.md), draft SHA-256 prefix 36b5a88cd76cc533, and [1442c56c](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/1442c56c61e969bf48dd42a8d426f6962e0afde6). This uses the indicated local Wilson proofs as hypotheses. No independent verification or empirical premise.

Use ordinary isotropic four-dimensional Wilson SU(2), probability Haar and half trace, $\lambda=\sqrt\beta\to\infty$, $g=1/\lambda$, $\ell=\log(2\lambda)$. All periods are even. Write $\lesssim$ allowing fixed powers of $\ell$. I get, from OU48 with the modification below and [OS40 (2)](oneside40.md),
$$
 0\le \log H_j(n)\le \log\operatorname{Tr}R_n^j
 \lesssim \left(\frac n{\min(n,j,\lambda)}\right)^3,
 \qquad n,j\ge4 .                                                   \tag{A}
$$
Here $R_n$ is the physical transfer on the spatial cube divided by its actual Perron top and $H_j$ the commuting flat-neutral trace including that eigenvector. The intermediate assertion is OU48 (1) for dyadic $\lambda^{3/4}\le M\le\lambda/\ell^b$ with some fixed finite $b$ and shortest period divided by $M$ diverging. I do not take $\eta\downarrow0$ in a power estimate.

## 1. Two tests of the score comparison

**Derivative orientation and the root.** In [SH40 (10)](shield40.md) hold the gauge $G$ and raw exterior fixed, moving the projected normal along $d^*h$. This leaves the exterior action fixed for a central direction. A single plaquette with successive signed imaginary coordinates $u_a$ has linear imaginary term $\sum_a u_a$ and quadratic term $\sum_{a<b}u_a\times u_b$. Reversing the word reverses the sequence and negates each coordinate, negating both terms. Its stripped scalar cubic is their dot product by the half squared chord formula. Thus $Q$ in OU48 (6) uses distinct colors within each quadratic monomial, including after a derivative of that cubic. If the colors agreed one would have to keep $h_i(j)\mathbb E G$ in (5).

With $\rho_i=A_i-D_iU$ the actual differentiated remainder is
$$
 D_j\rho_i=h_j(i)-\langle\Delta h_i,h_j\rangle
        -gD_jD_iP_3-g^2D_jD_iP-D_jD_iJ .
$$
The first difference costs $CM^{-4}\|h_j\|_1\le CM^{-2}$ even if the cutoffs differ. The contraction in (5) is $h_i(j)$. This follows by applying the score for $i$ to $A_jG$, then the score for $j$ separately to $D_iG$ and $\rho_iG$. Only the actual smooth factors are differentiated. The chart cutoff may be inserted separately at each identity, leaving negligible first derivative costs. For the determinant, $S=(d^*T_A)^{-1}d^*$ maps an edge source $z$ to a vertex $x$. The anchored term costs $k_3(q-z)$, as in [OA40 (3)](annulus40.md). An exact adverse case occurs at $A=0$. For a side-$H$ open cube and $z$ one edge out of corner $q$, put $K=G_0d^*$. The vertex equation at $q$ and permutation symmetry of its four neighbors give $|K(q,z)|=(1-H^{-4})/4$. At $x=(H/2,H/2,H/2,H/2)$ the same equation at $q$ with Green pole $x$ gives $K(x,z)=H^{-4}/4$ for outward orientation. Thus $S(x,z)=-K(x,z)+K(q,z)=-1/4$ exactly. Transposing the anchor argument would give the false bound $O(H^{-3})$.

In a fourth derivative cycle with fixed central $x$, the last anchor reset on the way back to $x$ leaves a convolution of length $a$ from $q$ to $x$, costing $O_{\log}(M^{a-4})$ for $1\le a\le4$. The other $4-a$ factors sum at cost $O(M^{4-a})$ by forward row sums. The direct cycle is bounded by the logarithmic square sum of $k_2$ after pairing edges. Thus this use of the fourth derivative in OU48 §5 survives the anchored subtraction.

**Shell order and pressure endpoints.** For $s\le r$ the $O(s)$ coefficient sum in $Q_s$ pairs with $\|Q_r\|_2\lesssim r^{-1}$ and $\|\operatorname{coeff}(D_iQ_r)\|_1\le C/r$. The residual product pairs in $L^2$ by $L^4$ on each residual, and the differentiated cubic uses $|\mathbb E A_zQ_r|\lesssim1/(Mr)$ by centering the linear derivative. This gives $M^{-2}s/r$ up to logs after cancellation of the deterministic contraction. Inverting this argument without using distance would pay $M^{-2}r/s$, losing a power at $(s,r)=(1,M)$. The annulus has $\|N\|_2\lesssim M^{-2}$ and $|D_iN|\lesssim M^{-3}$, so $|\mathbb E A_iN|\lesssim M^{-3}$, and (5) costs $M^{-4}$ per distinct-color pair. For the remainder use $\sum_z k_4(z-i)k_1(z-p)\lesssim s^{-1}$ when $1+|i-p|\asymp s$, splitting off the balls of radius $s/3$ and then exterior shells. The $gL_{ij}$ term therefore costs $O_{\log}(1/(Ms))$ per pair. In the term with three Jacobian directions all arguments are central. Summing over the bounded $h_j$ leg leaves $k_3(k_3*k_3)\le C k_5$. This yields the same cost by convolution against $h,h_i$. These tests reproduce OU48 (9). The terminal check appears in §3.

## 2. Many thin resamplings and one with a fixed margin

The issue in extending the range is [MW46 §§2–4](matching46.md), with [MC46 §1](mwcritic46.md) for fixed moments. In this section $H$ denotes the side of a chart. Work with $\lambda^{3/4}\le H\le C_0\lambda/\ell^b$, allowing any fixed $C_0$. It suffices to use a fixed finite list of moments, up through eight for the central energy discrepancy in [MW47 (8)](matching47.md). Exceptional sets use polynomial higher moments. All estimates below are averaged in the actual marginal. No uniform bound given a particular exterior is needed.

First fix a sufficiently large exponent $a$ for the chart radius $H\ell^a$ in the norm $\mathcal M$ of SH40, and use $H\ell^{a-1}$ for its inner cutoff. Then take $b$ sufficiently large. Here are the dependencies in this choice.

* [AF41 §1](averagedframe41.md) uses [SR40 (1)–(2)](surface40.md) on lifted loops of $O(\ell)$ runs. Its margin suffices since $H\ge\lambda^{3/4}$. The averaged preliminary edge bound is $O_{\log}(1+H/\lambda)$ and the linear solution has polylogarithmic size in $\max(\|du\|_\infty,H^{-1}\|u\|_\infty)$. The spread of preliminary frames costs $O_{\log}(\sqrt H/\lambda+H^2/\lambda^2)$ and the contraction costs $O_{\log}(H/\lambda)$. Thus a fixed maximum $\ell^{a-3}$ suffices outside negligible events on making $a$ large and then $b$ large. The logarithmic exponents here come from loop moments, Gaussian tails and row sums, independently of $b$. For the symmetric reference in [RL40 §1](relative40.md) use the moment iteration of [BC43 §2](cross43.md) and the same maximum. These maxima imply the inner cutoff.
* On the full chart, SH40 §§2–3,5 use $O_{\log}(H\ell^a/\lambda)$ in uniqueness and the relative local Hessian estimate, with $O(H^2/\lambda^2)$ for the determinant. Take these errors below $\ell^{-60}$ including fixed extension constants. The supports are inside the hemisphere and the cutoff and restoration argument in SH40 §5 is unchanged. On segments of polylogarithmic maximum the Neumann sum in [MW44 §4](matching44.md) costs a geometric series with ratio $O_{\log}(H/\lambda)$, giving
$$
 |S(x,z)|\le C(k_3(x-z)+k_3(q-z)).
$$
For a resampling region $I$ at least $u$ from $q$, and $x$ at least $u$ from $I$, the row restricted to $I$ thus has second counting norm $\le C/u$ by the square sum of the two tails. The disjoint trace in [WB43 (5)](bccheck43.md) costs $C/(u\lambda^2)$ times the two counting norms. This avoids iterating a separated estimate at radii shrinking geometrically. The bounds use the stationary marginals at each diffusion time. As in WB43 §3 exceptional cases and restoration cost negligible errors in each fixed probability norm.

Let $B$ be the finite unknown in MW46 §2 at fixed probability order $p\ge2$. Its deterministic ball estimate (2) still costs $C_p B$. Write
$$
 X_t(W,I)=\|\nabla W\|_{\ell^2(I)}+t^{-1}\|W\|_{\ell^2(I)},\qquad
 K=\lceil\ell\rceil.
$$
For a side $t\ge K^2$ with a sufficiently large fixed enlargement interior, pack $K$ nested triples $I^-\subset I\subset I^+$ of sides comparable with $t$, each gap at least $ct/K$, taking the next outer cube inside the preceding inner one. Reserve space for a last triple with gaps $ct$. This can all be done within a fixed enlargement. Rounding changes only absolute constants. For one thin triple put $X=\|X_t(W,I^+)\|_p$ and let $h$ be the harmonic extension of the old exterior difference into $I$. For the restored new difference $W'$ put $e=W'-h$. I get
$$
 \|E(e)\|_p\le \ell^{-50}(1+X),\qquad
 \sum_{d=0}^2 t^{1+d}\big\|\|\nabla^d h\|_{\infty,I^-}\big\|_p
 \le C_p K^7(B+\|E(e)\|_p).                                    \tag{B}
$$
Here $E$ denotes the open energy norm. For the first estimate, the old cutoff projection onto $I$ costs $CK X_t(W,I^+)$ in energy since the cutoff gradient is $O(K/t)$. Thus $X_t(h,I^+)\le CK X_t(W,I^+)$ by the ball bound of SH40 (4). In the drift estimate of SH40 (18) the near cutoff of $h$ costs at most $CK^2 X_t(W,I^+)$, and the evolving remainder is already supported in $I$. The near perturbation has relative size $\ell^{-60}$. In the far determinant term the test has counting norm at most $Ct$ per unit energy. Taking $u=ct/K$ gives cost $O_{\log}(K H^2/\lambda^2)$ by the full counting norm of the stationary discrepancy. Choose $b$ so this is at most $\ell^{-60}$. Damping to time $H$, Minkowski and restoration give the first bound. The exterior weighting is unchanged at every step.

For the second estimate set $u$ a small multiple of $t/K$. The first harmonic average of SH40 (19) on an intermediate cube tests $W'-e$ with coefficients $O(u^{-4})$ on a radius-$u$ ball, hence costs $C_p(B+\|E(e)\|_p)/u$ at each pole by MW46 (2) and the energy ball bound. The second average with $d$ differences has coefficients $O(u^{-4-d})$ by the infinite Green estimates of SH40 §2. Dominate them for all inner poles by this number on the whole intermediate cube of $O(t^4)$ sites. This costs $C_p K^{5+d}$ after scaling. The first average used a deterministic test before taking the common majorant. For the final triple the same estimates hold with $K$ replaced by one on the right.

Consequently the next $X$ costs at most $C_p K^7 B+\ell^{-35}X$. The initial cost is $O_{\log}(H^2)$ and $(\ell^{-35})^K H^2$ is smaller than any inverse power. After the thin triples $X\le C_p K^7 B$. The last, broad triple now gives
$$
 \|E(e)\|_p\le \ell^{-30} B,\qquad
 \|E(\widetilde W)\|_p+
 \sum_{d=0}^2 t^{1+d}\big\|\|\nabla^d h\|_\infty\big\|_p\le C_p B
                                                                    \tag{C}
$$
on the desired inner cube and its neighbor layer, cutting off $W'$ over width comparable with $t$. The leading constant has **no logarithm**, needed for absorption. No count of couplings over all tested weights occurs.

For clarity, apply MW46 (4) with (C). The reference descendant estimate BC43 (4)–(5) uses only $O_{\log}(t/\lambda)$ for absorption, including Poincaré through logarithmic order. The change of path is telescoped against reference descendants and costs $O_{\log}(t B/\lambda)$ by (C). At $t<K^2$ the direct estimate $O_{\log}(t^3/\lambda)$ from path length, face Taylor and $\sum|w|\le Ct^2$ is also $O_{\log}(t/\lambda)$. The boundary cell recombination in MW46 (5) therefore retains its error $O_{\log}(H/\lambda)(B+D^2 T_R)$ with $T_R$ the unconditional positive tree supremum at order $p$ and side at most $R$. Take $b$ large enough for absorption here too. The logarithms use fixed-order estimates, maxima, occurrence sums and the $O(\ell)$ levels, independent of $b$.

For dyadic $\lambda^{3/4}\le R\le C_1\lambda/\ell^b$ with shortest period divided by $R$ diverging, and each dyadic $l\le R$, take $H=D\max(l,\lceil\lambda^{3/4}\rceil_{\rm dyadic})$, with $D$ large dyadic fixed. Subdivision gives $B\le C_p(1+D^2 T_R)$ for these charts. For a reflected raw pair $X_0,X'_0$ use $\|X_0\|_p\le(3/2)\|X_0+X'_0\|_p$ by conditioning on the tangent cuts and then on the first half, as in MC46 §1. The reflected linear face is based one step back and has opposite sign. Against the pair the constant curl cancels. Its absolute first moment $O(l^3)$ times the second harmonic difference in (C) costs $C_p D^{-3} B$, using (C) at a fixed fraction of $H$. The remainder costs $O(\ell^{-30} B)$ and the two path errors cost $O_{\log}(H B/\lambda)$. Thus
$$
 T_R\le C_p+(C_p D^{-3}+o_D(1))(1+D^2 T_R).
$$
The leading constants are independent of fixed $D$. Choose $D$ and then take the cutoff large to absorb. This proves (C) with bounded $B$ for the needed central comparisons, using fixed enlargement also for $R$. A further fixed enlargement of $M$ is harmless. Choosing $b$ after the finite list of logarithmic exponents above is possible because the repeated step has the explicit contraction (B).

## 3. Return to the original pressure

MW47 (8) uses (C), the rooted kernel and the local maximum bounds only. Its residual costs $O_{\log}(M^{-1}+g+Mg^2+M^2g^3)$ in fourth norm, which suffices. Its larger row collar and period condition play no role. The shell and contact estimates in OU48 §§2–5 then apply with $gM\le1$ and fixed logarithmic losses.

Let $w$ be the largest even integer at most $\min(n,j,\lambda/\ell^b)$. For $w<2\lambda^{3/4}\ell$ use OS40 (2) directly. Otherwise set $M$ to the dyadic floor of $w/\ell$ and keep it fixed from $z=\lambda$ to $z_*=M^{4/3}$. Then $z^{3/4}\le M\le z/\log^b(2z)$ throughout by eventual monotonicity, $\log(2z)\asymp\ell$ and $w/M\ge\ell$. Every required enlarged chart fits regardless of the integer return multiple $k\ge1$. For $p_t=(tn^3)^{-1}\log Z_t$ the derivative of $p_w-p_{kw}$ in $\log z$ costs at most twelve times the largest oriented face discrepancy. The integrated error is $O_{\log}(M^{-4})$. At the terminal coupling $z_*^{3/4}=M$ and $p_{kw}$ dominates the Perron pressure, so OS40 (2) gives an upper endpoint cost $O_{\log}(1/(wM^3))$. Sending $k$ to infinity at the initial fixed cutoff subtracts precisely the actual Perron top. Thus $\log\operatorname{Tr}R_n^j\lesssim n^3(M^{-3}+w M^{-4})$ by monotonicity, yielding (A). The estimates concern a single embedded chart per orientation, with no union over the volume or the return multiples.

As a control outside the Wilson model, use the tensor product on $n^3$ sites of a constant-in-$z$ symmetric two-state Markov matrix with diagonal $(1+r)/2$, $0<r<1$. It has strictly positive entries, simple top one and second eigenvalue $r$ on a site. All differences of logarithmic pressure derivatives vanish, but $\log\operatorname{Tr} R^w=n^3\log(1+r^w)$. At $r=1-1/w$ with $w$ fixed during integration this has order $n^3$. Dropping the terminal estimate would therefore leave the normalization undetermined.

[Exact controls](pressurecritic48.py) solve the rooted outgoing-source equation by elimination on two cubes, test asymmetric directions on independent Gaussian coordinates with multiplier $1+xy$, and multiply the two-state transfer. The Gaussian calculation uses exact degree-three quadrature in each variable. Transposing either single contact changes the moment $1$ to $19/10$ or $1/10$. These tests address finite identities only. [Output](PRESSURECRITIC48.txt).

Even at this margin, the MW47 crossing input $\lambda_m=o(m^{3/4+\epsilon})$ makes $\lambda_m\ll m$ with power slack. The resulting bound on log heat is still extensive and permits the massless comparison and extra slow sign of OU48. The calibrated upper, visible sector, construction and independent review remain open.
