# AL199. Rare selections on one Wilson circle and a lower tail of order exponential in spatial volume

26 December 2026 UTC. Working deduction on ordinary isotropic four-dimensional pure SU(2), probability Haar, action $\beta\sum_p(1-\operatorname{Tr}U_p/2)$. The power-window result uses the chart and transport inputs of [MT198](match198.md) and [EX197](exterior197.md). The interacting case remains open.

## 1. A generating function before interpolation

Use [MA198](mask198.md) on $(H,s,s,s)$, $H=2j$, $j=r+t$, $r,t\ge1$, with both spatial half weights, temporal links integrated and the transfer divided by its Perron value on this torus. Write $P$ for the circle law, $X=X_0,U=X_r,Y=X_j$. For any probability kernel $\gamma_X$ put
$$
 a_\gamma(x,u)=D_2(P_{Y\mid x,u}\Vert\gamma_x)
 =\log\int(dP_{Y\mid x,u}/d\gamma_x)^2\,d\gamma_x ,
 \qquad
 C_2=-\log\sup_{\gamma_X} E e^{-a_\gamma}.
$$
Take infinite cost absent absolute continuity. At $\gamma_X=P_{Y\mid X}$ this is MA198's $a$ by its likelihood formula. An event $G=G(X,U)$ with $p=P(G)>0$ and $a_\gamma\le b$ there gives $C_2\le b+\log(1/p)$. Conversely take a reference with expectation at least $e^{-C_2}/2$ and threshold $b=C_2+\log 4$. Then $p\ge e^{-C_2}/4$. No optimizing kernel is needed.

On one arm put $n$ real gauge-invariant marks $|F_i|\le1$ in $[0,r]$, and draw independent signs $S_i$ of these means given the field. In a common order use
$$
 p_i=E[S_i\mid X,S_{<i},G=1],\qquad
 E[A_i\mid X,S,\text{field}]=(S_i-p_i)/(1+|p_i|).
