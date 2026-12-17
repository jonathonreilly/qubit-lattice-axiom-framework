# TN53. How much of a Wilson prediction can all the exteriors keep?

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, tensor53. Exploratory argument at [29b3d430](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/29b3d43015b5cd771f594332a80aa457aef812df), after the [prior search](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round53.md), [PO52](posterior52.md), [CR52](critic52.md) and [QC52](comparison52.md). The estimate uses the mutual information with the entire target, even at large volume. A signed average of depth proportional to $\sqrt j$ can test the component predictable from the labels. The sampling bound for the signed version grows exponentially. The required upper on that component is open.

## 1. One label at a time, on the conditional distribution

Use [HS51 §1](static51.md) and [CR52 §1](critic52.md) at $\tau=0$, isotropic four-dimensional pure Wilson SU(2), half trace, probability Haar, even spatial side $n\ge4$, $N=3n^3$, $\beta\ge1$. Use all gauge invariants. At each cutoff take stationary time first, using the raw transfer $M(x)e^{\beta x\cdot x'}M(x')$ divided by its own positive Perron eigenvalue and conjugated by its Perron function, with stationary law $\pi$ equal to its normalized squared Perron function times Haar. At $j=2s+1$ or $2s+2$, $s\ge1$, $r=j-s-1$, tilt one expanded edge and an independent $Y\sim\pi$ by
$$
 K_r(X_0,Y)K_s(X_1,Y)/B_j,\qquad B_j=\operatorname{Tr}K_j .
$$
Use $W=\sqrt\beta(X_0+\widehat X)$ with the private opposite slice of [LB51 §2](labels51.md). Write $I=I(W;Y)$ and $\mathcal L=I(W;Y\mid U)$ for $U=W+G/\sqrt2$ with fresh standard normal $G$. Work in nats. In each of the following experiments $Y-W-Z$ is a Markov chain. Put $J=I(W;Y\mid Z)\le A\mathcal L$.

* $Z=U$, $A=1$.
* Select one of the six colors uniformly and independently. Include its index in $Z$ along with its [PO52 §1 version B](posterior52.md) exterior. Sample by that note's lift of the marginal of $W$, discarding the old target and redrawing $Y$ from its true law given $W$, independently of the lift. Equivalently use the exterior kernel given $W$ on the stated tilted pair. Then $J$ is the **average** of the six conditional informations, with $A=(1+\beta)/c_0$ by PO52 (1). Take $A\ge1$ by decreasing $c_0$ if necessary. Other fixed mixtures work with the corresponding average costs.

Introduce a separate observation $D_u=uY+B_u$ of the target, $B$ an independent standard Brownian motion in $4N$ real coordinates. At each $u>0$ and observation $d$ use the actual joint law given $D_u=d$. Let $P,Q$ be orthogonal projections onto functions of $W,Z$ respectively on that space. In particular the law for redrawing $W$ given $Z,d$ **includes** the likelihood of $d$ at $W$. Define
$$
 f=E[Y\mid W,d]-E[Y\mid d],\qquad
 [g]=\tfrac12\int_0^\infty E_{D_u}\|g\|_{L^2(W,Z\mid D_u)}^2\,du .
$$
Then exactly
$$
               [f]=I,\qquad [(1-Q)f]=J .                         \tag{1}
$$
Indeed, for $C=W$ or $Z$ the derivative of $I(C;D_u)$ equals half the mean square of $E[Y\mid C,D_u]-E[Y\mid D_u]$. To see this, the conditional density against the law of $B_u$ is $L_c(d)=E[\exp(d\cdot Y-u|Y|^2/2)\mid c]$. It solves the backward heat equation and has log gradient equal to the conditional prediction. Differentiate the integral of $L_c\log L_c$ against the forward Gaussian, obtaining half the integral of $|\nabla L_c|^2/L_c$. Subtract the unconditional formula. Bounded $Y$ gives Gaussian integrability on compact positive time ranges and convergence to zero at zero. As $u\to\infty$, $D_u/u\to Y$ in probability, so data processing and lower semicontinuity of relative entropy give the limit $I(C;Y)$ (equivalently use finite continuity partitions). Now $Q f=E[Y\mid Z,d]-E[Y\mid d]$ by conditional independence. Subtract by orthogonality to obtain (1). The initial information is finite by the bounded positive long columns at fixed cutoff. No entropy-to-variance conversion with a smallest-cell probability enters.

