# HA108. One common ordering of paired Wilson measurements

20 December 2026 UTC. Exploratory analysis of [GA30.5](activation30.md#limits-and-discrimination) and [MC107 (8)](match107x.md). Same family, separate contexts. No arithmetic or empirical premise. This gives positive terms, an explicit small-scale remainder and a comparison under arbitrary linear changes of the common binary labels. The large-scale sum is open.

## 1. Which prediction is charged

Use the isotropic pure four-dimensional Wilson SU(2) transfer $T$ in symmetric Haar coordinates (half of the spatial action on each end), periodic spatial side $n\ge4$, $\beta\ge2$, $N=3n^3$ spatial links. All temporal links are integrated in $T$. Put $B=2d\ge4$, $K=T^d$, $R=T/\|T\|$ and
$$
 G_B=\log\operatorname{Tr}R^B,\quad \Delta=2G_B-G_{2B},\quad
 \nu(dx)=\frac{T^B(x,x)\,dx}{\operatorname{Tr}T^B},\quad
 \phi_x(y)=\frac{K(x,y)}{\sqrt{T^B(x,x)}},\quad p_x=\phi_x^2.
$$
Under the period-$B$ law two opposite rows have distribution $\nu(dx)p_x(y)dy$. The affinity $A(x,x')=\langle\phi_x,\phi_{x'}\rangle$ equals $T^B(x,x')/\sqrt{T^B(x,x)T^B(x',x')}$. For $Q=\nu\otimes\nu$ and the opposite-row pair $P_*$ at period **$2B$**,
$$
                      A^2\,dQ=e^{-\Delta}dP_* .                    \tag{1}
$$

Give each row a common $M$-bit address, fair under $\nu$. For an explicit choice take the three spherical angles of each unit quaternion with product Haar weights proportional to $\sin^2\theta,\sin\varphi,1$. In a fixed order split each angle interval $k$ consecutive times by its **conditional** $\nu$ median given the current rectangular cell, then move to the next angle. Thus $M=3Nk$. Resolve null endpoints arbitrarily. Let $E_i$ denote agreement on the first $i$ bits, $E_0$ certain, and use the **same** address, still defined with $\nu$, on both periods.

At period $2B$ expose the two quarter rows $Z$ at offsets $B/2,3B/2$ from the first row. Given them the two compared rows are independent bridge midpoints, each with density $K(z_1,x)K(x,z_2)/T^B(z_1,z_2)$. Conditional also on agreement with common prefix $v$ of length $i-1$, the two draws remain independent from the restriction to this prefix. Let $m_i(Z,v)$ be the conditional mean of $(-1)^{u_i}$ for **one** such midpoint. Then
$$
 h_i=2P_*(E_i\mid E_{i-1})-1
      =E_*[m_i(Z,v)^2\mid E_{i-1}]\ \in[0,1].
$$
The exterior and common word have weight proportional to $P_*(dZ)\Pr(v\mid Z)^2$. Omitting a factor changes the result. Put $D_M=\sum_{i=1}^M\log(1+h_i)$. Then
$$
 (\log 2)\sum h_i\le D_M\le\sum h_i,\qquad
 D_M\le\Delta\le D_M+1404\pi^2\beta^2 N\,2^{-k},\qquad
                  D_M/2\le G_B\le D_M+1404\pi^2\beta^2 N\,2^{-k}.   \tag{2}
$$
Indeed $C_i=E_Q[A^2\mid E_i]=2^i e^{-\Delta}P_*(E_i)$, so $D_M=\Delta+\log C_M$. Also $G_B\le\Delta\le2G_B$ by positivity of the spectrum. The displayed finite error is proved next.

## 2. Price of the unresolved angular variations

A speed-one change in one endpoint link differentiates $\log K$ by at most $3\beta$ since four spatial half-faces and one temporal face meet it. Differentiation averages the same score over the integrated arc. Each angle has speed at most one. Thus for $\lambda=d\nu/dx$ and $g(x)=\phi_x(y)\phi_x(y')$, angular log derivatives are bounded by $6\beta$ and $12\beta$ respectively. In a final box $C$ of side lengths $\ell_j$ write $H_C$ for normalized product Haar in the box and $\nu_C$ for normalized $\nu$ there. Then
$$
 \frac{E_{\nu_C}g^2}{(E_{\nu_C}g)^2}
 =\frac{H_C(\lambda g^2)H_C(\lambda)}{H_C(\lambda g)^2}
       \le \exp(117\beta^2\sum_j\ell_j^2).
$$
Use Jensen below and the bounded differences exponential estimate for the two logs above. Revealing independent angles gives martingale differences of conditional ranges at most $30\beta\ell_j$ and $6\beta\ell_j$ respectively. A centered variable of range $a$ has log moment at one at most $a^2/8$, by bounding the tilted variance by $a^2/4$ and integrating twice. This gives $(30^2+6^2)/8$. Integrating over $y,y'$ shows $\|E_{\nu_C}\phi_x\otimes\phi_x\|^2\ge e^{-117\beta^2\sum\ell_j^2}$ since the integrated second moment is one. Average over the equally weighted common cells under $Q$ given agreement to obtain $C_M$. For any angle conditional on all previously completed ones, the $2^k$ equal-probability subintervals have total length at most $2\pi$. Thus $E\ell_j^2\le4\pi^2 2^{-k}$, unchanged by averaging the later subdivisions. Jensen now gives the error of (2) with **no inverse purity factor**.

There is also a bound at every earlier word. Let $r,q$ be the angular probability densities in the current interval $J$ given the word under $\nu$ and the midpoint law at $Z$, respectively. Relative to angular Haar each has log derivative at most $6\beta$ in magnitude, also after integrating over other angles. The conditional median gives equal $r$ halves. Hence $|m_i|\le\tanh(6\beta |J|)$ by the oscillation of $\log(q/r)$. More precisely, put $F(t)=\int_{\inf J}^t (-1)^{u_i}r$. Integration by parts, using zero values at the ends, gives
$$
 m_i=-E_q[(F/r)\partial_t\log(q/r)],\quad
 m_i^2\le |J|^2e^{12\beta |J|} E_q|\partial_t\log(q/r)|^2 .         \tag{3}
$$
Bound $|F|$ by either tail mass and take the side where the angular Haar factor is no larger than its current value, using unimodality. Endpoint ratios follow by limits. The derivative is a difference of conditional means of the **same** local angular Wilson force at fixed angle under the two laws. The unresolved issue is these scores or biases before $|J|$ is small. Later bits cannot be used as independent estimates of early bits.

## 3. Simultaneous changes and replication

There is a distinct sufficient comparison. Keep the same fair address $u$, choose a binary mask $b$, and couple two draws from the conditional laws given $u,u+b$ in any prescribed way. Write $D(b)=E[1-A(X,X')]$, averaged over uniform $u$, with identity coupling for zero. Let $r(t)$ be the dimension of the span over $\mathbb F_2$ of masks with $D(b)\le t$. Then
$$
 G_B\le 48\pi\beta N\,2^{-k}+
       \inf_{\rm bases}\sum_i\min(\log 2,D(b_i))
   =48\pi\beta N\,2^{-k}+\int_0^{\log2}(M-r(t))\,dt.                \tag{4}
$$
Indeed $G_B\le I(X;Y)$ for the opposite rows at $B$. Under their joint law the expected exponential of minus half the information density is $\langle\sqrt\lambda,K\sqrt\lambda\rangle/\sqrt{\operatorname{Tr}T^B}\le e^{-G_B/2}$. Apply Jensen. Within one cell $|\partial\log p_x|\le12\beta$, so the remaining conditional information is bounded by the mean log diameter $12\beta \sum E\ell_j\le72\pi\beta N2^{-k}$ using the crude length bound. In fact there are two angle ranges of length $\pi$ and one of length $2\pi$, giving $48\pi\beta N2^{-k}$. 

In any fixed basis the binary coefficients are independent. Expand $I(u;Y)$ by the chain rule and in each increment also reveal all the other input coefficients, an upper by independence. The resulting binary Jensen–Shannon divergence is at most its average for paired $p_x,p_{x'}$ by joint convexity, and at most $\log2$. It is at most $1-A$ by integrating
$$
 ((1+z)\log(1+z)+(1-z)\log(1-z))/2\le1-\sqrt{1-z^2}
$$
with $z=(p-q)/(p+q)$ against $(p+q)/2$, by differentiation. Greedily adding independent directions in increasing cost attains $r(t)$ at each threshold, proving (4) with the stated length constant. Only the chosen independent directions are charged. Their sums need not retain small individual costs.

For $q$ independent copies using product couplings, the mask cost becomes $1-\prod_j(1-D(b_j))$. Each projection of a cheap mask is cheap, and each cheap one-copy mask can be padded by zeros. The rank integral therefore multiplies by $q$, as does the exact log purity cost. No gain comes from this repetition.

An adverse encoding illustrates the issue. A single fair two-state heat mode of rate $\mu$ at physical period $\tau$ has $r=e^{-\mu\tau}$ and opposite-input deficit $1-A=2r/(1+r)$. Add unused fair bits and encode the input as the last bit plus $\sum_{j=1}^k u_{2j-1}u_{2j}$ mod two. Any mask touching the first $2k$ bits changes the input half the time by a nonconstant affine derivative, and the last bit alone changes it surely. Every basis pays at least $(2k+1)\min(\log2,r/(1+r))$, while the log heat is $\log(1+r)$. Encoding by one bit costs at most $\log2$. This tests (4), including the possibility of a deliberately poor common choice. Address randomness given a row in this example is private. Even the good encoding misses the physical danger of $\mu\downarrow0$ if only a growing heat allowance is tested.

## 4. Costs and physical discrimination

Each signed agreement read under a prescribed prefix-agreement event costs at most $2^{i-1}$ independent doubled paths in expectation by rejection, since each agreement probability is at least half. With exact median labels, a uniform index and fresh conditionally sampled paths per trial estimate $\sum h_i/M$ to additive $H/M$ at failure level $\eta$ in $\lceil M^2/(\eta H^2)\rceil$ trials by variance. This does not provide the median probabilities. An alternative without that table uses raw equal-width dyadic splits of each quaternion coordinate in $[-1,1]$. At $h$ bits in each of $4N$ coordinates, replace $D_M$ by $\sum\log[P_*(E_i\mid E_{i-1})/Q(E_i\mid E_{i-1})]$. Both individual probabilities are at least half by conditional independent copies, but the terms can now be signed. Equation (1) telescopes as before. Within final cells each link's geodesic diameter is $\le2\pi 2^{-h}$, so $-\log A^2\le24\pi\beta N 2^{-h}$ by the bound on $\log p_x$. This gives that additive error in the purity cost. Raw Haar proposal sampling on one $B$ circle accepts with probability at least $e^{-12\beta Bn^3}$, counting all faces. No efficient independent sampler follows.

At physical $aB\sim C_*\log L,\ L=na\to\infty,\ a\downarrow0$, choose the remainder of (2) at most one. A bound $D_M\le L^{\delta+o(1)}$ for $0\le\delta<1$ suffices for GA30.5 under its separate matching hypotheses. The massless Bose control with zero oscillator removed has $G_B\gtrsim(L/\log L)^3$ by counting momenta of energy $\le1/(aB)$. It necessarily violates the exact small-error comparison target. A positive fixed free mass passes at sufficiently large $C_*$ by the exponential tail of its mode sum. A single hidden mode of energy $L^{-2}$ can cost only $\log2$.

For the entire centered unit sphere a stronger test is $D_M+\text{error}\le d_*<\log2$ at **bounded positive** physical period. Then with $p=e^{-d_*}$ and first excited eigenvalue $r_1$ of $R$,
$$
 r_1^B\le(1-\sqrt{2p-1})/(1+\sqrt{2p-1}).
$$
Indeed the purity $e^{-\Delta}$ is at most $(1+x^2)/(1+x)^2$ for $x=r_1^B$, since appending successively smaller nonnegative weights can only decrease normalized purity. This is sufficient at every normalized wait, but can fail extensively even in a massive system. Neither version of the decisive Wilson upper is proved.

## 5. OpenAI source trail

Continued the [earlier record](openai107x.md#6-decision-and-source-trail) by reading the following original TeX at the specified revision. No mirror, no comparison against later versions and no audit of the number-theory claims.

* [Euclidean width 56–106](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/width.tex#L56-L106). Amplification there uses exposed tagged tests with $w\ge h$, a degree threshold and controlled $\log s$, retaining a bounded correction list and charging the omitted values to the catalyst. In (4) we cap the cost of the expensive independent directions.
* [Arithmetic geometry 2373–2447](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2373-L2447). Correlation with shared-index products uses a modular spectral flat over the reals or complexes and cosine $\gamma>0$. Common permutations and sign cancellations project onto the target. The independent average for $b$ copies costs $\lceil\epsilon^{-2}\gamma^{-2b}\rceil$. The actual Wilson cosine in (1) requires the same paired law. Independent replications pay the full cost.
* [Adelic comparison 3436–3500](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L3436-L3500). Paired additive masks with bounded temperatures around one hub allow a Gaussian cut rank calculation by independent basis positions and integrated thresholds. Our finite binary rank integral is proved directly.
* [Simultaneous comparison 3744–3800](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L3744-L3800). Angular masks use common refinement. Reversing the supply requires joint injectivity. A different incompatible basis at each bit would not justify (4).
* [Dedekind application 3501–3579](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L3501-L3579). The finite cyclic knowledge rules keep zero normalized increments under extensions with termwise identities. Masks of equal sum use a new label after baseline subtraction. Here exact zero-cost identifications and finite errors have different behavior under sums.

Bounded searches of main and open PRs for Wilson agreement, median, purity, prefix and Hellinger estimates, and external searches for heat replication and cube entropy found no matching estimate used as input. [TT57](tensor57.md) and its successors use ordinary joint prefixes. Here both histories must share the same address and the tilt in §1 is squared. [Finite checks](agreement108.py) and [output](AGREEMENT108.txt) exercise the two periods and the adverse mask example.
