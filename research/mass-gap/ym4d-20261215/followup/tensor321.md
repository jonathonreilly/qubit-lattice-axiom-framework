# GP321. A shared Gaussian observation of the whole Wilson pin

31 December 2026 UTC. Working derivation and [exact finite controls](tensor321.py), same lineage. The comparison in §2 gives a uniform fourth-power bound at the start of the observation, and its exact coefficient at every fixed Wilson cutoff. It also rules out a first-order concavity argument in this precision. The physical bound across all precisions is open.

## 1. The normalized response, including a prescribed exceptional row

Use [DT320 §§2–3](diagonal320.md), probability Haar, pure four-dimensional isotropic SU(2) with action $\beta(1-\operatorname{Tr}U_p/2)$ once per positive face, $0<\beta<\infty$, periodic spatial side $s\ge4$, period $4\mid t$, $t\ge4$. With both spatial half actions and integrated temporal links put $R=T/\|T\|$, $Z_t=\operatorname{Tr}R^t$ and $W=R^{t/2}/\sqrt{Z_t}$ on the full invariant space, extended by zero. Opposite spatial rows have density $W(u,v)^2$. Given the two bisectors $Y$ the rows are conditionally iid. All pin densities are the positive continuous versions. Restore temporal links in the sampling formulas.