## 2. Reflections and the cost of keeping one observation fixed

Let $V=(2P-1)(2Q-1)$, a unitary operator at each $u,d$. For an integer $m\ge1$ put
$$
 C_m=\left[\frac1m\sum_{k=0}^{m-1}V^k f\right].
$$
Then
$$
 \boxed{\qquad 0\le I-C_m\le\frac{m^2-1}{3}\,J
                        \le \frac{m^2-1}{3}\,A\mathcal L .\qquad}   \tag{2}
$$
In fact $(V-1)f=2(2P-1)(Q-1)f$. The deficit is $(2m^2)^{-1}\sum_{k,l<m}[V^k f-V^l f]$, with terms bounded by $4(k-l)^2 J$. Sum the squared differences. At $m=2$ equality holds in the first upper. This estimate does not assume that the entropy drop decreases along a chain of posterior redraws.

On functions of $W$, $K=PQP$ is the positive self-adjoint contraction averaging the redraw $W\to Z\to W'$ at fixed $d$. For the mixture this averages all six kernels. At $x\in[0,1]$ in its spectrum, $C_m$ weights the spectral mass of $f$ in (1) by
$$
 F_m(x)=\frac{\sin^2(m\theta)}{m^2\sin^2\theta},
 \qquad x=\cos^2\theta,\quad 0\le\theta\le\pi/2,\quad F_m(1)=1 .   \tag{3}
$$
Indeed $(V+V^*)/2$ commutes with $P$ and restricts to $2K-1$. The symmetric powers $(V^k+V^{-k})/2$ follow the cosine recursion. Square the geometric sum to obtain (3). The bound $F_m\le\min(1,1/(m^2(1-x)))$ follows. Also $1-F_m\le(m^2-1)(1-x)/3$ by the same pair argument. Thus an actual common function retains its full weight. Approximate common functions with $1-x\ll m^{-2}$ retain almost all their weight. A vanishing fraction on that band alone is insufficient if the adjacent band still contributes. This calculation refers to the one predicted vector on each conditional law, with no claim about its worst eigenfunction.

A nonnegative alternative uses $D_k^*=\tfrac12\int E\langle f,K^k f\rangle\,du$, integrating the same conditional inner products. Then $0\le I-D_k^*\le kJ$ by $1-x^k\le k(1-x)$. The signed expression trades $k$ of order $j/A$ for $m$ of order $\sqrt{j/A}$ in the degree of the test. It gives no free reduction in sampling work.

## 3. A finite window at the true Wilson tilt

Write $C_m^{[b,T]}$ for the same integral restricted to $b\le u\le T$. For absolute small $b>0$ and $T\ge24\beta$,
$$
      0\le C_m-C_m^{[b,T]}\le C N\big(b^4+\beta/T\big).             \tag{4}
$$
The small end is at most $I(W;D_b)$. The two projected columns are invariant under vertex gauges on $Y$ separately from $W$. Consequently a fresh independent gauge on $Y$ leaves $(W,Y)$ unchanged in law. Apply [FC52 (1),(3)](forest52.md) to $D_b/\sqrt b$ with input $Y$, strength $b$. This needs the separate symmetry.

