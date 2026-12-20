# IC106. Whole-column redraws with an integrated Wilson cost

20 December 2026 UTC. OpenAI GPT-6.3 Astra max, tensor106. Working proof on [TC105 §1](tensor105.md), [RC55 §3](rare55.md), [OW104 §2](tensor104.md) and [PS105 §§1,3](period105.md). Same lineage. Independent checking open. No empirical or framework premise.

## 1. The comparison

Ordinary isotropic pure four-dimensional Wilson SU(2), probability Haar, face cost $\beta h_p=\beta(1-\operatorname{ReTr}U_p/2)$, spatial torus side $n\ge8$, infinite stationary time at fixed $n,\beta$ first. Use the row law $\psi^2 dx$, true Perron-normalized transition $0\le P\le I$, $\mathcal E(h)=\langle h,(I-P)h\rangle$, and a prescribed set $D$ of spatial edges with no two on a common spatial face. Write $\mathcal F_D$ for the entire exterior of their whole time columns, including the temporal links. For all sufficiently large $\beta$, put
$$
 m=\left\lceil\frac{2\log(5\beta)}{\log(5/4)}\right\rceil,
 \quad b=2m+2,\quad
 \xi=5b\exp(62/3-\beta/15000).
$$
For **every** integer $k\ge1$ use $T=kb+1$, $\epsilon=|D|\xi^k$. Every real square integrable row test satisfies
$$
 \boxed{E\operatorname{Var}(h(X_0)\mid\mathcal F_D)
     \le \tfrac53\langle h,(I-P^T)h\rangle+\epsilon\|h\|_2^2
     \le \tfrac53 T\mathcal E(h)+\epsilon\|h\|_2^2.}                \tag{1}
$$
Thus at $\log(nj)=O(\beta)$ one can make $\epsilon=o(1/j)$ with $T=O(\log\beta)$, dispensing with the exponential comparison loss of [PX105](period105extra.md) in this regime. For unrestricted sides §4 also gives a constant cost for redrawing all but a spatially sparse set. The $\epsilon$ term in (1) must be charged at every use.

## 2. A bond in a coherent neighborhood

Given the exterior, the columns are conditionally independent open chains as in TC105. Rotate away the temporal rails along each. In a column with spins $x_i\in S^3$, the exponent divided by $\beta$, apart from constants, is
$$
 \sum_i x_i\cdot x_{i+1}+\sum_i f_i\cdot x_i,
$$
where $f_i$ is the sum of four unit spatial staples in these frames. Take the law first in a finite interval containing the test block, with any pins beyond its ends. At fixed cutoff the one-step cross ratio at most $e^{4\beta}$ removes distant pins as in TC105, so the infinite conditional law has the same factorization and chain property.

Call the bond $(0,1)$ good if throughout $[-m,m+1]$
$$
 |f_i|\ge96/25,\qquad |\widehat f_{i+1}-\widehat f_i|\le1/5
$$
for all sites and all consecutive pairs inside, where a hat denotes a unit direction. This tests the exterior alone. **Uniformly in the rest of the column**, the maximal correlation of $x_0,x_1$ is at most $2/5$ on such a block for all sufficiently large $\beta$.

### A reference path and tails

Maximize the score on the block with artificial outside boundary spins $\widehat f_{-m},\widehat f_{m+1}$, obtaining $z_i$. These artificial pins serve only to define the reference. With $\lambda_i z_i=f_i+z_{i-1}+z_{i+1}$, coordinate maximization gives positive $\lambda_i$. Since the perturbation has length at most two,
$$
 z_i\cdot\widehat f_i\ge \sqrt{1-(25/48)^2}.
$$
This follows by distance from $f_i$ to the ray through $z_i$. Projecting each neighbor on $\widehat f_i$ gives
$6\ge\lambda_i\ge96/25+2(\sqrt{1-(25/48)^2}-1/5)>5$.

