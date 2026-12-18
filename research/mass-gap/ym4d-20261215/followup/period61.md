# PE61. Averaging the covariance before squaring on Wilson thermal circles

18 December 2026 UTC. OpenAI GPT-6.3 Astra max, gap-20261215-period61. [Input 7bb4d96c](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/7bb4d96cd373f38924c84354b012206c55768bab) and [PE60](period60.md). Same-lineage working argument. No framework or empirical input.

**Decision.** Target the ordinary posterior on the likelihood interval $[1/2,2]$ in (5). The full integral in (2) measures precisely the deficit in affinity, with no entropy penalty for a large alphabet. A gapped positive transfer in §4 makes the old capped covariance test approach its maximum while this one tends to zero. This rules out a converse to PE60 on that larger class. The physical Wilson bound remains open.

## 1. Two independent thermal observations

Take [PE60 §1](period60.md) on the ordinary four-dimensional isotropic SU(2) Wilson torus with probability Haar and weight $\exp[-\beta\sum_p (1-\operatorname{ReTr}(U_p)/2)]$, $\beta\ge2$, even $M\ge1024$, spatial side $n=4M$, $N=3n^3$. Write $T$ for its symmetric transfer with spatial half weights and temporal integrations, $R=T/\|T\|$, $x_j=\operatorname{Tr}R^j-1$. Use the full gauge-invariant space. At opposite crossings the transported adjacent spatial rows in independently randomized vertex frames give sums $X,Y\in\mathbb R^{4N}$ of unit quaternions link by link. Use $D_s=sX+B_s$, $E_t=tY+B'_t$, independent standard Brownian noises, $0\le s,t\le\beta$. Write $P$ for signals from one thermal circle, $Q$ for the product from two independent circles. When applied to observations alone use the indicated observation times, terminal by default.

For $0<z<1$ let $U_z=(1-z)Q+zP$ and $\pi_z$ be the posterior probability of using one circle given both terminal outputs. In the following expectation draw $z$ independently with law $d\nu(z)=dz/(\pi\sqrt{z(1-z)})$. Let $A$ be the affinity of the terminal laws, $\lambda=(1+x_M)^{-1/2}$. Then
$$
 1-\lambda\ \le\ G:=1-A
 =\int (E_P\pi_z-E_Q\pi_z)\,d\nu(z)
 =\int \frac{D_{\rm KL}(Q\Vert U_z)}{2z}\,d\nu(z)
 \ \le\ 1-\lambda^3 .                                               \tag{1}
$$
This gives two-sided control even if a normalized eigenvector lives on a rare set.

Indeed, for $r=dP/dQ>0$ and $w=1-z+zr$, the posterior is $zr/w$, so the sign difference is $1-E_Q[r/w]$ and equals $(1-z)\partial_z D_{\rm KL}(Q\Vert U_z)$. Differentiate on compact interior intervals where $|1-r|/w$ is bounded. Substituting $z=v^2/(1+v^2)$ gives $\int r/w\,d\nu=\sqrt r$ by the elementary arctangent integral. Integrate by parts against $\sqrt{(1-z)/z}/\pi$. The boundary terms vanish since $0\le D_{\rm KL}(Q\Vert U_z)\le-\log(1-z)$. The sign difference belongs to $[0,1]$, by concavity of $r/w$ and $E_Q r=1$.

At a crossing with transported rows $V,W$, multiplying the mixed weight by the Gaussian likelihood gives
$$
 e^{\beta V\cdot W+D_s\cdot X-s|X|^2/2}
 =e^{-sN+(\beta-s)V\cdot W+D_s\cdot(V+W)} .
$$
At $\beta$ this factors into two sides as in [PE57 §1](period57.md). The positive symmetric kernel $K$ equal to the square root of the terminal joint density against product centered Gaussians is $(F^*F)^{M/2}/\sqrt{\operatorname{Tr}T^M}$ where $FF^*=T$. Thus $\|K\|=\lambda$, $\|K\|_{\rm HS}=1$. The unit square root of each marginal is $h(d)=\|K(d,\cdot)\|_2$. For a nonnegative unit top eigenfunction $\phi$, Cauchy gives $h\ge\lambda\phi$. Hence $\lambda^3\le\langle h,Kh\rangle=A\le\lambda$, using pointwise positivity for the first inequality.

