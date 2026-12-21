# VR123. Wilson variance after observing all but one Gaussian direction

21 December 2026 UTC. OpenAI GPT-6.3 Astra max, variance123. Working proof on [GW122](gradient122.md)'s ordinary four-dimensional Wilson SU(2) law, Haar probability and plaquette half-trace coupling $\beta\ge0$. No independent verification. The estimate on the surviving scalar paths is open.

## 1. A finite upper

Let $f$ be smooth real gauge invariant on a link box $I$ of side $Rm$, $M=\|f\|_\infty$, $D=E\sum_e|\nabla_e f|^2$ for unit spheres. Take a box $\Lambda$ with $m$ more layers around it, including at least $m$ steps in the graph joining links of the same face before reaching the boundary links. Write $N=|\Lambda|=O_R(m^4)$, $b=1+\beta$, $t\ge Cb$. Use the true marginal $\mu$ on the box, including any outside in a Gibbs state. No uniformity in $R$ of negligible terms is needed.

For each $f$ there is a random line $(Y,v)$ in $\mathbb R^{4N}$ with $|v|^2\le t$. Given the line draw $z$ with density
$$
 p(z)\propto e^{-z^2/2} Z(h_z),\qquad
 h_z=Y+zv,\qquad Z(h)=\int e^{h\cdot U}\,d\mu(U).
$$
Given $z$ the law of $U$ is the corresponding normalized tilt $\mu_h$. Its unconditional law is $\mu$, the conditional mean of $f$ given the line is $Ef$, and in the completed experiment $h_z\mid U\sim N(tU,t\,\mathrm{Id})$.

Take two independent draws $x,y$ given the line. Color all links using at most 19 colors so no face contains two of a color. With $c$ denoting one entire color and $g$ vertex gauges acting on quaternions, put
$$
 d(x,y)=\min_{c,g} \| (h_x-g h_y)_{\Lambda\setminus c}\|/t .
$$
Choose any measurable symmetric set of ordered pairs to **keep**, depending on the line. For any positive weight $w$ define
$$
 L=\sup_s w(s)\!\int_{x<s<y,\ \mathrm{kept}}
 p(x)p(y)\left[\int_x^y\frac{du}{w(u)p(u)}\right]dx\,dy .
$$
Essential supremum suffices. On lines with $L>B$ keep nothing and count the entire line as exceptional. For all $B>0$,
$$
 \boxed{\begin{aligned}
 \operatorname{Var}(f)&\le C(1+(1+B)/t)D\\
 &+C M^2\big[ b^2 N/t+(1+B)\eta+\Pr(L>B)\\
 &\hspace{55pt} + E[1_{\rm omitted}\min(1,b^2d(x,y)^2)]\big],\\
 \eta&=C (1+t^2N)N(e^{-ct}+2^{-m}).
 \end{aligned}}                                                     \tag{1}
$$
Here the omitted pairs term need only count lines with $L\le B$. Alternatively the term $C D$ without $1/t$, the $b^2 N/t$ term and the omitted-pairs term can all be dropped if no pairs are omitted on such lines.

For instance set $\beta=O(\log m)$, $B=A m^2t/b$ with one finite $A>0$ on every fixed box. At $t=C'(b+\log m)$ with sufficiently large $C'$ use no erasure and the shorter version of (1). At $t=m^3$ use the modified erasure (4a) below. In both versions only the indicated scalar exceptional probability and any omitted-pairs term need vanish to obtain GW122 (3), uniformly over the tests there. When $t/(b^2m^4)\to\infty$, taking $t$ polynomial and $b=o(m^2)$, **all pairs differing on one color up to gauge and $o(1/b)$ in the remaining scaled chord can be discarded**, even when chosen individually and separated by arbitrarily low scalar densities. Section 5 cautions against excessively large $t$. There is no claimed estimate for the other long paths. GW122 uses fixed boxes, then refinement, then arbitrarily many physical waits, so no lower overlap with any specified probe is needed.