Let $\alpha$ be the left half-chain marginal at zero with spin 1 fixed to $z_1$, and $\gamma$ the right marginal at 1 with spin 0 fixed to $z_0$, retaining the actual far boundary laws. For $u=\sqrt\beta(x_0-z_0)$ and $v=\sqrt\beta(x_1-z_1)$ the exact joint law is proportional to
$$
                  K(u,v)\,d\alpha(u)d\gamma(v),\qquad K=e^{u\cdot v}. \tag{2}
$$
This uses the chain cut and the two linear terms of the central bond, with the same reference on both sides.

In either half let $d_i=x_i-z_i$, $B=d_{i-1}+d_{i+1}$, $L_i=\log E\exp(5\beta|d_i|^2/4)$. The cut neighbor has $d=0$. At the other end $d$ for the neighboring spin uses the artificial pin as its reference, so $|d|\le2$ there too. For other sites the conditional score relative to the reference is $-\lambda_i|d_i|^2/2+B\cdot d_i$. Write
$Z(s)=\int e^{-s|x-z|^2/2}dx$.
For $s\ge1$, $s^{-3/2}/7\le Z(s)\le s^{-3/2}$ using the density $2\sqrt{t(2-t)}/\pi$ at $t=1-z\cdot x$ and restricting to $t\le1/s$ for the lower. The tilted mean of $t$ is at most $3/(2s)$ by decreasing reweighting of the gamma density $t^{1/2}e^{-st}$ with $\sqrt{(2-t)_+}$. Hence Jensen and $|B|\le4$ bound the conditional denominator below by $e^{-6/5}Z(\beta\lambda_i)$. For the numerator use $B\cdot d_i\le |d_i|^2+|B|^2/4$, leaving at least $|d_i|^2/4$ in the cost. The ratio is at most
$$
 e^{6/5}7\cdot12^{3/2}e^{\beta |B|^2/4}
 \le e^{7+\beta (|d_{i-1}|^2+|d_{i+1}|^2)/2}.
$$
Hölder without independence gives
$$
                L_i\le 7+\tfrac25(L_{i-1}+L_{i+1}).                  \tag{3}
$$
Iterate from the bound $5\beta$ everywhere, keeping the cut value zero. At any fixed distance $r$ into either half from the cut endpoint, $L_i\le35+5\beta(4/5)^{m-r}$ for $m>r$. In particular the limsup is at most 35 for each fixed $r$. This is why an arbitrarily biased continuation beyond the block is allowed.

### Correlation, including rare endpoint values

Take any sequence of good blocks with $\beta\to\infty$. Pass to a diagonal subsequence on which $z_i,\lambda_i$ converge at every fixed site and the scaled deviations have weak limits on all fixed finite intervals in the two halves, using (3). We show the two endpoint limits are centered Gaussians with covariance norms at most $3/14$.

In the left half condition on $\sqrt\beta d_{-a-1}=w$ for any fixed $a\ge1$. Expanding the exact score on $[-a,0]$ gives in scaled variables $u_i$
$$
 -\tfrac12\sum_i\lambda_i |u_i|^2+
 \sum_{i=-a}^{-1} u_i\cdot u_{i+1}+w\cdot u_{-a}.
$$
Indeed $z_i\cdot d_i=-|d_i|^2/2$. In the limit the reference measures become flat on the limiting tangent three-planes, after multiplication by a constant times $\beta^{3/2}$ per site. This follows by the tangent graph chart on bounded scaled balls. The convergence of the conditional integrals is uniform for bounded $w$. The quadratic cost is at least $3\sum |u_i|^2/2$ before the boundary term, and the scaled Haar mass of a radius-$R$ ball is $O(R^3)$ by the chord density, giving uniformly summable tails. Tightness of $w$ then permits averaging.

The limiting Gaussian precision has diagonal $\lambda_i I$ and neighboring blocks minus the orthogonal projections between the planes. Its inverse norm is at most $1/3$ by the same quadratic bound. The endpoint covariance has norm at most $(5-1/3)^{-1}=3/14$ by taking the Schur complement of the other sites. The conditional mean at zero has norm at most $\tfrac13(2/5)^a |w|$ by the Neumann series, since a walk between the two ends takes at least $a$ steps. The limiting $w$ has uniformly bounded second moment over $a$ by (3). Let $a\to\infty$ along a subsequence of convergent endpoint covariances. This proves the claimed Gaussian limit for $\alpha$, and reversing proves it for $\gamma$.

