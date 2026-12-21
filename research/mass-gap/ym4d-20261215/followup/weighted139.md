# A weighted Wilson covariance test with finite observation precision

21 December 2026 UTC. Working implications on four-dimensional pure isotropic Wilson SU(2), probability Haar, face weight $\exp[\beta(\operatorname{ReTr}U_p/2-1)]$, both spatial half weights, all temporal link integrations and gauge projection. Write $T$ for the unnormalized symmetric transfer on any of [G4](four138.md)'s boxes or an [FP136](prefix136.md) cube, $R=T/\|T\|$ for its own normalization and $P_0$ for the eight-sign average. This uses [PE57 (1)–(3)](period57.md)'s finite Gaussian cuts with a different weighting, direct comparison to clipping and a lower bound sensitive to a single rare neutral level. Independent verification and the required large-coupling estimate are open.

## 1. Two experiments on the actual circle

Set $N=3V$ for spatial volume $V$, and $8\mid M$. On a selected temporal crossing draw the two auxiliary vertex gauges of PE57, whose relative gauge is the original time link. If $P,Q$ are the two spatial rows in these frames, observe the quaternion vector $U=P+Q$ in the channel $d_s=sU+\sqrt s G$ with independent standard real Gaussian noise. Relative to the centered Gaussian observation the likelihood is $e^{d_s\cdot U-s|U|^2/2}$. Thus $e^{\beta P\cdot Q}$ becomes $e^{-sN+(\beta-s)P\cdot Q+d_s\cdot P+d_s\cdot Q}$. The endpoint $s=\beta$ removes the crossing exactly. Use independent gauge auxiliaries and noises at each cut. Group the inputs into $U,V_1$ with precisions $s,t$ respectively.

**Two cuts, projected.** Take opposite crossings and place a separate flat averaging seam strictly inside each intervening arc. Use the true probability proportional to the full action including both uniform reference labels. Let $T=LL^*$ be the full-precision factorization from PE57 §1, with $L$ mapping label space to rows, including the constants. The density of the two labels against the two centered Gaussians at $\beta,\beta$ is
$$
 p=\frac{K(d,e)^2}{\operatorname{Tr}P_0 T^M},
 \qquad K=L^* P_0 T^{M/2-1} L .
$$
Indeed each open arc has this kernel. Its nonzero eigenvalues coincide with those of $P_0T^{M/2}$ by exchanging factors and commutation. In particular the top is $\|T\|^{M/2}$ by invariance of the positive Perron vector. Put $q=p_1\otimes p_2$. Pairing the nonnegative kernel with the unit marginal roots gives
$$
 a=\int\sqrt{pq}\ \le (1+\theta(M))^{-1/2},\qquad
 \theta(M)=\operatorname{Tr}P_0 R^M-1 .                              \tag{1}
$$

**Four cuts, ordinary sign hidden.** Use the ordinary circle with $M\ge16$. Around each of the opposite rows $X,Y$ bracket the three-row segment centered there by its two immediate exterior crossings. These four crossings share no endpoints. Use one uniform flat flip on **both** input vectors around $X$, keeping it hidden. At full precision the segments conditional on the labels are independent, each depending only on its two labels. Applying the same flip to the first segment and its two labels preserves its conditional kernel by gauge commutation, invariance of spatial weights and change of variables. Therefore a pair of separate channels maps the joint label law to [NP137](project137.md)'s $A$, and its marginal product to $A_X\otimes A_Y$. This gives one randomization **after** the ordinary pointwise square. There is no separate randomization on the two arcs here.

## 2. The weighted integral

At each precision pair let $p,q$ be the joint observation law and product of its own marginals, $r=p/q$, and let $C$ be the posterior cross covariance of $U,V_1$ given **both complete displays** under $p$. Define
$$
 B=\int_0^\beta\int_0^\beta E_p\!\left[k(r)\|C\|_F^2\right]\,ds\,dt,\qquad
 k(r)=\frac{3r+4}{(r+4)\sqrt{1+r}} .
$$
The weight is at most one since $(r+4)^2(1+r)-(3r+4)^2=r^3$. It decreases to zero as $3/\sqrt r$. PE57 (3) integrates the unweighted covariance for twice the mutual information. The new bound allows high likelihood ratios to cost less.