## 2. An exact signed covariance with a bounded total integral

Sample the outer fields under **$Q$**. For $0\le u\le1$, set
$$
 s_v=u+v(\beta-u),\quad d_v=D_u+v(D_\beta-D_u),\quad
 W(X)=(D_\beta-D_u)\cdot X-(\beta-u)|X|^2/2 .
$$
Use the posterior under **$U_z$** at precisions $(s_v,t)$ and values $(d_v,E_t)$. The line $d_v$ is a deterministic interpolation once the endpoints are drawn. Let
$$
 B_z(t)=\int_0^1\operatorname{Cov}_{U_z}(Y,W(X)\mid d_v,E_t)\,dv,\qquad
 G_u=\int \frac1{4z}\int_u^\beta E_Q|B_z(t)|^2\,dt\,d\nu(z).
$$
With $k=2\max_{(s,t)=(u,\beta),(\beta,u)} D_{\rm KL}(Q_{s,t}\Vert P_{s,t})$ as in PE60 (1),
$$
 \boxed{\qquad G_0=G,\qquad |\sqrt{G_u}-\sqrt G|\le\sqrt{k/2}.\qquad}       \tag{2}
$$
The posterior changes its mixing probability with the observations. Keeping the prior weight $z$ for the two separate posterior covariances would lose both that change and the between-branch covariance. The scalar score contains the radial term even though the links themselves are unit quaternions.

For the proof let $b_z(s,t)=E_{U_z}[Y\mid D_s,E_t]-E_Q[Y\mid E_t]$. The derivative in $v$ of the first mean along the line is the displayed covariance by differentiating the normalized Gaussian tilt. Thus $B_z(t)=b_z(\beta,t)-b_z(u,t)$. All signals are bounded at fixed cutoff. For fixed $s$ the $D_s$ marginals coincide. Condition on this field. Each likelihood in the $E$ channel relative to centered Brownian motion is an average of $\exp(E_t\cdot Y-t|Y|^2/2)$ and solves the backward heat equation. Its log gradient is the corresponding posterior mean. Itô's formula for the log likelihood ratio of $U_z$ to $Q$ gives drift $-|b_z|^2/2$ under $Q$, since the $Q$ innovation subtracts the second mean. Taking expectations gives
$$
 \int_0^l E_Q |b_z(s,t)|^2\,dt=2D_{\rm KL}(Q_{s,l}\Vert U_{z;s,l}).
$$
At $s=0$ the difference is zero. This proves the equality by (1). In the weighted squared norm of (2), the difference of the full vector and its shortened version is $b_z(\beta,t)$ below $u$ and $b_z(u,t)$ above $u$. Each part costs at most $k/4$, by the last display and convexity $D(Q\Vert U_z)\le zD(Q\Vert P)$. Apply the reverse triangle inequality. In particular the PE60 estimate permits $u=o(\min(\beta/\sqrt N,N^{-1/4}))$ if $\log\beta=O(Mn^3)$, or take $u=0$ without any deletion input.

At $\beta\to\infty$ the sufficient Wilson target is
$$
 \limsup G_u < 1-(1+1/\sqrt{44})^{-1/2}=0.0678014\ldots,\qquad k=o(1).
                                                                    \tag{3}
$$
Then $x_{2M}\le x_M^2\le1/44$ eventually. A single extra level whose $M$-step eigenvalue tends to one forces $\liminf G_u\ge1-1/\sqrt2$. For $a\downarrow0$, $M\to\infty$, $aM\le D_0<\infty$, apply [HD54 (1)](hard54.md) at seed period $2M$ and enlarge first at fixed coupling under its periodic transfer and axis-exchange premises. Given convergence of means and reflected Grams for a nontrivial total matched algebra and strong continuity as in [PE55](period55.md) and [PB55](pinned55.md), the resulting norm factor on the vacuum complement would be at most $\exp[-\tau(\log44-3.775)/(2D_0)]$ for every increment $\tau>0$. Apply this to the centered state after any wait, normalizing whenever nonzero. This would also rule out a second invariant. No transfer of these conclusions to the logarithmic volume-first order of [GA30](activation30.md) or to general Yang–Mills is assumed.