First use any fixed set $S$ of $N$ spatial row links and let $X,X'$ be the two restrictions, each a vector of $N$ unit quaternions. Let $\mu,p$ be their one- and two-row densities. Write
$$
 D_S(x)=p(x,x)/\mu(x)^2,\qquad
 A(h)=E e^{h\cdot X},\qquad C(h)=E e^{h\cdot(X+X')},\qquad
 \Phi(h)=\log C(h)-2\log A(h).
$$
Each expectation uses the ordinary normalized circle. In particular $e^{\Phi}$ includes the entire bulk partition. It is the joint-to-product density ratio for two independent Gaussian observations given the pair, evaluated at the **same** field value $h$ at both ends. Indeed the likelihood of $h=rX+\sqrt r\,G$ relative to the centered Gaussian of covariance $rI$ is $e^{h\cdot X-rN/2}$. The two observations are not drawn and then required to coincide.

Let $a$ be the mean of $X$ under the normalized $A$ tilt, $b$ its mean under the normalized $C$ tilt, also the mean of $X'$ there. Put
$$
 V=E_C[X\cdot X']-|b|^2
  =E_C|E_C[X\mid Y]-b|^2\ge0.
$$
The second equality uses the bisectors and the identical tilt at both ends. For a prescribed $x$ set $H_r=rx+\sqrt r\,G$ with $G$ standard normal in $\mathbb R^{4N}$. Then
$$
 \boxed{\quad \log D_S(x)=\int_0^\infty E_G
   [V+|a-x|^2-|b-x|^2](H_r)\,dr .\quad}                         \tag{1}
$$
For a random outer $x$ independent of $G$ one can replace $x$ **inside the difference of squares** by $c=E[x\mid H_r]$ after taking expectation. In particular for $x\sim\mu$,
$$
 \boxed{\quad E_\mu\log D_S=\int_0^\infty E[V-|b-a|^2](H_r)\,dr .\quad} \tag{2}
$$
For the full row $N=3s^3$ this last quantity is [OP320 (3)](prefix320.md). No spanning tree, conditional density fit, or rare hard pin is required in these integrals.

**Proof.** Since $|X|^2=|X'|^2=N$, differentiation gives
$$
 \nabla\Phi=2(b-a),\qquad \tfrac12\Delta\Phi=E_C[X\cdot X']-2|b|^2+|a|^2 .
$$
Gaussian integration by parts yields $\partial_r E_G\Phi(H_r)=E_G[(x\cdot\nabla+\Delta/2)\Phi](H_r)$, giving the integrand of (1). The first two derivatives are bounded at finite $N$. At zero $\Phi=0$. Divide each tilted integral by the corresponding product of Haar one-link integrals. The resulting averages converge to $p(x,x)$ and $\mu(x)$ respectively as $r\to\infty$ since $H_{r,e}/r\to x_e$ almost surely for common $G$ and the exponential kernels concentrate there. The densities on the compact products are bounded above and below at fixed parameters, so dominated convergence applies to the log ratio. Section 3 gives absolute integrability in expectation. Conditioning on $H_r$ proves the substitution and Bayes gives $c=a$ for the ordinary outer law. Also $\Phi\ge0$ since $C=E_Y(E[e^{h\cdot X}\mid Y])^2$.

## 2. A bound independent of the field outside a cycle

Write $F_x(r)=E_G\Phi(H_r)$. There are absolute $r_0>0,K<\infty$ such that for **all** the above parameters, $S,x$ and $0\le r\le r_0$,
$$
 |F_x'(r)|\le K N r^3,\qquad 0\le F_x(r)\le K N r^4 .            \tag{3}
$$
The derivative at zero is one-sided. For a forest $F_x$ vanishes identically. If the girth of $S$ is $g$, the same proof gives $|F_x'(r)|\le K N(Kr)^{g-1}$ for small $r$. These estimates also hold for the ordinary outer law.

**Proof.** The law of $X$ given any $Y$ is invariant under independent spatial vertex gauges at the row, since the time links can transform too. This holds for the marginal and for the uniform gauge orbit of any prescribed $x$. Since the gauge action is orthogonal, $F_x$ is constant on that orbit. Thus we can randomize the planted $x$ over it, using the mean $c$ above. In particular the conditional law giving $c$ comes from tilting another gauge-invariant prior. This step avoids an unsquared first-order error against a prescribed link.

Consider **any** such prior and delete the field on link $e$. Expand each remaining likelihood as
$$
 e^{h_i\cdot X_i}=e^{-|h_i|}(1+K_i),\qquad K_i=e^{|h_i|+h_i\cdot X_i}-1\ge0 .
$$
Given $X$, the active terms are independent with probabilities $K_i/(1+K_i)\le q_i=1-e^{-2|h_i|}$.

Suppose the active component of the first endpoint of $e$ is a tree disjoint from its other endpoint. Then $X_e$ is Haar given the active graph. Indeed first average the prior over independent Haar vertex gauges. For each fixed original row, change gauge variables on this tree to the gauge at its root and the new values on its edges. These variables are independent Haar by successive leaf integration. The active factors on the tree depend only on those edge values. The free root gauge at the first endpoint gives the claim. Disconnection alone would leave an issue with internal conjugations on cycles.

For girth $g$ the good case holds whenever this component has fewer than $g-1$ edges. Otherwise there is a connected subset of $g-1$ active edges through that endpoint. There are at most $6^{2(g-1)}$ such subsets by traversing every edge twice starting there. Thus, with $J$ running over these subsets, the bad probability is at most $\epsilon_e=\sum_J\prod_{i\in J}q_i$. Restoring the tilt on $e$ increases this probability by at most $e^{2|h_e|}$. The new mean differs from the tilted Haar mean on link $e$ by at most
$$
 d_e=2 e^{2|h_e|}\epsilon_e.
$$
For a forest the good case always holds and the whole row restriction given $Y$ is product Haar by the same argument.

Given any plant, the norms $|H_{r,i}|$ are independent with laws independent of the plant. For $r\le1$, $\|q_i\|_2\le 2\sqrt{4r+r^2}$ and $\|e^{2|H_{r,e}|}\|_2$ is bounded by an absolute constant. Hence $E d_e^2\le K(Kr)^{g-1}$. This bound is common to $a_e,c_e$ and every conditional mean given $Y$ under the double tilt, hence to $b_e$ as well. Each of the two squared differences in (1) after substitution is at most $4d_e^2$ per edge. The contribution to $V$ is at most $d_e^2$ by centering at the tilted Haar mean. This proves (3), since $g\ge4$.

**Exact start at fixed cutoff.** Let $C_4(S)$ contain each unoriented simple four-cycle once, including winding cycles when $s=4$. Write $w_L$ for the real part of the oriented quaternion product around $L$ (use quaternion conjugation in reverse, also for general four-vectors). Then
$$
 \lim_{r\downarrow0}\frac{F_x(r)}{r^4}
 =\frac{1}{64}\sum_{L\in C_4(S)}
       \operatorname{Cov}(w_L(X),w_L(X')).                           \tag{4}
$$
Every summand is strictly positive at fixed parameters. Thus concavity in $r$ even on a neighborhood of zero fails whenever $S$ contains a four-cycle. A concave nonnegative function with zero value and zero right derivative at zero could never become positive there.

To prove (4) put $A_Y=E[e^{h\cdot X}\mid Y]$. All Taylor terms on forests are independent of $Y$, even for repeated edges. The only other supports through degree four are the four-cycles. Their terms are
$$
 E[\prod_{e\in L}(h_e\cdot X_e)\mid Y]
    =4^{-3}w_L(h) E[w_L(X)\mid Y].
$$
Indeed average over vertex gauges. The first three oriented links are independent Haar and the product of all four is an independent uniform conjugate of the original holonomy. Averaging this conjugate leaves just its scalar part. Each of the three Haar contractions uses $E vv^T=I/4$. Now $\Phi=\log(1+\operatorname{Var}_Y(A_Y)/A^2)$. Inserting $H_r=\sqrt r\,G+rx$, distinct cycles are orthogonal at leading order by a centered Gaussian edge, and $E w_L(G)^2=4^3$ by conditioning on three edges and multiplicativity of the quaternion norm. The fourth-order Taylor estimate for the centered $A_Y$ and $A\ge e^{-\sum|h_i|}$ give domination of $\Phi/r^4$ by a fixed-$N$ polynomial in $\sum|G_i|$ times an exponential linear in that sum for $0<r\le1$. Conditional independence turns the variance of each conditional Wilson loop mean into (4).

For $f=w_L-E w_L$ on the row, the summand is $\|W^{1/2}M_f W^{1/2}\|_{\rm HS}^2$, by the normalized pair kernel. The range of $W^{1/2}$ is dense on invariant functions. In fact each crossing convolution has positive coefficient in every SU(2) irreducible because the Taylor series of $e^{\beta\chi_{1/2}/2}$ has positive coefficients and every spin occurs in a tensor power of the defining representation. Tensoring preserves injectivity. The gauge projection restricts to the invariant sector and both spatial half multipliers are invertible there. Thus zero covariance would force the nonzero multiplication $M_f$ to vanish on that sector. No lower uniform in cutoff follows.

## 3. Sampling the integral, with a finite tail price

Here $B=1+6\beta$. Draw two independent circles under each of the two tilts, with all four draws independent given $h$. On an observed link take $m,m'$ to be the two opposite conditional means on the **same** first double draw, $n$ the first-end mean on the other double draw and $l,k$ the first-end means on the two single draws. Each mean conditions on its exterior. No plaquette meets both opposite links, so their joint conditional mean product factors given the common exterior. All five means are the mean of the unit-sphere exponential with parameter $h_e+\text{staple}$, where the six weighted staples have sum of norm $\le6\beta$. For this paragraph $x$ in a per-edge formula denotes $x_e$. Put
$$
 S_e=(m-x)\cdot(m'-x)-2(m-x)\cdot(n-x)+(l-x)\cdot(k-x).
$$
The conditional expectation of $\sum_e S_e$ is exactly the integrand before the Gaussian average in (1). The two independent copies used to subtract a square cannot replace the common draw in the first term.

With the $L^2$ norm including the Gaussian and draws, uniformly for every plant,
$$
 \|S_e\|_2\le w(r)=
 \begin{cases}
 16,& 0\le r<4B,\\
 320 B r^{-3/2}+400 B^2 r^{-2}+32e^{-r/32},&r\ge4B .
 \end{cases}                                                        \tag{5}
$$
For the second case first assume $|h_e|\ge r/2$ and set $u=h_e/|h_e|$. Each mean is within $10 B/r$ of $u$. Indeed normalizing a perturbed vector changes its direction by at most twice the perturbation divided by the original norm. At parameter length $q\ge r/4$ the radial deficit is at most $3/(2q)$, since one minus the axial coordinate has density proportional to $y^{1/2}e^{-qy}(2-y)_+^{1/2}$ on $y>0$. The last decreasing factor lowers the mean of a gamma variable by nonpositive covariance. In $S_e$ the common $|u-x|^2$ cancels **samplewise**. The remaining bound is $80 B|u-x|/r+400B^2/r^2$ and $\|u-x\|_2\le4/\sqrt r$. On the complementary event use $|S_e|\le16$ and $\Pr(|G_e|\ge\sqrt r/2)\le4e^{-r/16}$ by the Gaussian exponential moment. This proves (5).

Draw $r$ with density $w/J$, $J=\int w\le1508 B$. Return $J\sum_e S_e/w(r)$. Its mean is (1), its second moment at most $N^2J^2$ by the triangle inequality without independence across links. This also computes (2) with one fresh ordinary outer row per repetition. Thus $\lceil N^2J^2/(\eta\epsilon^2)\rceil$ independent repetitions suffice for error $\epsilon$ with failure probability at most $\eta$ by Chebyshev. This costs $O(s^6(1+\beta)^2)$ exact tilted draws at fixed accuracy and confidence, plus the optional outer draws. A selected row needs fresh validation or a simultaneous bound. The input differs from [AS320](score320.md). This draw count excludes work for sampling each tilted law, real arithmetic and finding a good pin. Ordinary-law rejection with the field likelihood alone has the crude upper $e^{4\sum|h_e|}$ on expected trials for the double tilt, which is not integrable against this precision law. A finite but expensive alternative proposes independent links with the specified one-link field tilts and Haar elsewhere. Accept with the ordinary Wilson weight $e^{-\beta\sum_p(1-\operatorname{Tr}U_p/2)}$. With $6s^3 t$ plaquettes the expected number of proposal paths is at most $e^{12\beta s^3t}$ for each request, uniformly in the field, assuming exact one-link draws and coins. Fixed hard links can simply be held fixed in this alternative.

For the ordinary outer law alone a sharper deterministic tail follows from the same centering. On $|h_e|\ge r/2$ every bisector conditional mean under the double tilt and the single mean are within $10B/r$ of $u$ by averaging the staple formula. Thus for $R\ge4B$,
$$
 \int_R^\infty E[V+|b-a|^2]dr
 \le N(500 B^2/R+320e^{-R/16}).                                    \tag{6}
$$
The exceptional event costs at most five per edge before weighting. This removes an infinite interval at explicit tolerance, with volume dependence.

**Finite upper endpoint for prescribed pins.** For every $x$ and $R\ge4B$ one also has the signed bound
$$
 |F_x(R)-\log D_S(x)|\le N(120 B^2/R+32 B e^{-R/16}).              \tag{7}
$$
To see this, put $u_e=H_{R,e}/|H_{R,e}|$ (ignore the null event of a zero denominator). First compare the two product-kernel averages in §1 at field $H_R$ with the densities at $u$. Replace one link at a time, separately at the two ends of $p$. Given the other variables each integrand depends on that link through $e^{a\cdot v}$ with $|a|\le6\beta$. Write $I(z)=\int e^{z\cdot v}dv$ with probability Haar. The change in log relative to evaluation at $u_e$ is
$$
 \log I(H_{R,e}+a)-\log I(H_{R,e})-a\cdot u_e.
$$
It costs at most $10 B^2/R$ on $|H_{R,e}|\ge R/2$ by integrating the tilted mean bound of (5) along $H_{R,e}+ta$, $0\le t\le1$. Else use $2B$. Since these are uniform multiplicative bounds they survive the other integrations. Counting $2N$ links for $p$ and twice $N$ for $\mu$ gives a total mean absolute error at most $40 NB^2/R+32NB e^{-R/16}$.

Next move the normalized directions from $x$ to $u$ one link at a time, simultaneously at both ends for the diagonal density. As a function of the one moving vector, the log density extends to the unit ball as a log integral of exponentials of linear forms, of slopes bounded by $2B$ for the diagonal and $B$ for the single end. Here no face meets both opposite links. For slope bound $d$ the gradient has norm at most $d$ and the Hessian has operator norm at most $d^2$ by taking the tilted covariance. Directions are independent at prescribed $x$, and rotational symmetry gives $E(u_e-x_e)=-x_e E|u_e-x_e|^2/2$. The absolute expected change by Taylor is at most $(d+d^2)8/R$ per link, using (5)'s direction estimate. Adding the diagonal change and twice the single change costs at most $80 N B^2/R$. This proves (7) after the Gaussian average. It is not an absolute integral bound on the pointwise signed derivative.

## 4. Completing a partial pin and distinguishing slow states

A prescribed pin $x_S$ leaves a formula for the missing log ratio. Now let $X,X'$ in the tilted expectations consist of just the $k$ remaining links $U$. Use the $A$ prior conditioned at the first end alone at $x_S$, and the $C$ prior conditioned at both ends there. The latter remains conditionally iid given the bisectors, whose distribution is reweighted by the **square** of the conditional prefix density. The derivatives in (1) use only constant norm and symmetry under endpoint exchange of the $C$ prior. Hence the left side of (1) becomes
$$
 \log D_{S\cup U}(x)-\log D_S(x_S)
$$
by the chain rule, and (5) uses $N=k$. One can likewise start at a prescribed soft tilt on $S$, retaining one tilt in $A$ and two in $C$ and computing the change of the soft diagonal ratio after hard pinning $U$. If no two remaining links share a face then all $2k$ conditional means in the double draw may be computed given the common exterior of these links, since their conditional law factors. The gauge argument (3) need not hold for a conditioned prior. This identity implies no smallness of the missing cost. [AT309](turn309.md) tests a different object, prediction of a stationary survivor.

For the **full** row, (1) below $-\tfrac12\log(.79)$ at one point, or (2) below $H_2((1+\sqrt{.58})/2)$, is sufficient for the compact purity $Z_{2t}/Z_t^2>.79$ by DT320 (2) and OP320 (3) respectively. At $s=2t$, $t/m\to B_*>0$ neither absolute estimate is supplied here. For (1) and (2) one may discard $[0,r_-]$ and $[r_+,\infty)$ at vanishing error provided $Nr_-^4\to0$ and $NB^2/r_+\to0$. The open estimate is the signed integral in the intervening interval. In the growing boxes of [GA30](activation30.md) one also has $\log Z_t\le\log D_{\rm full}(x)$ pointwise by $\mu(x)\le\|W\|W(x,x)$. Thus the corresponding logarithmic budget can be tested in the same formula. This leaves the GA30 matching, totality, limit order and zero-sector obligations intact.

To see how a loss can move to high precision, take the ordinary parity control of OP320 §4 on $n$ signs with one-step persistence $\rho$, $c_*=2\rho^{t/2}/(1+\rho^t)$. Its shared observation satisfies exactly
$$
 e^{\Phi(h)}=1+c_*\prod_{i=1}^n\tanh^2 h_i .
$$
This follows by expanding the pair mass proportional to $1+c_*\prod_i X_iX'_i$. Every proper subset gives zero log response. Even for the whole row, $F_x(r)\le c_*(E\tanh^2(r+\sqrt r\,G_1))^n$ tends to zero for each fixed finite $r$ as $n\to\infty$. At infinite precision the response is $\log(1+c_*)$ for every $x$. For $\rho=e^{-1/m^2}$ this tends to $\log 2$ in the compact limit, whereas $\rho=e^{-E/m}$ for fixed $E>0$ passes both full tests for sufficiently large fixed $B_*$. A hidden level of vanishing stationary mass with thermal weights proportional to $1,\rho^t$ in the collapsing case still forces purity tending to $1/2$. Six independent oscillators at energy $2\pi/s$ have purity $\tanh^6(\pi/2)<.79$ by the geometric sum. These last two statements test the spectral threshold, without assuming the Wilson sampler for those systems.

For independent physical tensor factors the log ratios and their response integrals add. Repeating measurements with the same hidden bisectors does not generate independent factors. In particular replacing $E_C[X\cdot X']$ by $|b|^2$ removes the positive term $V$ from (2), giving a nonpositive answer even for the persistent sign. Independent validation repetitions reduce sampling uncertainty only.

## 5. Primary comparisons and failed transfer of first-order control

Continues the separate [OpenAI](reading-openai.md) and [Alpöge](reading-alpoge.md) records. The following are targeted reads of primary passages. No tensor price or arithmetic claim is assumed in (1)–(7).

* OpenAI, [Euclidean geometry, introduction 55–114](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex#L55-L114), distinguishes one common binary label and three independent wires on a triangle. [Arithmetic tensor geometry 6991–7088](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L6991-L7088) states the Gaussian cut formula for unit-coefficient finite abelian subgroup tensors or their affine translates, and introduces copying symbols along a segment. Gaussian directions there choose cuts and price their ranks. In (1) the common field changes the **weights** of the two endpoint distributions, keeping the normalization. The sign example changes its response continuously with persistence even though the two-row matrix rank stays two.
* OpenAI, [Adelic comparison 393–459](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L393-L459), bounds a sum of expected local defects for a nonzero number-field tensor by a height. The more consequential step for this attempt is [Simultaneous comparison 891–1031](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L891-L1031). The proof uses exterior multiplication and contraction in opposite orders, computes both costs with a common wire removed, then halves the off-diagonal weight by choosing the alternative bound at opposite corners. In the first-order loss corollary, for a fixed nonzero integral placed tensor at a prime under the common scale-one support, placement convexity applied at inverse scales with weights $s\lambda_1/\lambda,(1-s)\lambda_2/\lambda$ gives convexity of the scaled local value. Nonnegative loss is then concave, so its ratio to scale is nonincreasing. **The analogous first-order upper is false for the physical pin as a function of observation precision.** Equations (3)–(4) exhibit strictly positive loss after vanishing first derivative on the actual model. We have neither the placement-convex perspective nor the arithmetic height bound for this response.
* OpenAI, [Dedekind application 5813–5876](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L5813-L5876), charges a binomial choice of rare positions and fixes a common large-scale limit before taking intercept derivatives. Here all differentiations are at fixed cutoff. Failure of a uniform exchange is explicit in the parity example, so a bound at each fixed precision alone is insufficient.
* Separately, [Levent Alpöge, original outline pp. 1 and 4, items 8–10, 12 and 14–16](https://alpo.ge/remark.pdf#page=4) describes square-root length iterated theta lifts, norm and divisibility charges, and a seesaw giving a Bessel period independent of the Hecke characters. The common field here uses one Wilson period and preserves the same conditioning in the positive term. Repetition supplies no theta lift or divisibility. For the distinct December Alpöge–Anonymous–Claude work see [the source distribution](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [Andrew Sutherland's report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html). The separate [unofficial Deicyde mirror, M40988 lines 1–33](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M40988.lean#L1-L33) defines a primitive using a truncated quartic and two prime-sum predicates, one over arbitrary finite sets and one with a chosen truncation. The fourth power in (3) comes entirely from the shortest spatial cycles. There was no archive comparison, Lean replay or dependence on the mirror.
* Yirong Shen, Lu Gan and Cong Ling, [Generalized Score Matching, Theorem 1, equations (7)–(14)](https://arxiv.org/pdf/2504.19288#page=3), compare two output densities from an additive independent Gaussian channel, using a matrix heat derivative and integration by parts. The double tilt evaluated on the diagonal here is not a second normalized output law for that comparison. Equation (1) repeats the scalar Gaussian derivative on the actual diagonal and retains the covariance term. No general divergence theorem is imported.

GitHub main code search for “Wilson diagonal Fisher pin” returned no excerpts. The open PR search “Wilson pin” included #10114 among wider matches, with no direct input identified. These were scoped searches. No empirical inputs, independent verification or formal audit. A positive physical gap, interacting matched construction and unique limiting vacuum remain open.