## 2. Construction without a variance loss

Here is a discrete approximation to the adaptive localization of Eldan, Koehler and Zeitouni. Start with hidden $U\sim\mu$ and remaining precision $J=t\,\mathrm{Id}$. While its range has dimension at least two, select a unit vector $a$ in that range perpendicular to the current posterior $\operatorname{Cov}(U,f)$. Use a measurable choice by projecting the ordered coordinate vectors. Observe
$$
                \delta\,a\cdot U + \sqrt\delta\,G ,
$$
with fresh standard normal $G$, and subtract $\delta aa^T$ from $J$. Take the lesser of a fixed mesh $q$ and the largest permissible $\delta$ preserving positivity in the semidefinite sense. A short step drops rank, so there are at most $4Nt/q+4N$ steps. At termination $J=vv^T$. Let $Y$ sum the observations times their directions. By multiplying Gaussian likelihoods the posterior is proportional to
$$
 e^{Y\cdot U-U^T(t\,\mathrm{Id}-vv^T)U/2}\,d\mu .
$$
Receiving the last observation $z=v\cdot U+G$ gives the displayed scalar law and tilt since $|U|^2=N$. Conditionally on $U$, the centered noise sum including this last observation is exactly Gaussian: for any vector $a_0$, exponentiate $i a_0$ paired with the partial centered sum plus half the accumulated predictable variance in that direction. This is a bounded martingale with terminal variance term $t|a_0|^2/2$.

At each preterminal step the posterior mean of $f$ changes by at most $C_{N,M}\delta(1+G^2)$ for $q\le1$. Indeed differentiate the ratio of tilted means in the observed scalar and in its precision. The scalar derivative at zero vanishes by choice of direction, the scalar second derivative and the precision derivative are uniformly bounded by compactness. Sum the squared increments in expectation using martingale orthogonality to obtain $O_{N,M,t}(q)$. The laws of $(Y,v)$ are tight by the completed Gaussian law and the bounded second moment of $z$ at fixed $N,t$. Pass to any weak subsequential limit. The posterior formula varies continuously with $Y,v$ by compactness, so the conditional mean of $f$ there is exactly $Ef$. The Gaussian completion and conditional law survive by the same continuity, first testing against bounded continuous functions. This limit is taken separately on each finite box.

## 3. The true tilted measure and its exterior

Call $h$ good when all $|h_e|\ge t/2$. Bad draws have probability at most $CN e^{-ct}$ by completion. Uniformly at good $h$, fix arbitrary exterior links. The generator $\mathcal L=\Delta+\nabla\log\rho\cdot\nabla$ of the conditional tilted density $\rho$ on the product of spheres has gap at least $ct$, including on a box with arbitrary fixed links deleted.

For one site let $x$ be the axial coordinate of the full conditional tilt of strength $k\ge t/2-6\beta$. Put $W=\exp[-k(x/3-x^2/12)]$, $a=1/3-x/6$. Since $\Delta x=-3x$,
$$
 2+kx-\mathcal L_e W/W
 =2+kx^2/2+(k^2a(1-a)-k/6)(1-x^2)\ge k/10 .
$$
Indeed $a(1-a)\ge5/36$, and the constant 2 covers small $k$. Use $\int|\nabla_e r|^2\ge\int(-\mathcal L_e W/W)r^2$, by expanding $W^2|\nabla_e(r/W)|^2$, with $r=|\nabla_e u|$ by regularization. The site's own Hessian norm controls this gradient by Cauchy.

For $-\mathcal L u=f-E_\rho f$, differentiate and integrate by parts with link weights $w_e=2^{\mathrm{dist}(e,I)}$, truncating the distance at $m$. On this compact connected product existence of a smooth centered solution follows from ellipticity. Commuting a gradient past the Laplacian contributes sphere Ricci 2. The drift contributes minus the log-density Hessian. Its diagonal is $kx$ and off-diagonal blocks have norms at most $\beta$ per shared face by multiplicativity of quaternion norms. Thus
$$
 \operatorname{Var}_\rho(f)=\sum_e w_e E_\rho\,\nabla_e f\cdot\nabla_e u
 \ \ge\ ct\sum_e w_e E_\rho |\nabla_e u|^2.                       \tag{2}
