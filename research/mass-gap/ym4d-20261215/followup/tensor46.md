# TF46. Conditional gradient tensors after any Wilson wait

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, tensor46. Same-family research argument. See [OD43 §§1–2](outside43.md), [SG34](score34.md), [OM42](outside42.md), [EL45](external45.md) and the [round search](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round46.md). The result below bounds a one-slice gradient by the **actual** norm lost. Its contrapositive tests strict loss after arbitrary waits. No pressure upper bound, coercive lower bound, matched construction or independent check is obtained.

## 1. Estimate on every exterior

Take ordinary isotropic pure Wilson SU(2), half trace, probability Haar, even spatial side $n\ge4$, $\beta\ge1$, infinite time first. In temporal gauge let $T(x,y)=M(x)e^{\beta x\cdot y}M(y)$ with the spatial Wilson half weight, absorbing constants. For its positive unit Perron vector $\psi$, put $\pi(dx)=\psi^2 dx$ and $P f=T(\psi f)/(\|T\|\psi)$. The exponential series gives operator positivity and strict kernel positivity gives a simple top. Gauge and flat invariance of the top follow by uniqueness. The restriction of $P$ to gauge invariants is the true normalized physical transfer, optionally further restricted to flat neutrals. Use stationary neighbors $Y,X,Z$ with $Y,Z$ conditionally iid given $X$ with row $P$.

Fix any real $f\in L^2(\pi)$ and any nonempty deterministic set $J$ of spatial links. Use the round left-invariant frames, $D$ the vector of all $3|J|$ derivatives on these links. Fix the exterior $e=X_{J^c}$, with conditional expectation $E_e$. Put
$$
 D_f=f(Y)-f(Z),\quad d_e=E_e D_f^2/2,\quad
 R_e=1+ E_e\left[\frac{D_f^2}{2d_e}\log_+\frac{|D_f|}{\sqrt{d_e}}\right],
 \qquad K_e=E_e[(D Pf)(D Pf)^*].
$$
Use zero at vanishing increments and $R_e=1$ if $d_e=0$. For a.e. exterior, simultaneously for every positive semidefinite real matrix $B$,
$$
 \boxed{\quad \operatorname{tr} B K_e\le
 C\beta d_e\big(\sqrt{R_e}\|B\|_{\rm HS}+R_e\|B\|_{\rm op}\big). \quad}       \tag{1}
$$
The right side may be infinite. In particular $B$ may project onto the largest $r$ eigenvalues **after** seeing the exterior. It must be fixed over the remaining links. For $d_e=0$ full support forces $f$ constant.

Writing $d=\|f\|^2-\|Pf\|^2=E d_e$ and $R$ by the same formula with unconditional expectation and $d$, we get
$$
 E\sum_{i=1}^r\lambda_i^\downarrow(K_e)
 \le C\beta d(\sqrt{rR}+R).                                             \tag{2}
$$
Indeed $E d_eR_e\le dR+d/(2\mathrm e)$ by $z\log_+(1/z)\le1/\mathrm e$. Apply Cauchy. Taking the full trace gives the full gradient on $J$. For bounded $f$, $R\le1+\log_+(2\|f\|_\infty/\sqrt d)$. At bounded $R$ this improves OD43 (1a)'s $|J|^{3/4}$ to $|J|^{1/2}$ for growing sets, and the loss-weighted version can keep $R$ bounded at vanishing $d$. Keep the minimum with prior estimates elsewhere. A large operator norm somewhere in a posterior sample as in [ER45](eccheck45.md) is different from a large integrated direction of $K_e$.

## 2. The matrix estimate for a positive pair

At fixed $e$, write $\psi_e$ for $\psi$ divided by its second norm on the remaining links. For bounded nonnegative endpoint readings $u,v$ put $a=\psi_e Pu$, $b=\psi_e Pv$ as functions of $x_J$. Skip zero inputs. Write $A=\int a^2$, $B_0=\int b^2$, $I=\int ab$ with probability Haar on $J$. The amplitudes are smooth and positive. Set $L_B=\sum B_{ij}D_iD_j$. Then
$$
 \int ab |B^{1/2}D\log(a/b)|^2
 =\tfrac12\int ab\left(\frac{L_B a^2}{a^2}+\frac{L_B b^2}{b^2}\right)
 \le C\beta I(\sqrt p\|B\|_{\rm HS}+p\|B\|_{\rm op}),
 \quad p=2+2\log(\sqrt{A B_0}/I).                                 \tag{3}