For the large end return to the **original** tilted pair $(W,Y)$, which the redrawing preserves. Expand both projected arcs and condition on their seam gauges, all integer links except one target coordinate $Y_e$, and the private edge construction. The two arc lengths are positive. The conditional law of $Y_e$ is proportional to $\exp(h_e\cdot Y_e)$ on the unit three-sphere, with $|h_e|\le6\beta$. The Perron factors cancel around the circle, leaving four spatial staples and two temporal neighbors, possibly rotated by the fixed seams. The private draw given $X_0,X_1$ adds no dependence on $Y$. With $D_u$ also given the field becomes $h_e+D_{u,e}$. This use of the old path is for the **marginal** in (1), never for the exterior kernel.

Let $P_v^\perp$ denote projection orthogonal to a unit vector $v$. Integration by parts before observing $D_u$, using $\Delta(h\cdot y)=-3h\cdot y$, gives
$$
       E|P_{Y_e}^\perp h_e|^2=3E(h_e\cdot Y_e)\le18\beta.          \tag{5}
$$
For a field $w$ of length $k\ge1$ the spherical mean differs from its unit direction by at most $C/k$. In polar angle the ratio for the deficit has density weight $\sin^2 r\,e^{-k(1-\cos r)}$ and numerator an additional factor $1-\cos r$. Comparison to Gaussian integrals gives numerator $O(k^{-5/2})$ and denominator at least $c k^{-3/2}$.

Take $u\ge24\beta$. On $|B_{u,e}|\le u/4$, $v=D_{u,e}/|D_{u,e}|$ differs from $Y_e$ by at most $C|B_{u,e}|/u$, and $(D_{u,e}+h_e)\cdot v\ge u/2$. Therefore the full conditional mean differs from $v$ by at most
$$
 \frac C u \left(1+|P_{Y_e}^\perp h_e|+\beta |B_{u,e}|/u\right).
$$
Here the directional change is bounded by $C|P_v^\perp h_e|/u$. The exceptional event costs at most $Ce^{-cu}$ in squared error. Average using (5) and $E|B_{u,e}|^2=4u$. Project down first to $W,D_u$, then subtract the optimal prediction given $D_u$ alone, using $v$ as competitor. This gives $E|f_e|^2\le C\beta/u^2$. Summing and integrating proves (4), since the signed average is contractive. The angular estimate saves a factor of $\beta$ over using the worst staple norm.

For $b=1/j$ and $T=24\beta j^4$ the neglected charge after multiplication by $(ja/L)^3$, $L=na$, is $O(1/j)$ uniformly in the side and coupling for large $j$. This leaves a wide interval of observation strengths.

**What strict positivity alone buys.** In the color experiment, on every conditional law, the centered norm of $K$ is at most $1-e^{-C\beta N}$, at the cost of an absolute constant in the exponent. Here are details to distinguish exact from approximate common information. At fixed $d$, the reweighting of the exterior lift by the target observation, divided by its mean, lies between $e^{\pm C\beta N}$. Indeed, conditioning on the rest of the original path, the entire $Y$ density relative to product Haar lies between these bounds by the same spatial and temporal factor count. Integrate the positive likelihood at $d$, first against this density and then against Haar to compare the normalizations. This argument is uniform even in $d$.

