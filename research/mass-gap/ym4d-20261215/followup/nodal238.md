# NT238. How close can two nearly invariant Wilson sectors be?

28 December 2026 UTC. A comparison on the actual normalized transfer at every coupling. A full row and **one sum** of transported neighbors suffice. Arbitrary changes of all links together cost the sum of squared chords with no list complexity or number of links outside that sum. The estimate applies to disjoint signs of the slowest eigenfunction even if a sign has negligible vacuum probability. We have no uniform upper on their separation.

## 1. A local comparison with an adaptive coupling

Use ordinary isotropic pure four-dimensional SU(2), probability Haar, cost $\beta(1-\operatorname{Tr}U_p/2)$ once per plaquette, $\beta>0$, even periodic spatial side $s\ge 8$. Write $P$ for the Markov conjugate of the transfer with both spatial half weights, time links integrated and true Perron division as in [MD217](motion217.md). Use the infinite-time stationary cylinder with row law $\pi$, and an integer $m\ge1$ lattice steps per physical unit. Work on the gauge-invariant space, since the rest has zero transfer. The positive semidefinite compact transfer has simple top at each cutoff by the quaternion expansion, gauge projection and strict kernel positivity.

Take three consecutive spatial rows. Retain the true temporal links to transport both outside rows into the frame of the middle row $x$. Call the transported rows $a,b$, and put $h=a+b$ in the quaternion embedding. Writing $u=(x,h)$, denote its law by $\sigma$. Use $\|x\|^2=\sum_i |x_i|^2$ without volume division. For $\kappa>42\beta$ let
$$
 B_\kappa(u,u')=\frac\kappa2\|x-x'\|^2+
          \frac{3\beta^2}{2(\kappa-42\beta)}\|h-h'\|^2 .        \tag{1}
$$
We may minimize this over a common gauge action on $(x',h')$ in (2), (4) and the gauge-invariant pointwise difference estimate. The raw divergence (3) uses unminimized coordinates, or the second law must be rotated too. In particular $\kappa=96\beta$ gives coefficients $48\beta,\beta/36$.

For every coupling $\Xi$ of $\sigma$ with itself and every real gauge-invariant $f\in L^2(\pi)$,
$$
 \boxed{\int e^{-B_\kappa}|f(x)-f(x')|^2\,d\Xi
             \le8\langle f,(I-P^2)f\rangle.}                   \tag{2}
$$
The coupling may depend on $f$ and on the cutoff. There is a simultaneous pointwise estimate in §2. Compared with [FM217 (3)–(4)](feedback217.md), a sum of absolute displacements can diverge at bounded quadratic cost. We pay for the change of $h$ as well. A comparison for arbitrary couplings of just the middle rows does not follow.

A sufficient target is that for each centered unit $f$ some $\Xi,\kappa$ give a left side at least $c/m$, with $c>0$ fixed. This implies $q_m^2\le e^{-c/8}$ for $q_m=\|P^m|_{1^\perp}\|$. It is enough to test unit vectors with $\langle f,(I-P^2)f\rangle\le 1/m$, replacing $c$ by $\min(c,8)$. The inequality applies to the normalized survivor after any wait. In §3 we give a different target requiring no prescribed signal on either sign.

## 2. A common auxiliary row, with the exact conditional normalization

Given the outside rows and both time-link arrays, $x$ has density
$$
 p_h(x)\propto\exp\{\beta [S(x)+h\cdot x]\},\qquad
 S(x)=\sum_{p\ \mathrm{spatial}}\operatorname{Tr}U_p(x)/2 .
$$
Indeed the two spatial halves multiply, and all Perron factors at the middle cancel. The same conditional holds given $h$ alone. Observe each $x_i$ independently as a unit quaternion $y_i$ with density $e^{\kappa x_i\cdot y_i}/Z(\kappa)$, where $Z$ is the one-site Haar integral. Given $y,h$, redraw the middle row $z$ with the exact posterior
$$
 p_{h,y}(z)\propto\exp\{\beta S(z)+(\beta h+\kappa y)\cdot z\}.
$$
Let $L_u$ be the resulting joint law of $(y,z)$ for starting data $u$. We prove
$$
 D(L_u\Vert L_{u'})\le B_\kappa(u,u') .                          \tag{3}
$$

The observation divergence is at most the first term of (1) since $E[y_i\mid x_i]$ is a scalar in $[0,1]$ times $x_i$. In the posterior comparison **hold $y$ fixed**. The field at site $i$ conditional on all other links is $\kappa y_i+\beta h_i$ plus the four spatial staples times $\beta$. Even under linear interpolation of the other fields and staples it has length at least $r=\kappa-6\beta$. For a unit quaternion $v$ with density proportional to $e^{w\cdot v}$, $|w|\ge r$, one has
$$
 E|v-w/|w||^2\le 3/|w|.
$$
Indeed $1-v\cdot w/|w|$ has the gamma density of shape $3/2$ and rate $|w|$ reweighted by the decreasing factor $(2-t)_+^{1/2}$, up to normalization. Its mean can only decrease by the two-copy covariance identity. The variance of any $l$-Lipschitz test is at most $3l^2/r$ by subtracting its value at the pole. Differentiation in a field direction and covariance Cauchy therefore bound the change in mean of that test by $3l/r$ times the field displacement.

For completeness let $M_{ij}$ count shared spatial faces for different links, $M_{ii}=0$. It is symmetric with row sums 12. Set $c=3\beta/r$, $C=cM$ so $\|C\|_2\le12c<1$. A changed neighbor moves a staple by at most its chord change. For a test with vector of single-coordinate Lipschitz constants $l$, refreshing link $i$ by its posterior conditional sets constant $i$ to zero and adds at most $C_{ij}l_i$ to each other constant. Changing $h$ to $h'$ in this update changes the test by at most $c l_i |h_i-h'_i|$.

Average the refresh uniformly over the $n=3s^3$ links to form $K_h$. Iterating $K_h$ gives constants bounded by $[I-(I-C)/n]^j l$ after $j$ updates. The oscillation tends to zero at each finite size, and $p_{h,y}$ is invariant. Telescope the two stationary expectations by inserting $(K_h-K_{h'})K_h^j$ under $p_{h',y}$ and summing over $j\ge0$. The absolute difference is at most
$$
 c\langle (|h_i-h'_i|)_i,(I-C)^{-1}l\rangle.
$$
For linear tests $v\cdot z$ take $l_i=|v_i|$. Thus $\|E_{h,y}z-E_{h',y}z\|\le 3\beta\|h-h'\|/(\kappa-42\beta)$. Integrating the derivative of the posterior log normalizer along the segment in $h$ gives the second term in (1) for the conditional divergence. This proves (3) by the chain rule. Interpolating $y$ through zero would invalidate the argument.

Put $D_f(u)=E_{L_u}|f(x)-f(z)|^2$. For the affinity $\rho=\int\sqrt{dL_u\,dL_{u'}}$, Jensen on the likelihood ratio gives $\rho^2\ge e^{-B_\kappa}$. Split $f(x)-f(x')$ at $f(z)$ before integrating against the geometric mean. Cauchy on the two terms gives
$$
 \rho |f(x)-f(x')|\le\sqrt{D_f(u)}+\sqrt{D_f(u')},
 \qquad e^{-B_\kappa}|f(x)-f(x')|^2\le 2[D_f(u)+D_f(u')] .
$$
Choose invariant representatives. Gauge invariance makes $D_f$ invariant under the same simultaneous rotation, permitting the minimum in (1). At stationarity $E D_f=2E\operatorname{Var}(f(x)\mid h,y)\le2\langle f,(I-P^2)f\rangle$. Indeed conditioning on both exact outer rows, time links and $y$ gives the very same posterior, and conditioning on one raw outer row gives the bound by reversibility. This proves (2). This integrated comparison uses no choice of a preferred set of directions.

## 3. Testing opposite signs without a lower on their stationary masses

Write $q=q_1>0$, $g=-\log q$ in lattice units. Let $A_+,A_-$ be the two strict sign sets of any real second eigenfunction of $P$. They have positive mass. On each set $A$ let $\theta$ be the top eigenvalue of $1_A P1_A$, $v$ its nonnegative unit eigenfunction on $A$, extended by zero. Then $\theta\ge q$, by testing on the corresponding positive or negative part and retaining the nonnegative crossing term. Compactness and strict kernel positivity give $v>0$ almost everywhere on $A$. On $A$ it is bounded above and away from zero at each fixed cutoff from the integral equation, without uniformity.

Use the stationary chain with law $v^2\pi$ and kernel $P(x,dx')v(x')/(\theta v(x))$ on $A$. Attach the true conditional time links to each bond. Denote by $\sigma_\pm$ the resulting laws of $(x,h)$ on two bonds. For **every** coupling $\Xi$ between them,
$$
 \boxed{\qquad E_\Xi e^{-B_\kappa}\le8g.\qquad}                    \tag{4}
$$
Start an unrestricted chain with the same initial $v^2\pi$. The two-step path likelihood of the restricted chain telescopes on survival to $v(X_2)/(\theta^2 v(X_0))$. Its entropy relative to the unrestricted path is $-2\log\theta$ by stationarity. Add the same observation channel to both laws. Under the unrestricted law, conditioning on the outer rows, transports and observation still gives exactly $p_{h,y}$. Under the restricted law the middle row belongs to $A$. Hence the expected $-\log p_{h,y}(A)$ under the restricted exterior and observation is at most $2g$ by the conditional entropy inequality. In particular for $f=1_{A_+}$ each restricted mean of $D_f$ is at most $2g$. On opposite signs the pointwise indicator bound proves (4). This uses the survival argument of [TE27.4](tensor27.md) with two different exterior laws. No bounded heat or isolated band is assumed.

For any chosen alignment in a coupling, write $R=E\|x-x'\|^2$, $H=E\|h-h'\|^2$. Jensen and optimization of the **single** $\kappa$ after averaging give
$$
 \beta(21R+\sqrt{3RH})\ge\log(1/(8g)).                           \tag{5}
$$
Use a limit if a cost vanishes. More strongly, if $q_m\to1$ then for each choice of $\kappa$ the coupled mass with $B_\kappa\le\log m$ is $o(1)$ since $mg\to0$. For $\beta\sim A\log m$ this excludes opposite signs interleaved at fixed small *total* squared distances in $x,h$, even for changes of every link and a coupling selected after seeing both sign laws. For $0<c\le8$, a uniform lower $E_\Xi e^{-B_\kappa}\ge c/m$ for some coupling at each cutoff would give $q_m\le e^{-c/8}$. It suffices to get that lower on every pair of disjoint gauge-invariant sets with $-\log\theta_\pm\le 1/m$. For arbitrary such sets replace $8g$ in (4) by $4(-\log\theta_+-\log\theta_-)$.

A joint draw requires two paths with the specified marginals including the restricted Perron weights. For a prescribed coupling, $N$ independent coupled draws of $e^{-B_\kappa}$ give variance of the mean at most $E e^{-B_\kappa}/N$. Relative tolerance $\epsilon$ at promised mean at least $c/m$ and failure probability $\eta$ costs $\lceil m/(c\epsilon^2\eta)\rceil$ independent pairs by Chebyshev, assuming exact sampling. The common $y$ in (3) is a comparison variable. Repetition on $d$ independent copies adds the divergences and replaces the lower on squared affinity by $\exp(-\sum B_i)$. Reusing one label does not provide independent draws.

### A second initial law with the same entropy bound

Let $f$ be the real second eigenfunction and $f_\pm$ its positive and negative parts, both taken nonnegative. For either sign put $A=A_\pm$, $u_0=f_\pm$. Run the **ordinary** chain from $\nu=u_0\pi/(\pi u_0)$, conditioning on survival in $A$ at both subsequent steps. Indeed $P_Au_0\ge q u_0$ for $P_A=1_A P1_A$ by the eigenfunction equation and positivity. Reversibility gives
$$
 \Pr_\nu(\text{survival})=\frac{\pi(P_A^2 u_0)}{\pi u_0}\ge q^2 .     \tag{6}
$$
The path conditioned on survival has entropy at most $2g$ relative to the unrestricted path from the same initial law. Thus (4)–(5) hold for the two new triple laws as well. Either marginal can even be mixed with the corresponding old one since the error estimate is linear in its own law. No restricted eigenfunction is needed for (6). Exact sampling from the initial law still requires the second eigenfunction. With $u_0=v$ instead, the same argument gives survival exactly $\theta^2$ and the middle marginal $v(x)P1_A(x)\pi(dx)/(\theta\,\pi v)$, involving only one factor of $v$. The distinction changes the answer on a massive control below.

## 4. Two controls

For a one-dimensional Gaussian oscillator take kernel proportional to $\exp[-(\cosh w)(x^2+z^2)/2+xz]$, $w>0$. Its ground state is proportional to $\exp[-(\sinh w)x^2/2]$. Gaussian integration gives the stationary chain with variance $V=1/(2\sinh w)$, one-step correlation $r=e^{-w}$ and innovation variance $r$. The centered norm is $r$ with unique direction $f=x/\sqrt V$ up to sign. Indeed the generating function $\exp(t f-t^2/2)$ maps to the same function with $rt$, giving the Hermite eigenbasis by Gaussian polynomial density. Given $x$, the sum of the two neighbors is $h=2rx+\sqrt{2r}\,G$ with $G$ an independent standard normal. Use (1) with $\beta=1$. The additive Gaussian observation of variance $1/\kappa$ has posterior precision $2\cosh w+\kappa$ and mean $(h+\kappa y)/(2\cosh w+\kappa)$, proving (3) by Gaussian divergence.

A sufficient version of the test in §1 only uses this slowest direction, provided one actually knows it. At $w=c/m$ with $c>0$ fixed take $x,x'$ jointly Gaussian with variance $V$, covariance $V-1/2$ for large $m$, and share $G$. At $\kappa=96$ the left side of (2) is exactly
$$
 V^{-1}[1+2(48+r^2/9)]^{-3/2}\asymp m^{-1}
$$
by integrating the unit normal difference. At $w=2\pi/(mL)$ with $L\to\infty$ the same direction defeats **all** couplings. The left side is at most $1/(21eV)=o(1/m)$ by maximizing $d^2 e^{-21d^2}$. On the actual collapsing Wilson example of [UC237 §4](unequal237.md), the failure of both sufficient lower bounds follows from (2),(4) and $q_m\to1$ on its stated inputs.

**Changing the weight at the node.** At $w=c/m$ use the initial laws (6) for the positive and negative half-lines. The positive initial density is $x e^{-x^2/(2V)}/V$ on $x>0$. The event that all three coordinates lie in $[1,2]$ has probability at least $c_0/V$, since the transition density there is uniformly bounded below. Conditioning on survival preserves this lower. Couple the two survivors by negating the entire path. On this event both differences in (1) are bounded. Hence for $\kappa=96$ one gets $E e^{-B_\kappa}\ge c_1/m$. The gapless case fails by (4), since $g=w$.

By contrast **every** coupling of the stationary restricted laws gives $o(1/m)$ here. We give details because this failure persists even with exact draws. Use the standardized variable $t=x/\sqrt V$ with standard Gaussian law $\gamma$ and let $v_w$ be the positive half-line restricted unit top vector, extended by zero. The restricted Gaussian operator is compact by the summable squared eigenvalues of the original, and positivity gives this eigenvector. In orthonormal Hermite coefficients set
$$
 \mathcal E_w(z)=\sum_{j\ge1}\frac{1-e^{-jw}}{w}|z_j|^2 .
$$
Since $\theta\ge r$, $\mathcal E_w(v_w)\le1$. For fixed $J$ the limsup of the squared tail from $J$ onwards is at most $1/J$. Thus every sequence $w\downarrow0$ admits a strongly convergent subsequence with nonnegative unit limit $v$ supported in the positive half-line. Fatou gives $\sum j|v_j|^2\le1$. This is the squared Gaussian derivative norm by taking Hermite polynomial partial sums and using the lowering rule. In particular $v$ is locally absolutely continuous in its Sobolev representative, with trace zero at zero.

The odd extension from the positive side has mean zero and squared norm two, with derivative energy at most two. For a Gaussian Sobolev function $z$, integration by parts with the Hermite polynomials gives derivative coefficients $\sqrt{j}z_j$ in degree $j-1$ (insert smooth cutoffs and use Cauchy for the tails). Hence equality is forced and only degree one remains. Thus $v(t)=\sqrt2\,t_+$, and $\mathcal E_w(v_w)\to1$ by Fatou and the upper. Also $\mathcal E_w(v)\to1$ by dominated convergence. For their mixed energy use finite-mode convergence followed by Cauchy on the tail with $\sum_{j>J}j|v_j|^2\to0$. Consequently $\mathcal E_w(v_w-v)\to0$ along every such subsequence.

For any $z$ supported in the positive half-line,
$$
 \int_{t>0} z(t)^2 \Phi(-\sqrt{rV}\,t)\,d\gamma(t)
       \le w\mathcal E_w(z),
$$
where $\Phi$ is the standard normal CDF. This is the contribution from opposite signs in the reversible Dirichlet form. For $z=v$ the integral is $O(V^{-3/2})$ by rescaling, and for $z=v_w-v$ it is $o(w)$. Hence for $v_w$ it is $o(w)$. Finally for $x>0>x'$ the integrand $e^{-B_\kappa}$ is at most $e^{-21x^2}\le C\Phi(-\sqrt r\,x)$, using the interval $[x,x+1]$ in the Gaussian tail. The claimed upper follows from the stationary positive marginal $v_w^2d\gamma$, uniformly in the opposite coupling. Thus weighting twice by the surviving amplitude can hide a narrow region that the once-weighted comparison needs.

Even a physical gap need not make (4) useful. Consider the separate two-point chain $x=\pm1$ with transition proportional to $e^{\beta xz}$, $\beta=(\log m)/2$. Its centered physical ratio $(\tanh\beta)^m\to e^{-2}$. Its opposite restricted chains are constant, so (1) costs at least $84\beta$ for all couplings, and $E e^{-B_\kappa}\le m^{-42}$. The sufficient lower based on this quadratic cost fails. This is a control of the proposed test with a different local spin space. An additional static bit would escape observation if omitted from the projections, and must be included in any claimed complete comparison.

## 5. Sources and decision

Compared [BN215 §2](bins215.md), [TE27.4](tensor27.md), MD217 and FM217. The auxiliary row is used inside the conditional comparison. Dobrushin's influence argument is proved here by iteration. At main de138ed5e845d9bce916d6c91d4e20b413fc55f6, searches of default-branch files and open PRs for Wilson nodal transfer Dobrushin, von Mises Wilson posterior, and Wilson killed chain transport returned no matching result. PRs #10124 and #10129 concern other questions. The targeted literature search for Wilson transfer, transport and nodal estimates supplied no estimate used here.

Following [the saved OpenAI reading](reading-openai.md), read the [primary sources at d8a83e9](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints), build files. Euclidean intro.tex 67–122 distinguishes common and independent triangle labels and tests direct sums. Arithmetic main.tex 447–509 deletes inconsistent repeated labels, selects one identity block by squared error, and bounds a minor using divisibility. Adelic main.tex 400–458 subtracts the product comparison to bound the sum of expected losses by height. Simultaneous main.tex 944–1012 uses alternative estimates on opposite entries, taking the large-copy limit before halving again. Dedekind main.tex 6070–6148 selects active extrema on different sides of the perturbation, charges new rows and retains the same nearly optimal sector. Here (3) keeps one observed row common inside both posteriors and pays once for changing its law. Two independent observed rows can have an extensive squared difference even at $x=x'$. The restrictions are chosen before the comparison, and the expected errors have one two-bond budget for each sign. There is no identity block with a divisible error or arithmetic height control for these real weights.

Separately read [Levent Alpöge's outline](https://alpo.ge/remark.pdf) p. 1, p. 3 note 4 and p. 4 items 8–10, 12, 14–16 on multiplicity from iterated theta lifts, a common Bessel period, divisibility, the cost per lift and averaging. Here conditioning on $h$ gives a common normalized comparison for all origins with the same sum of transported neighbors. Copies of the test add the cost in (3). No automorphic lifting or divisibility is supplied. Consulted the distinct [December Alpöge–Anonymous–Claude distribution](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [Andrew Sutherland's report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html). Following [the saved record](reading-alpoge.md), read the [unofficial mirror](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P), M40988 on the integrated profile and two truncations, M71675 lines 39–79 on the separate metric and arithmetic requirements, M62381 lines 38–86 on rounding the square root while preserving both cutoffs, M98999 lines 43–99 on the positive far tail and splitting the close part. In (4) keeping the exponential inside the expectation retains the small-distance part that (5) loses. A mean-distance upper alone can be too costly. No archive comparison, Lean replay or number-theoretic result as premise.

**Decision.** Prefer (2) for an upper on slow survival. Seek a stationary coupling moving the actual unit low directions by mean square $c/m$ while paying bounded cost in (1), or use the full weighted integral. First try displacements of the center and opposite changes of the neighbors preserving their sum. Independent rows generally pay for the entire volume. Use (4) with the initial law (6) to exclude specific hidden signs and retain [CF238](uc238.md) for a signed comparison without a chosen coupling. The diagnosis of the signs alone cannot close the gap. Apply any uniform positive loss to fixed physical time Grams only on the same total unselected strongly continuous match. A joint sequence alone need not describe the spatial-first theory. Neither such a loss, simple unselected vacuum, nontrivial identified match nor general-group result is proved. [Finite checks](nodal238.py) test the constants, conditional comparison and controls. Same-family working mathematics pending independent review.