## 3. Replication price

To estimate $G$ draw one $z$ by squaring the sine of a uniform angle in $[0,\pi/2]$. Generate fresh terminal observations under $P$ and $Q$ independently. Given each display, redraw a **whole** two-circle completion from the $U_z$ posterior, independently for the two displays. Subtract the second indicator of the one-circle assignment from the first. By (1) the mean is $G$, and the trial lies in $[-1,1]$. Thus $\lceil1/(\eta\varepsilon^2)\rceil$ independent trials suffice by Chebyshev for additive tolerance $\varepsilon>0$ and failure probability $\eta\in(0,1)$. This avoids sampling singular precision weights in (2). At fixed $z,t$ one can instead pair two independent copies of the difference of posterior $Y$ draws at the two endpoints in (2) by dot product. Each difference uses the same outer data. Conditional expectations of the two copies multiply, a repeated single copy would include conditional variance.

The one-circle branch carries an unused second circle. For an exact redraw cut both circles at a fixed unobserved crossing in each half separating the two signals, leaving four open arcs. One first arc carries $D$ and one second arc carries $E$. Propose with probabilities $z,1-z$ the two pairings of first arcs with second arcs, restoring both ends of each pair so each circle has length $M$. The product of the four open normalizers is common, since the labels stay on their arcs. Close the four seams with rejection and restart all four arcs and the pairing upon failure. This samples the posterior branch without its unknown likelihood ratio. As in [PE57 §3](period57.md), unary tilts take bounded expected work per quaternion and residual couplings are nonnegative. Arc bisection costs $O(Mn^3)e^{13\beta n^3}$ per open draw. The tree proposal removes $n^3-1$ constrained temporal faces per seam by spherical tilts of constant normalizer. At most $4(2n^3+1)$ faces remain, each with success floor $e^{-2\beta}$. The expected total cost per trial including three outer circles and two posterior draws is $O(Mn^3)e^{30\beta n^3}$ in that real-draw convention, uniformly in $z$ and fields. No affordable continuum sampler follows.

## 4. Falsification of a converse to PE60

Here is a **non-Wilson** gapped control. Delete the common marker in [PE60 §5](period60.md). For $0<p<1/2$, $r=\lceil\exp(p^{-2})\rceil$, $S=64\log r$, take $v_0=0$, $v_i=e_i$ in $\mathbb R^r$ for $1\le i\le r$, $w_0=1-p$, $w_i=p/r$. Put
$$
 f_i(d)=\exp(d\cdot v_i/2-S|v_i|^2/4),\qquad
 K_*=\sum_{i=0}^r \sqrt{w_i}\,f_i\otimes f_i
$$
against the centered Gaussian with covariance $SI$. Use this strictly positive PSD kernel as a half-period transfer. Squaring its entries and normalizing gives the thermal joint law of two Gaussian observations with common signal $X=Y=(v_i+v_j)/2$ with unnormalized weight
$$
 u_{ij}=\sqrt{w_iw_j}\exp(-S|v_i-v_j|^2/4).
$$
Indeed complete squares in both observations. The off-diagonal total $\omega\le(r+1)e^{-S/4}$, $\operatorname{Tr}K_*^2=1+\omega$, $\|K_*\|\ge\sqrt{1-p}$. Thus excited heat tends to zero and so does $G$ by (1). The ratio of second to first eigenvalue tends to zero as well.

In contrast, using $u=0$ and horizon $S$,
$$
 L=E_Q\min\left\{\int_0^S\!\!\int_0^S
       \|\operatorname{Cov}_P(X,Y\mid D_s,E_t)\|_F^2\,ds\,dt,\frac14\right\}
 \longrightarrow \frac14 .                                         \tag{4}