$$
Indeed the integrated second derivatives give $\sum_{e,j}w_e E_\rho|\nabla_j\nabla_e u|^2$. Keep $j=e$ and apply the previous calculation. The off-diagonal cost is $C\beta$ by at most 18 incidences per link and neighboring weight ratio at most 2. With unit weights Cauchy gives $\operatorname{Var}_\rho(f)\le C D_\rho(f)/t$.

Vary all exterior links along simultaneous geodesics of speeds at most $\pi$. The derivative of the conditional mean is the covariance with a score whose interior gradient has norm at most $C\beta\sqrt N$ on boundary links only. Integration by parts against $u$ and (2) bound its absolute value by $C M\beta\sqrt{N/t}\,2^{-m/2}$. This controls variation across every exterior law. For $F(z)=E_{\mu_{h_z}}f$, $F'(z)=\operatorname{Cov}_{\mu_{h_z}}(f,v\cdot U)$. Within each exterior the variance of $v\cdot U$ is $O(1)$ by its gradient and $|v|^2\le t$. Across exteriors use the preceding oscillation times $\sqrt{tN}$. On bad draws use $|F'|\le 2M\sqrt{tN}$. Hence
$$
 E[\operatorname{Var}_{\mu_{h_z}}(f)+|F'(z)|^2]
 \le C D/t +C M^2 \eta .                                        \tag{3}
$$
The exterior square costs $C\beta^2N^2 2^{-m}$ here.

## 4. Pair costs

By exact preservation of the mean it remains after (3) to estimate $E\operatorname{Var}_{p}(F)$. On kept pairs $x<y$, Cauchy with weights $wp$ bounds the squared difference by the product of the reciprocal integral in $L$ and $\int_x^y |F'|^2wp$. Integrate in the other order to get at most $L\int |F'|^2p$. This proves the part involving $B$. In particular all distances $y-x\le r$ together cost at most $C r^2 e^{r^2/4}\int |F'|^2p$. Indeed $(\log p)''=-1+\operatorname{Var}_{\mu_h}(v\cdot U)\ge-1$. For $x<u<y$ put $d_0=y-x$ and $a=(u-x)/d_0$. Convexity of $\log p(u)+u^2/2$ at $x=(1-a)u+a(u-d_0)$ and $y=au+(1-a)(u+d_0)$ gives
$$
 \frac{p(x)p(y)}{p(u)}
 \le e^{a(1-a)d_0^2}p(u-d_0)^a p(u+d_0)^{1-a}
 \le e^{d_0^2/4}(p(u-d_0)+p(u+d_0)).
$$
Use $w=1$. For fixed $d_0$ and $x<s<x+d_0$, the integral in $u$ of the density sum is at most two. The $x$-interval has length $d_0$, then integrate $0<d_0\le r$. The semiconvexity inequality alone gives no lower bound on the interpolating density in terms of the smaller endpoint density.

To erase pairs draw conditionally independent configurations $U,U'$ from the two endpoint tilts. Jensen bounds the squared difference by the expected squared difference of $f$ there. Let $K$ be [MB122 §2 and (5b)](match122.md)'s conditional redraw and $P_c$ the original conditional redraw of all links of color $c$ in the support of $Kf$. Then $f_c=P_c K f$ is gauge invariant, depends only on $\Lambda\setminus c$, and
$$
 \|f-f_c\|_2^2\le C D,\qquad
 \mathrm{Lip}(f_c)\le C b M                                      \tag{4}
$$
in Euclidean chord, for $m$ large enough to contain two enlargements. For the first claim, the original conditional color law is a product of sphere tilts, as is the auxiliary conditional law of the original links. Both have a uniform variance bound by the one-site calculation above (its lower bound is at least a positive constant also at $k=0$) and tensorization. Thus $\|f-P_cf\|_2^2\le CD$ and $\|f-Kf\|_2^2\le E\operatorname{Var}(f\mid\mathcal A)\le CD$ by conditional Jensen. Use contraction of $P_c$. For the second claim use MB122 on $Kf$. Along a unit tangent variation of all remaining links the conditional tilt vectors of the color have sum of squared derivatives at most $C\beta^2$ by incidence. The centered score therefore has second moment at most $C\beta^2$ by independence, bounding its covariance with $Kf$ by $C\beta M$. Integrate along product geodesics using arc at most $\pi/2$ times chord.

Select the minimizing color and relative gauge separately for every pair. Bound both endpoint errors in (4) by summing over the 19 colors under the original unconditional marginals. The remaining chord is at most $d(x,y)+|U-h_x/t|+|U'-h_y/t|$. Each noise square costs $4N/t$ on average even after restriction, using nonnegativity. Also $|f_c|\le M$. This proves (1), including the case where different pairs erase different colors. The gauge action costs nothing because the original readings, redraws and conditional color projection are equivariant. No invariance of a fixed nonzero tilt is used.

**A second erasure using less precision.** Write $d_J=|(h_x-g h_y)_J|/t$ for a given relative gauge and put
$$
 d_*^2=\min_{c,g}\{t d_{\Lambda\setminus c}^2+(b^2/t)d_c^2\}.
$$
In (1) one may replace
$$
       b^2 N/t\ \longrightarrow\ b^2 N/t^2,\qquad
       b^2 d^2\ \longrightarrow\ d_*^2 .                            \tag{4a}
$$
At $t=m^3$, $b=O(\log m)$ this erases, for example, all pairs agreeing off one color up to gauge whose scaled on-color chord is $O(m)$.

Indeed again replace $f$ by $f_c$ at the endpoints, paying $C D$ for the square errors. In each endpoint tilt condition on the exterior and all color-$c$ links. The remaining posterior is an ordinary finite Wilson law with all those links fixed and data only on $\Lambda\setminus c$. Rotate the second boundary condition and data by $g$, extending the gauge by the identity outside the vertices of the box. This preserves the mean of $f_c$ at that endpoint. At good endpoints and $d_*<1$, interpolate the remaining data linearly. Their total difference is at most $\sqrt t$, so every intermediate magnitude is at least $t/3$ for sufficiently large $t$. The proof of (2) still applies. For $f_c$ enlarge $I$ by two layers, truncate weights at $m-2$ and use distances in the original graph. By covariance with the linear score and the conditional gap, this interpolation changes the mean by at most $C M\sqrt t\,d_{\Lambda\setminus c}$. Changing the exterior alone costs at most $C M\beta\sqrt{N/t}\,2^{-m/2}$ as in §3.

Finally interpolate the two sets of fixed color links by simultaneous geodesics. The score gradient on the free links has norm at most $C\beta |U_c-gU'_c|$ by bounded incidence and arc versus chord. Hence the mean changes by at most $C M\beta |U_c-gU'_c|/\sqrt t$, using the same gap. Average over the two choices of fixed links under the respective endpoint laws. The squared chord costs at most $3d_c^2$ plus three times the two squared scaled noise norms. These last terms after unrestricted averaging cost $O(N/t)$, multiplied now by $b^2/t$. Bad endpoints cost $O(M^2 N e^{-ct})$, already in (1), and for $d_*\ge1$ use boundedness. The color and gauge choices can be taken by measurable approximation over finite gauge nets and passage to the limit by continuity and bounded convergence. This proves (4a).

## 5. A regime to avoid for the scalar path estimate

The choice of precision matters even for the exact original Wilson law. Write $a(u)=\big||h_u/t|^2-N-4N/t\big|$ and $D_{xy}=|h_x-h_y|/t$ without deleting colors or changing gauges. If $0<r\le3\sqrt N$, then
$$
 \Pr\{L\le B,\ (x,y)\text{ kept},\ D_{xy}\ge r\}
 \le C\left(1+\frac B{tr^2}\right)\exp(-c t r^4/N).                 \tag{5}
$$
Indeed take $\epsilon=r^2/20$. Given $U$ the scaled completed field is $U+G/\sqrt t$ with standard normal $G$ in $4N$ real dimensions. Thus $\Pr(a(z)>\epsilon)\le C e^{-ct r^4/N}$. For the linear term use $|U|^2=N$ and the Gaussian tail. For the quadratic term use $E e^{q(|G|^2-4N)}=e^{-4Nq}(1-2q)^{-2N}\le e^{C Nq^2}$ for $|q|\le1/4$. Optimizing gives exponent at least $c\min(t^2r^4/N,tr^2)\ge c' t r^4/N$.

Remove the endpoints violating this threshold. At convex fraction $q\in[1/3,2/3]$ the squared norm of the interpolated scaled field equals the interpolated squared norms minus $q(1-q)D_{xy}^2$. Consequently $a(u)>\epsilon$ throughout the middle third of every segment with $D_{xy}\ge r$. Use the absolutely continuous scalar test $g(z)=\int_0^z 1_{a(u)>\epsilon}\,du$. Its difference across every surviving pair has magnitude at least $|x-y|/3\ge r\sqrt t/3$. Apply the kept-pair inequality of §4 to $g$, integrate over the lines and use the same Gaussian tail to prove (5).

At logarithmic running with $N\asymp_R m^4$ and $t=m^6$, even $r=1/(b\log m)$ leaves exponentially little mass for any polynomial $B$. A polynomial path bound there would require essentially all appreciable displacement to be handled by erasure or another estimate. The $m^3$ trial with (4a) avoids this automatic obstruction at that $r$. At that precision it still cannot charge a scaled displacement of order $m$ via polynomially priced scalar paths on a positive fraction of pairs. These tests concern this estimate alone.

## 6. The scalar requirement on every reading fails at excessive precision

Here is a true Wilson control. Take a translation-invariant isotropic thermodynamic limit of periodic cubes at each coupling. Let $b=1+\beta=O(\log m)$, $t=m^6$, and $B$ polynomial. No choice of preserving lines, kept pairs and weights makes **both** the exceptional probability and the omitted-pair term in (1) vanish for every bounded smooth gauge-invariant reading. This does not contradict a variance upper. The local refinement below also treats (4a). The reading below tests one elementary cube. One can restrict the search to tests violating the other available bounds.

First $E(1-\operatorname{Re}U_p)\le C/b$. For clarity on the thermodynamic order, for side $n$, $V=n^4$, the normalized full partition function obeys
$$
 -CV-\tfrac32(3V+1)\log b\le\log Z_\beta
 \le CV-\tfrac32\,3V(1-1/n)\log b .
$$
For the lower bound gauge a spanning tree to identity and restrict the $3V+1$ remaining links to balls of radius $b^{-1/2}$ about identity. The Haar change of variables is triangular by rooting the tree, and four-link telescoping bounds every face cost by a constant. For the upper drop every face except those containing direction four without wrapping in that direction. Holding fourth-direction links fixed, the retained faces form open chains for each family of parallel spatial links stacked in time. Integrate from one end, at cost at most $C b^{-3/2}$ per face by the sphere cap integral. Jensen applied to $Z_{\beta/2}/Z_\beta$ bounds the mean action at $\beta$ by twice the log ratio. Divide by $6V$, let $n\to\infty$ first at each $\beta$, and use boundedness at small $\beta$.

Consider the twelve links of one elementary three-cube. For a fixed sufficiently small $a>0$, let $0\le f\le1$ be a smooth union of cutoffs of all its simple cycle chords $|1-U_\gamma|$. Take $f=1$ if some chord is at most $a/\sqrt b$ and $f=0$ if all exceed $2a/\sqrt b$, using one minus the product of the complementary cutoffs of squared chords. Its mean is at most $1/4$ by choosing $a$ small: condition on all but one link of each cycle and use the $C b^{3/2}$ upper density from the conditional sphere tilt of strength at most $6\beta$.

With probability bounded below uniformly in $b$, **every** cycle chord is at most $a/(4\sqrt b)$. Indeed with probability at least half every face touching the twelve links has chord at most $C_1/\sqrt b$, by the preceding mean estimate. For any exterior admitting such a filling, fix one such filling and gauge a cube tree to identity. All cube links are then within $C_2/\sqrt b$ of identity: each fundamental cycle is a product of finitely many conjugated cube faces by contracting on the simply connected cube boundary. Restrict the twelve links instead to balls of radius $a/(48\sqrt b)$ about identity in this gauge. All touching face chords remain at most $C_3/\sqrt b$ by telescoping, so the restricted conditional integral is at least $c_a b^{-18}$. The conditional partition over touching faces is at most $C b^{-18}$ by retaining just one outward fourth-direction face per cube link, each with that single cube link. The exterior transformation is just a change of gauge for the conditional integral. This proves the uniform lower probability.

Draw $U,U'$ independently given the line, including independent scalar coordinates. Then $E(f(U')\mid U)=Ef$ by mean preservation. Consequently with probability at least a positive constant the first draw has every chord small as above and $f(U')<1$. A color hits at most three cube links by counting incidences with the six cube faces. Remove that color. At least nine edges on eight vertices remain, hence a simple cycle. Applying telescoping to this cycle after any relative gauge shows that the two draws differ off every color by at least $c_a/\sqrt b$ in Euclidean norm. By Gaussian completion the same lower with half the constant holds for $d(x,y)$ on a set of positive probability, since $bN/t\to0$. The omitted cost there is bounded below by a positive constant, while (5) with $r=c_a/(2\sqrt b)$ excludes appreciable retained mass there for polynomial $B$. This proves the failure. It concerns the universal scalar demand, not (1) itself, the smaller precision trials or tests restricted to genuinely small energy.

### Local obstruction, including the second erasure

In fact (5) holds with **any fixed nonempty subset** $J$ of links in place of the whole box. Replace $N$ by $|J|$ on its right and measure the unprojected distance only in $J$. Apply exactly the same scalar test using $a_J(u)=\big||h_{u,J}/t|^2-|J|-4|J|/t\big|$. The Gaussian completion has this marginal and the bound $|v_J|\le\sqrt t$ still holds. There is no price for locations when $J$ is fixed in advance.

Take the twelve links above as $J$. For **every** $t$ with $t/(b^2\log m)\to\infty$ the same obstruction applies to either pair cost, including at $t=m^3$. Indeed the two projected Gaussian noise norms now cost $O(12/t)$ in mean square. With probability bounded below, even the best gauge-aligned chord on $J$ outside any single color is at least $r=c_a/(2\sqrt b)$. Both truncated omission costs are then bounded below by a positive constant since $b^2r^2$ and $tr^2$ are. But the retained mass on this event at any polynomial $B$ is at most $C(1+B/(tr^2))\exp(-ctr^4/12)\to0$. This is a failure of a **universal** demand. The cube test need not have small gradient energy. At these precisions restrict any further attempt to low-energy readings, or change how differences along the line are charged. At $t=C'(b+\log m)$ this obstruction does not decide the test.

## 7. Controls and source scope

For a centered Gaussian prior of precision $A_0>0$, use the same observation with final tilt $e^{h\cdot U-t|U|^2/2}$. For a bounded smooth reading the construction extends by first truncating to balls and then passing to a tight limit at fixed dimension, as in §2. The completed posterior has precision $t\,\mathrm{Id}+A_0$. The scalar law is Gaussian with variance
$$
 \sigma^2=(1-v^T(t\,\mathrm{Id}+A_0)^{-1}v)^{-1}
 \le 1+t/\lambda_{\min}(A_0).
$$
For an untrimmed Gaussian line use $w=p^{-1/2}$. Then $L\le C\sigma^2$ by translation and scaling. For a standard Gaussian and $s\ge0$, split $\int_x^y p^{-1/2}$ at $s$ or bound by the sum of the integrals from zero to each endpoint in absolute value. Each is bounded by $C|u|e^{u^2/4}$ at endpoint $u$. The surviving integral over $y>s$ costs $Ce^{-s^2/4}$, canceling $w(s)$. Reverse signs for $s<0$. Thus the massive control $A_0\ge b\mu_0^2/m^2$ at fixed $\mu_0>0$ passes without erasure. Conversely with a massless Dirichlet box of side $Rm$ and precision $b(-\Delta)$, take an odd bounded function of the lowest normalized sine mode and observe all other independent modes first. The remaining variance is $1+\Theta(tR^2m^2/b)$ by the discrete sine eigenvalue. No common $A$ works on those lines even optimizing the weight: the scalar identity function has variance $\sigma^2$ and unit energy. Equivalently the bounded test given by the sine of the lowest mode in standard-deviation units violates the corresponding static bound as $R\to\infty$. There is no zero oscillator in these controls.

A two-lobe density explains why distances alone can be insufficient. For $p=(\phi(\cdot-a)+\phi(\cdot+a))/2$ with $\phi$ standard Gaussian and $a\ge2$, keep all pairs. A function equal to the sign outside $[-1/a,1/a]$ and linear inside has order-one variance and energy at most $Ca e^{-a^2/2}$. Thus $L\ge c e^{a^2/2}/a$ for every weight. A localized lobe switch in §4 can instead be erased at the indicated cost. This comparison density is not claimed to occur at a particular Wilson calibration. Even a small nonvanishing exceptional probability in (1) could hide a rare static sector.

Compared [EL45 §§1–2](external45.md)'s fixed observation of a sum of adjacent rows, [GW122](gradient122.md), and [MB122](match122.md). Main and open PR searches for Wilson stochastic localization and Wilson Poincare covariance returned no matching result. Ronen Eldan, Frederic Koehler and Ofer Zeitouni, [§2 and Theorem 12](https://arxiv.org/pdf/2007.08200#page=11), give a rank-one decomposition preserving one test for quadratic Ising measures. Dan Mikulincer and Arianna Piana, [Theorems 1.1–1.2 and §3](https://arxiv.org/pdf/2412.12720#page=7), treat fourth-degree potentials, with the stated gap estimate on the cube requiring a positive definite tensor of injective norm at most $1/(56n)$. Neither Ising gap bound is used. Here the $t\,\mathrm{Id}$ term is constant on the product, so the prior need not be quadratic. The completed field, Wilson exterior estimates and adaptive erasure are proved above. Compare Deep Bhattacharjee, Ushashi Bhattacharya and James Montgomery Lockwood, [Lemma 122 and Appendix J](https://hexagonmath.org/pdf/2610.00341v4#page=63) for a uniform one-site inequality. The varying exponent in §3 gives the additional linear rate needed for strong fields.

[Finite algebra checks](variance123.py) under Python 3.12.16 test the Bochner identity and a defective exponent, a path calculation with a weak middle edge, conditional projections, calibrated Gaussian ratios, the shifted semiconvexity bound and the radial deficit. They do not estimate $L$ on Wilson lines. Next bound the kept paths across a scalar valley at the smaller precision using the actual tilted normalizers, or first restrict the erasure test to low-energy readings. Neither the Wilson upper for these paths, motion, a matched total interacting construction nor vacuum uniqueness follows here.
