# OC207. A single ordinary period, two samplers and a hidden selector

26 December 2026 UTC. Work on the exact action, transfer, geometry, bit $f$ and harmonic cutoff of [FC206b §§1–2](cap206b.md). Let $Z_t=\operatorname{Tr}R^t$, $G_t=\log Z_t$, $K=R^{B/2}$, $\nu(x)=R^B(x,x)/Z_B$. Use any deterministic spatial-link order. [ST134 §1](stopped134.md) compares a clipped cost with the total heat defect. The following logarithmic comparison works also when $G_B$ diverges. It avoids the long completions in [LP206b (6)](paths206b.md). Both current forecasts use the **same ordinary period** $B$.

## 1. One fixed cap and two possible histories

Use the laws
$$
 P(x,y)=K(x,y)^2/Z_B,\qquad H(x,y)=\nu(x)\nu(y).
$$
One may sample the antipodes of one circle, or the rows from two independent circles. Read $Y$ first. At each link of $X$ compare the two ordinary forecast densities
$$
 a_i=p(X_i\mid X_{<i},Y),\quad b_i=p(X_i\mid X_{<i}),
 \quad s_i=(a_i(f)-b_i(f))^2,\quad S=\sum_i s_i .
$$
Here $p$ denotes $P$, and $b_i$ is also the forecast under $H$. The forecasts stay fixed whichever law is sampled. Set $F_W=-\log E_W e^{-S}$, $u=F_W/N$, $W=P$ or $H$. With $k\ge24e\beta$, $\eta_k=[2(6e\beta/k)^k]^2$,
$$
 \frac{u}{6}\le\frac{G_B}N\le C\min\{
 e^{12\beta}(k^4 u+\eta_k),\ \beta(k^2\sqrt u+\sqrt{\eta_k})\}.            \tag{1}
$$
The upper also holds for **any** $u\ge F_W/N$, in particular $E_WS/N$. For $P$ one has the further estimate
$$
 2 E_P S\le I_P(X;Y)\le G_B+\frac{B}{2}(G_{B-2}-G_B).              \tag{2}
$$

**Proof.** Write $W'$ for the other law, $L=\log(W/W')$ and $D_i=\int(\sqrt{a_i}-\sqrt{b_i})^2$. The affinity $A=E_W e^{-L/2}$ is between $e^{-3G_B/2}$ and $e^{-G_B/2}$ by [ST134 §1](stopped134.md). Indeed pair $K/\sqrt{Z_B}$ with $\sqrt\nu$ on both sides. For the lower, the latter dominates the positive unit Perron function divided by $\sqrt{Z_B}$ by the spectral diagonal. The upper uses the operator norm.

The likelihood starts at one on $Y$, then multiplies by the ratios of the current forecasts. The conditional expected inverse square root of each factor equals $1-D_i/2$. As $s_i\le D_i$ by Cauchy on the difference of square roots and the total variation bound for a bit, iteration gives $E_W e^{-L/2+S/2}\le1$. Apply Hölder to $e^{-L}, e^{-L/2+S/2}, e^{-S}$ with weights $1/4,1/2,1/4$. This gives $A\le e^{-F_W/4}$, proving the lower in (1).

Set $t_i=\int(a_i-b_i)^2$. For either pair $(q,U)$ below one has $E_W e^{qL-U}\le1$,
$$
 (1,e^{12\beta}\sum_i t_i),\qquad ((24\beta)^{-1},C\sum_i\sqrt{t_i}).
$$
Indeed write $p,h$ for the next densities under $W,W'$ in that order. Both are mixtures of the ordinary six-staple law with parameter norm at most $6\beta$, hence lie in $[e^{-12\beta},e^{12\beta}]$. For the first bound use $\int p^2/h=1+\int(p-h)^2/h$. For the second, subtract $h$ inside $\int p^{1+q}h^{-q}$. The derivative in $p$ is at most $(1+q)e^{24q\beta}$, and $\|p-h\|_1\le\sqrt{t_i}$. Iterate the conditional bounds. For any $\xi\ll W$ of finite entropy, Jensen applied first to this inequality and then to $A$ yields
$$
 q G_B\le (1+2q) D(\xi\Vert W)+E_\xi U .                            \tag{3}
$$