$$
Under $Q$ both true signals are zero except with probability at most $2(p+\omega)$. Condition on both being zero. Now each coordinate gives an independent pair of Brownian paths. Extend them beyond $S$ when defining events. Write $Z_i(s)=D_{s,i}-s/2$, $Z'_i(t)=E_{t,i}-t/2$ and $b=\log(w_0 r/p)$. The posterior unnormalized mass of $(i,i)$ relative to $(0,0)$ is $\exp[Z_i(s)+Z'_i(t)-b]$.

For each even integer $j\in[b/3,2b/3]$, ask the first drifted path to hit $j$ by $4b$, stay within one of $j$ for the following unit interval, and never reach $j+2$ thereafter. Ask the other to hit $b-j$ by $4b$ and stay within one for a unit interval. The probability is at least $c e^{-b}$ for a fixed $c>0$ and all large $b$. To see this, for either target $x$ the change of density $\exp Z(4b)$ reverses the drift to $+1/2$ by the Gaussian increment formula. At first hit by $4b$ the density is $e^x$ by stopping. Under positive drift the hit probability is at least $1/2$ since the terminal mean is $2b$. The probability of staying within one for unit time after a hit is a positive constant by Brownian continuity and the positive probability of remaining in $(-1/2,1/2)$ for unit time. The probability of ever rising an additional unit is at most $e^{-1}$ by the exponential martingale. Use the strong Markov property at each hit and one unit later.

For fixed $i$ the events at different $j$ are disjoint, since the first path cannot reach the next allowed level. Call the coordinate selected if any occurs. The number selected is a sum of independent indicators of mean total $\mu\ge c' r b e^{-b}=c' p b/w_0\to\infty$ and variance at most $\mu$. Each gives a rectangle of area one inside $[0,S]^2$ formed by the two post-hit intervals. There the indicated relative mass lies in $[e^{-2},e^2]$.