Before that reweighting fix the variables in the exterior common to all colors, leaving free the two full slices $X_0,\widehat X$. The fixed variables include the seam, integer neighbors, extra Perron neighbor and $V_1=W_1$ of PO52. By the factors in PO52 (3) and LB51 §2, the conditional density of the two full slices against independent Haar lies between $e^{\pm H}$ with $H=C(\beta N+\sqrt\beta\sum_e |V_{1,e}|)$. Under the lift $V_1=\sqrt\beta(X_0+X_1)+G'$ with fresh standard normal conditional on the integer path. Thus $E e^H\le e^{C'\beta N}$ by Gaussian moments and $E e^{-H}\ge e^{-C'\beta N}$ by Jensen. Write $\nu$ for the product law of the sums under independent Haar. For any scalar $g(W)$ the variance at fixed $d$ is at most $e^{C''\beta N}\operatorname{Var}_\nu g$ by the upper comparisons. For color $S$, bound the squared error of **every** exterior predictor by the lower comparisons, replacing the two slices by independent Haar while leaving the common exterior fixed. The best Haar predictor sees precisely the sums on $S^c$ for this purpose, since the omitted coordinates are independent. Thus the averaged conditional variance for that color is at least $e^{-C''\beta N}E_\nu\operatorname{Var}_\nu(g\mid W_{S^c})$. Sum over colors and use product variance tensorization (expand in the orthogonal constant and centered spaces of each color). Division by six proves the norm claim. For $Z=U$ the same type of bound follows from the Gaussian affinity calculation of [FC52 §2](forest52.md), since $|W|\le2\sqrt{\beta N}$. Consequently $C_m\le e^{C\beta N}I/m^2$ in either experiment. This finite estimate is too expensive at fixed physical aspect.


## 4. Physical test and attempts to break it

Use $m=\max(1,\lfloor\sqrt{j/A}\rfloor)$. If on the chosen parity at every period required by [CR52 §3](critic52.md),
$$
                 C_m^{[1/j,24\beta j^4]}\le I/4+e_j,\qquad e_j\ge0, \tag{6}
$$
then $I\le(4j/9)\mathcal L+(4/3)(e_j+O(N/j^4))$ by (2),(4). This suffices for CR52 (2) with $\alpha=2/9<1/3$. One needs bounded initial heat under refinement at each fixed physical side and period and the corresponding scaled charge bounds, for each dyadic pair on the same cube at the same coupling. Use refinement first, then either [BP51 §2A](bridge51.md)'s uniform initial scaled bounds on fixed cubes and vanishing late scaled charges to reach a finite seed, or §2B's one pressure representative with all its matching and existence inputs, taking volume after refinement and large time last. In B the normalized charges must vanish in that order. The coefficient does not meet the $1/6$ test for unbounded mesh drops. For the six colors one wants $\beta=o(j)$ for growing depth. The same result holds with $D_k^*$ restricted to the same window in (6) instead of $C_m$, using $k=\lfloor j/(3A)\rfloor$. This follows from $I-D_k^*\le kJ$ and the identical tail bound. No coupling trajectory or identification of a nontrivial matched continuum sector is established here. Simplicity is a separate obligation.

* **Gaussian comparison, $Z=U$.** Use the independent tilted modes of [DS52 §6](discrimination52.md), including their private sums. At a given precision, let $v_d$ be the conditional variance of $W$ in one mode. Since $f$ is centered linear in $W$, its $K$ eigenvalue is $2v_d/(1+2v_d)$ by Gaussian regression. The information measure in (1) for this mode is $-\tfrac12\,d\log v_d$, since the integrated derivative to the current precision is $I(W;D_u)=\tfrac12\log(v_R/v_d)$ with $v_R$ the tilted initial variance. This ranges from $v_d=v_R$ to $v_R(1-b_{\rm corr}^2)$, with $b_{\rm corr}$ the tilted correlation. By (3) the full $C_m/I$ is at most $(1+2v_R)/m^2$. Here $v_R=2x(1+x^j)/((1-x)(1-x^j))$, $x=e^{-aE_a}$. Thus for $ja\to t$, fixed mode, $z=t\lim E_a>0$, its limiting upper is $4\coth(z/2)/z$. It decreases with energy also before refinement. For the massive family the full ratio is strictly below $1/4$ at sufficiently late fixed $t$, uniformly in side after refinement, by the lowest energy tending to one. Independent mode contributions add since the conditional projections preserve each mode subspace. For the massless family, (2) and DS52's ordered $\sum I/\sum 2j\mathcal L\to2/3$ instead give $\liminf C_m/I\ge3/4$ with totals and the full precision interval. For $D_k^*$ the massive upper becomes $\exp(-z\tanh(z/2)/12)$ by $x_{K}^k\le\exp(-k/(1+2v_R))$ for the same eigenvalue $x_K$, while the massless lower stays $3/4$. This tests the full comparison, without applying the Wilson truncation to Gaussian fields.
* **Hidden signal.** A bit determined by each exterior and $W$, with $Y$ depending on $W$ only through that bit, gives $Qf=f$ conditionally, so $C_m=I$ for every $m$, however rare the bit. In [CR52 §4](critic52.md)'s positive collapsing two-state transfer with $Z=U$ and $ja\to t$, $I\ge h_j\to\log 2$ and $j\mathcal L\to0$, so again $C_m/I\to1$. Its contribution per unit volume can vanish. For a fixed physical increment $T_0>0$ after wait $v$, the squared return $(1-\epsilon)e^{-2v}+\epsilon e^{-2vE}$, $0<E<1$, has ratio tending to $e^{-2T_0 E}$ at every fixed $\epsilon>0$, even if the crossover wait diverges as $\epsilon\downarrow0$. Taking $E\downarrow0$ or including an actual static component destroys a uniform strict ratio. A bound on scaled pressure alone does not preclude this. A genuine positive lower edge $E_*$ on the matched vacuum complement would bound all those squared ratios by $e^{-2T_0 E_*}$ at every wait by spectral calculus.

### Both whole slices instead of a color

A further choice, combining [HC53 (1)](hostile53.md) with (1)–(4), is to retain only $V$ and the two preceding neighbors of the true and private slices, with the HC53 redrawing. For any fixed $A>11/3$ and bounded $c_j$, the last upper bound in (2) now uses $A\mathcal L+C N e^{-c\beta}$ in place of $A\mathcal L$. The proofs through (4) need only $Y-W-Z$ and the unchanged $(W,Y)$ marginal. Thus at the same $m$ or $k$, (6) gives
$$
 I\le (4j/9)\mathcal L+\tfrac43 e_j+C_A N (j^{-4}+j e^{-c\beta}).
$$
In particular $m$ can grow like $\sqrt j$ without a loss of $\sqrt{1+\beta}$ in this comparison. The trade is an extra scaled price $O(j^4 e^{-c\beta})$. Even when $\beta$ is logarithmic in $j$ the constant in the running matters. Unlike a six-color redraw, this changes both entire spatial slices at once. It still retains temporal information. A posterior slow direction common to almost every such observation is precisely what must be tested. Neither a draw conditional on a stale $d$ nor a change of period between redraws gives (2).

## 5. Copies, fresh labels and cost

In (2) the observation $d$ is held fixed. Reusing a copy of a label is a single observation. Repeated applications of $K$ instead perform fresh conditional draws at each half-step, always at that same $d$. Taking a tuple of several fresh labels given the **same** $W$ is yet another experiment. For example $k$ independent $U$ readings are equivalent to one of variance $1/(2k)$ by the sample mean and independent contrasts. Their conditional loss is at most $\mathcal L$. Further observations may hide the very deficit being sought. For $k$ fresh Gaussian readings at precision $u$ on the same $Y$ in one frame the sufficient statistic has precision $ku$. The small-precision information upper from FC52 is $O(N(ku)^4)$ while $ku$ is small. With independent hidden fresh gauges before each reading the conditional channels multiply given $Y$, and convexity plus the pairwise divergence upper in FC52 gives $O(kNu^4)$ for $I(W;\text{readings})$. Those readings do not give the single-frame posterior of (1). Independent entire paths instead give a product tilt with additive information.

For an explicit price of a naive estimator assume exact conditional samplers. Draw $u$ uniformly in $[b,T]$, the true $D_u$ and a joint pair given $D_u$. Choose $k,l$ independently uniformly below $m$. Use the inner product with $V^{|k-l|}$ in the square expansion. Each reflection $2P-1$ or $2Q-1$ can be evaluated by conditionally redrawing with probability $2/3$ and weight $3$, or keeping the state with probability $1/3$ and weight $-3$. At each endpoint estimate $f$ by a draw of $Y$ given $W,d$ minus a draw given $d$ alone, with independent randomness at both endpoints conditional on the states even when $k=l$. Multiply their dot product by the path weight and $(T-b)/2$. Conditional averaging gives $C_m^{[b,T]}$ and the absolute value is at most $2N(T-b)9^{m-1}$. For error $\epsilon$ and failure probability $\delta$, Chebyshev permits $\lceil4N^2(T-b)^2 81^{m-1}/(\delta\epsilon^2)\rceil$ independent full trials. For the nonnegative $D_k^*$ test, take $k$ full redraw steps and the same two independently estimated endpoints. All weights are one. Thus the same trial bound with $81^{m-1}$ omitted suffices, at the longer depth. These are upper costs counting trials only. No such sampler or numerical Wilson estimate is supplied.

## 6. Primary proof readings

The transfer borrows the discipline of recording a common label exactly once and paying for independent variation separately. These are targeted proof readings of OpenAI's original LaTeX, supplementing [the previous record](reading-openai.md) and [QC52](comparison52.md). No arithmetic theorem or asserted zeta conclusion is a physical premise.

* [Euclidean, 120–138 and 189–245][eu]. The triangle restriction keeps two differences in a progression-free set and their sum in twice that set. Equality of the differences makes each surviving pair determine the triple. The proof subtracts the overlapping support in the repeated segment bound, then uses the difference body of a triangle to force equality. Here differences of powers are compared on the same conditional space.
* [Arithmetic, 2393–2459][ar]. Matched signs annihilate inconsistent symbols and permutation averaging projects onto one line. For the scaled tensor-power norm the proof uses $\lceil\epsilon^{-2}\gamma^{-2b}\rceil$ independent samples. Individual support widths are paid before product separation. Singleton contractions preserve the numerator and reduce the norm. The separation argument uses the correlation theorem under the modular-flat hypothesis. Our signed variance bound in §5 prices each reflection before averaging.
* [Adelic, 16382–16479][ad]. A union bound and Markov's inequality allow one sample across dyadic levels. Decreasing unions yield infinitely many successes on support. Fixed cylinders then precede calibration, with the field choices made before a sufficiently large successful replica count. No independence of those levels follows. We require the common $d$ throughout a conditional product, with separate trials for the sampling bound.
* [Simultaneous, 11832–11929][si]. After computing the meet with a lower tap, the proof inserts successive orders by the increments of height. For separate intervals, a single representative per dilation orbit on the stated base allows completion to a fundamental domain. Truncation and Frobenius give saturation first at small heights. Here (1) charges the increment of observed information instead of adding overlapping observations.
* [Dedekind application, 11227–11344][de]. The finite split through degree $2k$ pays the branch count. The quotient identifies cell pieces by confinement. Copies in different external levels remain distinct even when the class is the same, so a bit need not act idempotently there. We use actual orthogonal projections at a fixed conditional law, and the product of their reflections has no assumed commutation.

The outside search for Gaussian information derivatives and products of reflections led to Dongning Guo, Shlomo Shamai and Sergio Verdú, [Theorem 2, Appendix IV (209)–(222)](https://arxiv.org/pdf/cs/0412108#page=17), differentiating the output density and integrating by parts for the finite-power vector Gaussian channel, and Mario Szegedy, [§12, Lemma 8 and (32)–(41)](https://arxiv.org/pdf/quant-ph/0401053#page=22), resolving the common and rotating subspaces for two finite reflections. Sections 1–2 derive the bounded-input difference formula and the operator identity directly. No quantum access is assumed.

[Diagnostics](tensor53.py) · [output](TENSOR53.txt). Exact rational projections with a wrong conditional law as adverse control, plus uncertified midpoint quadrature for Gaussian modes. No independent or formal check. **Next obligation.** Bound (6) on the matched Wilson posterior, including modes seen by all exteriors at spectral distances of order $A/j$. The cutoff estimate of §3 leaves precisely that regime uncontrolled.

[eu]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/ew.tex#L120-L245
[ar]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2393-L2459
[ad]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L16382-L16479
[si]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L11832-L11929
[de]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L11227-L11344