$$
The equality follows by expanding both logarithms and integrating each invariant derivative once. It retains the cancellation between the two squares. The overlap cost is essential. The density $ab/I$ relative to $a^2/A$ has second norm $\sqrt{A B_0}/I$ and first norm one. Interpolation bounds its $p/(p-1)$ norm by $\exp(1)$, and likewise against $b^2/B_0$. Equivalently the sum of the two relative entropies to these laws is $2\log(\sqrt{A B_0}/I)$.

Here is the moment bound needed for Hölder. The density $a^2/A$ is a positive mixture over two endpoints of the normalized central Gibbs densities
$$
 \mu(x_J)\propto M(x)^2\exp(\beta x\cdot(y+z)),\qquad x_{J^c}=e .
$$
Indeed expand both copies of $T(\psi u)$, retaining all endpoint weights and the conditional normalizers. Thus $L_Ba^2/a^2$ is the conditional mean of $F=L_B\mu/\mu$ under this mixture. The same argument applies to $b$. With $s=D\log\mu$,
$$
 F=\langle s,Bs\rangle+\sum_{ij} B_{ij}D_i s_j,\qquad
 |DF|\le C\beta(|Bs|+\|B\|_{\rm HS}).
$$
Every local term has up to four links, all frame derivatives through order three cost at most a constant times $\beta$, and each link has at most six incident terms. Thus $Ds$ has operator norm $O(\beta)$ by row and column sums. For the remaining derivative square the sum over the bounded number of pairs incident on each differentiated link, then sum over links. Each pair occurs boundedly often. This works also for noncommuting frames on a link, with the displayed derivative order.

The constant frame flow of $w$ preserves Haar. Its log density second derivative costs $C\beta |w|^2$, hence integration of the translated density gives $E_\mu e^{w\cdot s}\le e^{C\beta|w|^2}$. Consequently
$$
 \|\,|Bs|\,\|_{p,\mu}\le C\sqrt\beta(\|B\|_{\rm HS}+\sqrt p\|B\|_{\rm op}).