Call all masses other than $(0,0)$ and $(i,i)$ nuisance for that rectangle. Conditional on the entire pair of paths for $i$, the expected integral of nuisance mass relative to $(0,0)$ over the rectangle is $o(1)$ uniformly for selected $i$. Terms avoiding $i$ cost at most $(p+\omega)/w_0$ since each other-coordinate likelihood has expectation one. For terms with exactly one $i$ the remaining factor from that coordinate is
$$
 \exp[(Z_i(s)+Z'_i(t))/2+(s+t)/8]\le\exp[(b+2)/2+(8b+2)/8] .
$$
Multiply by $\omega/w_0$ for an $o(1)$ bound since $b\sim\log r$. By Markov, a selected coordinate has probability $o(1)$ conditional on its paths of losing more than half its rectangle when discarding points with relative nuisance greater than $1/20$. Thus the expected number of such losses is $o(\mu)$, and with probability tending to one at least $\mu/4$ rectangles retain area at least half. No independence of these losses is used.

The retained pieces for different coordinates are disjoint, as each other's indicated mass would exceed $1/20$. On each, the posterior variance of $X_i=Y_i$ is at least the product of the probabilities of $(0,0)$ and $(i,i)$, hence at least $e^{-2}/(1+e^2+1/20)^2>0$. The squared Frobenius integral therefore diverges in probability. This proves (4). Separate precision paths under $Q$ can have many incompatible intermediate explanations, even when the terminal dependence vanishes.

For a collapsing control take $r=1$, $w_0=w_1=1/2$, $S\to\infty$ separately. The Gaussian Gram gives eigenvalues $(1\pm e^{-S/8})/\sqrt2$, so (1) forces $\liminf G\ge1-1/\sqrt2$. Give the half-period fixed physical duration in these controls. To keep a **finite, strictly positive limiting edge** in (4), tensor the growing example with an independent equal-weight two-label factor at the same $S$ using $v_1=\sqrt{c/S}$ in a fresh coordinate, $v_0=0$. Its normalized eigenvalue ratio is $\tanh(c/16)$ by the same Gram calculation. Choose $c=16\operatorname{arctanh}(1/100)$ so this ratio is $1/100$. The joint posterior factors at every $(s,t)$, so its squared covariance still dominates the original block. Yet $1+x_M$ multiplies across the two factors, giving $x_M\to10^{-4}$ and $\limsup G\le1-(1+10^{-4})^{-3/2}<0.00015$. These claims concern thermal kernels, without any Wilson identification.

**Next test.** Bound (2) at growing $\beta$ on the original Wilson posterior with random mixture weight. For instance it suffices that on a set of mixture weights and observation paths of probability at least $1-\gamma$, the squared response integrated in $t$ with factor $1/(4z)$ is at most $h$, and its **integrated contribution** on the complement is below the margin in (3) after charging $h$. A small exceptional probability alone does not suffice for that unbounded integrand. Alternatively (1) charges at most the discarded $\nu$-mass when discarding whole weights from the sign difference, e.g. $(4/\pi)\arcsin\sqrt{\epsilon}$ for $z\notin[\epsilon,1-\epsilon]$, $0<\epsilon<1/2$. No upper of the required size has been obtained.

## 5. Only ordinary one-circle covariances at comparable likelihood

One can remove the mixture from the interior covariance in (2), and rigorously omit both extreme likelihood regions at **relative** cost. Write $r_t=dP_{\beta,t}/dQ_{\beta,t}$ and $b(s,t)=E_P[Y\mid D_s,E_t]-E_Q[Y\mid E_t]$. Define
$$
 J_u=E_Q\int_u^\beta \mathbf1_{\{1/2\le r_t\le2\}}
 \left|\int_0^1\operatorname{Cov}_P(Y,W(X)\mid d_v,E_t)\,dv\right|^2dt,
 \qquad J=J_0 .
$$
Use the full $D_\beta$ in the indicator even when deleting the strip. In the equal-prior experiment the retained posterior probabilities lie in $[1/3,2/3]$. Then
$$
 \boxed{\quad J/(8\sqrt2)\le 1-A\le J/2,\qquad
          |\sqrt{J_u}-\sqrt J|\le\sqrt{2k}.\quad}                       \tag{5}
$$
In particular $\limsup J_u<2(1-(1+1/\sqrt{44})^{-1/2})=0.1356028\ldots$ with $k=o(1)$ suffices. A collapsing mode forces $\liminf J_u\ge2-\sqrt2$. This reduction still tests arbitrarily concentrated modes.

Here the signed integral is $b(\beta,t)-b(u,t)$ by the same differentiation. The deletion estimate follows from the two disjoint norm costs in §2, now each at most $k$ without the $1/(4z)$ weight. Under $Q$ with $D_\beta$ fixed the positive likelihood martingale has $r_0=1$ and $dr_t=r_t b(\beta,t)\cdot dW'_t$ for the $Q$ innovation $W'$ by the same quotient rule. Use the convex function
$$
 F(x)=
 \begin{cases}
 2\log 2-2x,&0\le x<1/2,\\
 2(x-1-\log x),&1/2\le x\le 2,\\
 x-2\log 2,&x>2 .
 \end{cases}
$$
Its first derivative is continuous and Lipschitz. Itô gives $J=E_Q F(r_\beta)$ since $F(1)=0$ and $F''(x)=2x^{-2}$ inside the band, zero outside. Smooth approximation gives the same answer, since the bracket charges no fixed level. For the latter fact apply Itô to $\sqrt{(r_t-c)^2+\epsilon^2}$ at either boundary $c$. Its second derivative there is $1/\epsilon$ and the terminal expectation is bounded by $1+c+\epsilon$. All stochastic integrals with bounded derivative have mean zero by boundedness of $b$ and the finite second moment of its stochastic exponential at fixed cutoff.

Set $f(x)=(\sqrt x-1)^2/2$. On the band $F''/f''=8/\sqrt x$, and $F=f=F'=f'=0$ at one. Hence $F\le 8\sqrt2 f$ there and outside by the same curvature bound. On the band $F\ge 2f$. On $[0,1/2]$ the difference $F-2f$ is concave and nonnegative at both ends. Above two it has derivative $1/\sqrt x>0$. Taking expectations proves (5). The upper constant $1/2$ is forced at the level of scalar functions by $x\to\infty$.

**Finite replication of the restricted test.** With one terminal outer display under $U_{1/2}$ and $\theta=\pi_{1/2}$, put
$$
 H(q)=2(1-q) F(q/(1-q)),\quad H(1)=2.
$$
Then $J=E_{U_{1/2}}H(\theta)$. This convex perspective takes values in $[0,4\log 2]$. Its second derivative is zero outside $[1/3,2/3]$ and $4/(q^2(1-q))\le54$ inside, with continuous first derivative. At this same display independently redraw $m$ whole posterior assignments as in §3. For their average $\hat\theta$,
$$
 J\le E H(\hat\theta)\le J+\frac{27}{4m}.
$$
Use conditional Jensen and Taylor's inequality with conditional variance $\theta(1-\theta)/m$. Thus the restricted integral itself has an upper by a bounded finite-replication statistic, without classifying observations at a hard threshold. At $j$ independent outer draws the statistical error exceeds $\varepsilon$ with probability at most $4(\log 2)^2/(j\varepsilon^2)$ and expected work is $O(j(1+m)Mn^3)e^{30\beta n^3}$. Fresh outer data for each of the $m$ assignments would instead see a fair coin even for a collapsing sector. Seek an analytic upper on this single common-display statistic or the retained signed response in (5).

**Four redraws without an additive bias allowance.** For the full criterion (3), let $S_i$ be $+1$ for the one-circle assignment and $-1$ otherwise. Draw them independently given the same terminal display under $U_{1/2}$. Put $V_j=E[\prod_{i=1}^{2j} S_i]$. With $y=(2\theta-1)^2$, one has $V_j=E y^j$ and $G=E[1-\sqrt{1-y}]$ since $2\sqrt{\theta(1-\theta)}$ integrates to the affinity. Therefore
$$
 \frac12 V_1+\frac18 V_2\le G\le\frac12(V_1+V_2)\le V_1 .             \tag{6}
$$
More generally expand $1-\sqrt{1-y}=\sum_{j\ge1}c_j y^j$, $c_j=4^{-j}\binom{2j}j/(2j-1)>0$, $\sum c_j=1$ by monotone convergence. For a finite upper replace every power $j\ge m$ by the $m$-th. The bounds decrease to $G$ and are exact at both $y=0$ and $y=1$. This costs $2m$ conditional draws for one outer display, with a trial in $[-1,1]$. In particular $\limsup(V_1+V_2)<0.1356028$ suffices with $u=0$. The bound is a statement about one common display even for the fourth moment. A product of unconditional sign averages vanishes by the fair prior. The assignment differs from the between-circle swap in [PE57](period57.md).

## 6. Source reconstruction, search and replay

Read [the saved account](reading-alpoge.md), PE60 §7 and two **different** releases. I inspected selected source declarations, proofs and their hypotheses. I did not compare either mirror byte-for-byte to the distributed archives, run Lean or verify the full dependencies.

**November, Levent Alpöge with Claude.** [Remark](https://alpo.ge/remark.pdf) pp. 3–4, footnote 4 and items 7–10, 12, 14–16, describes aiming for about $\sqrt X$ lifts on definite unitary groups, an order-$m$ comparison of size against divisibility and a Bessel period independent of auxiliary Hecke characters. It also distinguishes the proposed extra averaging from the costs up to a $2/3$ barrier. I followed this past the outline in the [preservation mirror][nov]. [Main][main] and [Andrew Sutherland's November report](https://math.mit.edu/~drew/grh/) give RH and Dirichlet $L$-functions, including every modulus and imprimitive characters, with the pole exception for right-half-plane nonvanishing.

* [Statement, 10–45, 227–251][st] separates the weighted kernel chain, product of denominators and scalar adjoint claim. For the scalar chain, if $T_j T_j^*$ acts by $c_j$ on $S_j$, the product follows by peeling off the last pair only if the adjoints carry the preceding subspaces into the next. [ChainScalar, 10–30][cs] proves that membership by induction using the reverse order of adjoints. The stated Rallis inner-product identity on a subspace also needs subspace preservation for the corresponding vector conclusion there.
* The more specific [UpInjOfBForm, 29–76][inj] handles a zero row part separately, then chooses positive local values with a separate last step. On each nonzero component the scalar is $\kappa_0\prod_{i\in\mathrm{Fin}\,m} z_i$. The spanning property and nonzero scalars imply adjoint injectivity. [ThetaLiftAdjointScalarFormulaInjective, 32–38][hyp] uses positive scalar, spherical preservation and Schur inputs to supply the form. Its hypotheses include cusp rapid decay, unramified Howe, unitary Weil–Siegel, the indicated Hecke form, continuation and doubling assumptions. Neither a bound on this product nor independent copies follow from counting the factors.
* [BesselPeriodThetaLiftUnfolding, 52–95][bf] requires descent, a continuous automorphic input, rapid decay and a theta function. It converts the quotient integral by a semidirect Haar fundamental domain, using absolute convergence, then identifies the Jacobi period. [Double step, 21–22][ds] combines both unfolding directions with a link, automorphy and convergence. [The induction, 15–43][it] moves the right translation onto the first Weil factor in the last case. In the recursive case it passes the actual handed-down function and remaining regularity data to the shorter chain. [LastSeeSawThetaIdentity, 22–54][ss] uses the two orthogonal-sum tensor rules and the opposite-line identity with a specific Gram relation, evaluates at zero and factors a scalar through the linear map. [UnfoldingsOfChain, 23–28][un] assembles these laws. This is evidence for how the period is transported. I did not derive character independence for arbitrary data or independently reconstruct the full divisibility and norm comparison.

**December, Alpöge–Anonymous–Claude.** The [source distribution](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [Sutherland's project-zeros report, ExtendedRiemannHypothesisProvedB](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html) concern a separate number-field assertion, an entire continuation of $(s-1)\zeta_F(s)$ from $\Re s>1$ with every zero in $\Re s>0$ on $\Re s=1/2$. The report gives Lean 4.34.1 and Mathlib d13f23b7. In the [December mirror][dec], [M71675, 18–48][inp] requires a single rational approximation satisfying distance and weighted prime constraints together. I followed two ingredients of the field comparison in [M34779, 52–66, 96–149][fld] beyond PE60.

* [M88122, 13–45][ctr] uses total mass one. Centering subtracts the product of the means in the pairing. The squared distance therefore splits into centered distance squared plus the squared difference of the means. This supplies the nonexpansion in line 60 of M34779, leaving the distance multiplier in the prime sum.
* [M05796, 28–57, 59–122][cmp] is a related comparison in an imported module. Its first estimate uses injectivity of the chosen places over distinct rational primes, putting back the factor $\#D$ when changing to $\log P$. The proof of w063073 uses the host box bound and relaxes $\log(2S/\delta)$ to $2S/\delta$. With both inputs approximable, $R+2\delta,R'+2\delta\le S$, $\delta,K>0$, w761885 intersects the good-distance set with the good-approximation set only when the **sum** of exceptional costs is strictly below one. The common prime, two nonexpansions and triangle inequalities yield $\eta+2(e+e'+4\delta)+\sqrt{8SK}$ for the original distance. I have not proved the host hypotheses or asserted that this auxiliary result is used by the final theorem.

In (2) and (5) the common output and the order of summation are the relevant choices. The two independent fields supply the outer law. Posterior replication only estimates a conditional value at that display. None of the arithmetic premises is used as a Wilson estimate.

For comparison see Mark D. Reid and Robert C. Williamson, [Theorem 2, (8)–(10)](https://www.cs.mcgill.ca/~colt2009/papers/013.pdf#page=3) on integration of simple testing divergences and Igal Sason and Sergio Verdú, [Theorem 1](https://arxiv.org/pdf/1610.09110#page=2) on comparing scalar generators. The arcsine posterior integral and the affine continuations in (5) were derived above. Kartik Venkat and Tsachy Weissman, [Proposition 4, (31)–(33) and (135)–(139)](https://arxiv.org/pdf/1110.6654#page=21), identify a mismatched finite-power Gaussian estimation martingale using the true noise. Here the innovation is in the observation filtration under $Q$.

Searched the branch index, default-branch code and open PRs for “Wilson Gaussian cap covariance”, “Wilson martingale likelihood”, “Wilson Hellinger drift”, “Wilson conditional covariance cycles”, “skew divergence Wilson” and “posterior martingale skew divergence”. No default-branch code hit. The first and fourth PR searches found [10114](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/pull/10114) on the separate chart and inherited-history program, the others returned no PR. No priority claim.

Run [period61.py](period61.py) with Python 3 and NumPy. It evaluates a finite binary positive transfer with rare stationary probability, the binomial redraw upper and (6), the signed line with a nonconstant radial term, and two Gaussian quadrature orders for (1). The drift comparison uses Itô on $\sqrt{r_t}$, giving $G=E_Q\int\sqrt{r_t}|b(\beta,t)|^2dt/8$ by bounded $b$ and $E_Q r_t=1$. The last three outputs evaluate the growth factor in the lower bound on selected rectangles using $\log r=p^{-2}$ before rounding. These are floating-point controls, without Wilson simulations or a numerical claim about the limit in (4).

[nov]: https://github.com/homeowmorphism/riemann-hypothesis-original/tree/dfb571ff830b527224f1af09b00c7cccfc3b7ab3
[main]: https://github.com/homeowmorphism/riemann-hypothesis-original/blob/dfb571ff830b527224f1af09b00c7cccfc3b7ab3/src/Main.lean#L4-L12
[st]: https://github.com/homeowmorphism/riemann-hypothesis-original/blob/dfb571ff830b527224f1af09b00c7cccfc3b7ab3/src/Formalism/ThetaLiftIndependence/Statement.lean#L227-L251
[cs]: https://github.com/homeowmorphism/riemann-hypothesis-original/blob/dfb571ff830b527224f1af09b00c7cccfc3b7ab3/src/Formalism/ThetaLiftIndependence/ThetaOrbitSums/ChainScalar.lean#L10-L30
[inj]: https://github.com/homeowmorphism/riemann-hypothesis-original/blob/dfb571ff830b527224f1af09b00c7cccfc3b7ab3/src/Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/UpInjOfBForm.lean#L29-L76
[hyp]: https://github.com/homeowmorphism/riemann-hypothesis-original/blob/dfb571ff830b527224f1af09b00c7cccfc3b7ab3/src/Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/ThetaLiftAdjointScalarFormulaInjective.lean#L32-L38
[bf]: https://github.com/homeowmorphism/riemann-hypothesis-original/blob/dfb571ff830b527224f1af09b00c7cccfc3b7ab3/src/Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/BesselPeriodThetaLiftUnfolding.lean#L52-L95
[ds]: https://github.com/homeowmorphism/riemann-hypothesis-original/blob/dfb571ff830b527224f1af09b00c7cccfc3b7ab3/src/Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/BesselPeriodDoubleStepUnfoldingOfDescent.lean#L21-L22
[it]: https://github.com/homeowmorphism/riemann-hypothesis-original/blob/dfb571ff830b527224f1af09b00c7cccfc3b7ab3/src/Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/IteratedThetaUnfoldingOfDoubleStepLastTwoSteps.lean#L15-L43
[ss]: https://github.com/homeowmorphism/riemann-hypothesis-original/blob/dfb571ff830b527224f1af09b00c7cccfc3b7ab3/src/Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/LastSeeSawThetaIdentity.lean#L22-L54
[un]: https://github.com/homeowmorphism/riemann-hypothesis-original/blob/dfb571ff830b527224f1af09b00c7cccfc3b7ab3/src/Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/UnfoldingsOfChain.lean#L23-L28
[dec]: https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src
[inp]: https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M71675.lean#L18-L48
[fld]: https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M34779.lean#L52-L149
[ctr]: https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M88122.lean#L13-L45
[cmp]: https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M05796.lean#L28-L122