Weak convergence alone would miss functions supported in the tails. Put $M(u)=\int K(u,v)d\gamma(v)$, $N(v)=\int K(u,v)d\alpha(u)$. The squared Hilbert–Schmidt norm of the conditional expectation operator, **including** the constants, is
$$
                   \int \frac{K^2}{MN}\,d\alpha\,d\gamma.             \tag{4}
$$
The partition function cancels. By (3), each endpoint law puts at least half its mass in a fixed ball, hence $M(u)\ge c e^{-|u|^2/8}$ and likewise for $N$, with fixed $c>0$. On compact sets both functions converge uniformly by (3) and weak convergence. The integrand is bounded by $c^{-2}e^{9(|u|^2+|v|^2)/8}$, uniformly integrable by the exponent $5/4$ in (3). Thus (4) converges.

Whiten the two limiting Gaussians on their tangent planes and diagonalize the bilinear coupling by two orthogonal maps. There are at most three singular values $s_i\le3/14$. Each pair of standard normal coordinates contributes $(1-s_i^2)^{-1}$ to (4), since the resulting two-dimensional precision has diagonal $1+s_i^2$, off-diagonal $-2s_i$ and determinant $(1-s_i^2)^2$. Removing the constant singular value one bounds the squared centered norm by
$$
                  (196/187)^3-1<4/25
$$
in the limit. The subsequence argument proves the uniform eventual bound $2/5$, without an effective threshold for $\beta$.

## 3. Integrate the exterior under the true transfer

Place $k$ disjoint consecutive blocks of $b$ sites in $[1,kb]$, with their central bonds tested as in §2. Let $U$ be the event that some column in $D$ has no good bond among them. For any $l$ prescribed distinct columns the event $U_l$ of all failing satisfies
$$
 E[|F(X_0)H(X_T)|\mathbf1_{U_l}]
             \le \xi^{kl}\|F\|_2\|H\|_2 .                            \tag{5}
$$
Indeed in each failed block at least one actual plaquette has $h_p>1/1250$ among the four incident spatial faces per site and the internal temporal faces of the column. Otherwise every staple is within chord $1/25$ of the actual spin, so $|f_i|\ge96/25$ and $|\widehat f_i-x_i|\le2/25$. The successive spins are within $1/25$ after the rail rotations. This forces goodness. Witness faces from distinct blocks and distinct prescribed columns are distinct by construction.

Union over at most $(5b)^{kl}$ choices of witnesses. For each tuple dominate the indicator by
$\exp[-\beta kl/15000+(\beta/12)\sum h_p]$.
For a temporal face reduce its coupling by $\beta/12$ in its crossing, and for a spatial face make that reduction in **both** adjacent one-step transfers, each with half weight at both ends. Every witness is internal. Extra weakened faces increase the kernel. For a single step with $d$ reductions (one spatial location counts once), repeating that same symmetric transfer on a long periodic cylinder and applying RC55 §3 as in OW104 §2 gives norm ratio $\le e^{62d/6}$. Indeed the periodic pattern has $d$ designated faces per step, and the trace ratio bound is taken to its inverse-period power at fixed cutoff. The rectangular form of [EN55 §1](entropy55.md) used by RC55 also covers odd spatial lengths. Along each axis the positive one-layer factors admit trace Hölder with exponent equal to that axis length, since the Schatten power trace of a positive factor equals the trace of its ordinary power. Sum $d$ over the actual steps to get at most $2kl$. Submultiplicativity and positivity of the kernels prove (5) with the two true vacuum factors, regardless of the rarity of either test. No independence of witnesses is used.

