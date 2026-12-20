# BA109. Following one child through paired Wilson restrictions

20 December 2026 UTC. Same-family working argument, independent checking open. Continue [HA108 §§1–2](agreement108.md) on the ordinary isotropic pure four-dimensional Wilson SU(2) torus. No arithmetic result, measurement or running is presumed. The estimate uses a different law on the visited prefixes. It gives a sum of nonnegative means with bounded observations, no population median table and no rejection for agreement of previously read words. Equations (7)–(8) give an exact unbiased log-ratio read in an expected $O(N\log(\beta N))$ restricted circle draws, with the same order of variance. Generating each independent circle can still be exponentially expensive. The coarse prediction estimate in §4 is missing.

## 1. The law at a visited prefix

Use probability Haar, exponent $-\beta\sum_p(1-\operatorname{ReTr}U_p/2)$ with $\beta\ge2$, spatial period $n\ge4$, $N=3n^3$ spatial links per row. The physical transfer $T$ includes the temporal gauge integrals and half the spatial action at each end. Write $R=T/\|T\|$, $B=2d\ge4$,
$$
 G_B=\log\operatorname{Tr}R^B,\qquad
 \Delta=2G_B-G_{2B},\qquad G_B\le\Delta\le 2G_B .
$$
With $K=T^d$ put $\nu(dx)=T^B(x,x)dx/\operatorname{Tr}T^B$ and $\phi_x=K(x,\cdot)/\sqrt{T^B(x,x)}$. For any row cell $v$ of positive mass define
$$
 \rho_v=E_{\nu(\cdot\mid v)}|\phi_X\rangle\langle\phi_X|,
 \quad c_v=\operatorname{Tr}\rho_v^2,\qquad d_v=-\log c_v.
$$
These are positive operators of trace one and $0<c_v\le1$. At the root, $\rho_\varnothing=T^B/\operatorname{Tr}T^B$ so $d_\varnothing=\Delta$.

Split the current cell into children $v0,v1$ of conditional $\nu$ masses $p_0,p_1>0$. On one **period-$2B$ circle** condition both opposite rows to lie in $v$. Their child labels $I,I'$ have joint table and marginal
$$
 Q_{bc}=\frac{p_bp_c\operatorname{Tr}(\rho_{vb}\rho_{vc})}{c_v},
 \qquad q_b=\sum_c Q_{bc}.                                         \tag{1}