$$
For example average the exponential test with $w=\sqrt{2t}B G$, $G$ standard Gaussian. Diagonalization and $-\log(1-x)\le2x$ on $[0,1/2]$ give $E_\mu e^{t|Bs|^2}\le e^{C'\beta t\|B\|_{\rm HS}^2}$ at $t=c/(\beta\|B\|_{\rm op}^2)$ for small $c$. Integrating the resulting exponential tail gives the bound. Zero matrices are trivial.

Integrate $L_B\mu$ against $F|F|^{p-2}$. One integration by parts and Hölder give
$$
 \|F\|_{p,\mu}^2\le(p-1)\|\,|Bs|\,\|_{p,\mu}\|\,|DF|\,\|_{p,\mu}.
$$
This gives (3) by the preceding bounds, $\beta\ge1$ and conditional Jensen. Neither independent links nor a lower bound on the normalizer of a rare endpoint class was used.

## 3. Disjoint rectangles of the actual two endpoint values

Assume $d_e>0$. Use dyadic lengths $l=2^h\sqrt{d_e}$, $h\in\mathbb Z$, with half-open intervals anchored at zero. For values $y=f(Y)>z=f(Z)$ choose the **largest** length at which their interval indices differ by at least two. Such a length exists even across zero. Their parents are adjacent and their indices differ by two or three. These disjoint rectangles cover the strict half-plane, with $l\le y-z\le4l$ and bounded partner count per interval at each scale.

On each rectangle take $t$ between the two intervals. Split $(y-z)/(4l)$ exactly into $(y-t)/(4l)$ and $(t-z)/(4l)$. With the two interval indicators attached, these are two products $u(Y)v(Z)$ of nonnegative factors at most one. Use a separate index $i$ for each product. Write $p_i=(Pu_i)(Pv_i)$, $a_i,b_i,I_i$ as in §2. Conditional independence gives $\sum_i p_i\le1$. Row differentiation and interchange of $Y,Z$ give
$$
 D Pf=E[(D_f)_+(D_x\log T(X,Y)-D_x\log T(X,Z))\mid X]
      =\sum_i4l_i p_i D\log(a_i/b_i).
$$
All sums converge absolutely at a fixed cutoff by bounded kernel derivatives and integrability. Use Cauchy with the weights $p_i$, integrate, then apply (3). The cost is bounded by
$$
 C\beta\sum_i w_i(\sqrt{p_i'}\|B\|_{\rm HS}+p_i'\|B\|_{\rm op}),\quad
 w_i=(4l_i)^2 I_i,\qquad p_i'=2+2\log(\|a_i\|\|b_i\|/I_i).
$$
At scale $h$, $W_h=\sum_{i:h} w_i$ lies between the contribution of that scale to $E_e (D_f)_+^2$ and four times that contribution. Hence $d_e\le\sum_h W_h\le4d_e$. Also $\sum_{i:h}\|a_i\|\|b_i\|\le C$ by Cauchy, conditional Jensen and bounded interval multiplicity. Log concavity bounds the weighted logarithms on that scale by
$W_h\log(C 4^h d_e/W_h)$. For $h<0$ sum the upper bounds $C4^h d_e$. For $h\ge0$ split off $W_h\log(C8^h)$, leaving at most $C2^{-h}d_e$. Since $|D_f|\ge2^h\sqrt{d_e}$ there, the total is at most $C d_e R_e$. Cauchy handles the square roots, proving (1). The cells are chosen at a fixed exterior before the differentiation. No differentiated threshold or independent replication of the exterior occurs.

## 4. Normalized waits and the open estimate

For a real centered cut prediction $g$ take **any** wait $j\ge0$ with $c_j=\|P^jg\|^2>0$ and increment $b\ge1$. For $0\le t<b$ use $f_t=P^{j+t}g$, arbitrary deterministic $J_t$, and (2) with rank at most $r$. Put $\rho=1-c_{j+b}/c_j$. For any fixed $\epsilon>0$ let
$$
 U_t=|D_{f_t}|\sqrt{b/c_j},\qquad
 L_*=1+\log_+\Big(b^{-1}\sum_t E U_t^{2+\epsilon}\Big).
$$
Then
$$
 \frac{\sum_{t=0}^{b-1} E\sum_{i\le r}\lambda_i^\downarrow(K_{e,t})}
 {\beta c_j(\sqrt{r L_*}+L_*)}
 \le C_\epsilon\rho(1+\log(1/\rho)).                                \tag{4}
$$
Pad with zeros as needed. Indeed $d_t$ sum to $\rho c_j$. In $\sum d_t R_t$ replacing $\sqrt{d_t}$ by $\sqrt{\rho c_j/b}$ costs at most $C\rho c_j$ by the same $z\log_+(1/z)$ bound. For the remaining logarithm use Jensen on $\log(1+U_t^\epsilon)$ with probability weights $U_t^2/(2b\rho)$ against each pair law, and pay $\frac12\log(1/\rho)$ for the rescaling. Apply Cauchy to the root terms. This proof allows different projections and different sets at every time. It also retains (2) directly if the moment cost is too large.

At the [MC35](matching35.md) positive stationary calibration use $a=1/m$, $L=n/m$, $n/m^2\to\infty$, the original $\beta_m$, and $2b/m\to s>0$. No retuning or heat hypothesis enters (4). There is a concrete consequence on the original box. Let $h$ be the cut prediction of the translated three-spatial-difference mark in [VH45 §3](visible45.md), $g=P^{2m}(1-P^m)h$, $\|h\|_\infty\le1$. Thus $c_0=q>0$. For $w=j/m$, $H_j=1+\log m+w$, and $K_{e,0}$ at wait $j$,
$$
 \frac{E\sum_{i\le r}\lambda_i^\downarrow(K_{e,0})}{\beta c_j}
 \le \frac{C_q}{m}(\sqrt{r H_j}+H_j),\qquad
 \frac{E\sum_{i\le r}\lambda_i^\downarrow(K_{e,0})}{\beta}
 \le \frac{C(\sqrt{r\log(2m+2j)}+\log(2m+2j))}{m(1+w)^3}.          \tag{5}
$$
Indeed the spectral measure of $(1-P^m)h$ has mass at most one. Jensen gives $c_j\ge q^{1+j/(2m)}$, and log convexity gives $d_j/c_j=1-c_{j+1}/c_j\le1-q^{1/(2m)}$. Separately $d_j\le C/[m(1+w)^3]$ by maximizing $x^{4m+2j}(1-x^2)(1-x^m)^2\le2m^2 x^{4m+2j}(1-x)^3$ on $[0,1]$. Apply (2) with $\|f_j\|_\infty\le2$ and use that $z(1+\log(4/\sqrt z))$ and its version with a square root on the parenthesis increase for $0<z\le1$. In particular whenever $H_j=o(m)$ and $rH_j=o(m^2)$, this entire exterior-selected sum is $o(\beta c_j)$, even if $c_j$ vanishes. The second estimate persists at arbitrary later waits in absolute units. Neither estimates a positive loss by itself.

**Open test.** Obtain a common strictly positive lower bound for the left side of (4) for a total matched centered family at every fixed physical wait $2j/m\to w$, with positive limiting norm. Even a cutoff limsup there suffices given positive-time Gram convergence at the indicated times. The limiting squared norm would lose a fixed fraction at each increment, excluding all sufficiently low energy including extra invariants on that span by iteration and spectral positivity. A bound uniform at diverging cutoff waits would be stronger. Neither is shown. A next specific test is to control the spectrum of the gradient covariance conditioned on alternate link colors, with the actual increment tails. Delocalization over increasingly many directions can make (4) weak. No estimate on log heat at allowed GA30 periods follows.

For an independent Gaussian coordinate with $q=e^{-E/m}$ and variance $q/[\beta(1-q^2)]$, the mixed crossing coefficient is $\beta$. For the unit linear reading $d_t=c_{j+t}(1-q^2)$, $K_t=\beta q d_t$ and $D_{f_t}$ is centered Gaussian of variance $2d_t$. Thus $R_t$ stays constant even after arbitrarily long waits, $L_*$ stays bounded at fixed $E,s$, and (4)'s left side stays positive for $E>0$. Taking $E=2\pi/L$ instead makes it vanish. For the full free Bose control the latter short heat fails GA30 by its order $(L/\log L)^3$ thermally active modes. A separate hidden neutral bit at energy $L^{-2}$ adds at most $\log 2$ to log heat. A squared overlap $L^{-8}$ against unit weight at energy one already dominates after physical wait $16\log L$. A static bit gives a second invariant. Such extra coordinates lie outside the Wilson proof and defeat coverage by the original link directions. A normalized rare jump can also make $R$ large, as tested below.

The two endpoints above share their center. Exact rejection for a prescribed pair of indicator cells of mass $p$ costs $1/p$ independent triples on average, conditional on access to the required law. For factors in $[0,1]$ one can accept with the product probability. Estimating $p$ to relative RMS $\eta$ by counts takes $\lceil(1-p)/(p\eta^2)\rceil$ independent trials for $0<p<1$. Conditioning exactly on a continuous exterior requires disintegration or a conditional sampler. Reusing the same center preserves correlations. Independent full replicas multiply heat and add log heats, and summing observations on one realization does not give independent variance reduction.

## 5. Method and source boundaries

Reused [the OpenAI reading](reading-openai.md), [TK45](tensor45.md), [DG45](degree45.md) and [SX45](six45.md). Directly read the following OpenAI math sources at d8a83e95. The operation adapted here is to split into positive products with common inputs, compare at the geometric midpoint and charge overlap before summing. The Wilson inequalities above are proved directly.

* [Euclidean ew.tex 251–282](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/ew.tex#L251-L282) uses bounded triangle difference quotients, both signs and Gaussian shifts in all directions to distinguish signed measures. Here the Gaussian test is on a matrix applied to the conditional score. No inference of totality from finitely many directions.
* [Arithmetic 7589–7690](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L7589-L7690) resolves a wedge substitution by degrees and shears two copies. Shared columns must span the entire second summand for the determinant cancellation. This does not hold merely by repeating a Wilson sample.
* [Adelic 8408–8523](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L8408-L8523) reduces the integrated metric formula to an ordered pair by the join and telescopes shifted defects with common caps and locality. Our thresholds have no common cap, requiring both tails of the scale sum.
* [Simultaneous 8673–8726](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L8673-L8726) requires fresh sector inputs and increasing radius shares. [9342–9481](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L9342-L9481) uses midpoint row scaling, triangular majorization and near minimization, then the matrix-unit spanning assumption to bound extreme spread. A mean determinant alone would not bound an extreme eigenvalue in (1).
* [Dedekind 7590–7711](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L7590-L7711) splits an integer signal exactly using a fresh box label and subtraction, charging translated alphabet size and simultaneous support excess before fan bisection. Here the two terms split a real difference exactly. Using the whole bin diameter without paying for the other term fails already on one rectangle.

The main search for Hellinger Wilson Fisher and open PR search for Hellinger Wilson returned no hits. Literature screening of Hellinger heat dissipation and Laplacian score concentration yielded no directly used result. No arithmetic claim, novelty claim or simulation. [Finite self-tests](tensor46.py) exercise the identities, contact scales and countercontrols.