At fixed $X,Y$ let $\alpha_i$ average $s_i$ over cap centers and set $J=\sum_i\alpha_i$. Under a common vertex gauge transformation of $X$ alone both forecasts transform at once, moving the cap center by the relative endpoint gauge. Both $P$ and $H$ are invariant. The spanning-tree Hölder argument of [LP206b (3)](paths206b.md) gives $E_W e^{-S}\le E_W e^{-cJ}$ with $c=r(1-e^{-1/r})$, $r=(s^3-1)/(3s^3)$, since here $0\le s_i\le1$. Indeed on each tree the relative gauges are independent Haar, so each factor costs at most $1-(1-e^{-1/r})\alpha_i$. The geometric mean over translated and axis-permuted trees uses every edge with frequency $r$. Use $d\xi/dW\propto e^{-cJ}$ in (3), so $D(\xi\Vert W)+c E_\xi J\le F_W$.

The [single-radius calculation of FC206b (3)](cap206b.md) applies to the signed density $a_i-b_i$. Its degree $l\ge1$ multiplier has magnitude at least $c'/(l+1)^2$ and the constant vanishes. The two Taylor tails cost at most $4\eta_k$ together in squared norm. Hence $t_i\le C k^4\alpha_i+4\eta_k$. Substitute in (3) and apply Cauchy to the second choice to prove (1).

For (2), the chain rule gives the sum of $E_P D(a_i\Vert b_i)$. Each conditional cost is at least $2s_i$ by grouping the cap and its complement, then using the second derivative $1/[x(1-x)]\ge4$ of binary negative entropy. To prove the upper without any dimension factor use the strip method of [GA30 (3)](activation30.md), now with scalar kernels on the product probability $H$. For $0\le\Re z\le1$ put
$$
 U_z(x,y)=\frac{R^{(B/2-1)(1-z)+Bz}(x,y)}
                 {\sqrt{\nu(x)\nu(y)}} .
$$
Use finite spectral truncations omitting zero modes. On the line $\Re z=0$ the $L^2(H)$ norm is at most $\sqrt{Z_{B-2}}$ by orthogonality. On the other line the $L^\infty$ norm is at most $Z_B$ by Cauchy against the two diagonals of $R^B$. At $\theta=2/(B+2)$, $p=2/(1-\theta)$, three lines gives
$$
 \|U_\theta\|_p\le Z_{B-2}^{(1-\theta)/2}Z_B^\theta.