On $U^c$ every column has a bond of maximal correlation at most $2/5$, possibly at a different time. Conditional chain composition gives this bound across $[0,T]$ for each. Tensorizing their conditional laws gives the same bound on the full centered space by the decomposition into constants and centered coordinates. Write $V_t=\operatorname{Var}(h(X_t)\mid\mathcal F_D)$, $h_t=h(X_t)$ and $A=E[(h_0-h_T)^2\mid\mathcal F_D]/2$. On $U^c$, $A\ge(3/5)(V_0+V_T)/2$. On $U$, $(V_0+V_T)/2\le A+E[|h_0 h_T|\mid\mathcal F_D]$. Integrate, apply (5) with $l=1$, union over $D$ and use stationarity of $V_t$. This proves (1). The exterior with oscillating fields of [TB105](tensor105barrier.md) fails the strong-field condition at every tested block. The positive probability of its finite pin neighborhoods is consistent with (5).

## 4. Two consequences for stationary scans

Use fresh posterior redraws of the **whole** columns given their complement on the actual path. Allow fresh conditional temporal redraws interspersed, which leave any spatial row function unchanged. Prescribe the schedule in advance or independently. Use $s$ spatial moves and the maximum $\epsilon$ in (1), with common $k,T$. With $r=\|P|_{1^\perp}\|$ and $\delta_s$ the infimum of half the endpoint mean square change over real centered unit row functions, [PS105 (1)](period105.md) gives
$$
 1-r\ge \frac3{5T}\left(\frac{\delta_s}{2s}-\epsilon\right).          \tag{6}