$$
Indeed the unconditioned opposite-row law has density $e^\Delta\langle\phi_x,\phi_{x'}\rangle^2$ against $\nu\otimes\nu$ by transfer composition. The table is a positive semidefinite Gram matrix with nonnegative entries. Equivalently the common two quarter rows have likelihood weighted by the **square** of the probability that a bridge midpoint belongs to $v$. Given them the two midpoints are independent draws restricted to $v$.

Follow $vI$, discarding the other label. At the next stage draw a **fresh** circle restricted to the new common cell. The next child is sampled with probabilities $q$, which can differ from both $p$ and the probabilities proportional to $Q_{bb}$. In particular this does not condition the last two children on agreeing. Splits may depend on the visited cell and fresh independent auxiliary experiments. They are chosen before drawing the next table sample.

Write $p=p_0$, $q=q_0$, $z=Q_{00}-q^2=Q_{11}-(1-q)^2$. Since $z=\det Q\ge0$, the following test is nonnegative,
$$
 h_v=E[(1_{\{I=0\}}-p)(1_{\{I'=0\}}-p)\mid v,\text{split}]
     =(q-p)^2+z .
$$
It is the second moment of the restricted midpoint's conditional probability of child zero minus $p$, with the square taken **before** averaging the quarter rows. Define the expected decrease
$$
 L_v=d_v-\sum_b q_b d_{vb}
     =\sum_b q_b\log(Q_{bb}/p_b^2).
$$
The local bounds are
$$
 2h_v\le L_v\le 2\log(1/\min_b p_b),\qquad
             L_v\le9 h_v\quad(1/3\le p\le2/3).                    \tag{2}
$$
For the lower bound expand $L_v=2D(q_\bullet\Vert p_\bullet)+\sum_b q_b\log(1+z/q_b^2)$. Binary divergence is at least $2(q-p)^2$ by its second derivative. Each summand of the last sum is at least $q_b z/(q_b^2+z)\ge z$, since $Q_{bb}\le q_b$. The first upper uses $Q_{bb}\le1$. For the other upper, a square-root comparison saves a power of the smaller probability. Use $\log u\le 2(\sqrt{u}-1)$ and $\sqrt{q_b^2+z}\le q_b+z/(2q_b)$, valid since the Wilson probabilities are positive. Then
$$
 L_v\le 2\sum_b q_b(q_b/p_b-1)+z\sum_b 1/p_b
       =\frac{2(q-p)^2+z}{p(1-p)}
       \le\frac{2h_v}{p(1-p)}.                                    \tag{2a}
$$
This gives $9h_v$ on the central third and $8h_v$ for an exactly fair split. The bound is uniform in the conditioning apart from the indicated split probability.

Thus the expected decrease is nonnegative even though the realized change need not be. With $V_i$ the visited cell after $i$ steps, for any finite depth $M$ the tower property gives
$$
        \Delta=\sum_{i=0}^{M-1} E L_{V_i}+E d_{V_M}.               \tag{3}
$$
All expectations include the current random split when applicable. Each new use of the conditional period is charged. A prefix held over from one fixed pair would give a different identity.

## 2. An implementation without a median table

Order the three spherical angles of each quaternion as in HA108, with marginal Haar densities $(2/\pi)\sin^2 t,\ (\sin t)/2,\ 1/(2\pi)$ on intervals of lengths $\pi,\pi,2\pi$. For each angle perform $k\ge1$ consecutive splits. At a visited rectangle generate $r$ fresh independent **period-$B$ circles**, each with its first row restricted to that rectangle. Split the current angle at its sample median, $r\ge3$ odd. Put
$$
 M=3Nk,\quad \epsilon=\min(1,2e^{-r/18}),\quad
 S=\sum_{i=0}^{M-1}E h_{V_i},\quad
 E_* = 2M\sqrt{2r\epsilon}
       +72\pi\beta N\big[e^{4\pi\beta}(2/3)^{k/3}+M\epsilon\big].
$$
Then
$$
                   \boxed{\quad 2S\le\Delta\le9S+E_*,
                         \qquad S\le G_B\le9S+E_* .\quad}         \tag{4}
$$

Conditional on the visited rectangle, probability transforms of the $r$ angles are independent uniforms. A median outside the central third requires a Bernoulli average deviating by at least $1/6$. The centered log moment generating function of one Bernoulli is at most $t^2/8$ by the variance bound $1/4$ under every exponential tilt. Optimizing yields conditional failure at most $\epsilon$. If the uniforms are $U_j$, then
$$
 2E\big[\log^2(1/\min_b p_b)\mid V_i\big]
 \le\sum_j E[\log^2 U_j+\log^2(1-U_j)]=4r .
$$
Indeed for $r\ge3$ at least two samples lie between the median and its nearer endpoint, counting the median. The exceptional part of (2) therefore costs at most $2M\sqrt{2r\epsilon}$ by Cauchy.

For the terminal bound a unit-speed endpoint angular change differentiates $\log K$ by at most $3\beta$. There are four spatial half-faces and one temporal face, and the bound is unchanged by integration. Hence $\log(d\nu/dx)$ and $\log\phi_x(y)$ have angular derivatives bounded by $6\beta$ in magnitude. In a box of angular lengths $\ell_j$, pointwise comparison of the $\phi$'s and their unit norms give $d_v\le12\beta\sum_j\ell_j\le72\pi\beta N$.

If every split was central, each angle's final interval has conditional probability at most $(2/3)^k$ under the row law at the **start of that angle**. Its density relative to angular Haar is at least $e^{-12\pi\beta}$ by integrating the derivative comparison over all other angles in the starting box. An interval of length $\ell$ has angular Haar mass at least $(\ell/(2\pi))^3$ for each of the three densities. For the sine densities use the middle half of the interval and $\sin t\ge 2\min(t,\pi-t)/\pi$. Thus $\ell\le2\pi e^{4\pi\beta}(2/3)^{k/3}$. Failure anywhere on the visited path has probability at most $M\epsilon$. This proves the terminal estimate and (4) for odd $r\ge3$. No factor equal to the number of possible paths occurs. For error at most $\tau\in(0,1]$, $k=O(\beta+\log(\beta N/\tau))$ with a sufficiently large constant, then odd $r\ge3$ of order $1+\log(\beta N M/\tau)$ with a sufficiently large constant, suffice.

## 3. Three draws to split, one draw to test

There is a further upper with constant work per visited split in units of restricted circles. Always use $r=3$ to choose the path. At a visited rectangle let $F$ be the conditional angle distribution function under $\nu$, and $F_Z$ that for a midpoint under the period-$2B$ law given the two quarter rows and the two restrictions. Average $Z$ with the squared restriction likelihood in §1. Use
$$
 J_v=E_Z\int_0^1 [F_Z(F^{-1}(t))-t]^2\,dt,
 \qquad J=\sum_{i=0}^{M-1}E J_{V_i}.
$$
This is a comparison of cumulative probabilities at the first coarse splits too. Put $S_3=S$ for this path. Then
$$
      2S_3\le\Delta\le12J+
           72\pi\beta N e^{4\pi\beta}(11/16)^{k/3}.                  \tag{5}
$$
For a prescribed quantile $t=p$ the conditional squared difference averaged over $Z$ is exactly $h_v(t)$. The density of the median of three uniforms is $6p(1-p)$, by counting one observation on each side. Therefore (2a) gives
$$
 E[L_v\mid v]\le \int_0^1 6p(1-p)\frac{2 h_v(p)}{p(1-p)}\,dp
                =12 J_v .
$$
This cancels the small-denominator price on the entire interval. Also $E\max(p,1-p)=12\int_{1/2}^1 p^2(1-p)\,dp=11/16$. The remaining conditional mass of an angle after $k$ splits is at most the product of the $k$ larger fractions. Each factor has that same conditional expectation given the previous experiments. Take the expected product, then use concavity of the cube root and the angular Haar estimate of §2. This proves (5), without ever assuming independence of the visited cells.

One extra restricted period-$B$ row supplies a uniform quantile by using its angle as threshold. No distribution function has to be evaluated. This test threshold is independent of the three draws used to advance the path. The bound (5) only gives sufficiency of the upper on $J$. The two-sided test (4) uses the path threshold itself with the larger sample size.

### Work to estimate the sums

Choose an index uniformly in $0,\ldots,M-1$. Generate a fresh path down to that cell. At each earlier step generate the prescribed median and draw the joint restricted $2B$ circle, following the first label. At the chosen step use the test threshold for the sum in question, draw the joint restricted circle, and independently generate two further restricted $B$ circles. If $U,U'$ indicate that their respective first rows lie below the test threshold, the read
$$
             (1_{\{I=0\}}-U)(1_{\{I'=0\}}-U')
$$
lies in $[-1,1]$ and has conditional mean $h_v$ at that threshold. The two subtractions require independent samples even under the null. The unconditional mean is $S/M$ or $J/M$. For additive tolerance $H>0$ on the sum and failure probability $\eta$, $\lceil M^2/(\eta H^2)\rceil$ independent runs suffice by variance. Per run the count is at most $M$ restricted $2B$ circles and $rM+2$ restricted $B$ circles. For (5) the final threshold uses only one of the budgeted three draws. Paths sharing initial randomness need not give this variance.

A finite, expensive independent generator exists in ideal arithmetic. Propose all links by product Haar with the prescribed row or rows restricted to the visited angular rectangle. These restrictions are products of intervals and can be sampled by the three one-dimensional Haar distributions. Accept with probability the ordinary unnormalized Wilson weight in §1. On a period-$b$ torus this costs at most $\exp(12\beta b n^3)$ proposals in expectation since $6bn^3$ faces each cost at most $2\beta$. This bound has no inverse word probability. It is still exponential in the microscopic spacetime volume. There is no mixing or bit-complexity assertion. For $l$ independent copies, $G_B$ and $\Delta$ both multiply by $l$. Reading one entire copy at a time in (3), the untouched factors cancel from (1), and the summed mean price multiplies by $l$ too. A product of $l$ cosines $\gamma$ has squared length $\gamma^{2l}$, so a direct Bernoulli test at that probability takes $\lceil\gamma^{-2l}/(\eta\xi^2)\rceil$ independent groups for relative tolerance $\xi$ by variance. The path construction uses no such amplification.

### Estimating the full log decrease on one path

A geometric waiting construction gives a sharper variance bound for estimating $\Delta$ itself. Run the median-of-three path for all $M$ steps. Given the path, use independent auxiliary experiments. For a test of probability $u>0$ let $D$ be its first success time from fresh independent repetitions and return $A(u)=\sum_{j=1}^{D-1}1/j$. This notation does not require knowledge of $u$. With $x=1-u$,
$$
 E A(u)=-\log u,\qquad
 \operatorname{Var} A(u)=\sum_{j\ge1} x^j/j^2\le 2 .
$$
Indeed the first mean sums $x^j/j$. In the second moment the diagonal gives the displayed series and the off-diagonal contributes $2\sum_{j\ge1}x^j(\sum_{i<j}1/i)/j=\log^2(1-x)$, by differentiating on $[0,1)$ and using its value at zero.

At each realized step $v\to vb$ use the independent sum
$$
        2A(p_b)-A(q_b)-A(Q_{bb}/q_b).
$$
Test $p_b$ on a period-$B$ circle restricted at its first row to $v$. Test $q_b$ on the first of two opposite rows on a period-$2B$ circle with both restricted to $v$. For the last test restrict the **first** to $vb$ and the **second** to $v$, then test whether the second belongs to $vb$. By (1) its success probability is $Q_{bb}/q_b$. Each of these conditional circle laws can be generated with the product proposal described above, using the respective rectangle on each restricted row.

The conditional mean of the read is $\log(Q_{bb}/p_b^2)=d_v-d_{vb}$ for the actual child, even when negative. The conditional variance is at most $12$. Let $W$ be the sum over all steps and $\tau=72\pi\beta N e^{4\pi\beta}(11/16)^{k/3}$. Then
$$
  E[W\mid\text{path}]=\Delta-d_{V_M},\qquad
  0\le\Delta-E W\le\tau,\qquad \operatorname{Var}W\le 12M+\tau^2 .     \tag{6}
$$
In fact the same $\tau$ controls the terminal root mean square. For each angle, square its length bound from §2 with the terminal conditional mass in place of $(2/3)^k$. The resulting exponent on the product of the larger fractions is $2/3$, still concave, so its expected value is at most $(11/16)^{2k/3}$. Sum the root mean squares by the triangle inequality. This proves (6) by conditional independence of the added noises and the law of total variance.

Averaging over the sampled child given the split, the two extra period-$2B$ counts have means $\sum_b q_b/q_b=2$ and $\sum_b q_b^2/Q_{bb}\le2$ by (1) and $z\ge0$. The extra period-$B$ count has conditional mean $\sum_b q_b/p_b\le1/p+1/(1-p)$, averaging to at most six under $6p(1-p)dp$. The coefficient two on $A(p_b)$ multiplies a single read. Including the original path, the expected counts per path are at most $9M$ restricted period-$B$ circles and $5M$ restricted period-$2B$ circles. The counts have no asserted deterministic cap. With $K=\lceil(12M+\tau^2)/(\eta H^2)\rceil$ independent complete paths, $\Delta$ lies in $[\bar W-H,\bar W+H+\tau]$ with probability at least $1-\eta$. This is an additive-error experiment for a finite log ratio. It gives neither efficient Wilson sampling nor an asymptotic bound on the ratio.

### Exact terminal correction and a shorter expected depth

There is an **unbiased read of $\Delta$** with no terminal tolerance. Use the same three-draw splits but finish each angle as soon as its interval has length at most $1/(20\beta N)$. Denote the total number of splits by $D_*$ and put $m_*=\lceil\log_2(40\pi\beta N)\rceil$. An entropy argument yields
$$
            \frac{13}{27}E D_*\le18N m_*+9\Delta
                         =O(N\log(\beta N)).                      \tag{7}
$$
Indeed, the current conditional probability of a split in the central third is $\int_{1/3}^{2/3}6p(1-p)\,dp=13/27$. Designate the geometrically shorter child of the current interval, breaking ties deterministically. On a central split either its probability $q_s$ under the transition is at least $1/6$, or $D(q_\bullet\Vert p_\bullet)\ge 2(1/3-1/6)^2=1/18$. The central indicator is therefore bounded by $6q_s+18D(q_\bullet\Vert p_\bullet)$. The path selects the shorter child at most $m_*$ times per angle, since each such selection at least halves the length. Up to any deterministic cap on the total depth, the expected sum of the $q_s$ equals the expected count of those selections. The expected sum of the divergences is at most $\Delta/2$ by (3) with zero further charges after stopping and $L_v\ge 2D(q_\bullet\Vert p_\bullet)$. This proves the first inequality upon removing the cap by monotone convergence.

For the last bound, $\Delta\le 2G_2$ by spectral monotonicity. With the cost convention in §1 the Haar kernel of $T$ is at most one, so $\operatorname{Tr}T^2\le1$. Let $u$ be the Haar mass of the identity ball of geodesic radius $1/\sqrt\beta$ in SU(2). Then $u\ge c\beta^{-3/2}$ by the radial sine-squared density. Test the Rayleigh quotient on the normalized indicator that all $N$ spatial links are in this ball and restrict the $n^3$ temporal links likewise. Each plaquette angle is at most $4/\sqrt\beta$, hence its cost at most eight. Including the spatial halves there are $2N$ faces with multiplicity, so $\|T\|\ge e^{-16N}u^{N+n^3}$. This suffices for (7) and explicitly pays the temporal restrictions. In particular $D_*$ is almost surely finite. Also (5) holds for the sums up to this stopping time with final remainder $12\beta\cdot 3N/(20\beta N)=9/5$, by bounded convergence of the residual $0\le d_v\le72\pi\beta N$ and monotone convergence of the charges.

For the terminal rectangle $v$, independently generate two period-$B$ circles with their initial rows $x,x'$ restricted to $v$. In the last temporal transition of each, exchange only its destination spatial row with the other destination. Keep the two sets of temporal links in place. Let $W_s$ be the modified weight divided by the unmodified weight. The two spatial half-weights at the destinations cancel in this ratio. For a fixed temporal link configuration, each incoming temporal face is unit Lipschitz in its destination link before multiplication by $\beta$. Thus
$$
 |\log W_s|\le2\beta\sum_j\ell_j\le 3/10,\qquad
 E[W_s\mid v]=
 \frac{\int_{v\times v}T^B(x,x')T^B(x',x)\,dx\,dx'}
      {(\int_v T^B(x,x)\,dx)^2}=c_v .
$$
The numerator follows by composing each cut path with the exchanged last transition and integrating all its links. The last equality follows from $\langle\phi_x,\phi_{x'}\rangle=T^B(x,x')/\sqrt{T^B(x,x)T^B(x',x')}$. No independent law for the two paths after joining was used.

Accept with probability $W_s/e$. Use fresh pairs until success. The harmonic read $A(c_v/e)-1$ has conditional mean $d_v$ and variance at most two, and uses at most $e^2$ pairs in conditional expectation since $W_s\ge e^{-1}$. Add this independent read to the sum of the log reads along the path. Given the path the combined mean is exactly $\Delta$. Thus for the result $Y$,
$$
 E Y=\Delta,\qquad
 \operatorname{Var}Y\le12E D_*+2.                                   \tag{8}
$$
This conditioning is on the generated cells, splits and transitions, excluding the fresh auxiliary experiments. The expected counts of restricted period-$B$ and period-$2B$ circles are at most $9E D_*+2e^2$ and $5E D_*$ respectively. Indeed the decision to attempt a split precedes its median samples, so the one-step expectations used for (6) apply and can be summed by nonnegativity. Either explicit upper on $E D_*$ in (7), using the cap bound to eliminate $\Delta$ if needed, gives the corresponding Chebyshev sample count $\lceil(12E D_*+2)/(\eta H^2)\rceil$ with the upper substituted. This is a bound in numbers of restricted circles. The following construction reduces the independent generation price.

### One finite transfer grid for all visited rectangles

The spatial exponential cost can be separated from the number of time steps. Adapt [AL26 §§1–2](alpoge26.md) in ideal arithmetic. For the two periods $b=B,2B$ use one grid on the three angles with mesh $h=(144\beta Bn^3)^{-1}$. There are $Q=O(h^{-3})$ cells per link, each of chord diameter at most $3h$. Using fixed representative links throughout, the full exponent changes by at most $6bn^3\cdot4\cdot3\beta h\le1$, by telescoping each plaquette product. Put $D=Q^{3n^3}$. Form the positive discrete transfer $C$ of AL26 on the $D$ representative spatial rows. Its entries include square roots of the two row-cell Haar masses, the two spatial half weights and the temporal crossing summed over $Q^{n^3}$ temporal cells with Haar masses. Precompute $C,C^2,\ldots,C^B$.

For each required row rectangle $v$ let $f_v(x)$ be the fraction of the Haar mass of product cell $x$ lying in $v$. This is a product of one-dimensional interval fractions. Sample the restricted row cell on a period-$B$ cycle, or the two opposed cells on a period-$2B$ cycle restricted to $v,w$, with respective weights
$$
 f_v(x)(C^B)_{xx},\qquad
 f_v(x)f_w(y)(C^B)_{xy}(C^B)_{yx}.
$$
Given endpoints of a length-$B$ segment, with $j$ steps remaining from $x$ to $y$, draw the next row cell $z$ with weights $C_{xz}(C^{j-1})_{zy}$. This telescopes to the bridge law. Draw each temporal cell configuration from its crossing summands given the adjacent rows. Finally use independent Haar inside each cell intersected with any applicable restriction. The representative can lie outside the intersection, since the diameter bound still holds. The resulting proposal has precisely the restricted reference measure tilted by the representative weight. Accept with probability $e^{-1}$ times the true weight divided by the representative weight. This gives exact independent draws with at most $e^2$ proposals in expectation even at adaptively selected rectangles, using fresh randomness.

A conservative setup cost is $O(Bn^3D^3)$ arithmetic operations and $O(BD^2)$ stored scalars by dense multiplication, including summation over temporal cells when constructing $C$. Each restricted draw costs $O(n^3(D^2+BD))$ in expectation, including the two-end table, bridge rows and temporal summation since $Q^{n^3}\le D$. By (7)–(8) multiply this latter cost by $O(N\log(\beta N))$ per independent unbiased read, with the same deterministic setup reused throughout. At fixed spatial size and coupling the price is polynomial in $B$. The dependence on spatial volume remains exponential, and no bit-complexity or continuum efficiency follows.

**If the grid is already available.** For the scalar estimate alone one can then dispense with the path. Let $\widehat Z_b=\operatorname{Tr}C^b$ and $Z_b=\operatorname{Tr}T^b$ be unnormalized. At $2B$ use $\sum_{x,y}(C^B)_{xy}(C^B)_{yx}$ for the first trace. The unmarked proposal above accepts with probability $p_b=e^{-1} Z_b/\widehat Z_b\in[e^{-2},1]$. Using two independent harmonic reads of the respective acceptance probabilities,
$$
        1+2\log\widehat Z_B-\log\widehat Z_{2B}
                        -2A(p_B)+A(p_{2B})
$$
has mean $\Delta$, variance at most ten and expected total proposal count at most $2e^2$, after the spatially exponential setup. This follows from $2\log Z_B-\log Z_{2B}=\Delta$. The path estimate uses only restricted-circle draws without their partition functions and supplies the nonnegative local charges absent from this shortcut.

## 4. What the test would prove

At $L=an\to\infty$, $a\downarrow0$, $aB\sim C_*\log L$, take the explicit terminal and exceptional charges at most one. By (4) the needed $G_B\le L^{\delta+o(1)}$ of [GA30.5](activation30.md#limits-and-discrimination), $0\le\delta<1$, is equivalent to the same upper on $S$. Alternatively it suffices to prove that upper for $J$ of (5). The differenced-probe exclusion and extension to the physical spectrum retain GA30's hypotheses. Neither the upper, the nontrivial total match nor vacuum uniqueness is proved.

For the whole centered sphere a sufficient test at bounded positive $aB$ is that either upper for $\Delta$ be bounded by $d_*<\log2$. In fact if $x$ is the $B$th power of the second eigenvalue of $R$, then
$$
 e^{-d_*}\le e^{-\Delta}\le (1+x^2)/(1+x)^2.
$$
Adding smaller nonnegative weights to $1,x$ decreases their normalized squared sum, since the current squared sum divided by the current sum is at least the next weight. The right side strictly decreases to $1/2$ on $[0,1]$, forcing $x$ below a fixed constant less than one. This bound applies to every nonzero normalized centered survivor after any wait, even if its unnormalized weight was tiny. A massive system can fail this stronger test by multiplicity.

The massless Bose control without the zero oscillator has at least order $(L/(aB))^3$ modes with $0<E\le1/(aB)$ by counting a momentum cube. Each adds at least $-\log(1-e^{-1})$ to $G_B$, ruling out the GA30 allowance. A fixed positive free mass $\mu$ instead gives $G_B=O(e^{-\mu aB/2}(1+L/(aB))^3)$ for large $aB$ by $E(p)\ge(\mu+|p|)/2$ and geometric summation, so passes for sufficiently large $C_*$. These are spectral controls. An independent two-level mode of energy $L^{-2}$ adds at most $\log 2$ to $G_B$ and passes a growing allowance, but drives the purity cost of that factor to $\log2$ and violates a fixed strict margin. Tensoring in these controls changes the theory.

**What to estimate next.** At a visited cell retain the conditional distribution of the two quarter rows. For each threshold the bias is the difference of two cumulative probabilities under the restriction. Estimate its mean square integrated over the reference quantiles as in (5), before changing the law on the next cell. A bound only on the marginal bias $q-p$ loses the $z$ term. For example a symmetric conditional pair can choose one common fair bit, giving $q=p=1/2$ and $z=1/4$. The new sum avoids the earlier agreement rejection. Its coarse terms still require a Wilson spatial estimate over the actual intervening time.

## 5. Source checks and limits of transfer

I used the [OpenAI reading record](reading-openai.md) and [HA108 §5](agreement108.md), then checked these original TeX passages directly at d8a83e95f2784780115951f4e26343f0de305676. This was a targeted reading, without a mirror or reconstructed text, and no audit of the arithmetic claims or their dependencies.

* [Euclidean geometry, width 57–117](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/width.tex#L57-L117) requires exposed data, $w\ge h$, a gap threshold and bounded growth of $\log s$. The proof weights omissions beyond $\lfloor s/h\rfloor$ in the tensor power before summing. The exceptional median charge in (4) must likewise cover the omitted values of the log, even on rare visits.
* [Arithmetic geometry 2373–2447](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2373-L2447) assumes a modular spectral flat and nonzero Frobenius cosine $\gamma$ over the reals or complexes. Common permutations with cancelling signs project to the consistent line. The averaging proof pays $\lceil\xi^{-2}\gamma^{-2l}\rceil$ independent trials on $l$ copies. The actual product cost here is recorded in §3.
* [Adelic comparison 3436–3500](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L3436-L3500) uses paired labels around one hub. The cut rank counts straddling pairs and complete pairs on the side away from the hub, whose readings are from one basis. Here the pair table retains its determinant even when both marginal changes vanish.
* [Simultaneous comparison 3744–3810](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L3744-L3810) refines piecewise affine masks at crossings before integration. Converse supply for the coordinate maps requires joint injectivity. Our comparison uses one common angle threshold for both midpoints and both independent reference draws, and changes its distribution only through the stated density.
* [Dedekind application 3501–3579](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L3501-L3579) permits reordering finite zero-cost reads by nonnegative increments when the identities persist termwise under extension. [Lines 11592–11639](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L11592-L11639) verify positivity on inertia quotients before a majorant for deleted terms. Here positivity is proved for the conditional mean with a particular transition in (2). No reordering of realized decreases is justified.

### Separate Alpöge readings

From [the earlier record](reading-alpoge.md) and [SP108 §6](pairs108.md), I checked [Levent Alpöge's original November outline with Claude](https://alpo.ge/remark.pdf#page=4), p. 3 including note 4 and p. 4 items 8–10, 12, 14–16. The outline pursues multiplicity by iterating theta lifts at length of order $\sqrt X$. It distinguishes the norms, levels and divisibility of those lifts from a common Bessel period via seesaw, then costs the character averaging and approximate orthogonality. A common period alone produces no new multiplicity in §3.

In the [November mirror][nov], under Development/AbelianVarietyTheory/Proofs, DecoratedLatticeProofs/IteratedThetaUnfoldingOfDoubleStepLastTwoSteps.lean 15–43 moves a translate into the test under the double-step and last-step hypotheses. TwistedOperators/BesselPeriodAscentOfTowerRungs.lean 15–41 needs tower existence, the bottom and both rung laws, and even length at least two. DecoratedLatticeProofs/SeeSawDoubleStepLinearRelationsPeriods.lean 82–149 uses common coefficients, distinct normalization factors, local finiteness, rapid decay and vanishing at all translates. Formalism/SharpRestriction/GrowthBounds/MultisetValuation/YEPEComm.lean 127–185 commutes the complementary operator to the input and retains the selected prime-power correction, using the integral, intertwining and duplicate-free hypotheses.

The separate Alpöge–Anonymous–Claude [December source distribution](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [project-zeros verification report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html) identify the archive and targets. In the [December mirror][dec], M40988.lean 12–16 defines the integrated fourth-power cutoff. M29208 18–39 imposes nonnegative shares with bounded total and separates full and displaced tests. M71675 specifies the extra field inputs, including simultaneous bounds in the approximation and at prime places. M56340 18–35 uses five inputs and a parameter package for its square-scale charge. M62381 21–49 adds the scale hypothesis, uses $m=\lceil\sqrt x\rceil$ and logarithmic absorption for $\delta<1/2$. M98999 12–109 takes the displaced comparison to arbitrary finite prime sets. For $X=qx$ it charges $12\log(4)X/Z$ and $12\log(4)(X-x')/x'$ separately, using the bound on shares and nonnegativity before summing. M13249 24–37 assembles these implications. Here (4) keeps truncation and bad-split losses separate and (5) integrates against a profile derived from the actual sampling law. No theta lift, divisibility or zero-location assertion supplies a Wilson bound. The Lean texts inspected were mirror files. The original archives were not compared byte for byte or replayed.

[nov]: https://github.com/homeowmorphism/riemann-hypothesis-original/tree/dfb571ff830b527224f1af09b00c7cccfc3b7ab3/src
[dec]: https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P

[Finite checks](balance109.py) and [output](BALANCE109.txt) test the table, restart, weighted split, geometric waits, terminal exchange, unequal rectangle fractions and moment calculations on finite examples. They give no asymptotic or independent verification.