$$
Indeed pair with $\operatorname{sgn}(v)|v|^{p'(1+z)/2}$ for real simple dual tests of $p'$ norm one. The two boundary norms of the tests are at most one in $L^2$ and $L^1$ respectively. Pass by Hilbert–Schmidt convergence at $\theta$, an almost everywhere subsequence and Fatou. Since $U_\theta/\sqrt{Z_B}=\sqrt{P/H}$ and $p=2+4/B$,
$$
 E_P (P/H)^{2/B}\le Z_{B-2}/Z_B^{1-2/B}.
$$
Jensen proves (2). All periods here are lattice integers and $B\ge4$ is even. This last argument works also for a positive symmetric trace-class transfer on a countable space with strictly positive kernels at the indicated times.

## 2. Which estimates would suffice

At fixed $m,\beta$ take even $s=mL$, $B\sim C_*m\log L$ even, $L\to\infty$. With $k=\lceil24e\beta+B/m\rceil$, (1) retains the exponential rate in both directions. Thus for either history law the test is
$$
 W(S\le N a)\ge e^{-N b},\qquad a+b\le e^{-\gamma B/m+o(B/m)} .       \tag{4}
$$
The forward implication follows by restricting $E_W e^{-S}$. Conversely $W(S\le2F_W+\log2)\ge e^{-F_W}/2$ by splitting the same expectation, so a heat upper of that rate implies (4) below $3/C_*$. Equation (2) allows the ordinary mean on $P$ if the heat upper holds also two steps earlier. In fact $G_s(B-2)/s^3$ has the same exponential upper, up to the elementary spatial seam cap $1/C_*$, if the bound holds on a family covering all sufficiently large even periods with $B\sim C_*m\log L$. Use [CR203 §1](critic203.md) at each period before changing the side. No implication from an isolated successful size to an earlier period is needed for (4).

Use $G_B\le 2G_B-G_{2B}\le2G_B$ in [FR62 (5)–(6)](force62.md) after this seam comparison. On its phase, reflection and exterior hypotheses a common $\gamma>0$ gives physical edge at least $\min(\gamma,1/C_*)$ on its centered local completion. A fixed positive overlap, however small, first fixes the required exterior radius at that cutoff. Passing through refinement needs a total matched family in the same units. One extra decoupled collapsing two-state coordinate changes the log heat by at most $\log2$ and is invisible in the density limit. On the distinct power diagonal of [TA200 §4](thermal200.md) with its pressure and chart assumptions, $m^{2+\epsilon}\le\beta\le m^5$, $\log L\sim(\log m)^2$, the $x=2$ difference gives $G_B/N\gtrsim B^{-3}$. The second upper of (1) forces $F_W/N\gtrsim \beta^{-2}B^{-6} k^{-4}$. Thus even rare histories fail (4) at every positive physical rate there. This conclusion concerns that diagonal alone.

## 3. Two finite-transfer controls outside Wilson

**Tiny overlaps and the two period choices.** On one bit let the step have eigenvectors $(\sqrt{1-p},\sqrt p)$ and its orthogonal unit vector, eigenvalues $1,e^{-E/m}$ with $0<p<1$, $E>0$. Write $r=e^{-EB/(2m)}$. Under $P$, the one-bit marginal and covariance are
$$
 q_r=\frac{p+r^2(1-p)}{1+r^2},\qquad
 c_r=\frac{r[r+2(1-r)^2p(1-p)]}{(1+r^2)^2}.
$$
Indeed the covariance is the determinant of the normalized entrywise square of the half-period kernel, whose determinant before squaring is $r$. For independent sites and $f(x)=x$, the mean $s_i$ under either sampler is $c_r^2/[q_r(1-q_r)]$, by conditional projection on a single bit. Their independent bounded costs have $F_W\asymp E_W S$ by $1-e^{-s}\asymp s$ on $[0,1]$. In contrast the doubled-period conditional covariance of LP206b is $c_{r^2}$ on every path. For each fixed $p$ both decay like $r^2$ with a $p$-dependent coefficient. If $p=o(r^2)$, the ordinary squared forecast still costs order $r^2$ while the doubled covariance costs order $r^4$. This rules out a comparison with absolute constants across varying overlaps for general positive transfers. The one-step entries in this last limit need not have a uniform lower bound.

For $p=1/2$ the cost itself is $r^2/(1+r^2)^2$. Equal fixed energies give the gapped exponent $E$. Taking $E_j=(j/N)^{1/3}$ instead, $1\le j\le N$, gives $S/N\asymp (B/m)^{-3}$ when $B/m\to\infty$ and $N/(B/m)^3\to\infty$, by decreasing integral comparison with $e^{-(B/m)x^{1/3}}$. Every history fails the physical exponential in the latter case.

**Averaging the opposite row too soon.** Put $v_i=E_P(s_i\mid X_{<i})$. For a mean test replacing $s_i$ by $v_i$ is exact under $P$. In (4) it can erase an arbitrarily slow sector, even for strictly positive transfer entries with uniformly bounded single-bit ratios. The following sequence has $B=2d$, $d\sim C\log N$ for any fixed $C>0$, binary coordinates and $f(x)=x$. It satisfies
$$
 \frac{G_B}N\gtrsim\frac1{\log N},\qquad
 F_P\gtrsim G_B,\qquad
 -\log E_P e^{-\sum_i v_i}=O(\log^2 N).                               \tag{5}
$$
This transfer is spatially nonlocal.

For $h$ bits take unit vectors $u_+^{(h)},u_-^{(h)}$ given by the tensor powers of $(\sqrt3/2,1/2)$ and $(1/2,\sqrt3/2)$. Their inner product is $\delta^h$ with $\delta=\sqrt3/2$. Denote the associated rank-one projectors by $U_\pm^{(h)}$. Let $n\to\infty$, $h=\lceil5\log n/\log(1/\delta)\rceil$, $k=\lceil\log^2 n\rceil$, $N=2nh+k$. Define
$$
 A=\frac{U_+^{(h)}+U_-^{(h)}}{1+\delta^h},\qquad
 J=\text{orthogonal projection on }u_+^{(h)}+u_-^{(h)} .
$$
Then $AJ=JA=J$ and the two nonzero eigenvalues of $A$ are $1,\rho=(1-\delta^h)/(1+\delta^h)$. Use the unnormalized step
$$
 T=e^{-k/(2d)} U_+^{(k)}\otimes A^{\otimes n}\otimes J^{\otimes n}
                 + U_-^{(k)}\otimes J^{\otimes n}\otimes A^{\otimes n}.
$$
Read first the first data block of $nh$ bits, then the $k$ flags (the first tensor factor), then the last data block. Every entry is positive, $T\ge0$ in operator order and $\|T\|\le2$. Flipping a bit in one argument changes each kernel entry by a factor in $[1/\sqrt3,\sqrt3]$, also for $J$ by positivity of the sum. This persists for $T^d$ by summing over the first step. Hence conditional bit odds under the squared kernel and its marginals lie in $[1/3,3]$. The $q=1$ proof of (3) now applies directly with $U=8S$ since $\sum_{x=0,1}(a_i(x)-b_i(x))^2=2s_i$. Tilting $P$ by $e^{-S}$ proves $G_B\le8F_P$.

Expand $T^d$ into words, then its entrywise square into **ordered pairs** of words. All terms are nonnegative. The pairs with every sign plus or every sign minus have total masses $e^{-k}D$ and $D$ respectively, where $D=(1+\rho^{2d})^n=2^{n+o(1)}$. Each remaining pair has mass at most one. Indeed each data block has at least one occurrence of $J$ in that pair so the Hilbert–Schmidt inner product on that block is one. The flag products are rank one with norms at most one. There are at most $4^d$ pairs. Consequently $G_B\ge\log D-2d\log2$. Think of the pair as a latent label, with the two leading labels denoted $+$ and $-$.

Given either leading label the flag bits of $X$ are independent with probability of zero $3/4$ or $1/4$, and independent of the two data blocks. The inactive block (the one using $J$) is independent of all of $Y$. The $X$ marginal for an active data cell of $h$ bits is the normalized diagonal of $A^{2d}$, for an inactive cell the diagonal of $J$. These differ in total variation by at most $C'\delta^h$. In fact the symmetric and antisymmetric unit vectors are $(u_+^{(h)}\pm u_-^{(h)})/\sqrt{2(1\pm\delta^h)}$, and the sum of the products of the two nonnegative original vectors is $\delta^h$. Expanding the two squared unit vectors proves the bound, and the diagonal of $A^{2d}$ after normalization is a mixture of their squares. Thus the first data block laws for the two leading labels differ in total variation by at most $C'n\delta^h$ by telescoping the product.

At a prefix of the first block, $v_i$ is at most the posterior probability of a label other than $-$. Indeed it is a prediction variance, bounded by the variance on disclosing the label as well. For label $-$ the disclosed forecast is constant given the prefix, and using this constant as reference costs at most one on the other labels. The same reasoning bounds $v_i$ on the last block by the posterior probability of a label other than $+$. Let $E$ be all flags of $X$ zero. It has probability at least $c e^{-k}(3/4)^k$, and the conditional probability of a nonplus label there is at most
$$
 \tau=(e/3)^k+4^d e^k(4/3)^k/D .
$$
For the last block each $E_P(v_i\mid E)\le\tau$ by the tower rule since $E$ is already known. For the first block the unconditional mean is at most $e^{-k}+4^d/D$. Conditioning on $E$ changes its value by at most $C'n\delta^h+\tau+e^{-k}+4^d/D$, by the first-block marginal comparison just proved. The flags themselves cost at most $k/4$. Thus $E_P(\sum_i v_i\mid E)=O(k)$, proving (5) by restricting to $E$ and Jensen. The common $Y$ in (4) preserves information on the early block even when a later unusual flag changes which block carries it.

**Source and decision.** [TC114 §§1–2](tensor114.md) uses a second period in a nonnegative entropy comparison. [TT57 §1](tensor57.md) and [HK192 §1](heat192.md) preserve actual prefixes in a table of pairs. [PF115 §1](prefix115.md) prices a sparse initial list on its stated scales. None of those estimates is used to discard the later links here. The cap method follows Dmitriy Bilyk, Michelle Mastrianni and Stefan Steinerberger [pp. 11–12](https://arxiv.org/pdf/2308.00694#page=11) with the explicit three-sphere multiplier in FC206b. In OpenAI's [Arithmetic tensor geometry, lines 7104–7141](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L7104-L7141) independent differences retain a common endpoint label by simultaneous triangularization of commuting translations. Here $AJ=J$ makes the mixed products computable but the two flag projectors do not commute. The label in (5) belongs to a pair of words, and replacing it by its earlier posterior inside an exponential is precisely the failed step. No arithmetic theorem enters. Test (4) with a **common** opposite history or the unweighted mean in (2) over all ordinary joint prefixes. The physical exponential, nontrivial identification and totality remain open. [Finite checks](critic207.py) are author-side controls only. The first toy run missed equality in the uniform-marginal affinity by one floating-point unit at periods 10 and 20. The check now verifies the normalized row sum exactly and compares the computed affinity with a rounding tolerance.