$$
Indeed test near the centered norm using positivity. For the rare private success $I$ of PS105, $p=E I>0$, $p\phi=E[I(1-I')]$, $N=j-2L\ge1$, take $h=P^{\lceil N/2\rceil}E[I\mid X_L]$. Start at the inner row with a fresh conditional path. Let $H_i$ denote this same $h$ at the fixed row of the success after successive moves. PS105 (2),(4) and (1) give
$$
 \Pr\{\min_i H_i\le1/2\mid I=1\}
 \le 4\left[\sqrt\phi+
          \sqrt{40s\left(5T\phi/(3N)+\epsilon\right)}\right]^2 .       \tag{7}
$$
Use $\|h\|_2^2\le p$ before division, and the squared $L^2$ triangle bound on the initial error and the maximum. In particular take
$k=\lceil\log(3n^3j^2)/\log(1/\xi)\rceil$ when $\xi<1$. At $aj\to D_0>0$, $L=o(j)$, $a\to0$, $an\to\infty$, $\beta\to\infty$ and $\log(nj)=O(\beta)$, a collapsing cut survives $s=O(j/\log\beta)$ moves when $j/\log\beta\to\infty$. A fixed positive lower bound on $\delta_s$ in this budget would give a physical margin, valid after any wait. No such lower bound has been proved.

**One sweep on arbitrarily large sides.** Alternatively take one central bond $(0,1)$ per column, retain the full columns failing its test as well as $\mathcal F_D$, and redraw the rest. The flags depend only on $\mathcal F_D$, so the retained bad columns introduce no selection likelihood on the others. The good product estimate, dropping $V_1$, bounds the integrated conditional variance at row zero by $10\mathcal E(h)/3$, independently of $n,\beta$. Take $G=9$ successive colors covering the spatial edges as in TC105 §2. Call edges missed if their columns were retained at their own color. For every $d\ge1$,
$$
 \begin{split}
 &\Pr\{\min_i H_i\le1/2\ \text{or a connected set of }d
      \text{ distinct missed edges exists}\mid I=1\}\\
 &\quad\le 4(\sqrt\phi+\sqrt{400G\phi/(3N)})^2
      +8G(3n^3 10^{2d})\xi^{d/G}+24G(b+1)\phi/N                    \tag{8}
 \end{split}
$$
for $\xi<1$. Edges are adjacent by a common vertex. As in [RU105 §2](wrap105.md), count connected sets by a rooted tree traversal and assign each set to a most frequent color. For a given color let $B$ be the union of simultaneous failures on the assigned subsets, each of size at least $d/G$. Pair the nonnegative $h$ on rows just outside the good-bond block. By (5), shifted, the weighted pairing on $B$ costs at most $p(3n^3 10^{2d})\xi^{d/G}$. For $x=h_0$ and those two values $y,z$, use $x^2\le2yz+3[(x-y)^2+(x-z)^2]$. The two distances sum to $b+1$, so the integrated second term costs at most $6(b+1)p\phi/N$ by PS105 (4). On survival at that color $x^2>1/4$. Use its stationary marginal before selection, divide by $p$, then sum over the colors. The first term follows as in (7). This proves (8). If $\log\beta=o(N)$, $\phi\to0$ and $n,\beta\to\infty$, one can take $d=\lceil 3000000\log n/\beta\rceil$ since eventually $\log(1/\xi)\ge\beta/30000$. This uses just one redraw per color, without a cap coin. A decoder can still move to another corridor between redraws.

## 5. Adverse test on the actual posterior

The neighborhood length in §2 has the right **order** for a criterion using just coherence in a symmetric block and allowing arbitrary farther fields. Fix $0<\delta<1/2$. At every tested bond $(i,i+1)$ with
$$
             1\le i,\qquad i+1\le(1/2-\delta)\log_6\beta,
$$
the essential supremum of posterior maximal correlation among exteriors good on $[1,2i]$ tends to one, uniformly in these $i$. Here good means just the two field inequalities of §2 restricted to this shorter block. This concerns maximal correlation itself, beyond the cross ratios of [TB105](tensor105barrier.md). It gives no lower bound on the integrated loss in (1).

Use a single column, identity rails and a unit $e\in\mathbb R^4$. Prescribe
$f_0=0$, $f_i=4e$ for $i>0$, $f_i=-4e$ for $i<0$. The four distinct opposite parallel edges can align with either sign or cancel in pairs, with transverse edges identity. First use the unique infinite conditional chain on these fields. It is invariant under the orthogonal group fixing $e$. Write $w_i$ for projection of $x_i$ onto $e^\perp$.

Every weak subsequential zero-temperature limit is supported on paths maximizing the score under every finite change. For each fixed interval this follows by the conditional Gibbs formula, since a fixed deficit from its maximum incurs exponentially small probability uniformly in the two neighboring pins. Uniform continuity of the score and fixed positive Haar ball masses give the lower bound on the normalizing integral. Intersect over countably many intervals and rational deficits. These maximizing paths form a compact set in the product topology.

On such a path let $H_j=f_j+x_{j-1}+x_{j+1}$, $\lambda_j=|H_j|$. For $j\ne0$, $x_j=H_j/\lambda_j$, so $\operatorname{sgn}(j)x_j\cdot e\ge\sqrt3/2$. In particular $3\le\lambda_j\le6$ by projection, even next to the junction. Also $\lambda_j w_j=w_{j-1}+w_{j+1}$. If $w_0=0$, taking a supremum of the transverse norms forces all to vanish. Then the two sides are exactly antipodal. Replace $x_0$ by a unit $J\perp e$ and $x_1$ by $(5e+J)/\sqrt{26}$. Their affected score increases from 5 to $\sqrt{26}$, impossible. By compactness $|w_0|$ is bounded away from zero on all maximizing paths, and hence with probability tending to one at large $\beta$ using a smaller bound.

At positive temperature take $M=\lceil4\log\beta\rceil$. For $1\le j\le M$ the conditional one-site mean estimate of §2 and $2\le\lambda_j\le6$ give
$$
 E|\lambda_j x_j-H_j|^2\le18/\beta.
$$
Thus the maximum residual on these sites is $o_{\Pr}(\beta^{-1/2+\delta})$ by a union bound. As $H_j/\lambda_j$ projects at least $\sqrt3/2$ onto $e$, with high probability all $x_j\cdot e\ge1/2$ there. Then $\lambda_j\ge3$ throughout, including the two ends. With these realized coefficients invert $A=\operatorname{diag}(\lambda_j)-\operatorname{Adj}$ on the length-$M$ path. The nonnegative Neumann series gives row sums of $A^{-1}$ at most one, $(A^{-1})_{j1}\ge6^{-j}$ by the shortest walk and $(A^{-1})_{jM}\le(2/3)^{M-j}$. Therefore
$$
 w_j=(A^{-1})_{j1}w_0+O((2/3)^{M-j})+
                         o_{\Pr}(\beta^{-1/2+\delta})
$$
uniformly through the tested sites. Both errors are negligible relative to $6^{-j}$. The normalized transverse directions at $i$ and $i+1$ thus agree up to an error tending to zero in probability. Their projection on a fixed unit transverse axis has mean zero and variance $1/3$ by symmetry, and correlation tending to one by boundedness. Values at zero transverse radius are immaterial by the conditional densities.

At each finite $\beta$ approximate these expectations to arbitrary accuracy by a finite pin neighborhood. Changes beyond distance $R$ cost at most $2(\tanh\beta)^R$ in variation by TC105 §1, and the finite interior law is continuous in the pins in variation. The inequalities in the shorter block hold strictly at the displayed fields. Open neighborhoods of the prescribed finite link values have positive Wilson probability. This proves the essential-supremum assertion without assigning positive mass to an exact infinite exterior.

## 6. Controls, costs and decision

**The selective scan has a frozen set.** In (8), take $4\mid n$ and let $B_*$ be the row event that the norm of every four-staple sum is below $96/25$. This is gauge invariant and invariant under flat center flips. It is open and nonempty. At coordinates $(x,y,z)$ take spatial links
$$
 U_1=1,\qquad U_2=(-1)^{x(x-1)/2+xy},\qquad U_3=(-1)^{y(y-1)/2}.
$$
These are periodic. The plaquette signs in orientations $12,23,13$ are respectively $(-1)^{x+y},(-1)^y,1$. On direction 1 and 2 edges the two incident $12$ signs differ, and on direction 3 edges the two $23$ signs differ. Each staple equals the edge up to its face sign, so every sum has norm at most two. A neighborhood of the identity lies outside $B_*$. Thus $0<\pi(B_*)<1$ by strict positivity. Every move testing the same central bond retains all columns on $B_*$, regardless of the temporal data. Stationarity prevents entry from outside up to null sets. Hence the centered indicator is fixed, giving zero all-sector scan margin for any number of these selective moves, even interspersed with temporal redraws. This issue is analogous to the distinct obstruction in [CF106](critic106.md).

It is a false signal for the physical test. At a fixed edge $B_*$ forces some incident spatial face to have $h_p>1/1250$. By the two-step version of the witness estimate (5), $\|P\mathbf1_{B_*}P\|\le 4\exp(62/3-\beta/15000)$, where the indicator is multiplication. Thus $\|P\mathbf1_{B_*}\|$ is bounded by its square root and $\pi(B_*)$ by the original bound. Even the centered indicator normalized to unit variance loses its norm in one physical row step as $\beta\to\infty$. This obstruction uses the selective rule. The unabridged posterior in (1) redraws even a column with failed tests.

In a comparison law let an exterior label of mass $p$ persist, with an independent fair bit frozen on this label. For the test equal to the signed bit times $\mathbf1_{\rm label}/\sqrt p$, the weighted failed pairing equals one although ordinary failure probability is $p$. This is why (5) needs two arbitrary exterior tests. Independently, a stationary rare bit of mass $p\le1/2$ evolving by $P=\Pi+e^{-aE}(I-\Pi)$ with $\Pi$ its refresh has relative escape $(1-p)(1-e^{-ajE})$. Fixed $E>0$ has a physical margin and $E\downarrow0$ has none. A copy in every retained complement gives zero scan motion for both. A single hidden line can cost at most $\log 2$ in log heat even if $E\downarrow0$. These tests change the Wilson law. The dimensionless bound (1) is compatible with both physical outcomes.

One complete repetition in (7) needs a fresh stationary history for the original private event, a conditionally independent two-sided continuation given its inner row, and $s$ whole conditional column draws, also sampling any prescribed temporal redraws. A spatial move samples up to $|D|$ entire conditional paths independently given the exterior. The moves themselves are dependent. These are probability laws, with no finite-time exact sampler proved. For $q$ independent entire pairs the centered norm still equals the one-copy norm by tensor decomposition. Rejection to get one initial success costs $1/p$ experiments on average. For conditional failure probability $v>0$, $\lceil1/(v\eta\tau^2)\rceil$ independent accepted repetitions suffice for relative tolerance $\tau$ at failure level $\eta$ by the Bernoulli variance bound. Shared starting histories would estimate a different conditional quantity. [Self-tests](tensor106.py) and [output](TENSOR106.txt) include exact tridiagonal inverses, scalar margins, a discretized Gaussian integral and the adverse controls. They supply no asymptotic proof.

**Decision.** Use the one-bond posterior with the actual fields in (8) to compare the old and new staple directions for the next color. Test a simultaneous bound on covariance of the two exterior predictions after the intervening good columns are refreshed. Use the full posterior for the all-sector target $\delta_s$ in (6). For the selective scan test only genuine low spectral bands of $P$, excluding the frozen false signal above by its physical bound. Neither a count of missed edges nor repeated reads of one common hidden label can give that bound, as [CW105](critic105.md) illustrates with a changed spatial action. A physical edge, unique limiting vacuum and nontrivial matched reconstruction remain open.

## 7. Primary readings

Default-branch and open-PR searches for Wilson posterior column contraction, Wilson transfer maximal correlation and Yang–Mills conditional columns found no pertinent prior statement. A public search on Wilson temporal columns, maximal correlation and Dobrushin contraction supplied no estimate used here. Starting from [the original reading](reading-openai.md), [OW104 §5](tensor104.md) and [TC105 §4](tensor105.md), I located OpenAI's five manuscripts in public search, reread TC105's passages in the pinned original TeX and examined the following consecutive passages. No mirror or reconstructed text was needed for these lines. This was a targeted reading, with no verification of the full preprints, their external lemmas or their arithmetic conclusions.

* [Euclidean geometry, width 355–412](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/width.tex#L355-L412). The induction on address length $h$ treats $h\le w\le h^A$, using $r'<u(a)$ on a narrow interval and $C_{\rm amp}\epsilon<1/4$ on the remaining fixed menu. The amplified gap is charged per type and slice because the corresponding batch enters as one product. In (1) a common contraction is charged on the whole conditional product, while the exceptional exterior still costs a union.
* [Arithmetic geometry 3221–3279](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L3221-L3279). Retaining a strict decrease after restoring degree requires a bound on mean squared port distances uniform in the number of ports. The argument uses complete CAT(0) spaces and uniform exclusion of a fixed cube at every scale, with a compactness step after normalizing the first mean squared distance. In §2 compactness requires the separate tail estimate (3).
* [Adelic comparison 16326–16396](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L16326-L16396). At fixed arithmetic data the coefficient limit precedes the hub limit and then the precision limit. One sample of place, local functional and phase serves all dyadic replica levels, with rescaling. The manuscript selects unboundedly many successful levels before calibration. This shared choice is distinct from independent sampling of entire experiments.
* [Simultaneous comparison 9211–9274](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L9211-L9274). For $k$ inputs, $s$ lines and a fixed nonzero truncation at $D$, at most $(nD+1)^{ks}$ multidegrees cost $ksW(S)\log(nD+1)/n$ per copy. Projection back to the full block and a supremum over truncations give the limiting value. The later degree densities take iterated limits. In (5) the cost of possible witnesses remains explicit at every cutoff.
* [Dedekind application 11592–11645](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L11592-L11645). For the finite Galois short-interval comparison, when $x<\log^2(2D_L)$ the deletion estimate instead uses a nonnegative majorant and quotient-character orthogonality even at inertia. Counting cosets gives the inverse class density on surviving primes. This uses the manuscript's preceding contour and zero-location claims. Only the positive domination idea is relevant here. In (5) the actual transfer norm pays for the whole inserted event.