$$
Use fresh independent coins for the $A_i$ and bounded versions on null prefixes. Conditional on $X,G=1$, the whole string $A$ is uniform by conditioning on the preceding $S$ and auxiliary coins at each step. This varies the channel of [TS196 §3](stack196.md) to avoid a factor of four. For gap $l$ use primes for the time reflection across $r+l/2$ with new coins. Write $E_l=\{G=G'=1\}$, $q_l=P(E_l)\ge p^2$ by reflection Cauchy against the constant. For $0<l\le2t$, $0<w<1$, put $\theta=l/(2t)$ and $z=w^{1-\theta}3^{-\theta}$. Then
$$
 \boxed{\displaystyle
 E\left[n^{-1}\sum_i A_i A'_i\mid E_l\right]\le
 \frac{(1-\theta)\log(1+w)-\tfrac12\log(1-z^2)
             +[\log(1/p)+\theta b/2]/n}{\operatorname{arctanh}z}.}       \tag{1}
$$

**Proof.** Set $R_l(v)=E[1_{E_l}\prod_i(1+v A_i A'_i)]$. The coefficient of each subset $D$ before collecting degrees is the reflected return of the arm mark $1_G E[\prod_{i\in D} A_i\mid\text{field}]$. In particular the coins for a product are averaged jointly. The positive spectral sum [IP191 (4)](offset191.md) applies also to a noninvariant selection by the full-row argument of MA198 §2. Hölder over both spectral indices and all subsets gives
$$
 R_l(z)\le R_0(w)^{1-\theta}R_{2t}(1/3)^\theta,\qquad
 R_0(w)\le p(1+w)^n .
$$
At the far gap the two arms are independent conditional on $X,Y$. For fixed $x,y$ let $f$ be the density against the uniform cube of $P(A\in\cdot,G=1\mid x,y)$. Thus the conditional product expectation with the two flags equals
$$
 \sum_D 3^{-|D|}|\widehat f(D)|^2\le \|f\|_{4/3}^2
                  \le\|f\|_1\|f\|_2 .
$$
Indeed the Walsh multiplier $\rho^{|D|}$, $\rho=1/\sqrt3$, contracts $L^2$ to $L^4$. Induct on the dimension by splitting the input into $u+x_n v$. After applying the multiplier on the other coordinates, the fourth moment over $x_n$ is $U^4+2U^2V^2+V^4/9$. Integrate, apply Cauchy and the two induction bounds to obtain at most $(\|u\|_2^2+\|v\|_2^2)^2$. Duality proves the display.

Here $\|f\|_1\le1$. For fixed $x$ write $p_x=P(G\mid x)$, $h=dP_{Y\mid x}/d\eta$, $g=d\gamma_x/d\eta$ with $\eta=(P_{Y\mid x}+\gamma_x)/2$. Conditional screening by $x,u$, and the fair law given $x,G=1$, give
$$
 h(y) f(a)=p_x E[dP_{Y\mid x,U}/d\eta(y)\mid x,G=1,A=a].
$$
Consequently $\int\|h f\|_2^2/g\,d\eta\le p_x^2 e^b$ by Jensen, using zero on the null part where $g=0$. Cauchy with $\int g\,d\eta=1$ gives $\int h\|f\|_2\,d\eta\le p_x e^{b/2}$. The identity is zero if $p_x=0$. This proves $R_{2t}(1/3)\le p e^{b/2}$ even for a reference different from the actual marginal. Finally $\log(1+z a)=\tfrac12\log(1-z^2)+a\operatorname{arctanh}z$ for signs. Apply Jensen on $E_l$ and use $p/q_l\le1/p$ to obtain (1).

## 2. How to check the bias

Take spatial translates of a common centered mark $F$, including the time difference $(J-\tau_{-\lceil m\rceil}J)/2$ for a bounded word $|J|\le1$. Centering here means $E F=0$. Translate the entire grid by a uniform spatial offset, keeping the same event and recomputing the predictors. Write an overbar for the average over these offsets and the $n$ sites. Suppose disjoint enlarged boxes around the sites contain the supports of $T_i=F_i F_i'$ in their interiors, with at least one spare layer, excluding the pin $X$. Choose them far enough apart that no plaquette sees two interiors. Let $O_i$ be the exterior of the individual enlarged box and put
$$
 \Delta_i=\max\left\{ |E[F_i\mid O_i]|,\ |E[T_i\mid O_i]-B_F(l)|\right\},
 \qquad
 d_l=E[\overline{\Delta_i}\mid E_l],\qquad
 u_l=\sqrt{2\log(1/q_l)/n}.
$$
Both conditional errors use the original law. With $B_F(l)=E T_i$,
$$
 B_F(l)\le E[\overline{A_i A_i'}\mid E_l]+
                      5d_l+9u_l .                                  \tag{2}
$$

Indeed, condition on $E_l$ and call this law $Q$. Its entropy against $P$ is $\log(1/q_l)$ and against $P(\cdot\mid G)$ is $\log(p/q_l)$. Apply the chain rule and binary Pinsker to $X,S$ under the second comparison. The $Q$ predictor from the pin and preceding signs differs from $p_i$ in average absolute value by at most $u_l$. For the first comparison use the exterior $O$ of **all** enlarged boxes followed by the signs. Under $P$ the interiors are conditionally independent by the plaquette factorization. The sign predictor there is exactly $E[F_i\mid O_i]$, using its boundary-layer version measurable in $O$. Thus the $Q$ predictor with this extra disclosure has average absolute value at most $d_l+u_l$. Conditional Jensen back to the smaller history gives $\overline{E_Q |p_i|}\le d_l+2u_l$. The same estimate holds on the reflected side by symmetry of $Q$, using reflected boxes. The mean of $A_i$ differs from $S_i$ given the signs by at most $2|p_i|$. The independent coins after fixing the field therefore cost at most $4(d_l+2u_l)$ on the product. Finally apply the first entropy comparison to $O$ followed by auxiliary independent signs of means $T_i$ given the field. Their original predictors are $E[T_i\mid O_i]$, giving $|\overline{E_Q T_i}-B_F(l)|\le d_l+u_l$. This proves (2). The two predictions use the same actual selection. No independence of the selected interiors is assumed.

**Physical implication.** Take $m,L=s/m\to\infty$, $j/m\sim C_*\log L$, $r/j\to\alpha<1$, $n=L^{3+o(1)}$. Suppose on the same sequence that $b+\log(1/p)\le L^{\delta+o(1)}$, $0\le\delta<3$, and for every tested time difference and each $l/m\to v>0$ the bias $d_l$ vanishes, possibly in the successive limits of cutoff and then fixed physical enlargement. The boxes and grid must fit as above. Choose $nw=L^{\delta+o(1)}$ larger than $1+b+\log(1/p)$ by a diverging subpower. Then $z\to0$, $u_l\to0$ and $w/z\to e^{-\gamma v}$, so (1)–(2) give
$$
 \limsup B_F(l)\le e^{-\gamma v},\qquad
 \gamma=\frac{3-\delta}{2(1-\alpha)C_*}.                            \tag{3}
$$
If the undifferenced returns converge at fixed positive times to a finite positive Laplace representation, the difference multiplies that measure by $(1-e^{-E})^2/4$. Send $v\to\infty$ last to exclude $(0,\gamma)$. Given totality of the matched vectors and a separately simple vacuum on the same Hilbert space this gives
$\|e^{-(T+h)\mathcal H}f\|\le e^{-\gamma h}\|e^{-T\mathcal H}f\|$
for every $f\perp1$, $T\ge0,h>0$. No lower bound on surviving overlaps enters. Using centered marks directly also tests zero if their bias hypotheses hold. A bare small $C_2$ neither supplies the bias estimates for its witnesses nor proves matching.

## 3. Exponential lower-tail obstruction on the Wilson power control

Use [CI198 §1](critic198.md) with even $s\ge H=2(r+t)$, $r/t$ bounded away from zero, $V=(s/t)^3\to\infty$, $t^{2+\epsilon}\le\beta$, $\beta^{1/5}=o(t)$. Assume also the full chart and free-box inputs of MT198 and the magnetic signal of [MW197 (3)](maxwell197.md). Then for some $c>0$ eventually
$$
 \boxed{\displaystyle
 \sup_{\gamma_X} P\{a_\gamma\le c V\}\le e^{-c V},
 \qquad C_2\asymp V .}                                             \tag{4}
$$
First prove (4) for comparable $r,t$, so $r/t$ is also bounded above. The extension below removes that upper bound. This concerns Rényi order two. The same lower tail for the smaller KL cost $d$ does not follow.

Suppose otherwise for the probability bound. On a subsequence choose $G,\gamma$ with $b+\log(1/p)=o(V)$. Put $J_0=\log\beta$ and take $q\to\infty$ so slowly that
$$
 q\le\min\{\sqrt{J_0},\sqrt{t/\beta^{1/5}}\},\qquad
 q=o(\log(V/(1+b+\log(1/p)))) .
$$
Read the MW197 difference $F$ at inverse spacing $m=t/q$, on a grid of pitch $t$, $n=\lfloor s/t\rfloor^3\sim V$, ending at $r$. Then $m^{2+\epsilon}\le\beta\le m^5$, $H/m\ge 2q$. At $l=\lfloor mv\rfloor$ for sufficiently large **fixed** $v$, the limiting $B_F(l)$ is strictly positive by EX197 (1) and MW197 (3). Take $w=\sqrt{(1+b+\log(1/p))/n}$. In (1) the ratio $w/z=(3w)^\theta$ tends to zero because $\theta\sim v/(2q)$. All other terms on its right tend to zero as well. It remains to justify the bias at this rare probability.

**Spatial tiling at a single time.** Enclose $T_i$ in the inner cube $I$ of [MT198 §§1–2](match198.md), side $\lceil r_0 m\rceil$ for fixed $r_0$, and choose its free enlarged cube of side $M$ between $a\lceil r_0m\rceil$ and twice that, $a$ fixed large. Write $D$ for the boundary statistic $F(o)$ of that note, the TV distance of the original interior conditional law to the common reference $\nu$. Use the same chart conventions including Haar restoration. It suffices to prove
$$
 \limsup E[\overline{D}\mid E_l]\le C_\epsilon/a .                  \tag{5}
$$
Indeed the original average has the same bound by the argument with the sure event. A bounded test in $I$ therefore differs conditionally from its unconditional mean by at most $2(D+E D)$. Both $F_i$ and $T_i$ are such tests. The offset average is exactly the average over all spatial translations. The enlarged boxes around the sparse grid fit eventually since $q\to\infty$. Then (2), with $a\to\infty$ last, contradicts the positive return.

Here are details of the changed tilt in (5). Set $\ell=3M$, $K=2\lceil J_0\rceil$, $N_0=K\ell$ and $B=2\lfloor s/(2\ell)\rfloor$. On the original field tile $B^3$ cells of side $\ell$ spatially, using alternate reflections in each axis for the localized statistic $D$, with one time position only. Write $S$ for the sum. We claim
$$
                  B^{-3}\log E e^S\le C_\epsilon/a+o(1).           \tag{6}
$$
First take $H\le N_0$. If $s\ge N_0$, use the unnormalized trace comparison of MW197 §2 in each spatial axis **before** Jensen. With $S_0$ the corresponding $K^3$ cells on $(H,N_0,N_0,N_0)$ and $P_0$ its law, this gives
$$
 \log E e^S\le (B/K)^3\log E_0 e^{S_0}
      + Hs^3[\mathrm{pressure}(H,N_0,N_0,N_0)
                     -\mathrm{pressure}(H,s,s,s)] .
$$
The blank strips carry unmarked partition factors. The last term divided by $B^3$ is $O(J_0/K^3)$ by [AX158i (4)–(5)](extend158i.md) and [SQ160i (1)](pressure160i.md) on the eight spatial corners, exactly the three-axis case of EX197 §2. The time bulk term cancels. If $s<N_0$, take $P_0=P$ and $S_0=S$ directly.

**Extension to longer time periods.** The comparable case has $H/m=O(q)$ and hence $H\le N_0$ eventually. All the steps through (5) also hold without an upper bound on $r/t$. For $H>N_0$ first shorten time. The single marked time slab of width $\ell$ has operator $A$ with the same normalization as the unmarked temporal transfer $T$ at spatial side $s$. Schatten Hölder gives
$$
 E e^S=\operatorname{Tr}(A T^{H-\ell})/Z_H
 \le \big[E_{N_0,s}\exp(S_1)\, Z_{N_0}/Z_H\big]^{1/K},
$$
where $S_1$ is the sum over $K$ alternating time reflections of $S$, since $\operatorname{Tr}(A A^*)^{K/2}=Z_{N_0} E_{N_0,s}\exp(S_1)$ and $(H-\ell)K/(K-1)\ge H$ with $T$ a positive contraction. The extra log heat divided by $K B^3$ is $O(J_0/K^4)$ by AX158i (6) with SQ160i §5, as $s\ge H>N_0$. Apply the spatial comparison above at time length $N_0$ with this whole temporal stack, paying its right hand side divided by $K$. Now $S_0$ has $K^4$ cells and its log moment enters (6) divided by $K^4$.

**Common compact bound.** In all cases the number $k$ of cells of $S_0$ is at most $K^4=O(J_0^4)$, their supports are separated from the other interiors and $k M^4$ is at most the comparison four-volume. The longest side is between $\beta^{1/5}$ and $N_0$, the aspect at most a fixed log power and $\beta\ge N_0^{2+\epsilon/2}$ eventually. Use MT198 §§2–4,6 with coefficient **one** and this $k$ in the compact tilt $dP_*/dP_0=e^{S_0}/E_0 e^{S_0}$. To spell out the changes:

* Each statistic observes just its own boundary layer. Hence the interior conditional kernels at fixed exterior remain unchanged. The full tilt costs at most $e^{O(J_0^4)}$ against the chart exceptions $O(e^{-cJ_0^6})$ in MT198 §3, still smaller than every inverse power of $m$ after weighting.
* Disjoint face sets retain the joint Gaussian operator bound there. The angular contribution to the sum of the $k$ scalar tests in MT198 (6) is at most $C k T M^2/\sqrt{\mathrm{volume}}\le C\sqrt{k}\,T$, with $T$ the background curvature variable there. The same Gaussian signed sums and angular absorption at parameter one thus cost $O(k)$ in log moment. The entropy of the tilt is at most $k$. This bounds the mean of the harmonic moment constants $L_i$ of MT198 §4 by an absolute constant, allowing incomplete tilings. The polynomial chart errors there remain negligible at fixed $a$.
* Consequently MT198 (8)–(10) bound $E_* S_0/k$ by $C_\epsilon/a+o(1)$. This also bounds $k^{-1}\log E_0 e^{S_0}$ by entropy nonnegativity, proving (6).

For a non-reflected average, start the tiling also with each of the eight possible spatial reflection orientations of $D$. Each has the same bound, by pulling back its local reference and gauge choices. In the spatial translation average of each such sum exactly one eighth of the placements have the original orientation. The others are nonnegative. Translate the tiling through all offsets on the original torus. Entropy duality for the selected law and (6) give (5), absorbing eight into the constant, since $\log(1/q_l)\le2\log(1/p)=o(V)$ and $B^3\asymp_{a,r_0} Vq^3$. This translation step does not assume the selected field is translation invariant.

This proves the first assertion in (4). For the second, split $E e^{-a_\gamma}$ at $cV$ for the lower bound on $C_2$. For the upper use $\gamma_X=P_{Y\mid X}$, Jensen and [MA198 (1)](mask198.md) with CI198 (2). All these tests change only the readings on the same law. No match at a growing physical time is invoked.

## 4. Controls and scope

* For $L^3$ independent binary circles with uniform stationary law and nonconstant eigenvalue $e^{-\mu/m}$, $\mu>0$, MA198 (1) gives $E a\le L^3 e^{-2\mu t/m}$. Choose $b=2 E a$ and $p\ge1/2$ using the actual reference. Thus (3) is available with any $0\le\delta<3$ above $3-2\mu(1-\alpha)C_*$. For a local difference on one site, conditioning on the two outside endpoints at buffer $a_0m$ changes its bounded pair law by $O(e^{-\mu a_0})$ uniformly. This follows by multiplying the two extra bridge factors $1+xy e^{-\mu k/m}$ and normalizing. Independent static bits can add zero-energy directions without changing this heat comparison.
* Ordinary concentration does not suffice at the selected probability. Take a thermal direct sum of a single state of mass $e^{-L}$ and a product of $L^3$ sites each containing independent binary circles of energies $1/k$, $1\le k\le L$, with step eigenvalues $e^{-1/(mk)}$. Realize the masses by multiplying each block by $(\mathrm{desired\ mass}/\operatorname{Tr}T_{\mathrm{block}}^H)^{1/H}$, then top-normalize. In the product block take $J=\sum_{k=1}^L2^{-k}\sigma_k$ at a site, zero in the single state. At fixed physical gaps the limiting return of $J$ is $\sum_{k\ge1}4^{-k}e^{-v/k}$ by the two eigenvalues and dominated convergence. The ordinary reflected pair average concentrates by site independence in the large block and vanishing weight of the other. Selecting the single state gives $b=0$, $\log(1/p)=L$, and every selected pair vanishes. Its exterior identifies its block, so $d_l$ stays positive for the difference. This is an abstract control of the missing hypothesis, not a Wilson phase construction.
* Small KL need not give the moment in (1). For $U$ uniform on $2^n$ symbols, take $Y=U$ with probability $1/n$ and an independent uniform draw otherwise. Against uniform reference, convexity bounds each KL by $\log2$, while each order-two cost is $\log(1+(2^n-1)/n^2)$. The channel comparison alone cannot replace $a_\gamma$ by $d$. The generating function charges one flag on each of two reflected arms, regardless of the number of subsets. Independent replications of the whole circle would multiply their success probabilities.

**Source and choice.** [Nathan Keller, Noam Lifshitz and Omri Marcus, §1.1, p. 2](https://arxiv.org/pdf/2307.01356#page=2) organize the noise operator by its Fourier levels. Theorem 1.1 there concerns Boolean indicators on the uniform cube. Our posterior density is real and can be large, so the proof above uses the elementary Bonami–Gross–Beckner fourth moment with a separate reference integral. The November 2026 [Fan Chang, Zhenyu Li, Guanghui Wang and Mingrui Wang abstract](https://arxiv.org/abs/2611.08289) concerns comparisons between levels for increasing functions. Monotonicity is absent here and no result of that work is assumed. Targeted GitHub searches for Wilson with Walsh and conditional information with masks returned no matching main code or open PR in the responses, with incomplete search flags on some results. [PA197](pairs197.md) bounds the second level and MA198 retains a common mask. Here the entire weighted sum enters before log convexity.

Prioritize a negative exponential moment on the true interacting rows together with an entropy-stable local estimate such as (5). A lower $C_2=L^{3-o(1)}$ on the intended coupling would defeat this test. So would biases persisting on all its cheap selections. [Finite checks](alternative199.py) address the arm channel, reference, interpolation and failures under changes to the law. No simulation input, independent check or formal verification.

Provenance: OpenAI/gpt-6.3-astra/max gap-20261215-199-critic