Let $f(1)=f'(1)=0$, $f''(r)=2/(r\sqrt{1+r})$ and $D_f=E_q f(r)$. Then
$$
                D_f(\beta,\beta)\le B.                              \tag{2}
$$
To prove this put $u,v$ equal to the two posterior means under the joint prior minus the corresponding one-display means. The Gaussian differentiation rule used in PE57 §2 gives
$$
 \partial_s D_f=E_q w(r)|u|^2,\qquad w(r)=r^2f''(r)/2=r/\sqrt{1+r}.
$$
For detail, along the second observation at fixed first display, the product-prior generator on functions is the forward precision derivative plus half the observation Laplacian plus the product posterior mean of $V_1$ dotted with the observation gradient. This follows by integrating against the centered heat law times the product likelihood, which solves the backward heat equation. Quotients of joint and product likelihoods satisfy this generator with zero drift, and $\nabla r=rv$. The joint conditional mean of $U$ is a quotient of two joint likelihoods, with gradient $C$ and zero drift under the joint generator. Subtracting the first-display mean leaves drift $-Cv$ for $u$ under the product generator. The same zero-drift ratio rule in the first display gives the preceding formula. Hence
$$
 \partial_{st}D_f=E_q\!\left[
 w\|C\|_F^2+2(rw'-w)u^\top C v+\tfrac12 r^2w''|u|^2|v|^2
 \right].                                                         \tag{3}
$$
At finite sizes the inputs are bounded. Likelihoods and reciprocal likelihoods are bounded by exponentials linear in display norms with cutoff-dependent constants. Gaussian domination justifies the differentiations and integration up to the axes by continuity. As $w''=-(1+r/4)/(1+r)^{5/2}$, completing the square bounds the integrand by
$[w+2(rw'-w)^2/(-r^2w'')]\|C\|_F^2=r k(r)\|C\|_F^2$. Both axes give zero divergence. Retain (3) if this bound loses the margin.

## 3. One neutral level already costs a fixed amount

For the two-cut law set $b=a^{-2}$ and
$$
 m(b)=(1-1/b)f(0)+f(b)/b,\quad
 m(1)=0,\qquad m'(b)=\frac{4}{b(1+\sqrt{1+b})}.
$$
Here $f(0)$ exists by integrability of $r f''(r)$ at zero. Differentiating gives $b^2m'(b)=\int_0^b r f''(r)\,dr$. We claim
$$
                  B\ge D_f\ge m(b)\ge m(1+\theta(M)).              \tag{4}
$$
For $F(x)=f(x^2)$ one has $F'''(x)=4x f''(x^2)/(1+x^2)>0$ for $x>0$. The quadratic through $0$ (value $F(0)$) and tangent at $1/a$ is a lower bound on the positive half-line: subtract the quadratic and a multiple of $x(x-1/a)^2$ to vanish at a prescribed third point, then use Rolle three times. Continuity suffices at zero. Its expectation at $x=\sqrt r$ under $q$ depends only on $E x=a$, $E x^2=1$. Evaluate instead with mass $1/b$ at $1/a$ and the rest at zero. This gives $m(b)$. Apply (1).

In particular **$B\le9/25$ on each true G4 box suffices**. Indeed $m'$ is convex (product of positive decreasing convex factors), hence $m(5/4)\ge m'(9/8)/4>64/177>9/25$ using $\sqrt{17/8}<35/24$. No lower bound on an individual probe overlap, no bound on the number of states and no spatial dilution are used. A hidden level with normalized eigenvalue $1-m^{-2}$ and $M\asymp m$ forces $B\ge m(2-o(1))$ where $m(\cdot)$ here denotes the scalar comparison function. The same is true if its stationary mass is exponentially small. In fact $m(2)\ge m'(3/2)>1$. A parity-even massless mode of lattice energy $4\pi/n$ on the G4 cube has $\theta\ge e^{-\pi/8}>1/2$, forcing $B\ge m(3/2)\ge16/25$. For a uniform diagonal on $d$ symbols versus the product the likelihood takes only $0,d$, saturating the Hermite step. The weight reduces high-ratio costs, but near independence $k(1)=7/(5\sqrt2)$ so the weighted integral is nearly twice the mutual information. No blanket dominance over every information criterion is asserted.

## 4. Directly bounding the original clipped test

For the four-cut experiment let $H=A_X\otimes A_Y$. At each true prefix write $z=H_{<i}/A_{<i}$, $z'=z h_i/f_i$, $v_i=\int(f_i-h_i)^2/(2(f_i+h_i))$, where the $f_i$ condition on $X$ and $h_i$ do not. Set $c=1\wedge\sum_{j<i}v_j$ over the chosen sublist and $c'$ its next value. Then
$$
 C_A=E_A c_{\rm end}\le D_f(A\Vert H)\le D_f(\beta,\beta)\le B .      \tag{5}
$$
Indeed put $\phi(z)=z f(1/z)$, so $\phi''(z)=2z^{-3/2}/\sqrt{1+z}$. For $y>0$,
$$
 z^2\phi''(zy)\ge\min(1,\sqrt z)\phi''(y),\qquad
 \phi''(y)\ge (8/3)\,4/(1+y)^3 .
$$
The last follows by minimizing $(1+y)^5/y^3$ at $3/2$. Integrate twice about $y=1$ with the respective tangent subtracted, then integrate over $y=h_i/f_i$ under $f_i$. Its mean is one, so the conditional gain in $\phi$ is at least $(8/3)\min(1,\sqrt z)v_i$. For $z\le1$, integrating $\phi''(z)\ge(4/3)z^{-3/2}$ gives $\phi(z)\ge(8/3)(1-\sqrt z)^2$. Thus $\phi(z)+(8/3)\min(1,\sqrt z)\ge2$. Since $c'$ is predictable and $c'-c\le v_i$, $(1+c)\phi(z)-2c$ is a submartingale starting at zero. At the end $1+c\le2$. This proves the first inequality in (5). Conditional Jensen under the two separate channels proves the second.

For [FP136 (2)](prefix136.md) a bound $B\le1/3100$ leaves room for [LC135 (4)](local135.md)'s vanishing projected-cap error in mean. All the original order, size and calibration inputs still apply. The two-cut test at the first **finite** crossing in [AP138](application138.md) is a different route. Avoid [RT139 §5](rate139.md)'s excluded short times and maintain the aspect by enlarging the spatial boxes.

## 5. What it costs to sample

At fixed displays and precisions four independent joint posterior copies give an unbiased covariance-square sample
$$
 [(U_1-U_2)\cdot(U_3-U_4)]\,[(V_{1,1}-V_{1,2})\cdot(V_{1,3}-V_{1,4})]/4 .
$$
Every copy redraws the hidden variables, including any seam labels from their posterior. For the weight one needs additional information. A fresh posterior draw choosing between independent groups and a joint input, under equal prior odds and given those same displays, gives a coin with probability $p_*=1/(1+r)$ of the independent case. Use fresh coins independent of the four copies. Stop at the first success, say after $j$ failures. Return $\binom{2j}j/4^j$. Its expectation is $\sqrt{p_*}$ by the binomial series. Multiply independently by $1/3+(8/3)1_{\{\text{all fail}\}}$ using a random number $l$ of coins with probability $(3/4)^l/4$. Its mean is $(3+p_*)/(1+3p_*)$, giving precisely $k(r)$ after multiplication. Conditional expected coin count is $1+r+3$. This can be extremely large.

For uniform independent $s,t$ in the square include the factor $\beta^2$. The absolute trial bound is $768\beta^2 N^2$, by lengths $\le2\sqrt{2N}$ per input group and weight sample at most three. Thus the squared bound divided by $\epsilon^2\eta$, rounded up, suffices in independent outer trials at tolerance $\epsilon$ and failure probability $\eta$ by Chebyshev. This counts ideal posterior oracles. For example one can propose from the actual priors, including a fair choice when needed, then accept by the display likelihood divided by its common upper bound. Writing $D,E$ for displays and $J=2\sqrt{2N}$, a joint likelihood lies between $e^{-J(|D|+|E|)-\beta J^2}$ and $e^{J(|D|+|E|)}$. This bounds the rejection cost per oracle and the ratio $r$ by their quotient. Gaussian tails give finite expectation at each cutoff. Exact prior field rejection can itself cost $e^{12\beta MV}$ per circle, counting ideal operations. No efficient implementation, physical upper or numerical evidence is claimed.

[Finite diagnostics](signedcuts139.js) challenge the coefficients and the need for independent copies. These working bounds make no claim of a matched interacting theory.
